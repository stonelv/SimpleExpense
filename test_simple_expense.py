"""
SimpleExpense 测试文件
"""
import unittest
import tempfile
import os
import json
import csv
from datetime import datetime
from simple_expense import core

class TestExpense(unittest.TestCase):
    def test_expense_creation(self):
        expense = core.Expense(100.0, '餐饮', '2024-01-01', '午餐')
        self.assertEqual(expense.amount, 100.0)
        self.assertEqual(expense.category, '餐饮')
        self.assertEqual(expense.date, '2024-01-01')
        self.assertEqual(expense.note, '午餐')
    
    def test_expense_invalid_amount(self):
        with self.assertRaises(ValueError):
            core.Expense(-100.0, '餐饮', '2024-01-01')
    
    def test_expense_invalid_date(self):
        with self.assertRaises(ValueError):
            core.Expense(100.0, '餐饮', '2024/01/01')

class TestCoreFunctions(unittest.TestCase):
    def setUp(self):
        self.original_data_file = core.DATA_FILE
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        core.DATA_FILE = self.temp_file.name
        self.temp_file.close()
    
    def tearDown(self):
        if os.path.exists(core.DATA_FILE):
            os.unlink(core.DATA_FILE)
        core.DATA_FILE = self.original_data_file
    
    def test_add_expense(self):
        core.add_expense(50.0, '交通', '2024-01-01', '地铁')
        data = core.load_data()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['amount'], 50.0)
    
    def test_list_expenses(self):
        core.add_expense(100.0, '餐饮', '2024-01-01', '午餐')
        core.add_expense(200.0, '购物', '2024-01-02', '超市')
        
        all_expenses = core.list_expenses()
        self.assertEqual(len(all_expenses), 2)
        
        filtered = core.list_expenses(start_date='2024-01-01', end_date='2024-01-01')
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]['category'], '餐饮')
        
        category_filtered = core.list_expenses(category='购物')
        self.assertEqual(len(category_filtered), 1)
        
        keyword_filtered = core.list_expenses(keyword='午')
        self.assertEqual(len(keyword_filtered), 1)
    
    def test_show_summary(self):
        core.add_expense(100.0, '餐饮', '2024-01-01')
        core.add_expense(200.0, '购物', '2024-01-02')
        core.add_expense(150.0, '餐饮', '2024-02-01')
        
        # 测试按月份汇总
        # 这里我们捕获输出以验证结果
        import io
        import sys
        saved_stdout = sys.stdout
        try:
            sys.stdout = io.StringIO()
            core.show_summary(month='2024-01')
            output = sys.stdout.getvalue()
            self.assertIn('总支出：300.00 元', output)
            self.assertIn('记录数量：2 条', output)
        finally:
            sys.stdout = saved_stdout
    
    def test_import_export(self):
        # 测试导出到 JSON
        core.add_expense(100.0, '餐饮', '2024-01-01')
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
            export_file = f.name
        count = core.export_data(export_file, 'json')
        self.assertEqual(count, 1)
        
        # 测试导入 JSON
        count = core.import_data(export_file, 'json')
        self.assertEqual(count, 1)
        data = core.load_data()
        self.assertEqual(len(data), 2)
        
        # 测试导出到 CSV
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            csv_file = f.name
        count = core.export_data(csv_file, 'csv')
        self.assertEqual(count, 2)
        
        os.unlink(export_file)
        os.unlink(csv_file)
    
    def test_empty_file(self):
        # 测试空文件情况
        data = core.load_data()
        self.assertEqual(len(data), 0)
        
        expenses = core.list_expenses()
        self.assertEqual(len(expenses), 0)

if __name__ == '__main__':
    unittest.main()
