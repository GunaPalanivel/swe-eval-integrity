"""Bound a planned cohort mean from the completed observations."""

import json
from fractions import Fraction
from itertools import product
from pathlib import Path


def bounds(earned, slots, maximum):
    """Earned items are observed integer points. Unobserved slots remain open."""
    if type(slots) is not int or type(maximum) is not int:
        raise ValueError("cohort size and maximum points must be integers")
    if slots < 1 or maximum < 1 or len(earned) > slots:
        raise ValueError("invalid cohort or score scale")
    if any(type(value) is not int or not 0 <= value <= maximum for value in earned):
        raise ValueError("observed points outside the score scale")
    possible_points = slots * maximum
    remaining = slots - len(earned)
    return (Fraction(sum(earned), possible_points),
            Fraction(sum(earned) + remaining * maximum, possible_points))


def reproduce():
    completed = [3, 3, 3, 3]
    slots, requirements = 6, 4
    result = {}
    for rule in ("all_required", "per_requirement"):
        def points(matches):
            return int(matches == requirements) if rule == "all_required" else matches

        maximum = points(requirements)
        low, high = bounds([points(x) for x in completed], slots, maximum)
        possible_means = []
        for tail in product(range(requirements + 1), repeat=slots - len(completed)):
            total = sum(points(n) for n in [*completed, *tail])
            possible_means.append(Fraction(total, slots * maximum))
        if (low, high) != (min(possible_means), max(possible_means)):
            raise ValueError("formula disagrees with enumerated completions")
        result[rule] = {"lowest": str(low), "highest": str(high),
                        "completions_checked": len(possible_means)}
    return result


if __name__ == "__main__":
    observed = reproduce()
    expected = json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf-8"))
    if observed != expected:
        raise SystemExit("replay disagrees with saved bounds")
    print(json.dumps(observed, indent=2))
