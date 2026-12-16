from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import json
from datetime import datetime

wb = Workbook()
sheet = wb.active

headers = ['用例编号', '优先级', '模块/接口名', '接口名称', '测试场景', '请求方法', '请求URL', 'ContentType', '请求参数(JSON)', '预期状态码', '预期结果']

header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
header_font = Font(bold=True, color='FFFFFF')

for col_num, header in enumerate(headers, 1):
    cell = sheet.cell(row=1, column=col_num, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')

column_widths = [12, 8, 20, 25, 25, 10, 50, 12, 80, 12, 30]
for col_num, width in enumerate(column_widths, 1):
    sheet.column_dimensions[chr(64 + col_num)].width = width

base_data = {
    'storeCode': '1001',
    'pgSeq': '1',
    'orderId': '2604165890198146194',
    'serialNo': '28951',
    'userId': '10131932102'
}

test_cases = []

# 接口1: 写入会员店搜索满意度反馈
test_cases.append({
    '用例编号': 'CLUB_COMMENT_001',
    '优先级': 'P0',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '正常场景-提交满意反馈',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'createId': '',
        'feedbackLabels': '商品齐全',
        'feedbackType': 1,
        'hopeList': '有机蔬菜',
        'pgSeq': base_data['pgSeq'],
        'searchWord': '蔬菜',
        'storeCode': base_data['storeCode'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,提交成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_002',
    '优先级': 'P0',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '正常场景-提交不满意反馈',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'createId': '',
        'feedbackLabels': '商品不足',
        'feedbackType': 0,
        'hopeList': '新鲜水果',
        'pgSeq': base_data['pgSeq'],
        'searchWord': '水果',
        'storeCode': base_data['storeCode'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,提交成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_003',
    '优先级': 'P0',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '正常场景-匿名用户提交反馈',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'createId': 'anonymous',
        'feedbackLabels': '搜索功能好用',
        'feedbackType': 1,
        'hopeList': '',
        'pgSeq': base_data['pgSeq'],
        'searchWord': '牛奶',
        'storeCode': base_data['storeCode'],
        'userId': ''
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,提交成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_004',
    '优先级': 'P1',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '异常场景-缺少必填参数',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({}, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,参数校验失败'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_005',
    '优先级': 'P1',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '异常场景-feedbackType参数值错误',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'createId': '',
        'feedbackLabels': '',
        'feedbackType': 2,
        'hopeList': '',
        'pgSeq': base_data['pgSeq'],
        'searchWord': '测试',
        'storeCode': base_data['storeCode'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,feedbackType值只能为0或1'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_006',
    '优先级': 'P2',
    '模块/接口名': '会员店搜索满意度反馈',
    '接口名称': '写入会员店搜索满意度反馈',
    '测试场景': '异常场景-feedbackLabels参数过长',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/search/feedback',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'createId': '',
        'feedbackLabels': 'A' * 1000,
        'feedbackType': 1,
        'hopeList': '',
        'pgSeq': base_data['pgSeq'],
        'searchWord': '测试',
        'storeCode': base_data['storeCode'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,参数长度超限'
})

# 接口2: 写入客诉处理结果
test_cases.append({
    '用例编号': 'CLUB_COMMENT_007',
    '优先级': 'P0',
    '模块/接口名': '同步客诉处理结果',
    '接口名称': '写入客诉处理结果',
    '测试场景': '正常场景-写入客诉处理结果',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/complain/sync',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'catogoryName': '商品质量问题',
        'commentSeq': 'COMMENT001',
        'handingRemark': '已联系客户处理',
        'handingStatus': 1,
        'handingTime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'handler': '客服001',
        'orderId': base_data['orderId'],
        'orderSubIds': 'SUB001,SUB002',
        'problemCat': '商品类',
        'updateId': 'ADMIN001',
        'updateTime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,同步成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_008',
    '优先级': 'P1',
    '模块/接口名': '同步客诉处理结果',
    '接口名称': '写入客诉处理结果',
    '测试场景': '异常场景-缺少orderId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/complain/sync',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'catogoryName': '商品质量问题',
        'commentSeq': 'COMMENT001',
        'handingRemark': '',
        'handingStatus': 1,
        'handingTime': '',
        'handler': '',
        'orderId': '',
        'orderSubIds': '',
        'problemCat': '',
        'updateId': '',
        'updateTime': '',
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单ID必填'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_009',
    '优先级': 'P2',
    '模块/接口名': '同步客诉处理结果',
    '接口名称': '写入客诉处理结果',
    '测试场景': '异常场景-handingTime格式错误',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/complain/sync',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'catogoryName': '商品质量问题',
        'commentSeq': 'COMMENT001',
        'handingRemark': '已处理',
        'handingStatus': 1,
        'handingTime': '2024-01-01',
        'handler': '客服001',
        'orderId': base_data['orderId'],
        'orderSubIds': 'SUB001',
        'problemCat': '商品类',
        'updateId': '',
        'updateTime': '',
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,时间格式错误'
})

# 接口3: 获取商品差评&配送差评标签
test_cases.append({
    '用例编号': 'CLUB_COMMENT_010',
    '优先级': 'P0',
    '模块/接口名': '评论标签信息',
    '接口名称': '获取商品差评&配送差评标签',
    '测试场景': '正常场景-获取配送标签',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/labels/getLabels',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'cpSeqs': []
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,返回配送标签列表'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_011',
    '优先级': 'P0',
    '模块/接口名': '评论标签信息',
    '接口名称': '获取商品差评&配送差评标签',
    '测试场景': '正常场景-获取商品标签',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/labels/getLabels',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'cpSeqs': ['CAT001', 'CAT002']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,返回商品分类对应的标签'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_012',
    '优先级': 'P1',
    '模块/接口名': '评论标签信息',
    '接口名称': '获取商品差评&配送差评标签',
    '测试场景': '异常场景-cpSeqs参数类型错误',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/labels/getLabels',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'cpSeqs': 'CAT001'
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,cpSeqs应为数组类型'
})

# 接口4: 发表线上评论信息
test_cases.append({
    '用例编号': 'CLUB_COMMENT_013',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '正常场景-发表好评',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '商品质量很好，包装完整',
                'commentType': 0,
                'goodsLabels': '质量好,包装完好',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'a',
        'expressLabels': '',
        'expressStar': 5,
        'expressText': '配送及时',
        'ip': '192.168.1.1',
        'npsLabels': '',
        'npsScore': 9,
        'orderId': base_data['orderId'],
        'qualityStar': 5,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,评论发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_014',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '正常场景-发表差评',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '商品有损坏',
                'commentType': 1,
                'goodsLabels': '商品损坏',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'i',
        'expressLabels': '配送慢',
        'expressStar': 2,
        'expressText': '配送速度太慢',
        'ip': '192.168.1.1',
        'npsLabels': '',
        'npsScore': 3,
        'orderId': base_data['orderId'],
        'qualityStar': 2,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,评论发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_015',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '正常场景-黑金会员发表评论',
    '请求方法：'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': 'http://example.com/img1.jpg,http://example.com/img2.jpg',
                'commentText': '非常好的商品',
                'commentType': 0,
                'goodsLabels': '非常好',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'm',
        'expressLabels': '',
        'expressStar': 5,
        'expressText': '',
        'ip': '192.168.1.1',
        'npsLabels': '服务好',
        'npsScore': 10,
        'orderId': base_data['orderId'],
        'qualityStar': 5,
        'userId': base_data['userId'],
        'vipType': 1
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,黑金会员评论发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_016',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '异常场景-缺少orderId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '测试',
                'commentType': 0,
                'goodsLabels': '',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'a',
        'expressLabels': '',
        'expressStar': 0,
        'expressText': '',
        'ip': '',
        'npsLabels': '',
        'npsScore': 0,
        'orderId': '',
        'qualityStar': 0,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单ID必填'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_017',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '异常场景-npsScore超出范围',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '测试',
                'commentType': 0,
                'goodsLabels': '',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'a',
        'expressLabels': '',
        'expressStar': 0,
        'expressText': '',
        'ip': '',
        'npsLabels': '',
        'npsScore': 11,
        'orderId': base_data['orderId'],
        'qualityStar': 0,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,npsScore应在0-10之间'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_018',
    '优先级': 'P2',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '边界场景-npsScore为-1(未评分)',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '测试',
                'commentType': 0,
                'goodsLabels': '',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'a',
        'expressLabels': '',
        'expressStar': 0,
        'expressText': '',
        'ip': '',
        'npsLabels': '',
        'npsScore': -1,
        'orderId': base_data['orderId'],
        'qualityStar': 0,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_019',
    '优先级': 'P2',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表线上评论信息',
    '测试场景': '边界场景-星级评分为边界值',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentInfoList': [
            {
                'commentPicUrls': '',
                'commentText': '测试',
                'commentType': 0,
                'goodsLabels': '',
                'orderSubId': 'SUB001'
            }
        ],
        'commentSource': 'a',
        'expressLabels': '',
        'expressStar': 1,
        'expressText': '',
        'ip': '',
        'npsLabels': '',
        'npsScore': 0,
        'orderId': base_data['orderId'],
        'qualityStar': 1,
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,最低评分发表成功'
})

# 接口5: 发表简易评价
test_cases.append({
    '用例编号': 'CLUB_COMMENT_020',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '正常场景-安卓端发表好评',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 'a',
        'commentType': 0,
        'goodsName': '有机蔬菜',
        'ip': '192.168.1.1',
        'orderId': base_data['orderId'],
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,简易评价发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_021',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '正常场景-iOS端发表差评',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 'i',
        'commentType': 1,
        'goodsName': '测试商品',
        'ip': '192.168.1.1',
        'orderId': base_data['orderId'],
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,简易评价发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_022',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '正常场景-小程序端发表评价',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 'm',
        'commentType': 0,
        'goodsName': '水果',
        'ip': '192.168.1.1',
        'orderId': base_data['orderId'],
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,简易评价发表成功'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_023',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '异常场景-缺少orderId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 'a',
        'commentType': 0,
        'goodsName': '',
        'ip': '',
        'orderId': '',
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单ID必填'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_024',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '异常场景-commentSource参数错误',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 'x',
        'commentType': 0,
        'goodsName': '测试',
        'ip': '',
        'orderId': base_data['orderId'],
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 0
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,commentSource参数值错误'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_025',
    '优先级': 'P2',
    '模块/接口名': '评论相关接口',
    '接口名称': '发表简易评价',
    '测试场景': '边界场景-黑金会员发表评价',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/addQuickComment',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'commentSource': 't',
        'commentType': 0,
        'goodsName': '测试商品',
        'ip': '',
        'orderId': base_data['orderId'],
        'orderSubId': 'SUB001',
        'serialNo': base_data['serialNo'],
        'userId': base_data['userId'],
        'vipType': 1
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,黑金会员简易评价发表成功'
})

# 接口6: 批量获取订单评价时间
test_cases.append({
    '用例编号': 'CLUB_COMMENT_026',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '批量获取订单评价时间',
    '测试场景': '正常场景-批量获取订单评价时间',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentData',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderIds': [base_data['orderId'], '2604165890198146195'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,返回订单评价时间信息'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_027',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '批量获取订单评价时间',
    '测试场景': '异常场景-orderIds为空数组',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentData',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderIds': [],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单ID列表不能为空'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_028',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '批量获取订单评价时间',
    '测试场景': '异常场景-缺少userId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentData',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderIds': [base_data['orderId']],
        'userId': ''
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,用户ID必填'
})

# 接口7: 获取订单评价信息
test_cases.append({
    '用例编号': 'CLUB_COMMENT_029',
    '优先级': 'P0',
    '模块/接口名': '评论相关接口',
    '接口名称': '获取订单评价信息',
    '测试场景': '正常场景-获取订单评价信息',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentInfo',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderId': base_data['orderId'],
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode=0000,返回订单评价详细信息'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_030',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '获取订单评价信息',
    '测试场景': '异常场景-缺少orderId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentInfo',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderId': '',
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单ID必填'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_031',
    '优先级': 'P1',
    '模块/接口名': '评论相关接口',
    '接口名称': '获取订单评价信息',
    '测试场景': '异常场景-缺少userId',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentInfo',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderId': base_data['orderId'],
        'userId': ''
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,用户ID必填'
})

test_cases.append({
    '用例编号': 'CLUB_COMMENT_032',
    '优先级：'P2',
    '模块/接口名': '评论相关接口',
    '接口名称': '获取订单评价信息',
    '测试场景': '异常场景-订单不存在',
    '请求方法': 'POST',
    '请求URL': 'http://club-comment-api.beta1.fn/comment/getCommentInfo',
    'ContentType': 'application/json',
    '请求参数': json.dumps({
        'orderId': '9999999999999999999',
        'userId': base_data['userId']
    }, ensure_ascii=False),
    '预期状态码': '200',
    '预期结果': 'rsCodecode!=0000,订单不存在'
})

for row_num, case in enumerate(test_cases, 2):
    for col_num, header in enumerate(headers, 1):
        cell = sheet.cell(row=row_num, column=col_num, value=case.get(header, ''))
        cell.alignment = Alignment(horizontal='left', vertical='center', wrap_text=True)

for row in sheet.iter_rows(min_row=2):
    sheet.row_dimensions[row[0].row].height = 60

output_path = 'D:/agent/Ai_Test/api_cases/评论接口测试用例_20260416.xlsx'
wb.save(output_path)
print(f'文件已保存至: {output_path}')
print(f'共生成 {len(test_cases)} 条测试用例')
