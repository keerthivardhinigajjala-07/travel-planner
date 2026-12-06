import requests


class CurrencyConverter:
    def __init__(self, rate: float) -> None:
        self.rate = rate

    def convert(self, amount: float) -> float:
        return amount * self.rate


def fetch_rate(base: str, target: str) -> float:
    url = f"https://api.frankfurter.app/latest?from={base}&to={target}"
    return requests.get(url, timeout=10).json()["rates"][target]
