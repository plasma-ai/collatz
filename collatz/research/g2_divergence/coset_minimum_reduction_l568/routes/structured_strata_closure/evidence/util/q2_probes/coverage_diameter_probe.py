#!/usr/bin/env python3
"""Exact Q-2 Probe A: anchor coverage and E-9 Cayley diameters.

Finite domain (hard-coded): the three recorded rungs (46,29), (65,41),
and (84,53), whose quotient orders are respectively 48, 112, and 32.
The companion quotient_engine.py is a byte-copy of the repository's
certified quotient/dlog engine.  Every local dlog is pow-verified there.

This driver:
  * reconstructs J=(Z/DZ)^*/<2> as an explicit finite product of cyclic
    coordinate sets;
  * computes every coset's membership in the forward-anchor, inverse
    conductor-anchor, and E-9 word balls;
  * exhaustively BFSes the symmetric E-9 Cayley graph, hence computes its
    exact diameter;
  * performs the pre-registered dlog mutation and (19,12) key-1 controls.

All arithmetic is exact Python integer arithmetic.  There is no random input.
Bound the wall clock on invocation as documented in run.sh.
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter, deque
from functools import lru_cache
from itertools import product
from pathlib import Path

import quotient_engine as qe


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

TARGET_FACTORS = {
    (46, 29): {39409: 1, 44110909: 1},
    (65, 41): {19: 1, 29: 1, 17021: 1, 44835377399: 1},
    (84, 53): {11: 1, 467: 1, 11979433: 1, 657030219467: 1},
}
EXPECTED_INDEX = {(46, 29): 48, (65, 41): 112, (84, 53): 32}


def conductor(pair: tuple[int, int]) -> int:
    a, k = pair
    return abs(2**a - 3**k)


def q_inventory(k: int) -> list[int]:
    """Q_k verbatim from zone_ii_statement, for zero-based spine index k."""
    answer = {1}
    answer.update(conductor(SPINE[i]) for i in range(1, k) if conductor(SPINE[i]) > 1)
    for i in range(1, k + 1):
        a, n = SPINE[i]
        ap, np = SPINE[i - 1]
        e = abs(2 ** (a - ap) - 3 ** (n - np))
        if e > 1:
            answer.add(e)
    return sorted(answer)


def earlier_conductors(k: int) -> list[int]:
    return sorted(
        {conductor(SPINE[i]) for i in range(1, k) if conductor(SPINE[i]) > 1}
    )


def factor_product(fac: dict[int, int]) -> int:
    return math.prod(p**e for p, e in fac.items())


def order_from_factorization(base: int, modulus: int, fac: dict[int, int]) -> int:
    order = factor_product(fac)
    assert pow(base, order, modulus) == 1
    for p in sorted(fac):
        for _ in range(fac[p]):
            if order % p == 0 and pow(base, order // p, modulus) == 1:
                order //= p
            else:
                break
    assert pow(base, order, modulus) == 1
    for p in qe.factorize(order):
        assert pow(base, order // p, modulus) != 1
    return order


def add(x: tuple[int, ...], y: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((a + b) % m for a, b, m in zip(x, y, mods))


def neg(x: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((-a) % m for a, m in zip(x, mods))


def build_quotient(a: int, kappa: int, fac: dict[int, int]):
    d = abs(2**a - 3**kappa)
    assert factor_product(fac) == d
    primes = sorted(fac)
    assert all(e == 1 for e in fac.values())
    assert all(qe.is_prime(p) for p in primes)
    dlogs = {p: qe.PrimeDlog(p) for p in primes}
    moduli = [p - 1 for p in primes]

    @lru_cache(maxsize=None)
    def vec(u: int) -> tuple[int, ...]:
        u %= d
        assert math.gcd(u, d) == 1
        return tuple(dlogs[p].dlog(u % p) for p in primes)

    two_vec = list(vec(2))
    rows = [
        [moduli[i] if i == j else 0 for j in range(len(primes))]
        for i in range(len(primes))
    ]
    rows.append(two_vec)
    diagonal, transform = qe.diagonalize(rows, len(primes))
    live = [j for j, s in enumerate(diagonal) if s > 1]
    coordinate_moduli = tuple(diagonal[j] for j in live)

    def label_vec(v: tuple[int, ...] | list[int]) -> tuple[int, ...]:
        return tuple(
            sum(v[i] * transform[i][j] for i in range(len(primes))) % diagonal[j]
            for j in live
        )

    @lru_cache(maxsize=None)
    def label(u: int) -> tuple[int, ...]:
        return label_vec(vec(u))

    identity = tuple(0 for _ in coordinate_moduli)
    assert label(1) == identity
    assert label(2) == identity
    phi = math.prod(moduli)
    index = math.prod(coordinate_moduli)

    # Independent order/index reconstruction, using the certified p-1
    # factorizations already recovered by each local dlog engine.
    local_orders = [
        order_from_factorization(2, p, dlogs[p].fac) for p in primes
    ]
    order2 = math.lcm(*local_orders)
    assert phi // order2 == index
    assert pow(2, order2, d) == 1
    for q in qe.factorize(order2):
        assert pow(2, order2 // q, d) != 1

    # Pre-registered mutation: one incorrect local dlog coordinate for 2
    # must cease to represent the killed <2> relation.
    mutation = None
    for i, p in enumerate(primes):
        bad = two_vec[:]
        bad[i] = (bad[i] + 1) % moduli[i]
        bad_label = label_vec(bad)
        if bad_label != identity:
            assert pow(dlogs[p].g, bad[i], p) != 2 % p
            mutation = {
                "component_prime": p,
                "true_local_dlog": two_vec[i],
                "mutated_local_dlog": bad[i],
                "true_relation_label": list(identity),
                "mutated_relation_label": list(bad_label),
                "compatibility_failure": True,
            }
            break
    assert mutation is not None

    return {
        "D": d,
        "primes": primes,
        "phi": phi,
        "order2": order2,
        "index": index,
        "coordinate_moduli": coordinate_moduli,
        "identity": identity,
        "label": label,
        "all_cosets": list(product(*(range(m) for m in coordinate_moduli))),
        "mutation": mutation,
    }


def analyze_rung(a: int, kappa: int) -> dict:
    k = SPINE.index((a, kappa))
    group = build_quotient(a, kappa, TARGET_FACTORS[(a, kappa)])
    d = group["D"]
    label = group["label"]
    mods = group["coordinate_moduli"]
    zero = group["identity"]
    all_cosets = group["all_cosets"]
    assert group["index"] == EXPECTED_INDEX[(a, kappa)] == len(all_cosets)
    assert len(set(all_cosets)) == len(all_cosets)
    assert pow(3, kappa, d) == pow(2, a, d)

    qs = q_inventory(k)
    ds = earlier_conductors(k)
    unit_qs = [q for q in qs if math.gcd(q, d) == 1]
    unit_ds = [q for q in ds if math.gcd(q, d) == 1]
    omitted_nonunit_qs = sorted(set(qs) - set(unit_qs))
    omitted_nonunit_ds = sorted(set(ds) - set(unit_ds))

    lm1 = label(d - 1)
    l3 = label(3)
    # gcd(K,|J|)=1 on all three target rungs, hence [3]=0; verify rather
    # than assuming it.
    assert math.gcd(kappa, group["index"]) == 1
    assert l3 == zero

    def signed_chain(base_label: tuple[int, ...]) -> set[tuple[int, ...]]:
        out = set()
        for sign_label in (zero, lm1):
            for gamma in range(kappa):
                out.add(
                    add(add(sign_label, base_label, mods),
                        tuple((gamma * x) % m for x, m in zip(l3, mods)), mods)
                )
        return out

    forward: set[tuple[int, ...]] = set()
    for q in unit_qs:
        forward |= signed_chain(label(q))

    inverse_conductor: set[tuple[int, ...]] = set()
    for q in unit_ds:
        inverse_conductor |= signed_chain(neg(label(q), mods))

    # Sensitivity row for the only ambiguity in the survey wording:
    # D_i^{-1} is the primary family; replacing D_i by every q in Q_k is
    # separately reported, never silently substituted.
    inverse_q: set[tuple[int, ...]] = set()
    for q in unit_qs:
        inverse_q |= signed_chain(neg(label(q), mods))

    named_generators: list[tuple[str, tuple[int, ...]]] = [
        ("-1", lm1),
        ("3", l3),
    ]
    named_generators += [(str(q), label(q)) for q in unit_qs]
    # Deduplicate at the class level, remove identity, then symmetrize.
    class_to_names: dict[tuple[int, ...], list[str]] = {}
    for name, g in named_generators:
        class_to_names.setdefault(g, []).append(name)
    base_classes = {g for g in class_to_names if g != zero}
    symmetric = base_classes | {neg(g, mods) for g in base_classes}
    assert symmetric

    exact_two = {add(x, y, mods) for x in symmetric for y in symmetric}
    ball_two = {zero} | symmetric | exact_two

    distances: dict[tuple[int, ...], int] = {zero: 0}
    words: dict[tuple[int, ...], list[list[int]]] = {zero: []}
    queue: deque[tuple[int, ...]] = deque([zero])
    while queue:
        x = queue.popleft()
        for g in sorted(symmetric):
            y = add(x, g, mods)
            if y not in distances:
                distances[y] = distances[x] + 1
                words[y] = words[x] + [list(g)]
                queue.append(y)

    generated = set(distances)
    diameter = max(distances.values())
    distance_histogram = dict(sorted(Counter(distances.values()).items()))
    max_witness = min(x for x, dist in distances.items() if dist == diameter)
    assert generated == set(all_cosets)
    assert len(ball_two) == sum(v for dist, v in distance_histogram.items() if dist <= 2)

    mask_counts: Counter[str] = Counter()
    coset_rows = []
    for c in sorted(all_cosets):
        flags = {
            "forward_anchor": c in forward,
            "inverse_D_anchor": c in inverse_conductor,
            "inverse_Q_sensitivity": c in inverse_q,
            "E9_exact_length_2": c in exact_two,
            "E9_ball_length_le_2": c in ball_two,
        }
        mask = "|".join(name for name, present in flags.items() if present) or "none"
        mask_counts[mask] += 1
        coset_rows.append(
            {
                "label": list(c),
                **flags,
                "E9_distance": distances[c],
            }
        )

    return {
        "rung": [a, kappa],
        "D": d,
        "factorization": {str(p): e for p, e in TARGET_FACTORS[(a, kappa)].items()},
        "phi": group["phi"],
        "order_D_2": group["order2"],
        "index": group["index"],
        "quotient_coordinate_moduli": list(mods),
        "Q_k": qs,
        "earlier_conductors_D_i": ds,
        "omitted_nonunit_Q": omitted_nonunit_qs,
        "omitted_nonunit_D_i": omitted_nonunit_ds,
        "class_of_3": list(l3),
        "forward_anchor_cosets": len(forward),
        "inverse_D_anchor_cosets": len(inverse_conductor),
        "inverse_Q_sensitivity_cosets": len(inverse_q),
        "E9_distinct_nonidentity_generator_classes": len(base_classes),
        "E9_symmetric_generator_classes": len(symmetric),
        "E9_exact_length_2_cosets": len(exact_two),
        "E9_ball_length_le_2_cosets": len(ball_two),
        "E9_generated_cosets": len(generated),
        "E9_exact_Cayley_diameter": diameter,
        "E9_distance_histogram": {str(k): v for k, v in distance_histogram.items()},
        "E9_max_distance_witness": {
            "label": list(max_witness),
            "certificate_as_class_labels": words[max_witness],
        },
        "generator_label_names": {
            ",".join(map(str, g)): names for g, names in sorted(class_to_names.items())
        },
        "coverage_mask_counts": dict(sorted(mask_counts.items())),
        "mutation_control": group["mutation"],
        "cosets": coset_rows,
    }


def base_key1_control() -> dict:
    """Independent full <2>-table control at the base rung (19,12)."""
    d, order = 7153, 1705
    assert d == 23 * 311
    table: dict[int, int] = {}
    x = 1
    for t in range(order):
        assert x not in table
        table[x] = t
        x = 2 * x % d
    assert x == 1 and len(table) == order
    census = [1, 3, 9, 13, 25, 27, 35, 39, 47, 49, 73, 75, 81, 105]
    missing = [y for y in census if y not in table]
    assert not missing
    # Mutation of one entry is caught by direct exponentiation.
    y = 47
    true = table[y]
    bad = (true + 1) % order
    assert pow(2, true, d) == y and pow(2, bad, d) != y
    return {
        "rung": [19, 12],
        "full_table_size": len(table),
        "known_key_1_census": census,
        "all_14_attributed_to_key_1": True,
        "sample_dlog_pow_check": {"value": y, "true": true, "mutated": bad,
                                  "mutation_rejected": True},
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = [analyze_rung(a, k) for a, k in TARGET_FACTORS]
    result = {
        "status": "PASS",
        "formulation_scope": {
            "rungs": [[46, 29], [65, 41], [84, 53]],
            "inverse_anchor_primary_reading":
                "sigma*3^beta*D_i^{-1}, every earlier conductor D_i>1",
            "inverse_anchor_sensitivity_reading":
                "sigma*3^beta*q^{-1}, every q in Q_k",
            "word_metric":
                "undirected/symmetric Cayley metric on nonidentity E-9 classes",
        },
        "base_key1_control": base_key1_control(),
        "rungs": rows,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("Q-2 PROBE A PASS")
    for row in rows:
        print(
            f"rung {tuple(row['rung'])}: I={row['index']}; "
            f"forward={row['forward_anchor_cosets']}; "
            f"inverse-D={row['inverse_D_anchor_cosets']}; "
            f"E9 ball<=2={row['E9_ball_length_le_2_cosets']}; "
            f"diam={row['E9_exact_Cayley_diameter']}; "
            f"distance_hist={row['E9_distance_histogram']}"
        )
    print("base (19,12) key-1 control: 14/14")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
