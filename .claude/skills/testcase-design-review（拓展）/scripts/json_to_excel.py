#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON to excel转换工具

调用方式

    1.命令行调用方式:
        python json_to_excel.py -i input.json -o ./output.xlsx

    参数说明:
        -i, --input     输入的JSON文件名称路径（必需）
        -o, --output    输出的Excel文件名称路径（必需）




    2.作为模块导入:
        from json_to_excel import json_to_excel

        data = [
             {
                "模块名称": "登录",
                "用例名称": "正确的用户名密码 登录成功",
                "优先级": "1",
                "前置条件": "用户已注册且状态正常",
                "操作步骤": "1.输入正确的用户名\n2.输入正确的密码\n3.点击登录 按钮\n",
                "预期结果": "1.用户名输入成功\n2.密码以密文显示\n3.登录成功，跳转至系统首页，显示用户信息\n"
            }
        ]
        json_to_excel(data, "output.xlsx")

"""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from typing import List, Dict, Optional
from openpyxl import load_workbook

# 默认模板路径
DEFAULT_TEMPLATE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates', 'Excel模版.xlsx')


def json_to_excel(
    json_data: List[Dict],
    output_path: str,
    template_path: Optional[str] = None
) -> Dict:
    """
    将JSON测试用例数据写入Excel模板副本

    Args:
        json_data: JSON格式的测试用例数据列表
        output_path: 输出文件完整路径（包含文件名）
        template_path: Excel模板文件路径（可选，默认使用 DEFAULT_TEMPLATE_PATH）

    Returns:
        Dict: {
            "success": bool,
            "file_path": str,      # 成功时返回
            "message": str,        # 成功或失败的提示
            "count": int           # 写入的用例数量
        }
    """
    result = {
        "success": False,
        "file_path": None,
        "message": "",
        "count": 0
    }

    # 验证输入
    if not json_data or not isinstance(json_data, list):
        result["message"] = "输入数据为空或格式错误"
        return result

    # 使用默认模板路径
    if template_path is None:
        template_path = DEFAULT_TEMPLATE_PATH

    # 检查模板文件
    if not os.path.exists(template_path):
        result["message"] = f"模板文件不存在: {template_path}"
        return result

    # 确保输出目录存在
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # 确保文件扩展名为 .xlsx
    if not output_path.endswith('.xlsx'):
        output_path += '.xlsx'

    try:
        # 复制模板文件
        shutil.copy2(template_path, output_path)

        # 加载并写入数据
        wb = load_workbook(output_path)
        ws = wb["用例"]

        field_mapping = {
            "模块名称": "C",
            "用例名称": "E",
            "优先级": "J",
            "前置条件": "F",
            "操作步骤": "G",
            "预期结果": "H",
        }

        start_row = 2
        for idx, case in enumerate(json_data):
            row = start_row + idx
            for json_field, col_letter in field_mapping.items():
                if json_field in case:
                    ws[f"{col_letter}{row}"].value = case[json_field]

        wb.save(output_path)

        result["success"] = True
        result["file_path"] = output_path
        result["message"] = f"成功生成文件: {os.path.basename(output_path)}"
        result["count"] = len(json_data)

    except Exception as e:
        result["message"] = f"生成失败: {str(e)}"
        # 清理失败时产生的临时文件
        if os.path.exists(output_path):
            os.remove(output_path)

    return result


def _parse_args() -> argparse.Namespace:
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description="将JSON文件转换为Excel测试用例",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python json_to_excel.py -i testcases.json -o output.xlsx

        """
    )

    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="输入的JSON文件路径（必需）"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        required=True,
        help="输出的Excel文件路径（必需）"
    )

    parser.add_argument(
        "-t", "--template",
        type=str,
        default=None,
        help="Excel模板文件路径（可选，默认使用内置模板）"
    )

    return parser.parse_args()


def _load_json_file(file_path: str) -> List[Dict]:
    """加载并验证JSON文件"""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")

    if not path.is_file():
        raise ValueError(f"路径不是文件: {file_path}")

    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON解析错误: {e}")
    except Exception as e:
        raise ValueError(f"读取文件失败: {e}")

    if not isinstance(data, list):
        raise ValueError("JSON根元素必须是数组")

    return data


def main() -> int:
    """命令行入口"""
    args = _parse_args()

    try:
        test_cases = _load_json_file(args.input)
        result = json_to_excel(
            json_data=test_cases,
            output_path=args.output,
            template_path=args.template
        )

        if result["success"]:
            print(f"Excel文件已生成: {result['file_path']}")
            print(f"共写入 {result['count']} 条测试用例")
            return 0
        else:
            print(f"错误: {result['message']}", file=sys.stderr)
            return 1

    except FileNotFoundError as e:
        print(f"错误: {e}", file=sys.stderr)
        return 1

    except ValueError as e:
        print(f"错误: {e}", file=sys.stderr)
        return 1

    except Exception as e:
        print(f"未知错误: {e}", file=sys.stderr)
        return 1



if __name__ == "__main__":
    sys.exit(main())
