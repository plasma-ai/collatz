#!/usr/bin/env python3
"""CRT/label-side verifier for the frozen anchor-transport inventory card.

The author's evidence walks cosets and builds discrete-log tables.  This leg
does not: it solves the carriage equations by modular inverses, groups label
residues directly, and measures budget reach by forward label exponentiation
and residue sets.  Every verdict is an integer equality or inequality.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.set_int_max_str_digits(0)

SUBJECT_DATE = "2026-07-31T18:18:40Z"  # the audited subject's date; this instrument reads no repository file
SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
COND = [abs((1 << a) - pow(3, k)) for a, k in SPINE]
EXPECTED_LABELS = {2: 10, 3: 48, 4: 68, 5: 174, 6: 287, 7: 424}
EXPECTED_COLLISIONS = {2: 2, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0}
EXPECTED_CONGRUENT = {2: 4, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0}
EXPECTED_CANONICAL = {2: 19, 3: 16, 4: 114}
ORD2 = {3: 1705, 4: 1001140, 5: 36215055468, 6: 3433941554912820,
        7: 1146192361748037144810}
EXPECTED_REACH = {0: 176, 1: 211, 255: 386, (1 << 32) - 1: 962,
                  (1 << 64) - 1: 1582, (1 << 128) - 1: 1705}
ZONE_II = {25: 261, 47: 1690, 73: 779, 75: 973}


def args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "output" / "l568_result.json")
    return p.parse_args()


def q_set(k: int) -> list[int]:
    q = {1}
    q.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        dk = SPINE[i][1] - SPINE[i - 1][1]
        step = abs((1 << da) - pow(3, dk))
        if step > 1:
            q.add(step)
    return sorted(q)


def coord(dp: int, d: int, u: int) -> tuple[int, int, int]:
    y = u * pow(dp, -1, d) % d
    num = dp * y - u
    assert num % d == 0
    s = num // d
    lam, r = divmod(s, dp)  # Python's Euclidean remainder handles s<0.
    assert 0 <= r < dp
    return y, r, lam


def uncoord(dp: int, d: int, y: int, r: int, lam: int) -> int:
    return dp * y - d * r - lam * d * dp


def v2(u: int) -> int:
    n, t = abs(u), 0
    assert n
    while not n & 1:
        n >>= 1
        t += 1
    return t


def three_field() -> dict[str, object]:
    cells = 0
    for k in range(2, 8):
        dp, d = COND[k - 1], COND[k]
        for u in range(-400, 401):
            if math.gcd(u, d) != 1:
                continue
            y, r, lam = coord(dp, d, u)
            assert 0 < y < d and math.gcd(y, d) == 1
            assert uncoord(dp, d, y, r, lam) == u
            cells += 1
        # Deterministic signed 256-bit anchors exercise negative floor/sign.
        state = 0x9E3779B97F4A7C15 ^ d
        for j in range(40):
            state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 256)
            u = (1 << 255) | state | 1
            if j & 1:
                u = -u
            while math.gcd(u, d) != 1:
                u += 2 if u > 0 else -2
            y, r, lam = coord(dp, d, u)
            assert uncoord(dp, d, y, r, lam) == u
            assert (1 if u > 0 else -1) == (1 if uncoord(dp, d, y, r, lam) > 0 else -1)
            assert v2(u) == 0
            cells += 1

    # Surjectivity is algebraic, but exhaust a finite codomain box as a trap.
    box = 0
    dp, d = COND[2], COND[3]
    for y in range(1, d):
        if math.gcd(y, d) != 1 or y > 30:
            continue
        for r in range(dp):
            for lam in range(-3, 4):
                u = uncoord(dp, d, y, r, lam)
                assert math.gcd(u, d) == 1 and coord(dp, d, u) == (y, r, lam)
                box += 1
    return {"roundtrip_cells": cells, "inverse_box_cells": box}


def factor_trial(n: int) -> dict[int, int]:
    """Exact trial factorization, sufficient for the recorded order values."""
    out: dict[int, int] = {}
    for p in (2, 3, 5):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    f, step = 7, (4, 2, 4, 2, 4, 6, 2, 6)
    i = 0
    while f * f <= n:
        while n % f == 0:
            out[f] = out.get(f, 0) + 1
            n //= f
        f += step[i]
        i = (i + 1) % len(step)
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def order_certificate(d: int, order: int) -> dict[str, object]:
    factors = factor_trial(order)
    assert math.prod(p ** e for p, e in factors.items()) == order
    assert pow(2, order, d) == 1
    maximal = {p: pow(2, order // p, d) for p in factors}
    assert all(v != 1 for v in maximal.values())
    return {"D": d, "order": order, "factorization": factors,
            "proper_divisor_residues_nonunit": maximal}


def collision_witness() -> dict[str, object]:
    dp, d, dn = COND[1], COND[2], COND[3]
    rows = []
    for sigma in (1, -1):
        us = [sigma, sigma * 27]
        src = [coord(dp, d, u) for u in us]
        dst = [coord(d, dn, u) for u in us]
        assert src[0][0] == src[1][0] and src[0][2] == src[1][2] == 0
        assert dst[0][0] != dst[1][0] and dst[0][2] == dst[1][2] == 0
        rows.append({"sigma": sigma, "source": src, "target": dst})
    assert [r["source"][0][0] for r in rows] == [8, 5]
    assert [[x[0] for x in r["target"]] for r in rows] == [[2201, 2203], [4952, 4950]]
    cert13 = order_certificate(13, 12)
    cert7153 = order_certificate(7153, 1705)
    assert pow(2, 431, 7153) == 27
    assert all(pow(2, m, 7153) != 27 for m in range(431))
    return {"rows": rows, "pow_2_431_mod_7153": 27,
            "orders": [cert13, cert7153], "relative_offsets": [0, 431]}


def label_collisions() -> list[dict[str, object]]:
    report = []
    for k in range(2, 8):
        dp, d, dn = COND[k - 1], COND[k], COND[k + 1]
        labels = [(q, b, q * pow(3, b)) for q in q_set(k) if math.gcd(q, d) == 1
                  for b in range(SPINE[k][1])]
        assert len(labels) == EXPECTED_LABELS[k]
        buckets: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
        for row in labels:
            buckets[row[2] % d].append(row)
        congruent = []
        obstructions = []
        for bucket in buckets.values():
            for i in range(len(bucket)):
                for j in range(i + 1, len(bucket)):
                    q1, b1, w1 = bucket[i]
                    q2, b2, w2 = bucket[j]
                    if w1 == w2:
                        continue
                    congruent.append(((q1, b1), (q2, b2)))
                    delta, t = abs(w1 - w2), 0
                    while (delta << t) < d * dp:
                        for sigma in (1, -1):
                            u1, u2 = sigma * (w1 << t), sigma * (w2 << t)
                            c1, c2 = coord(dp, d, u1), coord(dp, d, u2)
                            if (c1[0], c1[2]) != (c2[0], c2[2]):
                                continue
                            if math.gcd(u1, dn) != 1 or math.gcd(u2, dn) != 1:
                                continue
                            z1, z2 = coord(d, dn, u1), coord(d, dn, u2)
                            if (z1[0], z1[2]) != (z2[0], z2[2]):
                                obstructions.append({"labels": [(q1, b1), (q2, b2)],
                                                     "sigma": sigma, "t": t,
                                                     "source": [c1[0], c1[2]],
                                                     "targets": [z1[0], z2[0]],
                                                     "bound": [1 << t, d * dp // delta]})
                        t += 1
        assert len(congruent) == EXPECTED_CONGRUENT[k]
        assert len(obstructions) == EXPECTED_COLLISIONS[k]
        report.append({"rung": SPINE[k], "labels": len(labels),
                       "congruent_w_pairs": len(congruent), "collisions": obstructions})
    return report


def canonical_census() -> list[dict[str, object]]:
    cap = 1 << 40
    out = []
    for k in range(2, 8):
        dp, d, dn = COND[k - 1], COND[k], COND[k + 1]
        if k >= 5:
            assert d > cap
            out.append({"rung": SPINE[k], "vacuous": True, "D_gt_cap": True})
            continue
        buckets: dict[tuple[int, int, int], set[int]] = defaultdict(set)
        for q in q_set(k):
            if math.gcd(q, d) != 1:
                continue
            for beta in range(SPINE[k][1]):
                w = q * pow(3, beta)
                for t in range(41):
                    u = w << t
                    if u >= cap:
                        break
                    for sigma in (1, -1):
                        su = sigma * u
                        y, _, lam = coord(dp, d, su)
                        buckets[(y, lam, sigma)].add(su)
        obstructions = []
        for key, uset in buckets.items():
            if len(uset) < 2:
                continue
            targets = {u: coord(d, dn, u)[0] for u in uset if math.gcd(u, dn) == 1}
            if len(set(targets.values())) > 1:
                obstructions.append({"record": key, "anchors": sorted(uset)[:3],
                                     "targets": sorted(set(targets.values()))[:3]})
        assert len(obstructions) == EXPECTED_CANONICAL[k]
        out.append({"rung": SPINE[k], "cap_bits": 40,
                    "obstruction_count": len(obstructions), "witnesses": obstructions[:2]})

    # Named depth witness, derived directly from the two carriage equations.
    u1, u2 = -pow(3, 5) * 139, -(1 << 11) * 13
    c1, c2 = coord(COND[2], COND[3], u1), coord(COND[2], COND[3], u2)
    t1, t2 = coord(COND[3], COND[4], u1), coord(COND[3], COND[4], u2)
    assert (c1[0], c1[2]) == (c2[0], c2[2]) == (5105, 1)
    assert [t1[0], t2[0]] == [4740381, 4740382]
    out.append({"named_depth_witness": {"anchors": [u1, u2], "source": [5105, 1, -1],
                                         "targets": [t1[0], t2[0]]}})
    return out


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def budget_reach() -> dict[str, object]:
    k = 3
    dp, d, period = COND[k - 1], COND[k], ORD2[k]
    inv = pow(dp, -1, d)
    subgroup = {pow(2, m, d) for m in range(period)}
    assert len(subgroup) == period
    labels = []
    for q in q_set(k):
        for beta in range(SPINE[k][1]):
            for sigma in (1, -1):
                w = sigma * q * pow(3, beta)
                if math.gcd(w, d) == 1 and w % d in subgroup:
                    labels.append(w)
    assert len(labels) == 36

    budgets = sorted(EXPECTED_REACH)
    reached = {b: set() for b in budgets}
    best: dict[int, int] = {}
    for w in labels:
        two = 1
        for m in range(period):
            u = w * two
            y = u * inv % d
            lam = (dp * y - u) // (d * dp)
            al = abs(lam)
            best[y] = min(best.get(y, al), al)
            for b in budgets:
                if al <= b:
                    reached[b].add(y)
            two <<= 1
    assert len(best) == period
    counts = {b: len(reached[b]) for b in budgets}
    assert counts == EXPECTED_REACH

    rho = ceil_log2(d * dp)
    anchors = {w * inv % d for w in labels}
    forward = {y * pow(2, e, d) % d for y in anchors for e in range(rho + 1)}
    cyclic = {y * pow(2, e % period, d) % d for y in anchors
              for e in range(-rho, rho + 1)}
    assert len(forward) == 549 and len(cyclic) == 957
    vals = sorted(best.values())
    assert vals[len(vals) // 2].bit_length() == 28 and max(vals).bit_length() == 78
    witness = {}
    for val, recorded_offset in ZONE_II.items():
        assert val in best
        witness[val] = {"recorded_offset": recorded_offset, "minimal_lambda": best[val],
                        "bits": best[val].bit_length()}
    assert [witness[v]["bits"] for v in sorted(witness)] == [21, 29, 53, 22]

    scaling = []
    orders = []
    for j in range(3, 8):
        dk, dpk = COND[j], COND[j - 1]
        lam = 2 * len([q for q in q_set(j) if math.gcd(q, dk) == 1]) * SPINE[j][1]
        rr = ceil_log2(dk * dpk)
        p = ORD2[j]
        bound0 = lam * (rr + 1)
        if j > 3:
            assert bound0 < p
        orders.append(order_certificate(dk, p))
        scaling.append({"rung": SPINE[j], "Lambda_bound": lam, "rho": rr,
                        "P": p, "B0_bound": bound0,
                        "constant_fraction_exponent_numerator": p - lam * rr,
                        "constant_fraction_exponent_denominator": lam})
    return {"labels": len(labels), "period": period, "rho": rho,
            "reach_counts": counts, "zone_I": len(cyclic), "forward_collar": len(forward),
            "median_bits": vals[len(vals) // 2].bit_length(), "max_bits": max(vals).bit_length(),
            "zone_II_witnesses": witness, "scaling": scaling, "order_certificates": orders}


def main() -> int:
    ns = args()
    coordinate = three_field()
    witness = collision_witness()
    collisions = label_collisions()
    canonical = canonical_census()
    reach = budget_reach()
    result = {
        "subject_date": SUBJECT_DATE, "arithmetic": "exact Python integers; no float",
        "method": "CRT/modular-inverse equations, label residue sets, no dlog table",
        "three_field": coordinate, "base_collision": witness,
        "label_collision_census": collisions, "canonical_offset_census": canonical,
        "budget_reach": reach, "status": "PASS",
        "failing_inputs": {
            "bijection": "change Euclidean r to a signed remainder or perturb the inverse formula",
            "collision": "change 27 to a noncongruent label or require equal target y",
            "decidability": "include t after 2^t|dw| >= D Dp",
            "canonical": "remove either named depth anchor",
            "reach": "change any budget, collar direction, or recorded order",
        },
    }
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("L568 INDEPENDENT HARNESS: PASS")
    print(f"three-field round trips: {coordinate}")
    print("label collision rows: " + str([(r['rung'], r['labels'], r['congruent_w_pairs'],
                                                len(r['collisions'])) for r in collisions]))
    print("canonical counts: " + str([(r.get('rung'), r.get('obstruction_count', 'VACUOUS'))
                                      for r in canonical if 'rung' in r]))
    print(f"reach B=0: {reach['reach_counts'][0]}/{reach['period']}; "
          f"Zone I={reach['zone_I']}; collar={reach['forward_collar']}")
    print(f"artifact: {ns.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
