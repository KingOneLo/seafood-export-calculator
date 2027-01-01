from seafood_calculator import landed_cost


def test_landed_cost_per_kg_and_container():
    result = landed_cost(goods_per_kg=0.68, freight_per_kg=0.15, quantity_kg=20000)
    assert result["cost_per_kg"] == 0.83
    assert result["total_cost"] == 16600.0
