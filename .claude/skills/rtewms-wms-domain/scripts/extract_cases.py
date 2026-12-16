#!/usr/bin/env python3
"""从 RTeWMS xmind 提取用例索引，生成 data/cases.tsv。

用法：
  python extract_cases.py \
    --xmind ../../../testcases/RTeWMS出库模块测试用例.xmind \
    --out ../data/cases.tsv

支持 XMind Zen（content.json）与旧版（content.xml）。
只提取标题匹配 M<模块>-<序号> 的节点，不依赖第三方库。
"""

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

CASE_RE = re.compile(r"^(?:【冒烟】)?(M\d+-\d+)\s*(.*)$")


def walk_zen(topic, module, rows, sheet):
    title = topic.get("title", "") or ""
    m = CASE_RE.match(title.strip())
    if m:
        rows.append((sheet, module, m.group(1), title.strip()))
    for child in topic.get("children", {}).get("attached", []):
        walk_zen(child, module, rows, sheet)


def parse_zen(content):
    sheets = json.loads(content.decode("utf-8"))
    rows = []
    for sheet in sheets:
        sheet_title = sheet.get("title", "") or ""
        root = sheet.get("rootTopic", {})
        for module_topic in root.get("children", {}).get("attached", []):
            module = (module_topic.get("title", "") or "").strip()
            walk_zen(module_topic, module, rows, sheet_title)
    return rows


def local(tag):
    """去掉 XML 命名空间，兼容旧版 XMind。"""
    return tag.rsplit("}", 1)[-1]


def child(el, name):
    for c in list(el):
        if local(c.tag) == name:
            return c
    return None


def walk_xml(topic, module, rows, sheet):
    title_el = child(topic, "title")
    title = (title_el.text or "").strip() if title_el is not None else ""
    m = CASE_RE.match(title)
    if m:
        rows.append((sheet, module, m.group(1), title))
    children = child(topic, "children")
    if children is None:
        return
    for topics in list(children):
        if local(topics.tag) != "topics":
            continue
        if topics.get("type") not in (None, "attached"):
            continue
        for topic_el in list(topics):
            if local(topic_el.tag) == "topic":
                walk_xml(topic_el, module, rows, sheet)


def parse_xml(content):
    root = ET.fromstring(content)
    rows = []
    for sheet in root.iter():
        if local(sheet.tag) != "sheet":
            continue
        title_el = child(sheet, "title")
        sheet_title = (title_el.text or "").strip() if title_el is not None else ""
        root_topic = child(sheet, "topic")
        if root_topic is None:
            continue
        children = child(root_topic, "children")
        if children is None:
            continue
        for topics in list(children):
            if local(topics.tag) != "topics":
                continue
            if topics.get("type") not in (None, "attached"):
                continue
            for module_topic in list(topics):
                if local(module_topic.tag) != "topic":
                    continue
                mt = child(module_topic, "title")
                module = (mt.text or "").strip() if mt is not None else ""
                walk_xml(module_topic, module, rows, sheet_title)
    return rows


def extract(xmind_path):
    with zipfile.ZipFile(xmind_path) as zf:
        names = set(zf.namelist())
        if "content.json" in names:
            return parse_zen(zf.read("content.json"))
        if "content.xml" in names:
            return parse_xml(zf.read("content.xml"))
        raise SystemExit("未找到 content.json 或 content.xml，可能不是有效的 xmind 文件")


def main():
    parser = argparse.ArgumentParser(description="提取 xmind 用例索引")
    parser.add_argument("--xmind", required=True, help="xmind 文件路径")
    parser.add_argument("--out", required=True, help="输出 TSV 路径")
    args = parser.parse_args()

    xmind = Path(args.xmind)
    if not xmind.exists():
        raise SystemExit(f"文件不存在：{xmind}")

    rows = extract(xmind)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        f.write("sheet\tmodule\tcase_id\ttitle\n")
        for row in rows:
            f.write("\t".join(row) + "\n")

    prefixed = sum(1 for r in rows if "【冒烟】" in r[3])
    print(f"已写入 {out}：共 {len(rows)} 条，其中【冒烟】{prefixed} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
