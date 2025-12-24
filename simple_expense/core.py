"""
SimpleExpense 核心功能模块
"""
import json
import csv
from datetime import datetime
import os

DATA_FILE = os.path.join(os.path.expanduser('~'), '.simple_expense.json')

class Expense:
    def __init__(self, amount, category, date, note=''):
        self.amount = float(amount)
        self.category = category.strip()
        self.date = date
        self.note = note.strip()
        self.validate()
    
    def validate(self):
        if self.amount <= 0:
            raise ValueError("金额必须为正数")
        try:
            datetime.strptime(self.date, '%Y-%m-%d')
        except ValueError:
            raise ValueError("日期格式不正确，请使用 YYYY-MM-DD")
    
    def to_dict(self):
        return {
            'amount': self.amount,
            'category': self.category,
            'date': self.date,
            'note': self.note
        }

def load_data():
    """加载数据文件"""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_data(data):
    """保存数据到文件"""
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except IOError as e:
        raise Exception(f"保存数据失败：{e}")

def add_expense(amount, category, date, note=''):
    """添加支出记录"""
    expense = Expense(amount, category, date, note)
    data = load_data()
    data.append(expense.to_dict())
    save_data(data)

def list_expenses(start_date=None, end_date=None, category=None, keyword=None):
    """列出支出记录"""
    data = load_data()
    filtered = data
    
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e['date'], '%Y-%m-%d') >= start]
        except ValueError:
            raise ValueError("开始日期格式不正确")
    
    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e['date'], '%Y-%m-%d') <= end]
        except ValueError:
            raise ValueError("结束日期格式不正确")
    
    if category:
        filtered = [e for e in filtered if e['category'].lower() == category.lower()]
    
    if keyword:
        filtered = [e for e in filtered if keyword.lower() in (e['note'] + e['category']).lower()]
    
    return sorted(filtered, key=lambda x: x['date'], reverse=True)

def show_summary(month=None, category=None):
    """显示汇总报表"""
    data = load_data()
    
    if month:
        try:
            year, month_num = map(int, month.split('-'))
            filtered = [e for e in data if datetime.strptime(e['date'], '%Y-%m-%d').year == year and datetime.strptime(e['date'], '%Y-%m-%d').month == month_num]
        except ValueError:
            raise ValueError("月份格式不正确，请使用 YYYY-MM")
    else:
        filtered = data
    
    if category:
        filtered = [e for e in filtered if e['category'].lower() == category.lower()]
    
    if not filtered:
        print("没有找到匹配的记录")
        return
    
    total_amount = sum(e['amount'] for e in filtered)
    categories = {} 
    for e in filtered:
        cat = e['category']
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += e['amount']
    
    print(f"汇总统计：")
    print(f"总支出：{total_amount:.2f} 元")
    print(f"记录数量：{len(filtered)} 条")
    
    if len(categories) > 1:
        print("\n按类别统计：")
        for cat, amt in sorted(categories.items()):
            print(f"  {cat}: {amt:.2f} 元 ({(amt/total_amount)*100:.1f}%)")

def import_data(file_path, format_type):
    """导入数据"""
    if not os.path.exists(file_path):
        raise Exception("文件不存在")
    
    new_data = []
    
    if format_type == 'json':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported = json.load(f)
            for item in imported:
                expense = Expense(item['amount'], item['category'], item['date'], item.get('note', ''))
                new_data.append(expense.to_dict())
        except Exception as e:
            raise Exception(f"JSON 导入失败：{e}")
    
    elif format_type == 'csv':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    expense = Expense(row['amount'], row['category'], row['date'], row.get('note', ''))
                    new_data.append(expense.to_dict())
        except Exception as e:
            raise Exception(f"CSV 导入失败：{e}")
    
    current_data = load_data()
    current_data.extend(new_data)
    save_data(current_data)
    return len(new_data)

def export_data(file_path, format_type):
    """导出数据"""
    data = load_data()
    
    if format_type == 'json':
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            raise Exception(f"JSON 导出失败：{e}")
    
    elif format_type == 'csv':
        try:
            with open(file_path, 'w', encoding='utf-8', newline='') as f:
                if not data:
                    return 0
                writer = csv.DictWriter(f, fieldnames=['amount', 'category', 'date', 'note'])
                writer.writeheader()
                for item in data:
                    writer.writerow(item)
        except Exception as e:
            raise Exception(f"CSV 导出失败：{e}")
    
    return len(data)
