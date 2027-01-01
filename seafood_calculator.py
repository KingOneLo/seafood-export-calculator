"""Landed-cost calculator for frozen seafood exports.

Calculates total cost per kilogram and per container from goods price,
freight, freezing, packaging, customs and other per-kg costs.
"""

def landed_cost(goods_per_kg, freight_per_kg=0.0, freezing_per_kg=0.0,
                packaging_per_kg=0.0, customs_per_kg=0.0, other_per_kg=0.0,
                quantity_kg=20000):
    per_kg = (goods_per_kg + freight_per_kg + freezing_per_kg +
              packaging_per_kg + customs_per_kg + other_per_kg)
    return {"cost_per_kg": round(per_kg, 4),
            "total_cost": round(per_kg * quantity_kg, 2),
            "quantity_kg": quantity_kg}

if __name__ == "__main__":
    # Example: sardines at 0.68 USD/kg goods + 0.15 USD/kg freight, 20 MT
    print(landed_cost(0.68, freight_per_kg=0.15))
