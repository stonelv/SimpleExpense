# SimpleExpense 功能清单

## ✅ 已实现功能

### 1. 支出记录
- [x] 记录金额（正数验证）
- [x] 记录类别（必填）
- [x] 记录日期（默认今天，格式验证）
- [x] 记录备注（可选）
- [x] 数据持久化存储

### 2. 列表/筛选
- [x] 列出所有记录
- [x] 按日期范围筛选（开始日期、结束日期）
- [x] 按类别筛选
- [x] 按关键字筛选（备注或类别中包含）
- [x] 结果按日期倒序排列

### 3. 汇总与报表
- [x] 统计总支出
- [x] 统计记录数量
- [x] 按类别统计支出和占比
- [x] 支持按月份筛选
- [x] 支持按类别筛选

### 4. 导入/导出
- [x] 导出数据到 CSV
- [x] 导出数据到 JSON
- [x] 从 CSV 导入数据
- [x] 从 JSON 导入数据
- [x] 导入时自动验证数据格式

### 5. 测试
- [x] 支出记录验证测试
- [x] 数据增删改查测试
- [x] 筛选功能测试
- [x] 汇总功能测试
- [x] 导入导出测试
- [x] 边界情况测试（空文件、非法输入）

### 6. 文档
- [x] README 文档（安装、使用、模块说明、测试）
- [x] 示例数据（sample.csv、sample.json）
- [x] 项目结构说明

## 🚀 运行方式

```bash
# 安装
pip install -e .

# 或者直接运行
python -m simple_expense
```

## 📝 使用示例

```bash
# 记录支出
python -m simple_expense add 100.0 餐饮 --note "午餐"

# 列出记录
python -m simple_expense list --category "餐饮"

# 汇总统计
python -m simple_expense summary --month "2024-01"

# 导出数据
python -m simple_expense export data.json --format json
```
