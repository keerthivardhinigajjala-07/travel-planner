from src.converter import CurrencyConverter, fetch_rate

rate = fetch_rate("USD", "INR")
converter = CurrencyConverter(rate)

print(f"1 USD = {rate} INR")
print(f"100 USD = {converter.convert(100)} INR")
