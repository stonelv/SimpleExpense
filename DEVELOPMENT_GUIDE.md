# SimpleExpense 开发指南

## 项目结构

```
SimpleExpense2/
├── simple_expense/           # 主模块
│   ├── __init__.py          # 模块初始化
│   ├── __main__.py          # 模块入口
│   ├── core.py              # 核心功能
│   └── main.py              # 命令行入口
├── test_simple_expense.py    # 测试文件
├── sample.csv                # 示例数据
├── sample.json               # 示例数据
├── README.md                 # 项目文档
└── setup.py                  # 安装配置
```

## 核心模块说明

### 1. `core.py`

**主要类和函数：**

- `Expense` 类：
  - 负责支出记录的验证和数据结构
  - 验证规则：金额必须为正数，日期必须为 YYYY-MM-DD 格式
  - `to_dict()` 方法：转换为字典格式用于存储

- `load_data()` 和 `save_data()`：
  - 数据持久化功能
  - 数据存储在用户主目录下的 `.simple_expense.json` 文件中

- `add_expense()`：
  - 添加支出记录
  - 自动验证输入格式

- `list_expenses()`：
  - 筛选和列出支出记录
  - 支持日期范围、类别、关键字筛选

- `show_summary()`：
  - 汇总统计功能
  - 显示总支出、记录数量和按类别统计

- `import_data()` 和 `export_data()`：
  - 数据导入导出功能
  - 支持 CSV 和 JSON 格式

### 2. `main.py`

**命令行参数解析：**

- `add` 命令：`amount`（必填）、`category`（必填）、`--date`（可选）、`--note`（可选）
- `list` 命令：`--start-date`（可选）、`--end-date`（可选）、`--category`（可选）、`--keyword`（可选）
- `summary` 命令：`--month`（可选）、`--category`（可选）
- `import` 命令：`file_path`（必填）、`--format`（必填，支持 csv/json）
- `export` 命令：`file_path`（必填）、`--format`（必填，支持 csv/json）

## 开发流程

### 1. 安装依赖

```bash
# 安装 pytest（用于测试）
pip install pytest

# 安装项目（可选）
pip install -e .
```

### 2. 运行测试

```bash
# 运行所有测试
python -m pytest test_simple_expense.py -v

# 运行特定测试
python -m pytest test_simple_expense.py::TestExpense -v
```

### 3. 开发新功能

1. 在 `core.py` 中实现核心功能
2. 在 `main.py` 中添加命令行参数支持
3. 在 `test_simple_expense.py` 中编写测试用例
4. 运行测试确保功能正确

### 4. 发布版本

1. 更新 `setup.py` 中的版本号
2. 更新 `README.md` 中的使用说明
3. 运行测试确保所有功能正常

## 扩展建议

### 1. 预算管理
- 添加预算设置功能
- 实现超预算预警
- 显示预算剩余额

### 2. 报表可视化
- 添加图表生成功能（需要第三方库如 matplotlib）
- 支持按周/季度统计

### 3. 数据备份
- 添加自动备份功能
- 支持备份到云端（需要第三方库如 boto3）

### 4. 多用户支持
- 添加用户认证功能
- 支持多用户数据隔离

## 技术栈

- Python 3.12+
- 标准库（json, csv, argparse, datetime, os）
- unittest（测试框架）

## 许可证

MIT
