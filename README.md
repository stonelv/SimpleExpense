# SimpleExpense - 简易记账器

一个基于Python 3.12+的命令行简易记账器，使用标准库实现，无需第三方依赖。

## 功能特性

- ✅ **记录支出**: 记录金额、类别、日期和备注
- ✅ **列表/筛选**: 按日期范围、类别、关键字筛选记录
- ✅ **汇总与报表**: 按月、按类别统计，预算剩余额，超预算预警
- ✅ **导入/导出**: 支持CSV与JSON双向导入导出
- ✅ **测试覆盖**: 核心功能与边界情况测试

## 安装

### 方式一：直接运行

```bash
python -m simple_expense
```

### 方式二：克隆仓库

```bash
git clone https://github.com/yourusername/SimpleExpense.git
cd SimpleExpense
python -m simple_expense
```

## 使用示例

### 1. 记录支出

```bash
# 记录支出（金额、类别）
python -m simple_expense add 100.5 餐饮

# 记录支出（带日期和备注）
python -m simple_expense add 50 交通 --date 2025-12-23 --note "地铁"
```

### 2. 列表/筛选

```bash
# 列出所有支出
python -m simple_expense list

# 按类别筛选
python -m simple_expense list --category 餐饮

# 按日期范围筛选
python -m simple_expense list --start-date 2025-12-01 --end-date 2025-12-31

# 按关键字筛选（搜索备注）
python -m simple_expense list --keyword "午餐"
```

### 3. 汇总与报表

```bash
# 总汇总
python -m simple_expense summary

# 按月汇总
python -m simple_expense summary --month 2025-12

# 按类别汇总
python -m simple_expense summary --category 餐饮

# 预算分析
python -m simple_expense summary --month 2025-12 --budget 1000
```

### 4. 导入/导出

```bash
# 导入CSV
python -m simple_expense import sample.csv --format csv

# 导入JSON
python -m simple_expense import sample.json --format json

# 导出CSV
python -m simple_expense export export.csv --format csv

# 导出JSON
python -m simple_expense export export.json --format json
```

## 模块说明

### 核心模块

- `simple_expense/core.py`: 包含Expense和ExpenseManager类，实现核心功能
  - `Expense`: 支出记录类
  - `ExpenseManager`: 支出管理类，负责数据存储、增删改查、导入导出等

- `simple_expense/__main__.py`: 命令行入口，处理命令行参数

### 数据存储

- 数据默认存储在当前目录的`expenses.json`文件中
- 支持CSV和JSON格式的导入导出

## 测试

### 运行测试

```bash
# 安装pytest
pip install pytest

# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_core.py

# 显示详细测试结果
pytest -v tests/
```

### 测试覆盖

- ✅ 支出记录创建
- ✅ 数据验证（金额、日期格式）
- ✅ 筛选功能（日期范围、类别、关键字）
- ✅ 汇总与报表
- ✅ 导入/导出功能
- ✅ 边界情况（空文件、非法输入、超预算）

## 示例数据

项目包含以下示例数据文件：

- `sample.csv`: CSV格式的示例数据
- `sample.json`: JSON格式的示例数据

## 技术栈

- Python 3.12+
- 标准库：csv, json, datetime, argparse, os, tempfile
- 测试框架：pytest

## 项目结构

```
SimpleExpense/
├── simple_expense/
│   ├── __init__.py
│   ├── __main__.py
│   └── core.py
├── tests/
│   └── test_core.py
├── sample.csv
├── sample.json
└── README.md
```

## 许可证

MIT
