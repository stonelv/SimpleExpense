import csv
import json
import os
from datetime import datetime, date
from typing import List, Dict, Optional


class Expense:
    def __init__(self, amount: float, category: str, date: str, note: Optional[str] = None):
        self.amount = amount
        self.category = category
        self.date = date
        self.note = note
        self.id = self._generate_id()
    
    def _generate_id(self) -> str:
        return f'exp-{int(datetime.now().timestamp() * 1000)}'
    
    def __repr__(self) -> str:
        return f"Expense(id={self.id}, amount={self.amount}, category={self.category}, date={self.date}, note={self.note})"
    
    def to_dict(self) -> Dict:
        return {
            'id': self.id,
            'amount': self.amount,
            'category': self.category,
            'date': self.date,
            'note': self.note
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Expense':
        expense = cls(
            amount=data['amount'],
            category=data['category'],
            date=data['date'],
            note=data.get('note')
        )
        if 'id' in data:
            expense.id = data['id']
        return expense


class ExpenseManager:
    def __init__(self, data_file: str = 'expenses.json'):
        self.data_file = data_file
        self.expenses: List[Expense] = []
        self._load_data()
    
    def _load_data(self) -> None:
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.expenses = [Expense.from_dict(item) for item in data]
    
    def _save_data(self) -> None:
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump([expense.to_dict() for expense in self.expenses], f, indent=2, ensure_ascii=False)
    
    def add_expense(self, amount: float, category: str, expense_date: Optional[str] = None, note: Optional[str] = None) -> Expense:
        if amount <= 0:
            raise ValueError('金额必须大于0')
        
        if not category:
            raise ValueError('类别不能为空')
        
        if expense_date is None:
            expense_date = date.today().isoformat()
        else:
            # 验证日期格式
            try:
                datetime.strptime(expense_date, '%Y-%m-%d')
            except ValueError:
                raise ValueError('日期格式错误，应为 YYYY-MM-DD')
        
        expense = Expense(amount, category, expense_date, note)
        self.expenses.append(expense)
        self._save_data()
        return expense
    
    def list_expenses(self, start_date: Optional[str] = None, end_date: Optional[str] = None, category: Optional[str] = None, keyword: Optional[str] = None) -> List[Expense]:
        filtered = self.expenses.copy()
        
        if start_date:
            filtered = [e for e in filtered if e.date >= start_date]
        
        if end_date:
            filtered = [e for e in filtered if e.date <= end_date]
        
        if category:
            filtered = [e for e in filtered if e.category.lower() == category.lower()]
        
        if keyword:
            filtered = [e for e in filtered if (e.note and keyword.lower() in e.note.lower())]
        
        # 按日期降序排序
        filtered.sort(key=lambda x: x.date, reverse=True)
        return filtered
    
    def get_summary(self, month: Optional[str] = None, category: Optional[str] = None, budget: Optional[float] = None) -> Dict:
        filtered = self.expenses.copy()
        
        if month:
            # 解析月份
            if len(month) == 7:  # YYYY-MM
                year, month_num = map(int, month.split('-'))
                filtered = [e for e in filtered if 
                           datetime.strptime(e.date, '%Y-%m-%d').year == year and 
                           datetime.strptime(e.date, '%Y-%m-%d').month == month_num]
            else:
                raise ValueError('月份格式错误，应为 YYYY-MM')
        
        if category:
            filtered = [e for e in filtered if e.category.lower() == category.lower()]
        
        total = sum(e.amount for e in filtered)
        count = len(filtered)
        
        summary = {
            'total_amount': total,
            'total_count': count,
            'expenses': filtered
        }
        
        if budget:
            remaining = budget - total
            summary['budget'] = budget
            summary['remaining'] = remaining
            summary['over_budget'] = remaining < 0
        
        # 按类别统计
        category_stats = {}
        for e in filtered:
            cat = e.category
            if cat not in category_stats:
                category_stats[cat] = {'amount': 0, 'count': 0}
            category_stats[cat]['amount'] += e.amount
            category_stats[cat]['count'] += 1
        summary['category_stats'] = category_stats
        
        return summary
    
    def import_data(self, file_path: str, format: str) -> int:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f'文件 {file_path} 不存在')
        
        imported_count = 0
        
        if format == 'csv':
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        amount = float(row['amount'])
                        category = row['category']
                        expense_date = row.get('date', date.today().isoformat())
                        note = row.get('note')
                        
                        self.add_expense(amount, category, expense_date, note)
                        imported_count += 1
                    except Exception as e:
                        print(f'导入记录失败: {e}')
                        continue
        
        elif format == 'json':
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item in data:
                    try:
                        amount = float(item['amount'])
                        category = item['category']
                        expense_date = item.get('date', date.today().isoformat())
                        note = item.get('note')
                        
                        self.add_expense(amount, category, expense_date, note)
                        imported_count += 1
                    except Exception as e:
                        print(f'导入记录失败: {e}')
                        continue
        
        return imported_count
    
    def export_data(self, file_path: str, format: str) -> int:
        if not self.expenses:
            return 0
        
        if format == 'csv':
            with open(file_path, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['id', 'amount', 'category', 'date', 'note'])
                writer.writeheader()
                for expense in self.expenses:
                    writer.writerow(expense.to_dict())
        
        elif format == 'json':
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump([e.to_dict() for e in self.expenses], f, indent=2, ensure_ascii=False)
        
        return len(self.expenses)
