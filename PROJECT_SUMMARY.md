# SimpleExpense 项目总结

## 项目概述

SimpleExpense 是一个基于 Python 3.12+ 的命令行记账工具，支持支出记录、筛选、汇总和数据导入导出。

## 功能实现

### 1. 记录支出
- 支持记录金额、类别、日期和备注
- 金额必须为正数
- 日期格式必须为 YYYY-MM-DD
- 数据持久化存储在用户主目录下的 `.simple_expense.json` 文件中

### 2. 列表/筛选
- 支持列出所有记录
- 支持按日期范围筛选
- 支持按类别筛选
- 支持按关键字筛选（备注中包含）

### 3. 汇总与报表
- 支持全部汇总统计
- 支持按月份汇总统计
- 支持按类别汇总统计
- 显示总支出和记录数量
- 按类别统计支出比例

### 4. 导入/导出
- 支持 JSON 和 CSV 格式的双向导入导出
- 导入时自动验证数据格式
- 导出时保留所有记录

## 技术栈

- Python 3.12+
- 标准库（json, csv, argparse, datetime）
- unittest（测试框架）

## 项目结构

```
SimpleExpense/
├── simple_expense/
│   ├── __init__.py
│   ├── __main__.py
│   ├── core.py
│   └── main.py
├── .gitignore
├── README.md
├── setup.py
├── test_simple_expense.py
├── sample.csv
└── sample.json
```

## 测试覆盖

- 支出记录验证（金额、日期格式）
- 数据增删改查
- 筛选和汇总功能
- 导入导出功能
- 边界情况测试（空文件、非法输入等）

## 使用方法

### 1. 记录支出
```bash
python -m simple_expense add 100.0 餐饮 --note "午餐"
python -m simple_expense add 200.0 购物 --date "2024-01-02" --note "超市"
```

### 2. 列出记录
```bash
python -m simple_expense list
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31"
python -m simple_expense list --category "餐饮"
python -m simple_expense list --keyword "午"
```

### 3. 汇总统计
```bash
python -m simple_expense summary
python -m simple_expense summary --month "2024-01"
python -m simple_expense summary --category "餐饮"
```

### 4. 导入/导出
```bash
python -m simple_expense export data.json --format json
python -m simple_expense import data.json --format json
python -m simple_expense export data.csv --format csv
python -m simple_expense import data.csv --format csv
```

## 示例数据

项目提供了 `sample.csv` 和 `sample.json` 两个示例数据文件，可以通过以下命令导入：

```bash
python -m simple_expense import sample.csv --format csv
python -m simple_expense import sample.json --format json
```

## 测试运行

```bash
python -m pytest test_simple_expense.py -v
```

## 许可证

MIT
