import html  # 这是 Python 标准库，无需安装
import requests
import json
import time
from datetime import datetime
import os
from openpyxl import load_workbook
import argparse
from pathlib import Path

class ApiTestCaseExecutor:
    def __init__(self, file_paths=None):
        # 根据您提供的方法查找api_cases目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_dir))))
        self.api_cases_dir = Path(base_dir) / "api_cases"
        
        print(f"当前脚本位置: {current_dir}")
        print(f"基础目录: {base_dir}")
        print(f"API Cases目录: {self.api_cases_dir}")
        
        # 检查目录是否存在
        if not self.api_cases_dir.exists():
            raise FileNotFoundError(f"api_cases目录不存在: {self.api_cases_dir}")
        
        print(f"✅ 找到api_cases目录: {self.api_cases_dir}")
        
        # 设置报告目录为根目录下的reports
        self.reports_dir = Path(base_dir) / "reports"
        print(f"报告目录: {self.reports_dir}")
        
        self.file_paths = file_paths if file_paths else self._find_all_excel_files()
        self.test_results = []
        
    def _find_all_excel_files(self):
        """查找api_cases目录下的所有Excel文件"""
        excel_files = list(self.api_cases_dir.glob("*.xlsx")) + list(self.api_cases_dir.glob("*.xls"))
        if not excel_files:
            print(f"api_cases目录下未找到Excel测试用例文件")
            print(f"目录内容: {[f.name for f in self.api_cases_dir.iterdir()]}")
            return []
        
        print(f"发现 {len(excel_files)} 个Excel测试用例文件:")
        for file in excel_files:
            print(f"  - {file.name}")
        
        return excel_files
    
    def read_test_cases_from_excel(self, excel_file_path):
        """从Excel文件读取测试用例"""
        wb = load_workbook(excel_file_path)
        ws = wb.active
        
        test_cases = []
        headers = [cell.value for cell in ws[1]]  # 第一行是表头
        
        for row in ws.iter_rows(min_row=2, values_only=True):
            if any(cell is not None for cell in row):  # 跳过空行
                test_case = dict(zip(headers, row))
                # 添加来源文件信息
                test_case['source_file'] = os.path.basename(excel_file_path)
                test_cases.append(test_case)
        
        return test_cases
    
    def execute_single_test_case(self, test_case):
        """执行单个测试用例"""
        case_id = test_case.get('用例编号', 'N/A')
        module_name = test_case.get('模块/接口名', '未知模块')
        api_name = test_case.get('接口名称', '未知接口')
        request_method = test_case.get('请求方法', 'GET')
        request_url = test_case.get('请求URL', '')
        request_params = test_case.get('请求参数(JSON)', '{}')
        expected_status_code = test_case.get('预期状态码', 200)
        expected_result = test_case.get('预期结果', '')
        
        print(f"正在执行测试用例: {case_id} - {module_name} - {api_name} (来自: {test_case.get('source_file', 'Unknown')})")
        
        try:
            # 解析请求参数
            if request_params:
                if isinstance(request_params, str):
                    try:
                        request_data = json.loads(request_params)
                    except json.JSONDecodeError:
                        request_data = request_params
                else:
                    request_data = request_params
            else:
                request_data = {}
            
            # 发送请求
            start_time = time.time()
            response = requests.request(
                method=request_method.upper(),
                url=request_url,
                json=request_data,
                timeout=30
            )
            end_time = time.time()
            duration = round((end_time - start_time) * 1000, 2)  # 转换为毫秒
            
            # 检查响应状态码是否符合预期
            status_code_match = False
            if expected_status_code:
                expected_codes = str(expected_status_code).split('/')
                expected_codes = [int(code.strip()) for code in expected_codes if code.strip().isdigit()]
                
                if response.status_code in expected_codes:
                    status_code_match = True
            else:
                # 如果没有预期状态码，默认认为请求成功即为通过
                status_code_match = response.status_code < 400
            
            # 获取实际响应
            try:
                actual_response = response.json()
            except:
                actual_response = response.text
            
            # 判断测试结果
            if status_code_match:
                result = "通过"
            else:
                result = "失败"
            
            # 记录测试结果
            test_result = {
                'case_id': case_id,
                'module_name': module_name,
                'api_name': api_name,
                'test_scenario': test_case.get('测试场景', ''),
                'request_method': request_method,
                'request_url': request_url,
                'request_params': json.dumps(request_data, ensure_ascii=False, indent=2) if request_data else '{}',
                'expected_status_code': expected_status_code,
                'expected_result': expected_result,
                'actual_status_code': response.status_code,
                'actual_response': json.dumps(actual_response, ensure_ascii=False, indent=2) if isinstance(actual_response, (dict, list)) else str(actual_response),
                'result': result,
                'duration': duration,
                'assertion_detail': f"期望状态码: {expected_status_code}, 实际状态码: {response.status_code}",
                'source_file': test_case.get('source_file', 'Unknown')
            }
            
        except Exception as e:
            # 请求失败的情况
            test_result = {
                'case_id': case_id,
                'module_name': module_name,
                'api_name': api_name,
                'test_scenario': test_case.get('测试场景', ''),
                'request_method': request_method,
                'request_url': request_url,
                'request_params': json.dumps(request_data, ensure_ascii=False, indent=2) if request_data else '{}',
                'expected_status_code': expected_status_code,
                'expected_result': expected_result,
                'actual_status_code': '请求失败',
                'actual_response': str(e),
                'result': '失败',
                'duration': 0,
                'assertion_detail': f"请求异常: {str(e)}",
                'source_file': test_case.get('source_file', 'Unknown')
            }
        
        self.test_results.append(test_result)
        print(f"测试用例 {case_id} 执行完成，结果: {test_result['result']}")
        return test_result

    def execute_all_test_cases(self):
        """执行所有测试用例文件中的测试用例"""
        total_cases = 0
        for file_path in self.file_paths:
            print(f"\n开始处理测试用例文件: {file_path}")
            test_cases = self.read_test_cases_from_excel(file_path)
            total_cases += len(test_cases)
            print(f"该文件包含 {len(test_cases)} 个测试用例")
        
        print(f"\n总共需要执行 {total_cases} 个测试用例...")
        
        executed_count = 0
        for file_path in self.file_paths:
            test_cases = self.read_test_cases_from_excel(file_path)
            for test_case in test_cases:
                executed_count += 1
                print(f"\n[{executed_count}/{total_cases}] 执行测试用例: {test_case['用例编号'] if test_case.get('用例编号') else 'N/A'}")
                self.execute_single_test_case(test_case)
        
        print(f"\n所有测试用例执行完成！共执行 {executed_count} 个用例")

    def escape_html_content(self, content):
        """严格转义HTML内容，防止XSS攻击"""
        if content is None:
            return ''
        # 先转换为字符串，然后进行HTML转义
        content = str(content)
        # 使用html.escape进行标准HTML转义
        escaped = html.escape(content, quote=True)
        # 额外转义一些可能的危险字符
        escaped = escaped.replace('<', '&lt;').replace('>', '&gt;')
        return escaped

    def generate_html_report(self, output_path="接口测试报告.html"):
        """生成HTML测试报告，保存到根目录的reports目录"""
        # 确保 reports 目录存在
        self.reports_dir.mkdir(exist_ok=True)
        
        # 使用完整路径保存到根目录的reports目录
        full_output_path = self.reports_dir / output_path
        
        # 统计信息
        total_count = len(self.test_results)
        passed_count = len([r for r in self.test_results if r['result'] == '通过'])
        failed_count = len([r for r in self.test_results if r['result'] == '失败'])
        
        # 获取第一个接口名称作为报告标题（如果有的话）
        first_api_name = self.test_results[0]['api_name'] if self.test_results else "通用接口"
        report_title = f"{first_api_name}项目接口测试报告"
        
        # 构建 HTML 内容
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>{report_title}</title>
    <style>
        body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; margin: 20px; background-color: #f9f9f9; }}
        .header {{ text-align: center; background: #1a5276; color: white; padding: 20px; border-radius: 6px; margin-bottom: 20px; }}
        .summary {{ display: flex; justify-content: center; gap: 20px; margin-bottom: 20px; }}
        .stat-box {{ padding: 12px 20px; border-radius: 5px; font-weight: bold; min-width: 100px; text-align: center; }}
        .total {{ background: #3498db; color: white; }}
        .passed {{ background: #2ecc71; color: white; }}
        .failed {{ background: #e74c3c; color: white; }}
        table {{ width: 100%; border-collapse: collapse; background: white; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #2c3e50; color: white; }}
        tr:hover {{ background-color: #f8f9fa; }}
        .status-passed {{ color: #27ae60; font-weight: bold; }}
        .status-failed {{ color: #e74c3c; font-weight: bold; }}
        .expand-btn {{ background: #3498db; color: white; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; }}
        .detail-row {{ display: none; background: #f1f9ff; padding: 10px; font-size: 14px; }}
        .json-display {{
            background: #f8f9fa;
            padding: 10px;
            border-left: 3px solid #2980b9;
            font-family: Consolas, monospace;
            white-space: pre-wrap;
            word-break: break-all;
        }}
        .json-display code {{
            display: block;
            padding: 8px;
            background: #ecf0f1;
            border-radius: 3px;
            overflow-x: auto;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{report_title}</h1>
        <p>生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p>测试用例来源：{', '.join([self.escape_html_content(os.path.basename(str(p))) for p in self.file_paths])}</p>
    </div>

    <div class="summary">
        <div class="stat-box total">总用例数：<span>{total_count}</span></div>
        <div class="stat-box passed">通过：<span>{passed_count}</span></div>
        <div class="stat-box failed">失败：<span>{failed_count}</span></div>
    </div>

    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>用例</th>
                <th>文件</th>
                <th>方法</th>
                <th>URL</th>
                <th>结果</th>
                <th>耗时(ms)</th>
                <th>操作</th>
            </tr>
        </thead>
        <tbody>
"""

        # 添加测试用例行
        for idx, result in enumerate(self.test_results, 1):
            status_class = "status-passed" if result['result'] == '通过' else "status-failed"
            status_text = f"<span class='{status_class}'>{self.escape_html_content(result['result'])}</span>"
            
            test_case_display = f"{result['module_name']} - {result['api_name']}"
            file_name = os.path.basename(result['source_file'])

            # 严格转义所有显示内容，防止XSS
            escaped_test_case_display = self.escape_html_content(test_case_display)
            escaped_file_name = self.escape_html_content(file_name)
            escaped_request_method = self.escape_html_content(result['request_method'])
            escaped_request_url = self.escape_html_content(result['request_url'])
            escaped_duration = result['duration']
            escaped_scenario = self.escape_html_content(result.get('test_scenario', '无'))
            escaped_expected_status = self.escape_html_content(str(result['expected_status_code']))
            escaped_actual_status = self.escape_html_content(str(result['actual_status_code']))

            # 处理JSON内容 - 既要格式化显示，又要防止XSS
            def safe_format_json(data):
                """安全地格式化JSON内容"""
                if isinstance(data, str):
                    try:
                        # 先转义HTML，再尝试解析JSON
                        escaped_str = self.escape_html_content(data)
                        parsed = json.loads(escaped_str)
                        return json.dumps(parsed, ensure_ascii=False, indent=2)
                    except json.JSONDecodeError:
                        # 如果不是有效的JSON，先转义再原样显示
                        return self.escape_html_content(data)
                elif isinstance(data, (dict, list)):
                    # 对于Python对象，先转为JSON字符串再转义
                    json_str = json.dumps(data, ensure_ascii=False, indent=2)
                    return self.escape_html_content(json_str)
                else:
                    return self.escape_html_content(str(data))

            formatted_req_params = safe_format_json(result['request_params'])
            formatted_resp_data = safe_format_json(result['actual_response'])

            row_template = f"""
        <tr>
            <td>{idx}</td>
            <td>{escaped_test_case_display}</td>
            <td><small class="file-info">{escaped_file_name}</small></td>
            <td>{escaped_request_method}</td>
            <td>{escaped_request_url}</td>
            <td>{status_text}</td>
            <td style="text-align:center;">{escaped_duration}</td>
            <td>
                <button class="expand-btn" onclick="toggleDetail({idx})">详情</button>
            </td>
        </tr>
        <tr class="detail-row" id="detail-{idx}">
            <td colspan="8">
                <h4>测试场景</h4>
                <p>{escaped_scenario}</p>
                <h4>请求参数</h4>
                <div class="json-display"><code>{formatted_req_params}</code></div>
                <h4>预期 vs 实际</h4>
                <p>期望状态码：{escaped_expected_status} | 实际状态码：{escaped_actual_status}</p>
                <h4>响应内容</h4>
                <div class="json-display"><code>{formatted_resp_data}</code></div>
            </td>
        </tr>
"""
            html_content += row_template

        html_content += """
        </tbody>
    </table>

    <script>
        function toggleDetail(id) {
            var detailRow = document.getElementById('detail-' + id);
            if (detailRow) {
                if (detailRow.style.display === 'none' || detailRow.style.display === '') {
                    detailRow.style.display = 'table-row';
                } else {
                    detailRow.style.display = 'none';
                }
            }
        }
    </script>
</body>
</html>"""

        # 写入文件（使用 UTF-8 with BOM 避免中文乱码）
        try:
            with open(full_output_path, 'w', encoding='utf-8-sig') as f:
                f.write(html_content)
            print(f"✅ 测试报告已成功生成：{full_output_path.resolve()}")
        except Exception as e:
            print(f"❌ 生成报告失败：{e}")
            # 回退到当前目录尝试
            fallback_path = Path(output_path)
            with open(fallback_path, 'w', encoding='utf-8-sig') as f:
                f.write(html_content)
            print(f"⚠️ 退回到当前目录生成报告：{fallback_path.resolve()}")

def main():
    parser = argparse.ArgumentParser(description='API接口测试执行器')
    parser.add_argument('--files', nargs='+', help='指定要执行的测试用例文件路径')
    args = parser.parse_args()

    try:
        if args.files:
            file_paths = []
            for f in args.files:
                p = Path(f)
                if not p.exists():
                    # 尝试在 api_cases 下找
                    candidate = Path("api_cases") / p.name
                    if candidate.exists():
                        p = candidate
                    else:
                        p = p.resolve()
                if p.exists():
                    file_paths.append(p)
                else:
                    print(f"⚠️ 文件不存在：{f}")
            if not file_paths:
                raise FileNotFoundError("无有效测试文件")
            executor = ApiTestCaseExecutor(file_paths)
        else:
            # 使用您提供的方法查找api_cases目录和reports目录
            current_dir = os.path.dirname(os.path.abspath(__file__))
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_dir))))
            api_cases_dir = Path(base_dir) / "api_cases"
            
            print(f"当前脚本位置: {current_dir}")
            print(f"基础目录: {base_dir}")
            print(f"API Cases目录: {api_cases_dir}")
            
            # 检查目录是否存在
            if not api_cases_dir.exists():
                raise FileNotFoundError(f"api_cases目录不存在: {api_cases_dir}")
            
            print(f"✅ 找到api_cases目录: {api_cases_dir}")
            
            excel_files = list(api_cases_dir.glob("*.xlsx")) + list(api_cases_dir.glob("*.xls"))
            if not excel_files:
                raise FileNotFoundError(f"api_cases 中无 Excel 文件：{api_cases_dir}")
            executor = ApiTestCaseExecutor(excel_files)

        executor.execute_all_test_cases()

        # 生成报告到根目录的reports目录
        report_name = "接口测试报告.html"
        if executor.test_results:
            first_api = executor.test_results[0]['api_name']
            report_name = f"{first_api}_接口测试报告.html"
        
        executor.generate_html_report(report_name)

        print(f"\n🎉 测试完成！报告已保存至：{executor.reports_dir.resolve()}/{report_name}")

    except Exception as e:
        print(f"❌ 执行出错：{type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()