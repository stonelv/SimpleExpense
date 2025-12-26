# SimpleExpense 项目结构

## 目录结构

```
SimpleExpense2/
├── simple_expense/           # 主模块目录
│   ├── __init__.py          # 模块初始化
│   ├── __main__.py          # 模块入口（支持 python -m）
│   ├── core.py              # 核心功能实现
│   └── main.py              # 命令行入口
├── test_simple_expense.py    # 测试文件
├── sample.csv                # CSV 示例数据
├── sample.json               # JSON 示例数据
├── README.md                 # 项目说明文档
├── setup.py                  # 安装配置
└── .gitignore               # Git 忽略文件
```

## 核心功能说明

### 1. 支出记录（add 命令）
- 记录金额、类别、日期和备注
- 自动验证输入格式（金额必须为正数，日期必须为 YYYY-MM-DD 格式）
- 数据持久化存储

### 2. 列表/筛选（list 命令）
- 按日期范围筛选
- 按类别筛选
- 按关键字筛选（备注或类别中包含指定关键字）
- 结果按日期倒序排列

### 3. 汇总与报表（summary 命令）
- 统计总支出和记录数量
- 按类别统计占比
- 支持按月份和类别筛选

### 4. 导入/导出（import/export 命令）
- 支持 CSV 和 JSON 格式
- 导入时自动验证数据格式
- 导出时保留所有字段

## 技术特点

1. **纯 Python 实现**：仅使用标准库，无第三方依赖
2. **数据持久化**：使用 JSON 文件存储数据
3. **命令行友好**：清晰的参数设计和错误提示
4. **完整测试**：覆盖核心功能和边界情况
5. **模块化设计**：功能分离，易于扩展

## 使用方式

```bash
# 安装
pip install -e .

# 或者直接运行
python -m simple_expense
```
