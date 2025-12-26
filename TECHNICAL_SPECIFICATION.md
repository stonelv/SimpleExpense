# SimpleExpense 技术规格

## 项目概述

SimpleExpense 是一个基于 Python 3.12+ 的命令行记账工具，支持支出记录、筛选、汇总和数据导入导出。

## 技术栈

- Python 3.12+
- 标准库（json, csv, argparse, datetime）
- unittest（测试框架）

## 项目结构

```
SimpleExpense/
├── simple_expense/
│   ├── __init__.py      # 模块初始化
│   ├── __main__.py      # 模块入口
│   ├── core.py          # 核心功能实现
│   └── main.py          # 命令行入口
├── .gitignore           # Git 忽略文件
├── README.md            # 项目文档
├── setup.py             # 安装配置
├── test_simple_expense.py # 测试文件
├── sample.csv           # CSV 示例数据
└── sample.json          # JSON 示例数据
```

## 核心模块说明

### 1. `simple_expense/core.py`

#### Expense 类
- 负责支出记录的验证和数据结构
- 验证金额必须为正数
- 验证日期格式必须为 YYYY-MM-DD
- 提供 `to_dict()` 方法将支出记录转换为字典

#### 数据持久化
- `load_data()`：从用户主目录下的 `.simple_expense.json` 文件加载数据
- `save_data()`：将数据保存到用户主目录下的 `.simple_expense.json` 文件

#### 功能实现
- `add_expense()`：添加支出记录
- `list_expenses()`：筛选和列出记录
- `show_summary()`：汇总统计
- `import_data()`：导入数据
- `export_data()`：导出数据

### 2. `simple_expense/main.py`

- 主命令行入口文件
- 负责解析命令行参数并调用相应功能
- 使用 `argparse` 库实现命令行参数解析

### 3. `test_simple_expense.py`

- 测试文件，覆盖核心功能的单元测试
- 使用 `unittest` 框架
- 测试覆盖：支出记录验证、数据增删改查、筛选和汇总、导入导出功能、边界情况测试

## 技术实现

### 1. 数据持久化
- 使用 JSON 格式存储数据
- 数据文件位于用户主目录下的 `.simple_expense.json`
- 支持数据的加载和保存

### 2. 命令行参数解析
- 使用 `argparse` 库实现命令行参数解析
- 支持子命令：add, list, summary, import, export
- 每个子命令支持相应的参数

### 3. 数据验证
- 支出记录的金额必须为正数
- 支出记录的日期格式必须为 YYYY-MM-DD
- 导入数据时自动验证数据格式

### 4. 筛选功能
- 支持按日期范围筛选
- 支持按类别筛选
- 支持按关键字筛选（备注中包含）

### 5. 汇总统计
- 支持全部汇总统计
- 支持按月份汇总统计
- 支持按类别汇总统计
- 显示总支出和记录数量
- 按类别统计支出比例

### 6. 导入/导出
- 支持 JSON 和 CSV 格式的双向导入导出
- 导入时自动验证数据格式
- 导出时保留所有记录

## 测试覆盖

### 1. 支出记录验证
- 测试支出记录的创建
- 测试非法金额（负数）
- 测试非法日期格式

### 2. 数据增删改查
- 测试添加支出记录
- 测试列出所有记录
- 测试按日期范围筛选
- 测试按类别筛选
- 测试按关键字筛选

### 3. 汇总统计
- 测试全部汇总统计
- 测试按月份汇总统计
- 测试按类别汇总统计

### 4. 导入/导出
- 测试 JSON 格式导入导出
- 测试 CSV 格式导入导出

### 5. 边界情况测试
- 测试空文件情况
- 测试非法输入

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
