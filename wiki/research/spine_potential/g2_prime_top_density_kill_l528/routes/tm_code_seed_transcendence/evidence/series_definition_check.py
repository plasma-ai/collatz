#!/usr/bin/env python3
"""Exact coefficient audit of the two series conflated on the route page."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
N = 64


def add_shifted(target, source, shift, sign=1):
    for i, value in enumerate(source):
        if i + shift < len(target):
            target[i + shift] += sign * value


F = [n.bit_count() & 1 for n in range(N)]
G = [0] * N
product = [1] + [0] * (N - 1)
power = 1
while power < N:
    add_shifted(G, product, power)
    old = product[:]
    add_shifted(product, old, power, -1)
    power *= 2

route_rhs_on_F = [0] * N
route_rhs_on_F[1] += 1
for n, value in enumerate(F):
    if 2 * n < N:
        route_rhs_on_F[2 * n] += value
    if 2 * n + 1 < N:
        route_rhs_on_F[2 * n + 1] -= value

route_rhs_on_G = [0] * N
route_rhs_on_G[1] += 1
for n, value in enumerate(G):
    if 2 * n < N:
        route_rhs_on_G[2 * n] += value
    if 2 * n + 1 < N:
        route_rhs_on_G[2 * n + 1] -= value

driver_rhs_on_F = [0] * N
for n, value in enumerate(F):
    if 2 * n < N:
        driver_rhs_on_F[2 * n] += value
    if 2 * n + 1 < N:
        driver_rhs_on_F[2 * n + 1] -= value
for n in range(1, N, 2):
    driver_rhs_on_F[n] += 1

conversion_rhs = [2 * value for value in F]
for n in range(1, N):
    conversion_rhs[n] -= 1

different = [i for i in range(N) if F[i] != G[i]]
verdict = {
    "probe_kind": "tm_series_definition_audit",
    "coefficient_range": [0, N - 1],
    "F_equals_product_sum_G": not different,
    "first_difference_degree": different[0] if different else None,
    "first_difference_F_coefficient": F[different[0]] if different else None,
    "first_difference_G_coefficient": G[different[0]] if different else None,
    "G_equals_2F_minus_z_over_1_minus_z": G == conversion_rhs,
    "F_satisfies_driver_equation": F == driver_rhs_on_F,
    "F_satisfies_route_display_equation": F == route_rhs_on_F,
    "G_satisfies_route_display_equation": G == route_rhs_on_G,
    "scope": "Exact finite coefficient witness to a definition mismatch; degree 3 alone falsifies equality of the formal series.",
}
(HERE / "series_definition_verdict.json").write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n")
print(json.dumps(verdict, indent=2, sort_keys=True))
assert verdict["first_difference_degree"] == 3
assert verdict["first_difference_F_coefficient"] == 0
assert verdict["first_difference_G_coefficient"] == -1
assert verdict["G_equals_2F_minus_z_over_1_minus_z"]
assert verdict["F_satisfies_driver_equation"]
assert not verdict["F_satisfies_route_display_equation"]
assert verdict["G_satisfies_route_display_equation"]
