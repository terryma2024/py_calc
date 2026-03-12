# 汇率转换CLI工具

一个简单易用的命令行汇率转换工具，实时从Google汇率获取最新数据。

## 功能特性
- ✅ 实时汇率查询，数据来自Google Finance
- ✅ 支持所有主流货币转换
- ✅ 内置常用货币代码列表
- ✅ 友好的错误提示
- ✅ 支持全局命令调用

## 安装方法
1. 进入项目目录：
```bash
cd ~/Projects/py_calc
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. （可选）安装为全局命令：
```bash
pip install -e .
```
安装完成后可以直接在任何地方使用 `currency-convert` 命令。

## 使用方法
### 基础转换
```bash
# 格式: currency-convert <源货币> <目标货币> <金额>
currency-convert USD CNY 100
```

### 查看常用货币代码
```bash
currency-convert -l
```

### 查看帮助信息
```bash
currency-convert --help
```

## 示例
```
$ currency-convert USD CNY 100
🔍 正在查询 USD → CNY 的最新汇率...
✅ 转换成功!
💱 实时汇率: 1 USD = 7.2450 CNY
💰 转换结果: 100.00 USD = 724.50 CNY
```

## 支持的货币
支持所有Google Finance收录的货币代码，常用货币包括：
- CNY: 人民币
- USD: 美元
- EUR: 欧元
- GBP: 英镑
- JPY: 日元
- KRW: 韩元
- HKD: 港币
- AUD: 澳元
- CAD: 加元
- SGD: 新元
