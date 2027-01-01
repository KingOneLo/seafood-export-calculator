# Seafood Export Calculator

Open-source landed-cost calculator for small frozen-seafood exporters.

It calculates the total cost **per kilogram** and **per container** from:
goods price, freight, freezing, packaging, customs and other per-kg costs.

Small traders in Yemen, Egypt and the Gulf often do these calculations
manually in spreadsheets before quoting a container. This tool makes the
calculation repeatable and easy to check.

## Usage

```python
from seafood_calculator import landed_cost

result = landed_cost(
    goods_per_kg=0.68,
    freight_per_kg=0.15,
    freezing_per_kg=0.05,
    packaging_per_kg=0.03,
    quantity_kg=20000,
)
print(result)
```

## العربية

حاسبة تكلفة مفتوحة المصدر لمصدري المأكولات البحرية المجمدة.
تحسب التكلفة الإجمالية للكيلوغرام وللحاوية من سعر البضاعة والشحن
والتجميد والتغليف والجمارك والتكاليف الأخرى.

## License

MIT
