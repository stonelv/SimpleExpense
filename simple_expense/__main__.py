#!/usr/bin/env python3
import argparse
import sys
from .core import ExpenseManager
from . import __version__


def main():
    parser = argparse.ArgumentParser(description='SimpleExpense - 简易记账器')
    parser.add_argument('--version', action='version', version=f'%(prog)s v{__version__}')
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # 记录支出
    add_parser = subparsers.add_parser('add', help='记录支出')
    add_parser.add_argument('amount', type=float, help='金额')
    add_parser.add_argument('category', help='类别')
    add_parser.add_argument('--date', help='日期 (格式: YYYY-MM-DD)')
    add_parser.add_argument('--note', help='备注')
    
    # 列表/筛选
    list_parser = subparsers.add_parser('list', help='列出支出记录')
    list_parser.add_argument('--start-date', help='起始日期 (格式: YYYY-MM-DD)')
    list_parser.add_argument('--end-date', help='结束日期 (格式: YYYY-MM-DD)')
    list_parser.add_argument('--category', help='类别')
    list_parser.add_argument('--keyword', help='关键字 (搜索备注)')
    
    # 汇总与报表
    summary_parser = subparsers.add_parser('summary', help='汇总与报表')
    summary_parser.add_argument('--month', help='月份 (格式: YYYY-MM)')
    summary_parser.add_argument('--category', help='类别')
    summary_parser.add_argument('--budget', type=float, help='预算金额')
    
    # 导入/导出
    import_parser = subparsers.add_parser('import', help='导入数据')
    import_parser.add_argument('file', help='导入文件路径')
    import_parser.add_argument('--format', choices=['csv', 'json'], default='csv', help='文件格式 (默认: csv)')
    
    export_parser = subparsers.add_parser('export', help='导出数据')
    export_parser.add_argument('file', help='导出文件路径')
    export_parser.add_argument('--format', choices=['csv', 'json'], default='csv', help='文件格式 (默认: csv)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    manager = ExpenseManager()
    
    try:
        if args.command == 'add':
            expense = manager.add_expense(args.amount, args.category, args.date, args.note)
            print(f'已记录支出: {expense}')
        
        elif args.command == 'list':
            expenses = manager.list_expenses(args.start_date, args.end_date, args.category, args.keyword)
            if expenses:
                for expense in expenses:
                    print(expense)
            else:
                print('没有找到匹配的支出记录')
        
        elif args.command == 'summary':
            summary = manager.get_summary(args.month, args.category, args.budget)
            print(summary)
        
        elif args.command == 'import':
            count = manager.import_data(args.file, args.format)
            print(f'已导入 {count} 条记录')
        
        elif args.command == 'export':
            count = manager.export_data(args.file, args.format)
            print(f'已导出 {count} 条记录')
            
    except Exception as e:
        print(f'错误: {e}')
        sys.exit(1)


if __name__ == '__main__':
    main()
