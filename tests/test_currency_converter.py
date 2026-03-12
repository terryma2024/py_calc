import pytest
import requests
from unittest.mock import patch, MagicMock
from currency_converter import get_exchange_rate, convert, COMMON_CURRENCIES
from click.testing import CliRunner

def test_get_exchange_rate_success(requests_mock):
    """测试正常获取汇率"""
    mock_html = '''
    <div class="YMlKec fxKbKc">6.8662</div>
    '''
    requests_mock.get("https://www.google.com/finance/quote/USD-CNY", text=mock_html)
    rate = get_exchange_rate("USD", "CNY")
    assert rate == 6.8662

def test_get_exchange_rate_invalid_currency(requests_mock):
    """测试无效货币代码"""
    mock_html = '''
    <div class="error">No data found</div>
    '''
    requests_mock.get("https://www.google.com/finance/quote/INVALID-CNY", text=mock_html)
    rate = get_exchange_rate("INVALID", "CNY")
    assert rate is None

def test_get_exchange_rate_network_error(requests_mock):
    """测试网络请求失败"""
    requests_mock.get("https://www.google.com/finance/quote/USD-CNY", status_code=500)
    rate = get_exchange_rate("USD", "CNY")
    assert rate is None

def test_get_exchange_rate_parse_error(requests_mock):
    """测试汇率解析失败"""
    mock_html = '''
    <div class="YMlKec fxKbKc">invalid_number</div>
    '''
    requests_mock.get("https://www.google.com/finance/quote/USD-CNY", text=mock_html)
    rate = get_exchange_rate("USD", "CNY")
    assert rate is None

def test_convert_success():
    """测试转换成功场景"""
    runner = CliRunner()
    with patch('currency_converter.get_exchange_rate', return_value=6.8662):
        result = runner.invoke(convert, ["USD", "CNY", "100"])
        assert result.exit_code == 0
        assert "100.00 USD = 686.62 CNY" in result.output

def test_convert_negative_amount():
    """测试负数金额"""
    runner = CliRunner()
    result = runner.invoke(convert, ["USD", "CNY", "--", "-100"])
    assert result.exit_code == 0
    assert "金额必须大于0" in result.output

def test_convert_zero_amount():
    """测试0金额"""
    runner = CliRunner()
    result = runner.invoke(convert, ["USD", "CNY", "0"])
    assert result.exit_code == 0
    assert "金额必须大于0" in result.output

def test_convert_invalid_amount():
    """测试无效金额格式"""
    runner = CliRunner()
    result = runner.invoke(convert, ["USD", "CNY", "abc"])
    assert result.exit_code == 2
    assert "Invalid value for 'AMOUNT'" in result.output

def test_convert_rate_fetch_failed():
    """测试汇率获取失败"""
    runner = CliRunner()
    with patch('currency_converter.get_exchange_rate', return_value=None):
        result = runner.invoke(convert, ["USD", "CNY", "100"])
        assert result.exit_code == 0
        assert "获取汇率失败" in result.output

def test_list_currencies():
    """测试列出常用货币"""
    runner = CliRunner()
    result = runner.invoke(convert, ["USD", "CNY", "100", "-l"])
    assert result.exit_code == 0
    for code, name in COMMON_CURRENCIES.items():
        assert f"{code}: {name}" in result.output

def test_help_command():
    """测试帮助命令"""
    runner = CliRunner()
    result = runner.invoke(convert, ["--help"])
    assert result.exit_code == 0
    assert "CLI 汇率转换工具" in result.output
    assert "FROM_CURRENCY" in result.output
    assert "TO_CURRENCY" in result.output
    assert "AMOUNT" in result.output

def test_currency_case_insensitive():
    """测试货币代码不区分大小写"""
    runner = CliRunner()
    with patch('currency_converter.get_exchange_rate', return_value=6.8662) as mock_get:
        result = runner.invoke(convert, ["usd", "cny", "100"])
        assert result.exit_code == 0
        mock_get.assert_called_once_with("USD", "CNY")
