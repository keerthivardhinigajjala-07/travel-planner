# Pythonic Coding Conventions

## 1. Java-to-Python refactor

| Java | Python |
|------|--------|
| `private double rate;` with getter/setter | Plain attribute: `self.rate = rate` |
| `System.out.println(x)` | `print(x)` |
| `for (int i = 0; i < n; i++)` | `for item in items:` |
| `String s = "Rate: " + rate;` | `f"Rate: {rate}"` |

**Before (Java):**
```java
public double getRate() { return rate; }
public void setRate(double rate) { this.rate = rate; }
```

**After (Python):**
```python
self.rate = rate  # no getter/setter needed
```

## 2. Conventions followed

- **PEP 8 naming:** `snake_case` for functions and variables (`fetch_rate`), `PascalCase` for classes (`CurrencyConverter`).
- **Type hints:** `def convert(self, amount: float) -> float:`
- **f-strings:** `f"https://api.frankfurter.app/latest?from={base}&to={target}"`
- **Plain attributes:** no Java-style getters and setters.
- **Docstrings:** short description inside each function or class.
- **Comprehensions:** `[x * 2 for x in values]` instead of index loops.
- **Context managers:** `with open("file.txt") as f:` so files close automatically.