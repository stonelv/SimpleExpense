#!/usr/bin/env python3
"""
SimpleExpense 主命令行入口
"""
import argparse
import sys
from datetime import datetime
from . import core

def main():
    parser = argparse.ArgumentParser(description='简易记账器')
    parser.add_argument('--version', action='version', version='SimpleExpense 1.0.0')
    
    subparsers = parser.add_subparsers(dest='command', required=True, help='可用命令')
    
    # 记录支出
    add_parser = subparsers.add_parser('add', help='记录支出')
    add_parser.add_argument('amount', type=float, help='金额（正数）')
    add_parser.add_argument('category', type=str, help='类别')
    add_parser.add_argument('--date', type=str, default=datetime.now().strftime('%Y-%m-%d'), help='日期（YYYY-MM-DD，默认今天）')
    add_parser.add_argument('--note', type=str, default='', help='备注')
    
    # 列表/筛选
    list_parser = subparsers.add_parser('list', help='列出支出记录')
    list_parser.add_argument('--start-date', type=str, help='开始日期（YYYY-MM-DD）')
    list_parser.add_argument('--end-date', type=str, help='结束日期（YYYY-MM-DD）')
    list_parser.add_argument('--category', type=str, help='类别筛选')
    list_parser.add_argument('--keyword', type=str, help='关键字筛选（备注中包含）')
    
    # 汇总与报表
    summary_parser = subparsers.add_parser('summary', help='汇总报表')
    summary_parser.add_argument('--month', type=str, help='指定月份（YYYY-MM）')
    summary_parser.add_argument('--category', type=str, help='指定类别')
    
    # 导入/导出
    import_parser = subparsers.add_parser('import', help='导入数据')
    import_parser.add_argument('file_path', type=str, help='导入文件路径')
    import_parser.add_argument('--format', type=str, choices=['csv', 'json'], required=True, help='导入格式')
    
    export_parser = subparsers.add_parser('export', help='导出数据')
    export_parser.add_argument('file_path', type=str, help='导出文件路径')
    export_parser.add_argument('--format', type=str, choices=['csv', 'json'], required=True, help='导出格式')
    
    args = parser.parse_args()
    
    try:
        if args.command == 'add':
            core.add_expense(args.amount, args.category, args.date, args.note)
            print(f"记录成功：{args.amount:.2f} 元 - {args.category}")
        elif args.command == 'list':
            expenses = core.list_expenses(args.start_date, args.end_date, args.category, args.keyword)
            if expenses:
                print(f"共 {len(expenses)} 条记录：")
                for exp in expenses:
                    print(f"{exp['date']} | {exp['amount']:.2f} | {exp['category']} | {exp['note']}")
            else:
                print("没有找到匹配的记录")
        elif args.command == 'summary':
            core.show_summary(args.month, args.category)
        elif args.command == 'import':
            count = core.import_data(args.file_path, args.format)
            print(f"成功导入 {count} 条记录")
        elif args.command == 'export':
            count = core.export_data(args.file_path, args.format)
            print(f"成功导出 {count} 条记录")
    except Exception as e:
        print(f"错误：{e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
