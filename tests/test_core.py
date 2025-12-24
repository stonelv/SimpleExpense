import os
import tempfile
import json
import csv
from datetime import date
import pytest
from simple_expense.core import Expense, ExpenseManager


class TestExpense:
    def test_expense_creation(self):
        expense = Expense(100.5, '餐饮', '2025-12-24', '午餐')
        assert expense.amount == 100.5
        assert expense.category == '餐饮'
        assert expense.date == '2025-12-24'
        assert expense.note == '午餐'
        assert expense.id.startswith('exp-')
    
    def test_to_dict(self):
        expense = Expense(100.5, '餐饮', '2025-12-24', '午餐')
        data = expense.to_dict()
        assert data['amount'] == 100.5
        assert data['category'] == '餐饮'
        assert data['date'] == '2025-12-24'
        assert data['note'] == '午餐'
        assert 'id' in data
    
    def test_from_dict(self):
        data = {
            'id': 'exp-1234567890',
            'amount': 100.5,
            'category': '餐饮',
            'date': '2025-12-24',
            'note': '午餐'
        }
        expense = Expense.from_dict(data)
        assert expense.amount == 100.5
        assert expense.category == '餐饮'
        assert expense.date == '2025-12-24'
        assert expense.note == '午餐'
        assert expense.id == 'exp-1234567890'


class TestExpenseManager:
    def setup_method(self):
        # 创建临时数据文件
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json', mode='w')
        json.dump([], self.temp_file)  # 初始化空列表
        self.temp_file.close()
        self.manager = ExpenseManager(self.temp_file.name)
    
    def teardown_method(self):
        # 删除临时文件
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)
    
    def test_add_expense(self):
        expense = self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        assert len(self.manager.expenses) == 1
        assert self.manager.expenses[0].amount == 100.5
        assert self.manager.expenses[0].category == '餐饮'
    
    def test_add_expense_invalid_amount(self):
        with pytest.raises(ValueError, match='金额必须大于0'):
            self.manager.add_expense(-100, '餐饮')
    
    def test_add_expense_empty_category(self):
        with pytest.raises(ValueError, match='类别不能为空'):
            self.manager.add_expense(100, '')
    
    def test_add_expense_invalid_date(self):
        with pytest.raises(ValueError, match='日期格式错误'):
            self.manager.add_expense(100, '餐饮', '2025/12/24')
    
    def test_list_expenses(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        
        all_expenses = self.manager.list_expenses()
        assert len(all_expenses) == 2
        assert all_expenses[0].date == '2025-12-24'  # 按日期降序
    
    def test_list_expenses_filter_category(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        
        filtered = self.manager.list_expenses(category='餐饮')
        assert len(filtered) == 1
        assert filtered[0].category == '餐饮'
    
    def test_list_expenses_filter_date_range(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        self.manager.add_expense(200.0, '购物', '2025-12-25', '超市')
        
        filtered = self.manager.list_expenses(start_date='2025-12-23', end_date='2025-12-24')
        assert len(filtered) == 2
    
    def test_list_expenses_filter_keyword(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        self.manager.add_expense(200.0, '购物', '2025-12-25', '超市购物')
        
        filtered = self.manager.list_expenses(keyword='购物')
        assert len(filtered) == 1
        assert filtered[0].note == '超市购物'
    
    def test_get_summary(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        self.manager.add_expense(200.0, '购物', '2025-12-25', '超市')
        
        summary = self.manager.get_summary()
        assert summary['total_amount'] == 350.5
        assert summary['total_count'] == 3
        assert len(summary['category_stats']) == 3
        assert summary['category_stats']['餐饮']['amount'] == 100.5
    
    def test_get_summary_with_budget(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-12-23', '地铁')
        
        summary = self.manager.get_summary(budget=120)
        assert summary['remaining'] == -30.5
        assert summary['over_budget'] is True
    
    def test_get_summary_month(self):
        self.manager.add_expense(100.5, '餐饮', '2025-12-24', '午餐')
        self.manager.add_expense(50.0, '交通', '2025-11-23', '地铁')
        
        summary = self.manager.get_summary(month='2025-12')
        assert summary['total_amount'] == 100.5
        assert summary['total_count'] == 1
    
    def test_import_export_csv(self):
        # 创建测试CSV文件
        with tempfile.NamedTemporaryFile(delete=False, suffix='.csv', mode='w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['amount', 'category', 'date', 'note'])
            writer.writeheader()
            writer.writerow({'amount': '100.5', 'category': '餐饮', 'date': '2025-12-24', 'note': '午餐'})
            writer.writerow({'amount': '50.0', 'category': '交通', 'date': '2025-12-23', 'note': '地铁'})
            test_csv = f.name
        
        # 导入CSV
        imported_count = self.manager.import_data(test_csv, 'csv')
        assert imported_count == 2
        assert len(self.manager.expenses) == 2
        
        # 导出CSV
        with tempfile.NamedTemporaryFile(delete=False, suffix='.csv') as f:
            export_csv = f.name
        
        exported_count = self.manager.export_data(export_csv, 'csv')
        assert exported_count == 2
        
        # 验证导出的CSV
        with open(export_csv, 'r', newline='') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            assert len(rows) == 2
            assert float(rows[0]['amount']) == 100.5
            assert rows[0]['category'] == '餐饮'
        
        # 清理临时文件
        os.remove(test_csv)
        os.remove(export_csv)
    
    def test_import_export_json(self):
        # 创建测试JSON文件
        test_data = [
            {'amount': 100.5, 'category': '餐饮', 'date': '2025-12-24', 'note': '午餐'},
            {'amount': 50.0, 'category': '交通', 'date': '2025-12-23', 'note': '地铁'}
        ]
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.json', mode='w') as f:
            json.dump(test_data, f, indent=2)
            test_json = f.name
        
        # 导入JSON
        imported_count = self.manager.import_data(test_json, 'json')
        assert imported_count == 2
        assert len(self.manager.expenses) == 2
        
        # 导出JSON
        with tempfile.NamedTemporaryFile(delete=False, suffix='.json') as f:
            export_json = f.name
        
        exported_count = self.manager.export_data(export_json, 'json')
        assert exported_count == 2
        
        # 验证导出的JSON
        with open(export_json, 'r') as f:
            exported_data = json.load(f)
            assert len(exported_data) == 2
            assert exported_data[0]['amount'] == 100.5
            assert exported_data[0]['category'] == '餐饮'
        
        # 清理临时文件
        os.remove(test_json)
        os.remove(export_json)
