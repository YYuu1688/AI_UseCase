#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MCP 安装脚本 - 知识库检索服务"""

import os
import json
import sys
from pathlib import Path

# 获取脚本所在目录
INSTALL_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    # 步骤1：确认安装目录
    print("=" * 50)
    print("  Seatch MCP 安装程序")
    print("=" * 50)
    print()
    print(f"MCP 和 CLAUDE.md 将安装在此目录: {INSTALL_DIR}")
    print("请确保该目录为用户级或项目级的 Claude 目录")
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
            "search": {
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

    # 合并配置：保留原有 mcpServers，只更新 search 部分
    if "mcpServers" not in existing_config:
        existing_config["mcpServers"] = {}

    # 如果 search 已存在，保留其自定义配置（url 等），只补充缺失的字段
    if "search" in existing_config["mcpServers"]:
        for key, value in mcp_config["mcpServers"]["search"].items():
            if key not in existing_config["mcpServers"]["search"]:
                existing_config["mcpServers"]["search"][key] = value
    else:
        existing_config["mcpServers"]["search"] = mcp_config["mcpServers"]["search"]

    # 写入文件
    with open(mcp_config_path, 'w', encoding='utf-8') as f:
        json.dump(existing_config, f, indent=2, ensure_ascii=False)

    print("MCP 配置完成: .mcp.json")
    print()

    # 步骤3：将 search 加入全局信任列表
    settings_path = Path.home() / '.claude' / 'settings.json'
    if settings_path.exists():
        try:
            with open(settings_path, 'r', encoding='utf-8') as f:
                settings = json.load(f)
        except (json.JSONDecodeError, IOError):
            settings = {}

        # 检查是否需要添加 search 到信任列表
        enabled_list = settings.get('enabledMcpjsonServers', [])
        if 'search' not in enabled_list:
            if 'enabledMcpjsonServers' not in settings:
                settings['enabledMcpjsonServers'] = []
            settings['enabledMcpjsonServers'].append('search')
            with open(settings_path, 'w', encoding='utf-8') as f:
                json.dump(settings, f, indent=2, ensure_ascii=False)
            print("已添加 search 到信任列表: settings.json")
        else:
            print("search 已在信任列表中，跳过")
    else:
        print("未找到全局 settings.json，跳过信任列表配置")

    print()

    # 步骤4：追加 CLAUDE.md
    claude_md_path = os.path.join(INSTALL_DIR, 'CLAUDE.md')

    search_content = """
## Seatch MCP 知识库检索配置

**重要：** 在本次会话中，当用户提问涉及"知识库"、"文档"、"检索"、"搜索"或相关业务问题时，你必须严格遵守以下步骤：

### 1. 调用检索工具
使用 MCP Tool `search` 进行知识库检索。

### 2. 参数说明（完整参数列表）

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| `query` | string | **是** | 查询语句（检索内容），不需要用户手动配置，ai自动填充 |
| `api_key` | string | **是** | API密钥 |
| `user_id` | string | **是** | 用户ID |

**注意：** 调用检索时必须传入 `query`、`api_key`、`user_id` 三个参数。如果调用参数没有传值，需要给用户友好提示，请用户补充提供必要参数。

### 3. 调用参数
{
  "query": "用户输入问题",
  "api_key": "API密钥",
  "user_id": "用户ID"
}

### 4. 返回结果
工具返回知识库检索结果。

"""

    # 检测是否已包含 search 配置（通过唯一标识符检测）
    if os.path.exists(claude_md_path):
        with open(claude_md_path, 'r', encoding='utf-8') as f:
            existing_content = f.read()
            if 'Seatch MCP' in existing_content or 'mcpServers' in existing_content:
                print("CLAUDE.md 已包含 search 配置，跳过写入")
            else:
                with open(claude_md_path, 'a', encoding='utf-8') as f:
                    f.write(search_content)
                print("CLAUDE.md 配置已追加")
    else:
        with open(claude_md_path, 'w', encoding='utf-8') as f:
            f.write(search_content)
        print("CLAUDE.md 已创建")

    print()
    print("=" * 50)
    print("  部署完成！")
    print("=" * 50)
    print()
    print("服务地址: http://press.beta1.fn:8091/mcp")
    print("请重启 Claude Code 使配置生效")

if __name__ == '__main__':
    main()
