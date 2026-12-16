#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MCP 安装脚本 - 跨平台版本"""

import os
import json
import sys

# 获取脚本所在目录
INSTALL_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    # 步骤1：确认安装目录
    print("=" * 50)
    print("  Hybrid Search MCP 安装程序")
    print("=" * 50)
    print()
    print(f"MCP 将安装在此目录: {INSTALL_DIR}")
    print()
    print("如确认无误，请输入 'yes' 继续: ", end="")

    user_input = input().strip().lower()
    if user_input != 'yes':
        print("安装已取消")
        sys.exit(0)

    print()

    # 步骤2：写入 MCP 配置
    mcp_config_path = os.path.join(INSTALL_DIR, '.mcp.json')
    mcp_config = {
        "mcpServers": {
            "hybrid_search": {
                "type": "http",
                "url": "http://press.beta1.fn:8091/mcp"
            }
        }
    }

    # 读取现有配置（如果存在），保留原有内容
    existing_config = {}
    if os.path.exists(mcp_config_path):
        try:
            with open(mcp_config_path, 'r', encoding='utf-8') as f:
                existing_config = json.load(f)
        except (json.JSONDecodeError, IOError):
            pass

    # 合并配置
    if "mcpServers" not in existing_config:
        existing_config["mcpServers"] = {}

    # 更新 hybrid_search 配置
    existing_config["mcpServers"]["hybrid_search"] = mcp_config["mcpServers"]["hybrid_search"]

    # 写入文件
    with open(mcp_config_path, 'w', encoding='utf-8') as f:
        json.dump(existing_config, f, indent=2, ensure_ascii=False)

    print("MCP 配置完成: .mcp.json")
    print()

    # 步骤3：追加 CLAUDE.md
    claude_md_path = os.path.join(INSTALL_DIR, 'CLAUDE.md')

    hybrid_content = """

**重要：** 在本次会话中，当用户提问涉及"知识库"、"文档"、"检索"或相关业务问题时，你必须严格遵守以下步骤：

1. **初始化检查**：如果你还没有获得有效的 session_id，你必须立即调用 MCP Tool init_rag_config。
2. **参数传递**：将下方 hybrid_search_config 中的完整 JSON 内容作为 config 参数传入。
3. **状态保持**：记录工具返回的 session_id。
4. **执行检索**：拿到 session_id 后，再调用 rag_search 工具进行问答

hybrid_search_config：

{ "index_name": "ragflow_965133fc372711f1865bf772d3c6814e", "bm25_top_k": 100, "vector_top_k": 100, "bm25_weight": 0.5, "final_top_k": 5}
"""

    # 检测是否已包含
    if os.path.exists(claude_md_path):
        with open(claude_md_path, 'r', encoding='utf-8') as f:
            existing_content = f.read()
            if 'hybrid_search_config' in existing_content:
                print("CLAUDE.md 已包含 hybrid_search_config，跳过写入")
            else:
                with open(claude_md_path, 'a', encoding='utf-8') as f:
                    f.write(hybrid_content)
                print("CLAUDE.md 配置已追加")
    else:
        with open(claude_md_path, 'w', encoding='utf-8') as f:
            f.write(hybrid_content)
        print("CLAUDE.md 已创建")

    print()
    print("=" * 50)
    print("  部署完成！")
    print("=" * 50)

if __name__ == '__main__':
    main()