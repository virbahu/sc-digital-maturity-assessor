import numpy as np

def weighted_decision_matrix(alternatives, criteria, weights):
    """Multi-criteria decision analysis with weighted scoring."""
    results = []
    for alt in alternatives:
        scores = {}
        total = 0
        for criterion, weight in weights.items():
            raw = alt.get(criterion, 50)
            normalized = raw / 100
            weighted = normalized * weight * 100
            scores[criterion] = round(weighted, 1)
            total += weighted
        results.append({"name": alt["name"], "total": round(total, 1), "scores": scores,
                       "rank": 0})
    results.sort(key=lambda x: -x["total"])
    for i, r in enumerate(results): r["rank"] = i + 1
    return results

def total_landed_cost(unit_cost, transport, duty_pct, lt_days, holding_pct, demand_annual, disruption_prob=0.05):
    """Total landed cost comparison including risk."""
    landed = unit_cost * (1 + duty_pct) + transport
    pipeline_inv = demand_annual / 365 * lt_days * unit_cost * holding_pct
    risk_cost = disruption_prob * lt_days * demand_annual / 365 * unit_cost * 0.3
    total = landed + pipeline_inv / demand_annual + risk_cost / demand_annual
    return round(total, 3)

if __name__ == "__main__":
    alts = [
        {"name": "Offshore China", "cost": 75, "quality": 80, "speed": 40, "risk": 55, "esg": 45},
        {"name": "Nearshore Mexico", "cost": 55, "quality": 85, "speed": 85, "risk": 75, "esg": 70},
        {"name": "Domestic US", "cost": 30, "quality": 95, "speed": 95, "risk": 90, "esg": 85},
    ]
    weights = {"cost": 0.25, "quality": 0.20, "speed": 0.20, "risk": 0.20, "esg": 0.15}
    for r in weighted_decision_matrix(alts, list(weights.keys()), weights):
        print(f"#{r['rank']} {r['name']}: {r['total']}")

    print("\nLanded Cost Comparison:")
    for name, params in {"China": (8, 2.5, 0.25, 45, 0.20, 100000, 0.08), "Mexico": (11, 1.0, 0.0, 7, 0.20, 100000, 0.02)}.items():
        print(f"  {name}: ${total_landed_cost(*params)}/unit")
