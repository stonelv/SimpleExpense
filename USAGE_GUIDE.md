# SimpleExpense 使用指南

## 简介

SimpleExpense 是一个基于 Python 3.12+ 的命令行记账工具，支持支出记录、筛选、汇总和数据导入导出等功能。本指南将详细介绍 SimpleExpense 的使用方法。

## 安装

### 1. 克隆项目

```bash
cd SimpleExpense
```

### 2. 安装依赖

```bash
pip install pytest
pip install -e .
```

## 快速开始

### 1. 记录支出

#### 基本用法
```bash
python -m simple_expense add 100.0 餐饮 --note "午餐"
```

#### 指定日期
```bash
python -m simple_expense add 200.0 购物 --date "2024-01-02" --note "超市"
```

#### 无备注记录
```bash
python -m simple_expense add 50.0 交通
```

### 2. 列出记录

#### 列出所有记录
```bash
python -m simple_expense list
```

#### 按日期范围筛选
```bash
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31"
```

#### 按类别筛选
```bash
python -m simple_expense list --category "餐饮"
```

#### 按关键字筛选
```bash
python -m simple_expense list --keyword "午"
```

#### 组合筛选
```bash
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31" --category "餐饮"
```

### 3. 汇总统计

#### 全部汇总
```bash
python -m simple_expense summary
```

#### 按月份汇总
```bash
python -m simple_expense summary --month "2024-01"
```

#### 按类别汇总
```bash
python -m simple_expense summary --category "餐饮"
```

#### 组合汇总
```bash
python -m simple_expense summary --month "2024-01" --category "餐饮"
```

### 4. 导入/导出

#### 导出数据到 JSON
```bash
python -m simple_expense export data.json --format json
```

#### 导入 JSON 数据
```bash
python -m simple_expense import data.json --format json
```

#### 导出数据到 CSV
```bash
python -m simple_expense export data.csv --format csv
```

#### 导入 CSV 数据
```bash
python -m simple_expense import data.csv --format csv
```

## 详细使用说明

### 1. 支出记录

#### 参数说明
- `amount`：金额（必填，正数）
- `category`：类别（必填）
- `--date`：日期（可选，格式为 YYYY-MM-DD，默认今天）
- `--note`：备注（可选）

#### 示例
```bash
# 记录今天的支出
python -m simple_expense add 100.0 餐饮 --note "午餐"

# 记录指定日期的支出
python -m simple_expense add 200.0 购物 --date "2024-01-02" --note "超市"

# 无备注记录
python -m simple_expense add 50.0 交通
```

### 2. 列表/筛选

#### 参数说明
- `--start-date`：开始日期（可选，格式为 YYYY-MM-DD）
- `--end-date`：结束日期（可选，格式为 YYYY-MM-DD）
- `--category`：类别（可选）
- `--keyword`：关键字（可选，备注或类别中包含）

#### 示例
```bash
# 列出所有记录
python -m simple_expense list

# 筛选 2024 年 1 月的记录
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31"

# 筛选餐饮类别记录
python -m simple_expense list --category "餐饮"

# 筛选备注中包含 "午" 的记录
python -m simple_expense list --keyword "午"

# 筛选 2024 年 1 月的餐饮记录
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31" --category "餐饮"
```

### 3. 汇总与报表

#### 参数说明
- `--month`：月份（可选，格式为 YYYY-MM）
- `--category`：类别（可选）

#### 示例
```bash
# 全部汇总
python -m simple_expense summary

# 统计 2024 年 1 月的支出
python -m simple_expense summary --month "2024-01"

# 统计餐饮类别的支出
python -m simple_expense summary --category "餐饮"

# 统计 2024 年 1 月的餐饮支出
python -m simple_expense summary --month "2024-01" --category "餐饮"
```

### 4. 导入/导出

#### 参数说明
- `file_path`：文件路径（必填）
- `--format`：格式（必填，支持 csv/json）

#### 示例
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

## 数据存储

数据默认存储在用户主目录下的 `.simple_expense.json` 文件中，格式如下：

```json
[
  {
    "amount": 100.0,
    "category": "餐饮",
    "date": "2024-01-01",
    "note": "午餐"
  },
  {
    "amount": 200.0,
    "category": "购物",
    "date": "2024-01-02",
    "note": "超市"
  }
]
```

## 错误处理

### 1. 非法输入示例
```bash
# 金额为负数
python -m simple_expense add -100.0 餐饮
```

### 错误输出
```
错误：金额必须为正数
```

### 2. 日期格式错误
```bash
python -m simple_expense add 100.0 餐饮 --date "2024/01/01"
```

### 错误输出
```
错误：日期格式不正确，请使用 YYYY-MM-DD
```

### 3. 文件不存在
```bash
python -m simple_expense import non_existent_file.json --format json
```

### 错误输出
```
错误：文件不存在
```

## 示例数据

### 1. 导入 CSV 示例数据
```bash
python -m simple_expense import sample.csv --format csv
```

### 2. 导入 JSON 示例数据
```bash
python -m simple_expense import sample.json --format json
```

## 测试运行

### 1. 运行所有测试
```bash
python -m pytest test_simple_expense.py -v
```

### 2. 运行特定测试
```bash
python -m pytest test_simple_expense.py::TestExpense -v
```

## 技术支持

### 1. 问题报告
- 项目主页：https://github.com/your-username/SimpleExpense2
- 问题跟踪：https://github.com/your-username/SimpleExpense2/issues
- 邮件联系：your-email@example.com

### 2. 文档参考
- README.md：项目说明文档
- USAGE_EXAMPLES.md：使用示例
- DEVELOPMENT_GUIDE.md：开发指南
- IMPLEMENTATION_NOTES.md：实现说明

## 许可证

MIT
