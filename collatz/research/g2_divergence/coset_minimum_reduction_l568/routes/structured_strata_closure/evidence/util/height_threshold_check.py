#!/usr/bin/env python3
"""Exact threshold check for the two-dimensional qST normalization.

For epsilon=1/5, n=2, S={infinity,2,3}, field degree 1, and three
distinct forms, Evertse--Ferretti Cor. 3.2 has the large-height threshold

    H0 = max((H*)^(1/9), 2^10).

At a coset coordinate whose origin is in the anchor lattice, Zone II starts
at cyclic distance rho+1, rho=ceil(log2(D*D_prev)).  This finite script
checks that the weakest such exponent on recorded spine cells k=3..8
simultaneously exceeds H0 (using H*<=D) and makes every y<D/2 satisfy
y<(2^i)^(4/5), without floating point.
"""

from __future__ import annotations

import json
from pathlib import Path


SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]


def main() -> None:
    output = Path(__file__).with_name("height_threshold_results.json")
    conductors = [abs(2**A - 3**K) for A, K in SPINE]
    rows = []
    for index in range(3, len(SPINE)):
        A, K = SPINE[index]
        D = conductors[index]
        previous = conductors[index - 1]
        rho = (D * previous - 1).bit_length()
        minimum_i = rho + 1
        x = 2**minimum_i
        largest_head = (D - 1) // 2

        growth_bridge = previous**4 >= D
        small_form = largest_head**5 < x**4
        coefficient_height = x**9 > D
        constant_height = x > 2**10
        assert growth_bridge
        assert small_form
        assert coefficient_height
        assert constant_height
        rows.append(
            {
                "spine_index": index,
                "A": A,
                "K": K,
                "D": D,
                "D_previous": previous,
                "rho": rho,
                "minimum_ZoneII_distance_from_an_anchor": minimum_i,
                "D_previous_to_fourth_at_least_D": growth_bridge,
                "all_y_below_half_obey_y_fifth_lt_2_to_4i": small_form,
                "2_to_i_ninth_exceeds_D": coefficient_height,
                "2_to_i_exceeds_2_to_10": constant_height,
            }
        )
    result = {
        "status": "PASS",
        "epsilon": "1/5",
        "scope": (
            "recorded spine indices 3..8, conditional on measuring the "
            "offset from an anchor belonging to the coset"
        ),
        "rows": rows,
    }
    output.write_text(json.dumps(result, indent=2) + "\n")
    print("P-5 HEIGHT-THRESHOLD CHECK PASS")
    for row in rows:
        print(
            f"k={row['spine_index']} ({row['A']},{row['K']}) "
            f"rho={row['rho']} i_min={row['minimum_ZoneII_distance_from_an_anchor']}"
        )
    print(f"WROTE {output}")


if __name__ == "__main__":
    main()
