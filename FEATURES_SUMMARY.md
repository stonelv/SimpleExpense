# SimpleExpense 功能总结

## 核心功能

### 1. 记录支出
- ✅ 支持记录金额、类别、日期和备注
- ✅ 金额必须为正数验证
- ✅ 日期格式必须为 YYYY-MM-DD 验证
- ✅ 数据持久化存储

### 2. 列表/筛选
- ✅ 支持列出所有记录
- ✅ 支持按日期范围筛选（--start-date, --end-date）
- ✅ 支持按类别筛选（--category）
- ✅ 支持按关键字筛选（--keyword）
- ✅ 记录按日期倒序排列

### 3. 汇总与报表
- ✅ 支持全部汇总统计
- ✅ 支持按月份汇总统计（--month）
- ✅ 支持按类别汇总统计（--category）
- ✅ 显示总支出和记录数量
- ✅ 按类别统计支出比例

### 4. 导入/导出
- ✅ 支持 JSON 格式导入导出
- ✅ 支持 CSV 格式导入导出
- ✅ 导入时自动验证数据格式
- ✅ 导出时保留所有记录

## 技术特性

- ✅ 基于 Python 3.12+ 开发
- ✅ 使用标准库，无第三方依赖
- ✅ 模块化设计，代码结构清晰
- ✅ 完整的单元测试覆盖
- ✅ 支持命令行参数解析
- ✅ 数据存储在用户主目录下的 `.simple_expense.json` 文件中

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

## 测试覆盖

- ✅ 支出记录验证（金额、日期格式）
- ✅ 数据增删改查
- ✅ 筛选和汇总功能
- ✅ 导入导出功能
- ✅ 边界情况测试（空文件、非法输入等）

## 示例数据

项目提供了 `sample.csv` 和 `sample.json` 两个示例数据文件，可以通过以下命令导入：

```bash
python -m simple_expense import sample.csv --format csv
python -m simple_expense import sample.json --format json
```
