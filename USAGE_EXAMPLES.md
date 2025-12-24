# SimpleExpense 使用示例

## 1. 记录支出

### 基本用法
```bash
# 记录今天的支出
python -m simple_expense add 100.0 餐饮 --note "午餐"
```

### 指定日期
```bash
# 记录指定日期的支出
python -m simple_expense add 200.0 购物 --date "2024-01-02" --note "超市"
```

### 无备注记录
```bash
# 无备注记录
python -m simple_expense add 50.0 交通
```

## 2. 列出记录

### 列出所有记录
```bash
python -m simple_expense list
```

### 按日期范围筛选
```bash
# 筛选 2024 年 1 月的记录
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31"
```

### 按类别筛选
```bash
# 筛选餐饮类别记录
python -m simple_expense list --category "餐饮"
```

### 按关键字筛选
```bash
# 筛选备注中包含 "午" 的记录
python -m simple_expense list --keyword "午"
```

### 组合筛选
```bash
# 筛选 2024 年 1 月的餐饮记录
python -m simple_expense list --start-date "2024-01-01" --end-date "2024-01-31" --category "餐饮"
```

## 3. 汇总统计

### 全部汇总
```bash
python -m simple_expense summary
```

### 按月份汇总
```bash
# 统计 2024 年 1 月的支出
python -m simple_expense summary --month "2024-01"
```

### 按类别汇总
```bash
# 统计餐饮类别的支出
python -m simple_expense summary --category "餐饮"
```

### 组合汇总
```bash
# 统计 2024 年 1 月的餐饮支出
python -m simple_expense summary --month "2024-01" --category "餐饮"
```

## 4. 导入/导出

### 导出数据到 JSON
```bash
python -m simple_expense export data.json --format json
```

### 导入 JSON 数据
```bash
python -m simple_expense import data.json --format json
```

### 导出数据到 CSV
```bash
python -m simple_expense export data.csv --format csv
```

### 导入 CSV 数据
```bash
python -m simple_expense import data.csv --format csv
```

## 5. 使用示例数据

### 导入 CSV 示例数据
```bash
python -m simple_expense import sample.csv --format csv
```

### 导入 JSON 示例数据
```bash
python -m simple_expense import sample.json --format json
```

## 6. 错误处理

### 非法输入示例
```bash
# 金额为负数
python -m simple_expense add -100.0 餐饮
```

### 错误输出
```
错误：金额必须为正数
```

### 日期格式错误
```bash
python -m simple_expense add 100.0 餐饮 --date "2024/01/01"
```

### 错误输出
```
错误：日期格式不正确，请使用 YYYY-MM-DD
```

## 7. 数据存储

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
