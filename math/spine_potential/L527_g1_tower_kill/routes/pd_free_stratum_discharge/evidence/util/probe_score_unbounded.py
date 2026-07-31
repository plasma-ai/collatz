#!/usr/bin/env python3
"""Exact breadth probe for the score-unbounded exclusion.

Bounded domain:
  * shortcut-map seeds 1 <= M <= 1024, 0 <= k <= 160;
  * doubling schedules d*2^i, d in {1,2,3,5}, first 15 anchors.

All checks use Python integers.  The tightening mutation multiplies the
left-hand side of the realizer certificate by two and must fail on genuine
orbits, so a green run is not a tautological harness check.
"""

import json


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def anchor_data(d: int, count: int):
    r = 0
    for i in range(count):
        depth = d << i
        score = 3 * depth - 2 * r
        yield i, r, depth, score
        r += depth + 1


checked = 0
violations = []
mutation_violations = []
tight_examples = []

for M in range(1, 1025):
    x = M
    for k in range(161):
        depth = v2(x + 1)
        # From 2^depth | x_k+1 and
        # 2^k(x_k+1) <= (M+1)3^k:
        #     2^(depth+k) <= (M+1)3^k.
        lhs = 1 << (depth + k)
        rhs = (M + 1) * 3**k
        checked += 1
        if lhs > rhs:
            violations.append((M, k, depth, lhs, rhs))
        if 2 * lhs > rhs:
            mutation_violations.append((M, k, depth))
        if k == 0 and M + 1 == 1 << depth:
            tight_examples.append((M, depth))
        x = T(x)

assert not violations
assert mutation_violations
assert len(tight_examples) >= 10

families = {}
for d in (1, 2, 3, 5):
    rows = list(anchor_data(d, 15))
    formula_ok = all(
        score == d * (1 << i) + 2 * d - 2 * i
        for i, _, _, score in rows
    )
    tail = rows[3:]
    rising = all(b[3] > a[3] for a, b in zip(tail, tail[1:]))
    floors = [
        ceil_div(1 << (depth + k), 3**k) - 1
        for _, k, depth, _ in rows
    ]
    floors_unbounded_sample = all(
        b > a for a, b in zip(floors[4:], floors[5:])
    )
    assert formula_ok and rising and floors_unbounded_sample
    families[str(d)] = {
        "last_anchor": rows[-1][:4],
        "last_realizer_floor_bits": floors[-1].bit_length(),
    }

payload = {
    "arithmetic": "exact Python integers",
    "orbit_domain": {"M": [1, 1024], "k": [0, 160]},
    "certificate_points": checked,
    "certificate_violations": len(violations),
    "tight_examples": len(tight_examples),
    "tightening_mutation": {
        "claim": "2^(v_k+k+1) <= (M+1)3^k",
        "violations": len(mutation_violations),
        "first": mutation_violations[0],
    },
    "doubling_families": families,
}
print(json.dumps(payload, sort_keys=True, indent=2))

