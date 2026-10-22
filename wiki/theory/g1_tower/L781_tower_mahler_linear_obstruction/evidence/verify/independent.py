#!/usr/bin/env python3
"""Independent exact reconstruction of L781's finite diagnostics.

Python 3.11+ standard library only; no repository package is imported.
Run with python -I independent.py. Optional --compare-author reads a fresh
author JSON output; it is never required by the independent verification.
All default obligations and negative controls also run under python -O.
Expected runtime: a few minutes or less; peak memory below 1 GiB.
The universal theorem is examined in report.md, not proved by these samples.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from math import gcd, isqrt
from pathlib import Path
import sys
import time

# Editable installations may inject the current checkout despite -I. This
# program is stdlib-only, but also removes that path explicitly.
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != Path.cwd().resolve()]
sys.dont_write_bytecode = True


class Failure(Exception):
    pass


checks = 0
controls: dict[str, object] = {}


def need(condition: bool, label: str) -> None:
    global checks
    checks += 1
    if not condition:
        raise Failure(label)


def equal(actual: object, expected: object, label: str) -> None:
    need(actual == expected, label)


def v2(n: int) -> int:
    if n == 0:
        raise Failure("valuation of zero requested")
    return (abs(n) & -abs(n)).bit_length() - 1


@dataclass
class Block:
    i: int
    anchor: int
    slack: int
    heads: list[int]
    first: int
    last: int
    begin: int
    anchor_start: int
    end: int

    @property
    def windows(self) -> int:
        return self.last - self.first


def construct(count: int, slack_override: int | None = None):
    """Quotient/remainder recurrence: u=5q+3+r -> u'=3q+1+r."""
    runs: list[int] = []
    blocks = []
    total_time = 0
    for i in range(1, count + 1):
        anchor = 2 ** (i + 4)
        slack = 25 * (i + 1) if slack_override is None else slack_override
        u = 3 * anchor
        heads = [u]
        stack = []
        while u > slack:
            q, remainder = divmod(u - 3, 5)
            need(q > 0, "positive construction run")
            stack.insert(0, q)
            u = 3 * q + 1 + remainder
            heads.append(u)
        first = len(runs)
        runs.extend(stack + [anchor])
        end = total_time + sum(stack) + anchor + len(stack) + 1
        blocks.append(Block(i, anchor, slack, heads, first, len(runs) - 1,
                            total_time, end - anchor, end))
        total_time = end
    support = []
    total = 0
    for d in runs:
        total += d
        support.append(total)
    return runs, blocks, support


def inverse_seed(runs: list[int]) -> tuple[int, int]:
    """Reverse whole zero/one-run maps, increasing precision from the end."""
    value = precision = 0
    for d in reversed(runs):
        precision += d + 1
        modulus = 2 ** precision
        value = (2 * ((2 ** d) * (value + 1) *
                      pow(3, -d, modulus) - 1)) % modulus
    return value, precision


def check_run_parities(seed: int, runs: list[int]) -> None:
    """x+1 divisible by 2^d certifies all d odd branches in that run."""
    x = seed
    for j, d in enumerate(runs):
        need(x % 2 == 0, f"preceding zero run {j}")
        x //= 2
        need((x + 1) % (2 ** d) == 0, f"all one parities run {j}")
        x = (3 ** d) * ((x + 1) // (2 ** d)) - 1


def run_carries(runs: list[int], constant: int = 1):
    c = ones = time_position = 0
    rows = []
    for j, d in enumerate(runs):
        start = time_position + 1
        before = c
        c = 3 ** d * c + constant * 2 ** start * (3 ** d - 2 ** d)
        time_position = start + d
        rows.append((j, d, start, time_position, ones, before, c))
        ones += d
    return rows


def telescope_carry(support: list[int], j: int) -> int:
    """Direct homogeneous evaluation of every term, with no Horner recurrence."""
    s = support[j]
    positive = 3 ** s + sum(
        2 ** (h + support[h]) * 3 ** (s - support[h]) for h in range(j)
    )
    return 2 * (positive - 2 ** (j + s))


def first_windows(bits: bytes, length: int) -> dict[int, int]:
    # Reverse enumeration plus overwriting records the first position. It
    # compares literal byte slices, rather than updating a shift register.
    windows = {bits[p:p + length]: p
               for p in range(len(bits) - length, -1, -1)}
    return {int(pattern, 2): p for pattern, p in windows.items()}


def binary_column_rank(bits: bytes, depth: int, width: int) -> int:
    sequences = [(2 ** a, r) for a in range(depth + 1) for r in range(2 ** a)]
    need(all(r + (width - 1) * step < len(bits) for step, r in sequences),
         "kernel common width")
    columns = [
        sum((bits[r + k * step] - 48) << j
            for j, (step, r) in enumerate(sequences))
        for k in range(width)
    ]
    # Column-space elimination, least set bit first.
    basis = {}
    for column in columns:
        while column:
            low = column & -column
            if low in basis:
                column ^= basis[low]
            else:
                basis[low] = column
                break
    return len(basis)


def pd_by_runs(runs: list[int]) -> tuple[set[int], dict[int, int]]:
    starts = []
    cursor = 0
    for d in runs:
        starts.append(cursor + 1)
        cursor += d + 1
    scores = [3 * d - 2 * t for d, t in zip(runs, starts)]
    selected = set()
    depths = {}
    for j, (d, t) in enumerate(zip(runs, starts)):
        later = max(scores[j + 1:], default=None)
        for ell in range(d):
            if later is None or scores[j] - 5 * ell >= later:
                selected.add(t + ell)
                depths[t + ell] = d - ell
    return selected, depths


def group_coefficients(support: list[int], first: int, last: int):
    exponents = [support[first - 1] if first else 0] + support[first:last + 1]
    result = {}
    for exponent in exponents:
        plus = sum(2 ** j for j in range(first, last + 1)
                   if (support[j - 1] if j else 0) == exponent)
        minus = sum(2 ** j for j in range(first, last + 1)
                    if support[j] == exponent)
        result[exponent] = plus - minus
    expected = [2 ** first] + [2 ** j for j in range(first, last)] + [-2 ** last]
    equal(list(result.values()), expected, "signed group boundary/internal coefficients")
    return result


def occupied_rows(support: list[int], cutoff: int) -> list[int]:
    """Union of closed row intervals, independently of matrix entries."""
    intervals = sorted((max(65, 2 ** a * s), min(cutoff, 2 ** a * s + 64))
                       for a in range(5) for s in support
                       if 2 ** a * s <= cutoff and 2 ** a * s + 64 >= 65)
    rows = []
    previous = 64
    for left, right in intervals:
        rows.extend(range(max(left, previous + 1), right + 1))
        previous = max(previous, right)
    return rows


def coefficient_columns(support: list[int], rows: list[int], prime: int):
    lookup = {s: pow(2, j, prime) for j, s in enumerate(support)}
    columns = []
    for a in range(5):
        scale = 2 ** a
        for t in range(65):
            column = []
            for n in rows:
                e = n - t
                column.append(lookup.get(e // scale, 0) if e % scale == 0 else 0)
            columns.append(column)
    return columns


def dense_column_rank(columns: list[list[int]], prime: int) -> tuple[int, int | None]:
    """Dense column elimination, opposite to the author's sparse row route."""
    work = [column.copy() for column in columns]
    if not work:
        return 0, None
    height = len(work[0])
    rank = 0
    determinant = 1
    for coordinate in range(height):
        chosen = next((j for j in range(rank, len(work))
                       if work[j][coordinate] % prime), None)
        if chosen is None:
            continue
        if chosen != rank:
            work[rank], work[chosen] = work[chosen], work[rank]
            determinant = -determinant
        pivot = work[rank][coordinate] % prime
        determinant = determinant * pivot % prime
        inverse = pow(pivot, -1, prime)
        normalized = [(v * inverse) % prime for v in work[rank][coordinate:]]
        for j in range(rank + 1, len(work)):
            factor = work[j][coordinate] % prime
            if factor:
                work[j][coordinate:] = [
                    (v - factor * u) % prime
                    for v, u in zip(work[j][coordinate:], normalized)
                ]
        rank += 1
        if rank == len(work):
            break
    if height != len(work):
        return rank, None
    return rank, determinant % prime if rank == len(work) else 0


def prime_check(n: int) -> None:
    need(n >= 2, "prime lower endpoint")
    composite = bytearray(isqrt(n) + 1)
    for d in range(2, len(composite)):
        if not composite[d]:
            need(n == d or n % d != 0, "prime divisor found")
            for multiple in range(d * d, len(composite), d):
                composite[multiple] = 1


def check_mutation(seed: int, mutant: int) -> int:
    changed = seed ^ mutant
    need(changed != 0 and v2(changed) == 17, "mutation first changed bit")
    need(changed != 2 ** 17, "mutation changes higher bits")
    return changed


def check_head_bound(old: int, new: int) -> None:
    need(5 * new >= 3 * old - 4, "symbolic head lower bound")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness", type=Path,
                        default=Path(__file__).parent.parent / "assets/verification_2026_10_20/assets/review/assets/subject/evidence/assets/witnesses.json")
    parser.add_argument("--compare-author", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    witness = json.loads(args.witness.read_text())
    runs, blocks, support = construct(11)
    equal((len(runs), blocks[-1].end), (80, 162988), "literal domain")
    seed, precision = inverse_seed(runs)
    equal(precision, blocks[-1].end, "reverse precision")
    equal(seed, int(witness["seed_hex"], 16), "retained full seed")
    equal((witness["word_blocks"], witness["word_length"]), (11, precision),
          "retained seed domain")
    check_run_parities(seed, runs)
    controls["seed-bit"] = lambda: check_run_parities(seed ^ 2 ** 17, runs)
    beta = []
    for block in blocks:
        s, n = inverse_seed(runs[:block.last + 1])
        equal(n, block.end, "block reverse precision")
        equal(s, seed % (2 ** n), "compatible block residue")
        beta.append([n, s.bit_length() - 1])
    expected_beta = [[64, 63], [190, 189], [470, 464], [1061, 1058],
                     [2282, 2281], [4772, 4771], [9807, 9806],
                     [19945, 19943], [40302, 40300]]
    equal(beta[:9], expected_beta, "nine beta values")
    controls["beta"] = lambda: equal(beta[2][1] + 1, expected_beta[2][1], "false beta")

    carry_rows = run_carries(runs)
    # One additional zero and one give enough precision for the final two
    # recorded error orders, without constructing the twelfth full word block.
    longer_seed, longer_precision = inverse_seed(runs + [1])
    equal(longer_precision, precision + 2, "two extra parity letters")
    equal(longer_seed % (2 ** precision), seed, "longer prefix compatibility")
    qualities = []
    for j, d, t, n, old_ones, old_carry, carry in carry_rows:
        equal(carry, telescope_carry(support, j), f"direct telescope {j}")
        for kind, numerator, denominator, error in (
            ("one_tail", old_carry + 2 ** t, 3 ** old_ones, t + d),
            ("raw", carry, 3 ** support[j], n + 1),
        ):
            common = gcd(numerator, denominator)
            equal(common, 1, f"reduced denominator {kind} {j}")
            height = max(numerator // common, denominator // common)
            mask = 2 ** (error + 1) - 1
            equal((longer_seed * denominator + numerator) & mask, 2 ** error,
                  f"exact error valuation {kind} {j}")
            row = dict(kind=kind, run=j, O=old_ones if kind == "one_tail" else support[j],
                       error_v=error, height_bits=height.bit_length(),
                       height_floor_log2=height.bit_length() - 1,
                       below_one=height > 2 ** error)
            if kind == "one_tail":
                row.update(t=t, d=d, gcd3=common)
            else:
                row["N"] = n
            qualities.append(row)
    equal([(r["kind"], r["run"]) for r in qualities if not r["below_one"]],
          [("one_tail", j) for j in range(3)], "finite quality exceptions")
    controls["terminal"] = lambda: equal(carry_rows[0][-1] + 2 ** (1 + support[0]),
                                         telescope_carry(support, 0), "missing terminal")
    controls["error-order"] = lambda: equal(
        v2((longer_seed + 2) % 2 ** 14), runs[0] + 2, "shifted one-tail error")
    controls["quality"] = lambda: need(qualities[0]["below_one"], "false first-run quality")
    deleted = run_carries(runs, 0)
    negative = run_carries(runs, -1)
    need(all(row[-1] == 0 for row in deleted), "zero-constant carries")
    equal([r[-1] for r in negative], [-r[-1] for r in carry_rows], "negative carry scaling")
    need(carry_rows[-1][-1] != 0, "nondeleted carry")
    controls["carry-deletion"] = lambda: equal(carry_rows[0][-1], 0, "nonzero constant")

    bits = format(seed, f"0{precision}b")[::-1].encode()
    word = b"".join(b"0" + b"1" * d for d in runs)
    complexity = [len(first_windows(bits, length)) for length in range(1, 13)]
    equal(complexity, [2 ** length for length in range(1, 13)], "finite seed factors")
    factor12 = first_windows(bits, 12)
    retained = {int(k): v for k, v in witness["factor12_first_positions"].items()}
    equal(set(retained), set(range(4096)), "all retained factor codes")
    equal(factor12, retained, "all retained first positions")
    controls["factor-position"] = lambda: equal(factor12[0] + 1, retained[0], "wrong first position")
    parity_complexity = [len(first_windows(word, length)) for length in range(1, 17)]
    equal(parity_complexity[:13], list(range(2, 14)) + [15], "parity factor boundary")
    controls["parity-complexity"] = lambda: equal(parity_complexity[12], 14, "false n+1 bound")
    ranks = [binary_column_rank(bits, a, 512) for a in range(8)]
    equal(ranks, [2 ** (a + 1) - 1 for a in range(8)], "kernel ranks")
    thue_morse = bytes(48 + bin(k).count("1") % 2 for k in range(precision))
    control_ranks = [binary_column_rank(thue_morse, a, 512) for a in range(8)]
    equal(control_ranks, [1] + [2] * 7, "Thue-Morse control ranks")
    controls["kernel-rank"] = lambda: equal(binary_column_rank(b"0" * precision, 7, 512),
                                           255, "zero stream false rank")

    modulus = 2 ** precision
    mutant = (seed - 2 ** 17 * pow(3, -support[-1], modulus)) % modulus
    changed = check_mutation(seed, mutant)
    mutation = dict(first_change=v2(changed), next_change=18 + v2(changed >> 18),
                    changed_count=changed.bit_count(), precision=precision)
    controls["mutation-boundary"] = lambda: check_mutation(seed, seed ^ 2 ** 17)

    pd, depths = pd_by_runs(runs)
    floors = []
    for block, nxt in zip(blocks, blocks[1:]):
        threshold = (nxt.heads[-1] + 2) // 5
        actual = {p for p in pd if block.begin <= p < nxt.begin}
        predicted = set(range(block.anchor_start, block.end - threshold + 1))
        equal(actual, predicted, f"padded pd block {block.i}")
        floors.append(min(depths[p] for p in actual))
    cut, cut_depth = pd_by_runs(runs[:blocks[8].last + 1])
    cut_min = min(cut_depth[p] for p in cut if p >= blocks[8].begin)
    equal(cut_min, 1, "finite cutoff pd minimum")
    need(floors[8] > 1, "padding matters")
    controls["pd-unpadded"] = lambda: equal(cut_min, floors[8], "unpadded equals padded")
    mr, mb, _ = construct(4, 8)
    mpd, md = pd_by_runs(mr)
    small = [(p, md[p]) for p in sorted(mpd) if mb[1].begin <= p < mb[-1].begin and md[p] < 3]
    need((233, 2) in small, "constant-slack pd witness")
    controls["slack"] = lambda: need(all(d >= 3 for _, d in small), "false constant-slack floor")

    sr, sb, ss = construct(60)
    need(sr[len(runs)] >= 1, "the two extra letters are a literal prefix")
    for block in sb:
        minimum = (block.slack - 3) // 5
        need(min(sr[block.first:block.last + 1]) >= minimum, "symbolic minimum gap")
        for old, new in zip(block.heads, block.heads[1:]):
            check_head_bound(old, new)
    controls["head-floor"] = lambda: check_head_bound(sb[0].heads[0], 0)
    defects = [dict(i=i, r=sb[i - 1].windows,
                    R12_base2=ss[sb[i - 1].first + 12] - 2 * ss[sb[i - 1].first])
               for i in (10, 14, 18, 30, 60)]
    equal(defects[0]["R12_base2"], 566, "prethreshold defect")
    controls["all-block-threshold"] = lambda: need(defects[0]["R12_base2"] < 0,
                                                   "false non-eventual clustering bound")
    groups = []
    for q in range(1, 5):
        for start in range(1, q + 1):
            entries = []
            initial = start
            while initial + q - 1 <= 24:
                first = sb[initial - 1].first
                last = sb[initial + q - 2].last
                coeffs = group_coefficients(ss, first, last)
                entries.append(dict(first_block=initial, first_run=first, last_run=last,
                                    terms=sorted(coeffs.items())))
                initial += q
            groups.append(dict(q=q, start=start, groups=entries))
    equal(len(groups), 10, "grouping starts")
    controls["group-boundary"] = lambda: equal(
        group_coefficients(ss, 0, 2)[ss[2]], 2 ** 2, "wrong last boundary sign")

    prime = 65521
    prime_check(prime)
    need(ss[-1] > 20000, "all coefficient support below cutoff is available")
    controls["prime"] = lambda: prime_check(65520)
    selected = witness["polynomial_pivot_exponents"]
    need(len(selected) == len(set(selected)) == 325 and
         all(type(n) is int and 64 < n <= 20000 for n in selected), "matrix input domain")
    matrix = coefficient_columns(ss, selected, prime)
    rank, determinant = dense_column_rank(matrix, prime)
    equal(rank, 325, "finite polynomial box rank")
    need(determinant is not None and determinant != 0, "nonzero exact determinant")
    damaged = [column.copy() for column in matrix]
    damaged[0] = [0] * len(selected)
    controls["matrix-column"] = lambda: equal(dense_column_rank(damaged, prime)[0],
                                             325, "deleted matrix column")
    geometric = [2 ** j for j in range(16)]
    geo_rows = occupied_rows(geometric, 20000)
    geo_matrix = coefficient_columns(geometric, geo_rows, prime)
    geo_rank, _ = dense_column_rank(geo_matrix, prime)
    need(geo_rank < 325, "geometric positive relation control")
    need(all(u - 2 * v == 0 for u, v in zip(geo_matrix[0], geo_matrix[65])),
         "geometric coefficient null vector")
    geo_lookup = {2 ** j: 2 ** j for j in range(16)}
    need(all(geo_lookup.get(e, 0) - (2 * geo_lookup.get(e // 2, 0) if e % 2 == 0 else 0)
             == (1 if e == 1 else 0) for e in range(20001)), "geometric relation through cutoff")
    controls["geometric-relation"] = lambda: need(
        all(u - v == 0 for u, v in zip(geo_matrix[0], geo_matrix[65])),
        "false H-H(x^2) relation")
    all_rows = occupied_rows(ss, 20000)

    rejected = []
    for name, action in controls.items():
        try:
            action()
        except Failure:
            rejected.append(name)
        else:
            raise Failure("Negative control did not fail: " + name)
    payload = dict(word_blocks=11, word_length=precision, beta=beta, pd_floors=floors,
                   cut_block9_minimum=cut_min, slack_mutation=small[0],
                   seed_hex=hex(seed), seed_complexity=complexity,
                   parity_complexity=parity_complexity, kernel_width=512,
                   kernel_ranks=ranks, thue_morse_ranks=control_ranks,
                   factor12_first_positions=factor12, mutation=mutation,
                   qualities=qualities, groups=groups, defects=defects)
    if args.compare_author:
        author = json.loads(args.compare_author.read_text())
        # JSON round trip normalizes tuple/list and integer/string key choices.
        normalized = json.loads(json.dumps(payload))
        for name, value in normalized.items():
            equal(value, author[name], "independent/author " + name)
        probe = author["polynomial_probe"]
        equal((probe["rank"], probe["prime"], probe["cutoff"], probe["columns"]),
              (rank, prime, 20000, 325), "author rank/domain")
        equal(probe["pivot_exponents"], selected, "author retained pivot selection")
        equal(probe["coefficient_row_count"], len(all_rows), "author occupied rows")
        positive = author["positive_control_probe"]
        equal((positive["rank"], positive["coefficient_row_count"]),
              (geo_rank, len(geo_rows)), "author positive control rank/domain")
    summary = dict(checks=checks, controls_rejected=rejected, beta=beta,
                   seed_complexity=complexity, parity_complexity=parity_complexity,
                   kernel_ranks=ranks, thue_morse_ranks=control_ranks,
                   mutation=mutation, pd_floors=floors, cut_block9_minimum=cut_min,
                   slack_mutation=small[0], defects=defects, group_starts=len(groups),
                   group_count=sum(len(r["groups"]) for r in groups),
                   qualities_checked=len(qualities), error_precision=longer_precision,
                   matrix_rank=rank, matrix_determinant_mod_prime=determinant,
                   matrix_prime=prime, matrix_row_count=len(all_rows),
                   positive_control_rank=geo_rank, positive_control_row_count=len(geo_rows),
                   elapsed_seconds=round(time.monotonic() - started, 3))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Failure as error:
        print("FAIL:", error, file=sys.stderr)
        raise SystemExit(1)
