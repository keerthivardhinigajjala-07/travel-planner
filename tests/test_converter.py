from src.converter import CurrencyConverter


def test_convert():
    assert CurrencyConverter(2.0).convert(10) == 20.0