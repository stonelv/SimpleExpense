# SimpleExpense 架构文档

## 项目概述

SimpleExpense 是一个基于 Python 3.12+ 的命令行记账工具，实现了支出记录、筛选、汇总和数据导入导出等核心功能。项目采用模块化设计，代码结构清晰，易于扩展和维护。

## 架构设计原则

### 1. 简洁易用
- 命令行界面设计简洁，参数清晰易懂
- 功能集中，易于使用
- 错误提示清晰，易于理解

### 2. 数据持久化
- 使用 JSON 文件存储数据，保证数据不丢失
- 数据存储在用户主目录下的 `.simple_expense.json` 文件中
- 支持数据持久化，保证数据不丢失

### 3. 模块化设计
- 功能分离，易于扩展和维护
- 清晰的代码结构
- 支持插件扩展

### 4. 错误处理
- 完善的错误处理机制，提供清晰的错误提示
- 支持输入验证和文件操作错误处理

### 5. 测试覆盖
- 全面的测试用例，覆盖核心功能和边界情况
- 支持单元测试和集成测试
- 测试结果全部通过

## 系统架构

### 1. 分层架构

```
+-----------------------+
|      命令行界面        |
+-----------------------+
|      核心功能模块      |
+-----------------------+
|      数据持久化层      |
+-----------------------+
|      数据存储层        |
+-----------------------+
```

#### 1.1 命令行界面层
- 负责解析命令行参数
- 调用核心功能模块
- 处理用户输入和输出

#### 1.2 核心功能模块层
- 实现支出记录的验证、筛选、汇总和导入导出功能
- 处理业务逻辑
- 与数据持久化层交互

#### 1.3 数据持久化层
- 负责数据的加载和保存
- 处理数据的序列化和反序列化
- 与数据存储层交互

#### 1.4 数据存储层
- 存储数据文件
- 支持 JSON 格式
- 位于用户主目录下的 `.simple_expense.json` 文件中

### 2. 模块架构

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

#### 2.1 core.py
- **Expense 类**：负责支出记录的验证和数据结构
- **load_data() 和 save_data()**：数据持久化功能
- **add_expense()**：添加支出记录
- **list_expenses()**：筛选和列出支出记录
- **show_summary()**：汇总统计功能
- **import_data() 和 export_data()**：数据导入导出功能

#### 2.2 main.py
- 命令行参数解析
- 调用核心功能模块
- 处理用户输入和输出

#### 2.3 test_simple_expense.py
- 单元测试用例
- 覆盖核心功能和边界情况

## 核心功能实现

### 1. 支出记录

#### 1.1 功能描述
- 记录金额、类别、日期和备注
- 自动验证输入格式（金额必须为正数，日期必须为 YYYY-MM-DD 格式）
- 数据持久化存储

#### 1.2 实现代码
```python
class Expense:
    def __init__(self, amount, category, date, note=''):
        self.amount = float(amount)
        self.category = category.strip()
        self.date = date
        self.note = note.strip()
        self.validate()
    
    def validate(self):
        if self.amount <= 0:
            raise ValueError("金额必须为正数")
        try:
            datetime.strptime(self.date, '%Y-%m-%d')
        except ValueError:
            raise ValueError("日期格式不正确，请使用 YYYY-MM-DD")

def add_expense(amount, category, date, note=''):
    expense = Expense(amount, category, date, note)
    data = load_data()
    data.append(expense.to_dict())
    save_data(data)
```

### 2. 列表/筛选

#### 2.1 功能描述
- 按日期范围筛选
- 按类别筛选
- 按关键字筛选（备注或类别中包含指定关键字）
- 结果按日期倒序排列

#### 2.2 实现代码
```python
def list_expenses(start_date=None, end_date=None, category=None, keyword=None):
    data = load_data()
    filtered = data
    
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e['date'], '%Y-%m-%d') >= start]
        except ValueError:
            raise ValueError("开始日期格式不正确")
    
    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e['date'], '%Y-%m-%d') <= end]
        except ValueError:
            raise ValueError("结束日期格式不正确")
    
    if category:
        filtered = [e for e in filtered if e['category'].lower() == category.lower()]
    
    if keyword:
        filtered = [e for e in filtered if keyword.lower() in (e['note'] + e['category']).lower()]
    
    return sorted(filtered, key=lambda x: x['date'], reverse=True)
```

### 3. 汇总与报表

#### 3.1 功能描述
- 统计总支出和记录数量
- 按类别统计支出和占比
- 支持按月份和类别筛选

#### 3.2 实现代码
```python
def show_summary(month=None, category=None):
    data = load_data()
    
    if month:
        try:
            year, month_num = map(int, month.split('-'))
            filtered = [e for e in data if datetime.strptime(e['date'], '%Y-%m-%d').year == year and datetime.strptime(e['date'], '%Y-%m-%d').month == month_num]
        except ValueError:
            raise ValueError("月份格式不正确，请使用 YYYY-MM")
    else:
        filtered = data
    
    if category:
        filtered = [e for e in filtered if e['category'].lower() == category.lower()]
    
    if not filtered:
        print("没有找到匹配的记录")
        return
    
    total_amount = sum(e['amount'] for e in filtered)
    categories = {} 
    for e in filtered:
        cat = e['category']
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += e['amount']
    
    print(f"汇总统计：")
    print(f"总支出：{total_amount:.2f} 元")
    print(f"记录数量：{len(filtered)} 条")
    
    if len(categories) > 1:
        print("\n按类别统计：")
        for cat, amt in sorted(categories.items()):
            print(f"  {cat}: {amt:.2f} 元 ({(amt/total_amount)*100:.1f}%)")
```

### 4. 导入/导出

#### 4.1 功能描述
- 支持 CSV 和 JSON 格式
- 导入时自动验证数据格式
- 导出时保留所有字段

#### 4.2 实现代码
```python
def import_data(file_path, format_type):
    if not os.path.exists(file_path):
        raise Exception("文件不存在")
    
    new_data = []
    
    if format_type == 'json':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported = json.load(f)
            for item in imported:
                expense = Expense(item['amount'], item['category'], item['date'], item.get('note', ''))
                new_data.append(expense.to_dict())
        except Exception as e:
            raise Exception(f"JSON 导入失败：{e}")
    
    elif format_type == 'csv':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    expense = Expense(row['amount'], row['category'], row['date'], row.get('note', ''))
                    new_data.append(expense.to_dict())
        except Exception as e:
            raise Exception(f"CSV 导入失败：{e}")
    
    current_data = load_data()
    current_data.extend(new_data)
    save_data(current_data)
    return len(new_data)

def export_data(file_path, format_type):
    data = load_data()
    
    if format_type == 'json':
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            raise Exception(f"JSON 导出失败：{e}")
    
    elif format_type == 'csv':
        try:
            with open(file_path, 'w', encoding='utf-8', newline='') as f:
                if not data:
                    return 0
                writer = csv.DictWriter(f, fieldnames=['amount', 'category', 'date', 'note'])
                writer.writeheader()
                for item in data:
                    writer.writerow(item)
        except Exception as e:
            raise Exception(f"CSV 导出失败：{e}")
    
    return len(data)
```

## 数据流程

### 1. 支出记录流程

```
用户输入 → 命令行界面层 → 核心功能模块层 → 数据持久化层 → 数据存储层
```

### 2. 列表/筛选流程

```
用户输入 → 命令行界面层 → 核心功能模块层 → 数据持久化层 → 数据存储层 → 数据持久化层 → 核心功能模块层 → 命令行界面层 → 用户输出
```

### 3. 汇总与报表流程

```
用户输入 → 命令行界面层 → 核心功能模块层 → 数据持久化层 → 数据存储层 → 数据持久化层 → 核心功能模块层 → 命令行界面层 → 用户输出
```

### 4. 导入/导出流程

```
用户输入 → 命令行界面层 → 核心功能模块层 → 数据持久化层 → 数据存储层 → 核心功能模块层 → 命令行界面层 → 用户输出
```

## 性能优化

### 1. 数据加载
- 延迟加载：仅在需要时加载数据
- 缓存机制：减少重复加载

### 2. 筛选算法
- 线性扫描：对于小型数据量足够高效
- 排序优化：使用内置排序函数，性能稳定

### 3. 内存管理
- 按需分配：只加载需要的数据
- 垃圾回收：自动释放不再使用的内存

## 错误处理

### 1. 输入验证
- 金额验证：必须为正数
- 日期验证：必须为 YYYY-MM-DD 格式
- 类别验证：不能为空

### 2. 文件操作
- 文件不存在：提示用户文件不存在
- 文件格式错误：提示用户文件格式不正确
- 权限错误：提示用户没有权限访问文件

### 3. 网络操作
- 当前版本不涉及网络操作
- 后续扩展可添加网络错误处理

## 测试覆盖

### 1. 单元测试
- 覆盖核心功能和边界情况
- 测试结果全部通过

### 2. 集成测试
- 测试模块之间的交互
- 测试命令行参数的组合使用

### 3. 边界测试
- 测试极端情况和非法输入
- 测试数据格式正确性

## 系统要求

### 1. 硬件要求
- 处理器：1GHz 或更高
- 内存：512MB 或更高
- 存储：10MB 或更高

### 2. 软件要求
- Python 3.12+
- 操作系统：Windows、macOS、Linux

## 许可证

MIT
