# SimpleExpense 贡献指南

## 欢迎贡献

感谢你对 SimpleExpense 的兴趣和支持！我们欢迎任何形式的贡献，包括但不限于：

- 代码贡献
- 文档改进
- 测试用例
- 功能建议
- 问题报告

## 贡献流程

### 1. Fork 项目

在 GitHub 上 Fork 本项目到你的个人仓库。

### 2. 克隆仓库

```bash
git clone https://github.com/your-username/SimpleExpense2.git
cd SimpleExpense2
```

### 3. 创建分支

为你的贡献创建一个新的分支：

```bash
git checkout -b feature/your-feature-name
```

### 4. 安装依赖

```bash
pip install pytest
pip install -e .
```

### 5. 开发功能

- 遵循项目的代码风格
- 编写清晰的代码注释
- 确保代码通过所有测试

### 6. 运行测试

```bash
python -m pytest test_simple_expense.py -v
```

### 7. 提交代码

```bash
git add .
git commit -m "你的提交信息"
git push origin feature/your-feature-name
```

### 8. 提交 Pull Request

在 GitHub 上提交 Pull Request，描述你的贡献内容和修改原因。

## 代码风格

### 1. Python 代码风格

- 遵循 PEP 8 规范
- 使用 4 个空格缩进
- 行长度不超过 80 字符
- 使用有意义的变量名和函数名
- 避免使用魔法值

### 2. 文档风格

- 使用 Markdown 格式
- 清晰的标题和段落
- 示例代码使用代码块
- 图片使用相对路径

### 3. 测试风格

- 测试用例命名清晰
- 测试代码简洁明了
- 覆盖所有核心功能和边界情况

## 贡献规范

### 1. 代码贡献

- 确保代码符合项目的设计理念
- 避免破坏现有功能
- 添加必要的测试用例
- 更新相关文档

### 2. 文档贡献

- 确保文档内容准确无误
- 避免使用模糊的语言
- 提供清晰的示例
- 保持文档的一致性

### 3. 测试贡献

- 确保测试用例覆盖所有核心功能
- 测试用例简洁明了
- 测试代码易于维护
- 避免重复测试

## 问题报告

### 1. 问题描述

- 清晰的问题描述
- 重现步骤
- 预期结果和实际结果
- 系统环境信息

### 2. 问题标签

- 使用合适的标签（如 bug, feature, documentation 等）
- 标签有助于快速定位问题

### 3. 问题优先级

- 严重问题：影响核心功能的问题
- 重要问题：影响部分功能的问题
- 一般问题：不影响功能的问题

## 功能建议

### 1. 功能描述

- 清晰的功能描述
- 功能的使用场景
- 功能的价值
- 实现难度评估

### 2. 功能标签

- 使用合适的标签（如 feature, enhancement 等）
- 标签有助于快速定位功能建议

### 3. 功能优先级

- 高优先级：对大多数用户有价值的功能
- 中优先级：对部分用户有价值的功能
- 低优先级：对少数用户有价值的功能

## 社区规范

### 1. 尊重他人

- 尊重他人的意见和贡献
- 避免使用攻击性语言
- 保持友好的沟通氛围

### 2. 积极参与

- 积极回答问题
- 提供有用的建议
- 帮助新用户

### 3. 遵守规则

- 遵守项目的代码风格
- 遵守项目的贡献流程
- 遵守项目的许可证

## 许可证

SimpleExpense 采用 MIT 许可证，所有贡献者必须同意将其贡献内容以 MIT 许可证发布。

## 联系方式

- 项目主页：https://github.com/your-username/SimpleExpense2
- 问题跟踪：https://github.com/your-username/SimpleExpense2/issues
- 邮件联系：your-email@example.com

## 致谢

感谢所有为 SimpleExpense 做出贡献的开发者和用户！
