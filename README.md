# SimpleExpense - 简易记账器

一个基于 Python 3.12+ 的命令行记账工具，支持支出记录、筛选、汇总和数据导入导出。

## 功能特性

- ✅ 记录支出（金额、类别、日期、备注）
- ✅ 列表/筛选（日期范围、类别、关键字）
- ✅ 汇总与报表（按月、按类别统计）
- ✅ 导入/导出（CSV 与 JSON 双向）
- ✅ 数据持久化存储
- ✅ 完整的测试覆盖

## 安装

```bash
# 克隆项目
cd SimpleExpense

# 运行测试
python -m pytest test_simple_expense.py -v
```

## 快速开始

### 1. 记录支出

```bash
# 记录今天的支出
python -m simple_expense add 100.0 餐饮 --note "午餐"

# 指定日期
python -m simple_expense add 200.0 购物 --date "2024-01-02" --note "超市"
```

### 2. 列出记录

```bash
# 列出所有记录
python -m simple_expense list

# 按日期范围筛选
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31"

# 按类别筛选
python -m simple_expense list --category "餐饮"

# 按关键字筛选
python -m simple_expense list --keyword "午"
```

### 3. 汇总统计

```bash
# 全部汇总
python -m simple_expense summary

# 按月份汇总
python -m simple_expense summary --month "2024-01"

# 按类别汇总
python -m simple_expense summary --category "餐饮"
```

### 4. 导入/导出

```bash
# 导出数据到 JSON
python -m simple_expense export data.json --format json

# 导入 JSON 数据
python -m simple_expense import data.json --format json

# 导出数据到 CSV
python -m simple_expense export data.csv --format csv

# 导入 CSV 数据
python -m simple_expense import data.csv --format csv
```

## 模块说明

### 1. `simple_expense/main.py`

主命令行入口文件，负责解析命令行参数并调用相应功能。

### 2. `simple_expense/core.py`

核心功能模块，包含：
- `Expense` 类：支出记录的验证和数据结构
- `load_data()` 和 `save_data()`：数据持久化
- `add_expense()`：添加支出记录
- `list_expenses()`：筛选和列出记录
- `show_summary()`：汇总统计
- `import_data()` 和 `export_data()`：数据导入导出

### 3. `test_simple_expense.py`

测试文件，覆盖核心功能的单元测试：
- 支出记录验证
- 数据增删改查
- 筛选和汇总
- 导入导出功能
- 边界情况测试（空文件、非法输入等）

## 测试运行

```bash
# 运行所有测试
python -m pytest test_simple_expense.py -v

# 运行特定测试
python -m pytest test_simple_expense.py::TestExpense -v
```

## 数据存储

数据默认存储在用户主目录下的 `.simple_expense.json` 文件中。

## 示例数据

项目提供了 `sample.csv` 和 `sample.json` 两个示例数据文件，可以通过以下命令导入：

```bash
python -m simple_expense import sample.csv --format csv
python -m simple_expense import sample.json --format json
```

## 技术栈

- Python 3.12+
- 标准库（json, csv, argparse, datetime）
- unittest（测试框架）

## 许可证

MIT
