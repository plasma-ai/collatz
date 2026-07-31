#!/usr/bin/env python3
"""Exact negative-rail check for the proposed finite U' abstraction."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = []

for K in range(4, 21):
    L = K + 3
    mod_l = 1 << L
    mod_k = 1 << K

    # The three extra bits are exactly those consumed by a d_next=2 hop.
    b_lift = mod_l - 1
    numerator = 9 * b_lift + 1
    j = 0  # numerator is already divisible by 8
    b_child_mod_k = (numerator >> 3) % mod_k

    # ord_{2^L}(9)=2^(L-3)=2^K for L>=4; check both the
    # closing exponent and its half to certify exactness of the period.
    period = 1 << K
    order_closes = pow(9, period, mod_l) == 1
    half_does_not_close = pow(9, period >> 1, mod_l) != 1

    # Twin exact rail: (9*1-1)/8=1.
    twin_child = (9 * 1 - 1) >> 3

    rows.append(
        {
            "K": K,
            "lift_precision": L,
            "plus_b_residue": b_lift % mod_k,
            "plus_j": j,
            "plus_child_residue": b_child_mod_k,
            "plus_rail_closes": b_child_mod_k == mod_k - 1,
            "conductor_period": period,
            "conductor_order_exact": order_closes and half_does_not_close,
            "twin_child": twin_child,
            "twin_rail_closes": twin_child == 1,
        }
    )

result = {
    "formulation": "abstraction_rail_obstruction.md",
    "rows": rows,
    "all_plus_abstract_rails_close": all(r["plus_rail_closes"] for r in rows),
    "all_conductor_orders_exact": all(r["conductor_order_exact"] for r in rows),
    "all_twin_rails_close": all(r["twin_rail_closes"] for r in rows),
    "exact_identities": {
        "plus_2adic": "(9*(-1)+1)/8 = -1",
        "twin_positive": "(9*1-1)/8 = 1",
        "canonical_plus_image": "[-1]_P=P-1 is even for every odd P",
    },
    "scope": (
        "kills only the unconstrained finite-residue/compatible-lift JSR "
        "formulation; canonical positive reachable states remain outside "
        "the negative rail"
    ),
}

(HERE / "abstraction_rail_results.json").write_text(
    json.dumps(result, indent=2, sort_keys=True) + "\n"
)
print(json.dumps(result, sort_keys=True))
raise SystemExit(
    0
    if result["all_plus_abstract_rails_close"]
    and result["all_conductor_orders_exact"]
    and result["all_twin_rails_close"]
    else 1
)
