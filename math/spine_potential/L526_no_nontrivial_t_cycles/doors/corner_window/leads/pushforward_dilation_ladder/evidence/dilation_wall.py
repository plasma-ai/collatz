#!/usr/bin/env python3
"""Exact evidence for the 113.1 dilation-wrap attack.

This is a standard-library-only, exact-integer engine.  It verifies:

* the corrected adjacent-unit ladder and cyclic monodromy;
* Fourier factorization without floating point, by equality of the underlying
  residue distributions;
* pivot/dilation covariance of the *complete* oriented integrand;
* the corner canonical profile's exact factor-mismatch obstruction;
* all 15 reachable analogue cells through A <= 24 and both inhabited twins;
* four verdict-flipping controls, each using the same count/covariance path as
  the unperturbed instance.

The optional output directory defaults beside this file.  The program writes a
compact report.json and exits nonzero on any failed check.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path


A_CORNER = 325_919_355_854_421_968_365
K_CORNER = 205_632_218_873_398_596_256
M_CORNER = 92

FAILURES: list[str] = []
REPORT: dict[str, object] = {}


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAILURES.append(label)
    suffix = f" :: {detail}" if detail else ""
    print(f"[{'PASS' if ok else 'FAIL'}] {label}{suffix}")


def carry_from_positions(positions: tuple[int, ...]) -> int:
    k = len(positions)
    return sum(3 ** (k - 1 - j) * 2 ** q for j, q in enumerate(positions))


@lru_cache(maxsize=None)
def carries(a: int, k: int) -> tuple[int, ...]:
    if not (0 <= k <= a):
        return ()
    return tuple(carry_from_positions(q) for q in combinations(range(a), k))


def balanced_blocks(a: int, k: int, m: int) -> list[tuple[int, int]]:
    """The corpus convention: quotient blocks, remainders placed first."""
    qa, ra = divmod(a, m)
    qk, rk = divmod(k, m)
    return [(qa + (i < ra), qk + (i < rk)) for i in range(m)]


def block_exponents(blocks: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Exponent pairs (p,q) for u_i = 2^p 3^q."""
    total_k = sum(k for _, k in blocks)
    alpha = kappa = 0
    out = []
    for a, k in blocks:
        out.append((alpha, total_k - kappa - k))
        alpha += a
        kappa += k
    return out


def block_units(blocks: list[tuple[int, int]], modulus: int) -> list[int]:
    assert modulus > 1
    return [pow(2, p, modulus) * pow(3, q, modulus) % modulus
            for p, q in block_exponents(blocks)]


def residue_distribution(blocks: list[tuple[int, int]], coefficients: list[int],
                         modulus: int) -> Counter[int]:
    assert len(blocks) == len(coefficients)
    out: Counter[int] = Counter()
    value_lists = [carries(a, k) for a, k in blocks]
    for values in product(*value_lists):
        out[sum(coef * value for coef, value in zip(coefficients, values)) % modulus] += 1
    return out


def scaled_counter(counter: Counter[int], scale: int, modulus: int) -> Counter[int]:
    return Counter({(scale * value) % modulus: count for value, count in counter.items()})


def profile_check(a: int, k: int, m: int, tag: str) -> dict[str, object]:
    """Verify F1 and complete-integrand F2 for one fixed block profile."""
    modulus = abs(2 ** a - 3 ** k)
    blocks = balanced_blocks(a, k, m)
    assert sum(x for x, _ in blocks) == a and sum(y for _, y in blocks) == k
    exponent_pairs = block_exponents(blocks)

    # The N=1 true-cycle cell has the one-element Fourier group.  Its symbolic
    # exponent checks still run; modular inverses are intentionally not faked.
    symbolic_ratios = [
        (blocks[i][0], -blocks[(i + 1) % m][1]) for i in range(m)
    ]
    symbolic_sum = (sum(p for p, _ in symbolic_ratios),
                    sum(q for _, q in symbolic_ratios))
    symbolic_ok = symbolic_sum == (a, -k)

    if modulus == 1:
        tuple_count = math.prod(len(carries(x, y)) for x, y in blocks)
        return {
            "tag": tag, "cell": [a, k], "modulus": modulus,
            "blocks": blocks, "symbolic_monodromy": symbolic_ok,
            "tuple_count": tuple_count, "pivot_covariance": True,
            "factorization": True, "modular_ladder": True,
        }

    units = block_units(blocks, modulus)
    ratios = [
        pow(2, blocks[i][0], modulus)
        * pow(pow(3, blocks[(i + 1) % m][1], modulus), -1, modulus)
        % modulus
        for i in range(m)
    ]
    ladder_ok = all(units[(i + 1) % m] == ratios[i] * units[i] % modulus
                    for i in range(m))
    monodromy_ok = math.prod(ratios) % modulus == 1

    # F(xi)=prod_i f_i(u_i xi) is checked exactly at every character at once:
    # its coefficient distribution is the convolution of the scaled block
    # carries.  Independently concatenate the local exponent subsets and compare
    # with the direct full-word carry, so this is not merely a product rebuilt
    # from the same side of the identity.
    direct = residue_distribution(blocks, units, modulus)
    word_dist: Counter[int] = Counter()
    concat_ok = True
    position_lists = [tuple(combinations(range(x), y)) for x, y in blocks]
    offsets = []
    running = 0
    for x, _ in blocks:
        offsets.append(running)
        running += x
    for local_rows in product(*position_lists):
        global_positions = tuple(offset + q for offset, row in zip(offsets, local_rows)
                                 for q in row)
        word_carry = carry_from_positions(global_positions)
        local_carries = [carry_from_positions(row) for row in local_rows]
        closure_value = sum(u * value for u, value in zip(units, local_carries)) % modulus
        concat_ok &= closure_value == word_carry % modulus
        word_dist[word_carry % modulus] += 1
    factorization_ok = (direct == word_dist and concat_ok
                        and sum(direct.values()) == math.prod(
                            math.comb(x, y) for x, y in blocks
                        ))

    # At pivot j, Y_j=-u_j^{-1}L.  Hence G_j(xi)=F(-u_j^{-1}xi).
    # All pivot distributions are scaled copies of the last-pivot distribution.
    pivot = m - 1
    pivot_scale = (-pow(units[pivot], -1, modulus)) % modulus
    base = scaled_counter(direct, pivot_scale, modulus)
    covariance_ok = True
    for j in range(m):
        scale_j = (-pow(units[j], -1, modulus)) % modulus
        observed = scaled_counter(direct, scale_j, modulus)
        mu = units[pivot] * pow(units[j], -1, modulus) % modulus
        expected = scaled_counter(base, mu, modulus)
        covariance_ok &= observed == expected

    # A concrete reduced factor-permutation cocycle.  The equality is tested
    # as a multiset identity; a dropped boundary factor must be detected.
    source_coeffs = [(-pow(units[pivot], -1, modulus) * units[i]) % modulus
                     for i in range(m - 1)]
    if len(source_coeffs) >= 2:
        dilation = source_coeffs[1] * pow(source_coeffs[0], -1, modulus) % modulus
    else:
        dilation = 1
    old = Counter((blocks[i], source_coeffs[i]) for i in range(m - 1))
    new = Counter((blocks[i], dilation * source_coeffs[i] % modulus)
                  for i in range(m - 1))
    common = old & new
    old_only, new_only = old - common, new - common
    cocycle_ok = new + old_only == old + new_only
    mutation_detected = False
    if old_only:
        corrupted = old_only.copy()
        key = next(iter(corrupted))
        corrupted[key] -= 1
        if corrupted[key] == 0:
            del corrupted[key]
        mutation_detected = new + corrupted != old + new_only

    return {
        "tag": tag, "cell": [a, k], "modulus": modulus, "blocks": blocks,
        "symbolic_monodromy": symbolic_ok, "modular_ladder": ladder_ok,
        "modular_monodromy": monodromy_ok,
        "factorization": factorization_ok,
        "direct_concatenation": concat_ok,
        "pivot_covariance": covariance_ok,
        "tuple_count": sum(direct.values()),
        "support": len(direct),
        "cocycle_boundary_each_side": sum(old_only.values()),
        "cocycle_identity": cocycle_ok,
        "dropped_boundary_detected": mutation_detected,
    }


def reachable_cells(max_a: int = 24) -> list[tuple[int, int]]:
    out = []
    for a in range(1, max_a + 1):
        for k in range(1, a):
            delta = 2 ** a - 3 ** k
            if delta > 0 and 3 ** k // delta >= 1:
                out.append((a, k))
    return out


def shortcut_cycles(a: int, k: int) -> list[int]:
    delta = 2 ** a - 3 ** k
    assert delta > 0
    out = []
    for x in range(1, 3 ** k // delta + 1, 2):
        current = x
        odd_count = 0
        for _ in range(a):
            if current & 1:
                odd_count += 1
                current = (3 * current + 1) // 2
            else:
                current //= 2
        if current == x and odd_count == k:
            out.append(x)
    return out


def full_phase_distribution(a: int, k: int) -> Counter[int]:
    modulus = abs(2 ** a - 3 ** k)
    if modulus == 1:
        return Counter({0: math.comb(a, k)})
    return Counter(value % modulus for value in carries(a, k))


def closure_count(blocks: list[tuple[int, int]], value_sets: list[tuple[int, ...]],
                  modulus: int) -> int:
    units = block_units(blocks, modulus)
    return sum(sum(u * x for u, x in zip(units, values)) % modulus == 0
               for values in product(*value_sets))


def arbitrary_covariance(blocks: list[tuple[int, int]],
                         value_sets: list[tuple[int, ...]], modulus: int) -> bool:
    """Same pivot-covariance path, but with arbitrary (non-carry) sets."""
    units = block_units(blocks, modulus)
    direct: Counter[int] = Counter()
    for values in product(*value_sets):
        direct[sum(u * x for u, x in zip(units, values)) % modulus] += 1
    pivot = len(blocks) - 1
    base = scaled_counter(direct, -pow(units[pivot], -1, modulus) % modulus, modulus)
    for j in range(len(blocks)):
        observed = scaled_counter(direct, -pow(units[j], -1, modulus) % modulus,
                                  modulus)
        mu = units[pivot] * pow(units[j], -1, modulus) % modulus
        if observed != scaled_counter(base, mu, modulus):
            return False
    return True


def corner_formal_certificate() -> dict[str, object]:
    """No gigantic modulus is constructed: work in Z^2/<(A,-K)> exactly."""
    a, ra = divmod(A_CORNER, M_CORNER)
    k, rk = divmod(K_CORNER, M_CORNER)
    blocks = balanced_blocks(A_CORNER, K_CORNER, M_CORNER)
    exponents = block_exponents(blocks)
    pivot_exp = exponents[-1]

    # Since gcd(A,K)=1, d(p,q)=Kp+Aq identifies the formal S-unit quotient
    # Z^2/<(A,-K)> with Z.  The common minus sign in all pivot coefficients is
    # irrelevant to multiplicative 2-3 dilations.
    def d(pair: tuple[int, int]) -> int:
        p, q = pair
        return K_CORNER * p + A_CORNER * q

    source: dict[tuple[int, int], list[int]] = defaultdict(list)
    source_pairs: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for i in range(M_CORNER - 1):
        relative = (exponents[i][0] - pivot_exp[0],
                    exponents[i][1] - pivot_exp[1])
        source[blocks[i]].append(d(relative))
        source_pairs[blocks[i]].append(relative)

    ratio_pairs = [(blocks[i][0], -blocks[(i + 1) % M_CORNER][1])
                   for i in range(M_CORNER)]
    ratio_d = [d(x) for x in ratio_pairs]
    correct_adjacency = all(
        d((exponents[(i + 1) % M_CORNER][0] - exponents[i][0],
           exponents[(i + 1) % M_CORNER][1] - exponents[i][1])) == ratio_d[i]
        for i in range(M_CORNER - 1)
    )
    # The wrap is equality in the quotient, not equality of the chosen lifts.
    wrap_lift = (exponents[0][0] - exponents[-1][0],
                 exponents[0][1] - exponents[-1][1])
    correct_adjacency &= d(wrap_lift) == ratio_d[-1]
    monodromy = (sum(p for p, _ in ratio_pairs), sum(q for _, q in ratio_pairs))
    monodromy_ok = monodromy == (A_CORNER, -K_CORNER) and d(monodromy) == 0

    # The plan-sketch index K_i is wrong exactly at the two K-boundaries.
    wrong_ratio_pairs = [(blocks[i][0], -blocks[i][1])
                         for i in range(M_CORNER)]
    wrong_rows = [i for i in range(M_CORNER)
                  if d(wrong_ratio_pairs[i]) != ratio_d[i]]

    # Exhaust the complete autocorrelation support.  For any nonzero formal
    # dilation delta, overlap can occur only when delta is a difference inside
    # one of the three type-labelled frequency sets.  Enumerating exactly those
    # candidates is therefore complete.
    candidate_deltas = {0}
    delta_lifts: dict[int, tuple[int, int]] = {0: (0, 0)}
    for kind, values in source.items():
        pairs = source_pairs[kind]
        for ix, x in enumerate(values):
            for iy, y in enumerate(values):
                delta = y - x
                candidate_deltas.add(delta)
                delta_lifts.setdefault(
                    delta,
                    (pairs[iy][0] - pairs[ix][0], pairs[iy][1] - pairs[ix][1]),
                )
    correlations: dict[int, int] = {}
    for delta in candidate_deltas:
        if delta == 0:
            continue
        overlap = 0
        for values in source.values():
            old = Counter(values)
            shifted = Counter(x + delta for x in values)
            overlap += sum((old & shifted).values())
        correlations[delta] = overlap
    best_overlap = max(correlations.values())
    best_deltas = sorted(delta for delta, overlap in correlations.items()
                         if overlap == best_overlap)
    source_size = sum(map(len, source.values()))

    # Formal equality in Z^2/<(A,-K)> could in principle miss an additional
    # congruence modulo Delta.  Close that loophole for every candidate overlap.
    # Reduce an error pair by the cell relation to |p| <= A/2.  Every nonzero
    # error has p and q of opposite signs (or one zero) and both 2^|p| and
    # 3^|q| are < 2^(A-74) < Delta; the latter uses 3^200 < 2^317.
    accidental_rows = 0
    accidental_bound_ok = True
    max_abs_p = max_scaled_q = 0
    for delta, lift in delta_lifts.items():
        if delta == 0:
            continue
        for kind, pairs in source_pairs.items():
            for x in pairs:
                for y in pairs:
                    p = x[0] + lift[0] - y[0]
                    q = x[1] + lift[1] - y[1]
                    n0 = p // A_CORNER
                    options = [(p - n * A_CORNER, q + n * K_CORNER)
                               for n in (n0, n0 + 1)]
                    p, q = min(options, key=lambda row: abs(row[0]))
                    if p == 0 and q == 0:
                        continue
                    accidental_rows += 1
                    max_abs_p = max(max_abs_p, abs(p))
                    max_scaled_q = max(max_scaled_q, 317 * abs(q))
                    accidental_bound_ok &= (
                        p * q <= 0
                        and abs(p) < A_CORNER - 74
                        and 317 * abs(q) < 200 * (A_CORNER - 74)
                    )

    # The best reduced cocycle, plus a verdict-flipping dropped-factor control.
    delta = best_deltas[0]
    old = Counter((kind, value) for kind, values in source.items() for value in values)
    new = Counter((kind, value + delta) for kind, values in source.items()
                  for value in values)
    common = old & new
    old_only, new_only = old - common, new - common
    exact_cocycle = new + old_only == old + new_only
    corrupted = old_only.copy()
    corrupt_key = next(iter(corrupted))
    corrupted[corrupt_key] -= 1
    if corrupted[corrupt_key] == 0:
        del corrupted[corrupt_key]
    dropped_detected = new + corrupted != old + new_only

    type_rows = []
    for kind, values in sorted(source.items()):
        steps = sorted(set(y - x for x, y in zip(values, values[1:])))
        type_rows.append({"cell": list(kind), "count": len(values),
                          "first": values[0], "last": values[-1],
                          "steps": steps})

    return {
        "quotients": [a, k], "remainders": [ra, rk],
        "gcd_A_K": math.gcd(A_CORNER, K_CORNER),
        "pivot": list(blocks[-1]),
        "block_type_counts": {str(kind): len(values) for kind, values in source.items()},
        "type_rows": type_rows,
        "correct_adjacency": correct_adjacency,
        "monodromy": list(monodromy), "monodromy_ok": monodromy_ok,
        "wrong_K_i_rows": wrong_rows,
        "candidate_nonzero_dilations": len(correlations),
        "best_overlap": best_overlap, "best_deltas": best_deltas,
        "source_factors": source_size,
        "minimum_unmatched_each_side": source_size - best_overlap,
        "accidental_congruence_rows_excluded": accidental_rows,
        "accidental_congruence_bound_ok": accidental_bound_ok,
        "max_abs_p_after_cell_reduction": max_abs_p,
        "max_317_abs_q_after_cell_reduction": max_scaled_q,
        "reduced_cocycle_exact": exact_cocycle,
        "dropped_boundary_detected": dropped_detected,
        "ratio_d_counts": {str(key): value for key, value in Counter(ratio_d).items()},
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().with_name("evidence_out"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print("=== 113.1 corrected ladder / bare-cocycle wall evidence ===")

    corner = corner_formal_certificate()
    REPORT["corner_formal"] = corner
    check("F1 corner canonical quotient/remainder data and pivot",
          corner["quotients"] == [3_542_601_694_069_804_003,
                                   2_235_132_813_841_289_089]
          and corner["remainders"] == [89, 68]
          and corner["pivot"] == corner["quotients"],
          f"q={corner['quotients']} r={corner['remainders']} pivot={corner['pivot']}")
    check("F1 gcd(A,K)=1, so d(p,q)=Kp+Aq is the exact formal ladder coordinate",
          corner["gcd_A_K"] == 1, f"gcd={corner['gcd_A_K']}")
    check("F1 corrected adjacent ratios and full cyclic monodromy are exact",
          bool(corner["correct_adjacency"] and corner["monodromy_ok"]),
          f"sum={corner['monodromy']}")
    check("CONTROL wrong K_i indexing FIRES at exactly the two K-profile boundaries",
          corner["wrong_K_i_rows"] == [67, 91],
          f"zero-based rows={corner['wrong_K_i_rows']}")
    check("F2 exhaustive corner autocorrelation: every nonidentity dilation leaves "
          "at least 24/91 source factors unmatched on EACH side",
          corner["best_overlap"] == 67
          and corner["minimum_unmatched_each_side"] == 24
          and corner["candidate_nonzero_dilations"] == 176
          and corner["accidental_congruence_bound_ok"]
          and 3 ** 200 < 2 ** 317,
          f"max overlap={corner['best_overlap']}; unmatched="
          f"{corner['minimum_unmatched_each_side']}; candidates="
          f"{corner['candidate_nonzero_dilations']}; extra-congruence rows excluded="
          f"{corner['accidental_congruence_rows_excluded']}; max |p|="
          f"{corner['max_abs_p_after_cell_reduction']}; max 317|q|="
          f"{corner['max_317_abs_q_after_cell_reduction']}")
    check("F2 reduced best-dilation cocycle is exact as a factor multiset identity",
          bool(corner["reduced_cocycle_exact"]))
    check("CONTROL dropped boundary factor FIRES through the same multiset detector",
          bool(corner["dropped_boundary_detected"]))

    print("\n--- corner-format toy moduli ---")
    toys = []
    for a, k, expected in [(7, 3, 101), (9, 4, 431), (11, 4, 1967)]:
        row = profile_check(a, k, 3, f"toy_{a}_{k}")
        toys.append(row)
        ok = (row["modulus"] == expected and row["symbolic_monodromy"]
              and row["modular_ladder"] and row["modular_monodromy"]
              and row["factorization"] and row["pivot_covariance"]
              and row["cocycle_identity"] and row["dropped_boundary_detected"])
        check(f"F1/F2 exact group-algebra and pivot covariance at modulus {expected}",
              bool(ok), f"cell=({a},{k}) blocks={row['blocks']} tuples={row['tuple_count']}")
    REPORT["toys"] = toys

    print("\n--- 15 reachable analogue cells, A <= 24 ---")
    analogue_rows = []
    hit_cells = []
    for a, k in reachable_cells(24):
        dist = full_phase_distribution(a, k)
        zero_count = dist[0]
        cycles = shortcut_cycles(a, k)
        if zero_count:
            hit_cells.append([a, k])
        m = min(3, a)
        profile = profile_check(a, k, m, f"analogue_{a}_{k}")
        profile_ok = (profile["symbolic_monodromy"] and profile["factorization"]
                      and profile["pivot_covariance"] and profile["modular_ladder"])
        if profile["modulus"] > 1:
            profile_ok &= profile["modular_monodromy"] and profile["cocycle_identity"]
        row = {"cell": [a, k], "modulus": abs(2 ** a - 3 ** k),
               "zero_count": zero_count, "cycle_minima": cycles,
               "profile_ok": bool(profile_ok), "profile": profile}
        analogue_rows.append(row)
        check(f"analogue ({a},{k}): oriented demand + F1/F2",
              bool(profile_ok and ((zero_count > 0) == bool(cycles))),
              f"N(0)={zero_count} cycles={cycles} profile_tuples={profile['tuple_count']}")
    REPORT["analogues"] = analogue_rows
    check("analogue battery has exactly 15 cells and discriminates 13 empty from "
          "the true-cycle cells (2,1),(4,2)",
          len(analogue_rows) == 15 and hit_cells == [[2, 1], [4, 2]],
          f"cells={len(analogue_rows)} hit_cells={hit_cells}")

    print("\n--- mandatory verdict-flipping controls ---")
    # C1. At a proved hit phase, translation to t=1 removes every hit.
    dist_42 = full_phase_distribution(4, 2)
    c1_silent, c1_fire = dist_42[0] == 2, dist_42[1] == 0
    check("CONTROL C1 translated target DISCRIMINATES on the same phase-count path: "
          "hit at t=0, miss at proved t=1",
          c1_silent and c1_fire, f"N(0)={dist_42[0]} N(1)={dist_42[1]}")

    # C2. Same cardinality target replacement flips a fixed two-block demand.
    blocks = [(2, 1), (3, 2)]
    actual_sets = [carries(*blocks[0]), carries(*blocks[1])]
    blind_sets = [actual_sets[0], (3, 4, 8)]
    actual_n = closure_count(blocks, actual_sets, 5)
    blind_n = closure_count(blocks, blind_sets, 5)
    blind_covariance = arbitrary_covariance(blocks, blind_sets, 5)
    check("CONTROL C2 structure-blind same-size replacement DISCRIMINATES on the "
          "same two-block demand path",
          len(actual_sets[1]) == len(blind_sets[1]) == 3
          and actual_n == 0 and blind_n == 3,
          f"actual N(0)={actual_n}; replacement N(0)={blind_n}")
    check("WALL witness: complete-integrand pivot covariance survives the unrelated "
          "same-size replacement (so covariance itself used no carry content)",
          blind_covariance)

    # C3. The literal empty phase at (5,3) is changed to a planted hit phase.
    dist_53 = full_phase_distribution(5, 3)
    check("CONTROL C3 planted hit DISCRIMINATES through the same phase-count path",
          dist_53[0] == 0 and dist_53[1] == 3,
          f"N(0)={dist_53[0]} N(1)={dist_53[1]}")

    # C4. Inhabited negative-sign twins: the same divisibility demand sees every
    # listed rotation.  A sign-blind emptiness consequence therefore fires here.
    twin_rows = []
    for a, k, expected in [(3, 2, 3), (11, 7, 11)]:
        dist = full_phase_distribution(a, k)
        twin_rows.append({"cell": [a, k], "modulus": abs(2 ** a - 3 ** k),
                          "zero_count": dist[0]})
        check(f"CONTROL C4 inhabited twin (K,A)=({k},{a}) FIRES against emptiness",
              dist[0] == expected,
              f"modulus={abs(2 ** a - 3 ** k)} N(0)={dist[0]}")
    REPORT["twins"] = twin_rows

    controls = {
        "translated_target": c1_silent and c1_fire,
        "structure_blind": actual_n == 0 and blind_n == 3 and blind_covariance,
        "planted_hit": dist_53[0] == 0 and dist_53[1] == 3,
        "twins": all(row["zero_count"] > 0 for row in twin_rows),
        "wrong_index": corner["wrong_K_i_rows"] == [67, 91],
        "dropped_boundary": bool(corner["dropped_boundary_detected"]),
    }
    REPORT["controls"] = controls
    check("all four mandatory controls are discriminating (plus two algebra controls)",
          all(controls.values()), str(controls))

    REPORT["failures"] = FAILURES
    REPORT["status"] = "pass" if not FAILURES else "fail"
    (args.output_dir / "report.json").write_text(json.dumps(REPORT, indent=2) + "\n")
    print(f"\nchecks_failed={len(FAILURES)}")
    print(f"report={args.output_dir / 'report.json'}")
    print(f"status={'pass' if not FAILURES else 'fail'}")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
