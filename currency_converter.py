#!/usr/bin/env python3
import click
import requests
from typing import Optional

COMMON_CURRENCIES = {
    "CNY": "人民币",
    "USD": "美元",
    "EUR": "欧元",
    "GBP": "英镑",
    "JPY": "日元",
    "KRW": "韩元",
    "HKD": "港币",
    "AUD": "澳元",
    "CAD": "加元",
    "SGD": "新元",
    "CHF": "瑞郎",
    "NZD": "纽元"
}

def get_exchange_rate(from_currency: str, to_currency: str) -> Optional[float]:
    """从Google汇率服务获取实时汇率"""
    try:
        url = f"https://www.google.com/finance/quote/{from_currency}-{to_currency}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 解析汇率
        search_text = f'<div class="YMlKec fxKbKc">'
        start_idx = response.text.find(search_text)
        if start_idx == -1:
            return None
            
        start_idx += len(search_text)
        end_idx = response.text.find('</div>', start_idx)
        rate_str = response.text[start_idx:end_idx].strip().replace(',', '')
        
        return float(rate_str)
    except requests.exceptions.RequestException as e:
        click.echo(f"❌ 网络请求失败: {str(e)}", err=True)
        return None
    except ValueError as e:
        click.echo(f"❌ 汇率解析失败: {str(e)}", err=True)
        return None

@click.command()
@click.argument('from_currency', type=str)
@click.argument('to_currency', type=str)
@click.argument('amount', type=float)
@click.option('--list-currencies', '-l', is_flag=True, help='列出常用货币代码')
def convert(from_currency: str, to_currency: str, amount: float, list_currencies: bool):
    """CLI 汇率转换工具
    
    FROM_CURRENCY: 源货币代码 (例如: USD)
    TO_CURRENCY: 目标货币代码 (例如: CNY)
    AMOUNT: 转换金额
    """
    if list_currencies:
        click.echo("📋 常用货币代码:")
        for code, name in COMMON_CURRENCIES.items():
            click.echo(f"  {code}: {name}")
        return
    
    # 统一转大写
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()
    
    if amount <= 0:
        click.echo("❌ 金额必须大于0", err=True)
        return
    
    click.echo(f"🔍 正在查询 {from_currency} → {to_currency} 的最新汇率...")
    rate = get_exchange_rate(from_currency, to_currency)
    
    if not rate:
        click.echo(f"❌ 获取汇率失败，请检查货币代码是否正确，或稍后重试", err=True)
        click.echo("💡 可使用 -l 参数查看常用货币代码列表")
        return
    
    result = amount * rate
    click.echo(f"✅ 转换成功!")
    click.echo(f"💱 实时汇率: 1 {from_currency} = {rate:.4f} {to_currency}")
    click.echo(f"💰 转换结果: {amount:.2f} {from_currency} = {result:.2f} {to_currency}")

if __name__ == "__main__":
    convert()
