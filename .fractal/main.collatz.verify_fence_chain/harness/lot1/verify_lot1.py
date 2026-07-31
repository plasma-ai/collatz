#!/usr/bin/env python3
"""Independent exact attack/reproduction for the pinned schedule-family theorem.

This leg deliberately does not import or execute the frozen driver.  It builds
greedy blocks by a doubling/bisection search for the maximal admissible m,
counts finite-prefix factors with a suffix automaton, and uses a separate raw
tuple census only as a small cross-check.  All load-bearing values are integers
or Fraction objects.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Callable


FAILURES: list[str] = []


def check(name: str, ok: bool, failing_input: str, detail: str = "") -> None:
    status = "PASS" if ok else "FAIL"
    suffix = f" -- {detail}" if detail else ""
    print(f"{status} {name}{suffix}")
    print(f"  failing input: {failing_input}")
    if not ok:
        FAILURES.append(name)


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def ceil_fraction(x: Fraction) -> int:
    return ceil_div(x.numerator, x.denominator)


def ceil_scaled_log2(n: int, p: int, q: int) -> int:
    """Return ceil((p/q) log_2(n)) by direct power bracketing."""
    assert n >= 1 and p >= 1 and q >= 1
    target = n**p
    k = max(0, (target.bit_length() - 1) // q)
    while (1 << (q * k)) < target:
        k += 1
    while k and (1 << (q * (k - 1))) >= target:
        k -= 1
    assert (1 << (q * k)) >= target
    assert k == 0 or (1 << (q * (k - 1))) < target
    return k


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def rational_ray(p: int, q: int, b: int) -> Callable[[int], int]:
    return lambda i: b + ceil_scaled_log2(i + 2, p, q)


def first_unit_index(p: int, q: int) -> int:
    """First I after which the raw logarithmic increment is strictly below 1."""
    i = 0
    while (i + 3) ** p >= (1 << q) * (i + 2) ** p:
        i += 1
    return i


def delayed_depth(i: int) -> int:
    if i < 512:
        return 21
    return 21 + ceil_log2(i - 512 + 2)


def irregular_threshold(r: int) -> int:
    assert r >= 1
    return (1 << r) + ((137 * r * r) % (1 << (r - 1)))


def irregular_depth(i: int) -> int:
    r = 0
    while irregular_threshold(r + 1) <= i:
        r += 1
    return 21 + r


def loglog_depth(i: int) -> int:
    inner = (i + 4).bit_length() - 1
    return 21 + (inner.bit_length() - 1)


def giant_jump_depth(i: int) -> int:
    if i == 0:
        return 21
    return 500 + ceil_log2(i + 2)


@dataclass(frozen=True)
class Schedule:
    name: str
    depth: Callable[[int], int]
    unit_from: int
    log_a_num: int
    log_a_den: int
    log_b: int
    envelope_degree: int
    envelope_b: int
    unbounded_reason: str


SCHEDULES = [
    Schedule(
        "boundary_ray_a=1/32_b=20",
        rational_ray(1, 32, 20),
        first_unit_index(1, 32),
        1,
        32,
        21,
        1,
        21,
        "ceil((1/32)log2(i+2)) is unbounded",
    ),
    Schedule(
        "W-star_ray_a=1_b=20",
        rational_ray(1, 1, 20),
        first_unit_index(1, 1),
        1,
        1,
        21,
        1,
        21,
        "ceil(log2(i+2)) is unbounded",
    ),
    Schedule(
        "ray_a=3/2_b=20",
        rational_ray(3, 2, 20),
        first_unit_index(3, 2),
        3,
        2,
        21,
        2,
        21,
        "ceil((3/2)log2(i+2)) is unbounded",
    ),
    Schedule(
        "constant_then_late_growth",
        delayed_depth,
        0,
        1,
        1,
        22,
        1,
        22,
        "the post-512 ceil-log staircase is unbounded",
    ),
    Schedule(
        "irregular_transition_locations",
        irregular_depth,
        0,
        1,
        1,
        21,
        1,
        21,
        "threshold r is finite for every r and tends to infinity",
    ),
    Schedule(
        "near_flat_loglog_growth",
        loglog_depth,
        0,
        1,
        1,
        22,
        1,
        22,
        "floor(log2(floor(log2(i+4)))) is unbounded",
    ),
    Schedule(
        "allowed_finite_giant_jump",
        giant_jump_depth,
        1,
        1,
        1,
        501,
        1,
        501,
        "the tail 500+ceil(log2(i+2)) is unbounded",
    ),
]


@dataclass(frozen=True)
class Block:
    index: int
    depth: int
    m: int
    start: int
    ones_start: int
    end: int
    ones_end: int


def admissible(N: int, O: int, d: int, m: int) -> bool:
    return 3 ** (O + d + m) >= (1 << (N + d + 1 + 3 * m))


def maximal_m(N: int, O: int, d: int) -> int:
    """Maximize m by bracketing and bisection, not by the author's walk."""
    assert admissible(N, O, d, 0)
    lo, hi = 0, 1
    while admissible(N, O, d, hi):
        lo, hi = hi, 2 * hi
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if admissible(N, O, d, mid):
            lo = mid
        else:
            hi = mid
    assert admissible(N, O, d, lo)
    assert not admissible(N, O, d, lo + 1)
    return lo


def build_word(schedule: Schedule, min_letters: int) -> tuple[bytes, list[Block]]:
    word = bytearray()
    blocks: list[Block] = []
    N = O = i = 0
    while len(word) < min_letters:
        d = schedule.depth(i)
        m = maximal_m(N, O, d)
        start, ones_start = N, O
        word.extend([1] * d)
        word.append(0)
        word.extend([1, 0, 0] * m)
        N += d + 1 + 3 * m
        O += d + m
        blocks.append(Block(i, d, m, start, ones_start, N, O))
        i += 1
    return bytes(word), blocks


def q_for_depth(d: int) -> int:
    def q_ok(q: int) -> bool:
        return 3 ** (d + q) >= (1 << (d + 1 + 3 * q))

    lo, hi = 0, 1
    while q_ok(hi):
        lo, hi = hi, 2 * hi
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if q_ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def suffix_automaton_counts(word: bytes, max_k: int) -> tuple[dict[int, int], int]:
    """Count distinct finite-prefix factors by suffix-automaton state intervals."""
    transitions: list[dict[int, int]] = [{}]
    link = [-1]
    length = [0]
    last = 0

    for symbol in word:
        cur = len(length)
        length.append(length[last] + 1)
        link.append(0)
        transitions.append({})
        p = last
        while p >= 0 and symbol not in transitions[p]:
            transitions[p][symbol] = cur
            p = link[p]
        if p < 0:
            link[cur] = 0
        else:
            q = transitions[p][symbol]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                clone = len(length)
                length.append(length[p] + 1)
                link.append(link[q])
                transitions.append(dict(transitions[q]))
                while p >= 0 and transitions[p].get(symbol) == q:
                    transitions[p][symbol] = clone
                    p = link[p]
                link[q] = clone
                link[cur] = clone
        last = cur

    diff = [0] * (max_k + 2)
    for state in range(1, len(length)):
        low = length[link[state]] + 1
        high = min(length[state], max_k)
        if low <= high:
            diff[low] += 1
            diff[high + 1] -= 1
    counts: dict[int, int] = {}
    running = 0
    for k in range(1, max_k + 1):
        running += diff[k]
        counts[k] = running
    return counts, len(length)


def raw_tuple_count(word: bytes, k: int) -> int:
    return len({tuple(word[i : i + k]) for i in range(len(word) - k + 1)})


def score_data(word: bytes) -> tuple[list[int], list[bool]]:
    depth = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        depth[k] = run
    scores = [3 * depth[k] - 2 * k for k in range(len(word))]
    future_max: int | None = None
    pd = [False] * len(word)
    for k in range(len(word) - 1, -1, -1):
        pd[k] = future_max is None or scores[k] >= future_max
        future_max = scores[k] if future_max is None else max(future_max, scores[k])
    return depth, pd


def recover_long_runs(word: bytes) -> tuple[list[int], bool]:
    runs: list[int] = []
    isolated_gap_ones = True
    i = 0
    while i < len(word):
        if word[i] == 0:
            i += 1
            continue
        j = i
        while j < len(word) and word[j] == 1:
            j += 1
        run = j - i
        if run >= 2:
            runs.append(run)
        else:
            isolated_gap_ones &= run == 1
        i = j
    return runs, isolated_gap_ones


def verify_pi(schedule: Schedule) -> None:
    indices = list(range(0, 20_001))
    indices += [1 << 20, (1 << 32) - 2, (1 << 64) - 2, (1 << 128) - 2]
    values = [schedule.depth(i) for i in indices]
    floor_ok = all(d >= 21 for d in values)
    finite_monotone = all(
        schedule.depth(i) <= schedule.depth(i + 1) for i in range(20_000)
    )
    unit_ok = all(
        schedule.depth(i + 1) - schedule.depth(i) in (0, 1)
        for i in range(schedule.unit_from, 20_000)
    )
    log_ok = True
    for i, d in zip(indices, values):
        excess = d - schedule.log_b
        if excess > 0:
            log_ok &= (1 << (schedule.log_a_den * excess)) <= (
                i + 2
            ) ** schedule.log_a_num
    unbounded_witness = max(values[-4:]) > values[0]
    check(
        f"{schedule.name}: Pi inventory certificate",
        floor_ok and finite_monotone and unit_ok and log_ok and unbounded_witness,
        "an index with D<21, a descent, a non-{0,1} tail step, a violated exact power-form logarithmic bound, or failure of the formula's stated unbounded construction",
        f"unit_from={schedule.unit_from} D0={values[0]} far={values[-4:]} reason={schedule.unbounded_reason}",
    )


def verify_greedy_member(
    schedule: Schedule, word: bytes, blocks: list[Block]
) -> dict[str, object]:
    band_ok = True
    q_ok = True
    m_bounds_ok = True
    for block in blocks:
        N, O, d, m = block.start, block.ones_start, block.depth, block.m
        band_ok &= 3**O >= (1 << N)
        band_ok &= 3 ** (O + 1) < (1 << (N + 3))
        qd = q_for_depth(d)
        q_ok &= m in (qd, qd + 1)
        m_bounds_ok &= 5 * (m + 2) > 2 * d
        m_bounds_ok &= 12 * (m - 1) < 5 * d
    last = blocks[-1]
    band_ok &= 3**last.ones_end >= (1 << last.end)
    band_ok &= 3 ** (last.ones_end + 1) < (1 << (last.end + 3))

    check(
        f"{schedule.name}: greedy maximum and boundary band",
        band_ok,
        "a block start/end (N,O) with 3^O<2^N or 3^(O+1)>=2^(N+3)",
        f"blocks={len(blocks)} last_depth={last.depth}",
    )
    check(
        f"{schedule.name}: two-valued rotation coding and m bounds",
        q_ok and m_bounds_ok,
        "a block (d,m) with m outside {q_d,q_d+1}, 5(m+2)<=2d, or 12(m-1)>=5d",
        f"head={[(b.depth, b.m) for b in blocks[:6]]}",
    )

    pow3_o = 1
    pow2_n = 1
    floor_ok = True
    for bit in word:
        floor_ok &= pow3_o >= pow2_n
        if bit:
            pow3_o *= 3
        pow2_n <<= 1
    floor_ok &= pow3_o >= pow2_n
    contribution_ok = all(
        (1 << (block.start + 3)) > 3 ** (block.ones_start + 1)
        for block in blocks
    )
    check(
        f"{schedule.name}: P floor and DIV block contributions",
        floor_ok and contribution_ok,
        "a letter position with 3^O<2^N or a block start whose exact S contribution is <=1/8",
        f"positions={len(word)} contributions={len(blocks)} each>1/8",
    )

    C = 1 << (schedule.envelope_b + 2)
    degree = schedule.envelope_degree
    peak_ok = True
    for block in blocks:
        k = block.start + block.depth
        op = block.ones_start + block.depth
        peak_ok &= 3**op < C * (k + 2) ** degree * (1 << k)
    check(
        f"{schedule.name}: exact polynomial peak envelope",
        peak_ok,
        "a block peak with 3^O >= C(n+2)^E 2^n",
        f"E={degree} C=2^{schedule.envelope_b + 2}",
    )

    depth, pd = score_data(word)
    criterion_ok = True
    gaps_ok = True
    h_ok = True
    boundary_hit = False
    h_values: list[int] = []
    start_i = schedule.unit_from
    for i in range(start_i, len(blocks) - 2):
        block = blocks[i]
        next_block = blocks[i + 1]
        d, m, s = block.depth, block.m, block.start
        d2 = next_block.depth
        bound = 5 * d - 3 * d2 + 6 * m + 2
        h = 3 * d2 - 6 * m - 2
        h_values.append(h)
        h_ok &= 2 * h > d - 16
        for j in range(d):
            predicted = 5 * j <= bound
            criterion_ok &= pd[s + j] == predicted
            if 5 * j == bound:
                boundary_hit = True
        for k in range(s + d, block.end):
            gaps_ok &= not pd[k]
        predicted_depths = [
            d - j for j in range(d) if 5 * j <= bound
        ]
        if predicted_depths:
            criterion_ok &= min(predicted_depths) == ceil_div(h, 5)
        criterion_ok &= all(
            depth[s + j] == d - j for j in range(d)
        )
    check(
        f"{schedule.name}: exact pd criterion and gap exclusion",
        criterion_ok and gaps_ok and h_ok,
        "a permanent-unit-tail run point disagreeing with 5j<=5D_i-3D_(i+1)+6m_i+2, a pd gap position, or h_i<=D_i/2-8",
        f"tested_blocks={len(h_values)} h_head_tail={h_values[:3] + h_values[-3:]} equality_checkpoint={boundary_hit}",
    )

    cylinder_ok = True
    cylinder_cases = 0
    j = 0
    while j < len(blocks):
        d = blocks[j].depth
        e = j + 1
        while e < len(blocks) and blocks[e].depth == d:
            e += 1
        ms = [block.m for block in blocks[j:e]]
        for ell in range(1, min(24, len(ms)) + 1):
            count = len(
                {tuple(ms[t : t + ell]) for t in range(len(ms) - ell + 1)}
            )
            cylinder_ok &= count <= 2 * ell
            cylinder_cases += 1
        j = e
    check(
        f"{schedule.name}: actual stretch cylinders obey 2ell",
        cylinder_ok,
        "a depth stretch and ell with more than 2ell distinct consecutive m-tuples",
        f"cases={cylinder_cases}",
    )

    max_k = 1024
    counts, states = suffix_automaton_counts(word, max_k)
    raw_ok = all(raw_tuple_count(word, k) == counts[k] for k in range(1, 13))
    internal_ok = all(
        counts[k] <= 33 * k * k + 293 * k + 633 for k in range(1, max_k + 1)
    )
    uniform_ok = all(
        counts[k] <= 256 * (k + 1) ** 2 for k in range(1, max_k + 1)
    )
    check(
        f"{schedule.name}: independent finite-prefix factor hunt",
        raw_ok and internal_ok and uniform_ok,
        "a raw-tuple/SAM disagreement or a K<=1024 with p_prefix(K) above 33K^2+293K+633 or 256(K+1)^2",
        f"letters={len(word)} sam_states={states} selected={[(k, counts[k]) for k in (8, 16, 32, 64, 128, 256, 512, 1024)]}",
    )

    recovered, isolated = recover_long_runs(word)
    recovery_ok = isolated and recovered == [block.depth for block in blocks]
    check(
        f"{schedule.name}: schedule recoverable from maximal long one-runs",
        recovery_ok,
        "a gap one adjacent to another one or a maximal run of length>=2 not equal to the ordered D_i list",
        f"recovered={len(recovered)} blocks",
    )

    firing_rows: list[tuple[int, int]] = []
    for M in (1, 1 << 10):
        K = 1
        while K <= 5000:
            n = 256 * (K + 1) ** 2
            phi = (
                C
                * (n + 2) ** degree
                * (M + Fraction(n, 3))
                + 1
            )
            if Fraction((1 << K) + 2) > phi:
                break
            K += 1
        if K > 5000:
            FAILURES.append(f"{schedule.name}: firing search guard")
        firing_rows.append((M.bit_length(), K))
    check(
        f"{schedule.name}: exclusion-side polynomial envelope is eventually beaten",
        all(K <= 5000 for _, K in firing_rows),
        "M=1 or 2^10 with no exact inequality 2^K+2>Phi(256(K+1)^2) by K=5000",
        f"first_rows={firing_rows}",
    )

    return {
        "counts": counts,
        "blocks": blocks,
        "word": word,
        "firing": firing_rows,
    }


def verify_generic_arithmetic() -> None:
    power_ok = 3**7 > 2**11 and 3**17 < 2**27 and 3 < 4
    per_depth_ok = True
    for K in range(1, 2001):
        for d in range(21, K + 6):
            ell = ceil_div(K, d + 1) + 2
            per_depth_ok &= 2 * (4 * d + 1) * ell <= 32 * K + 126
    generic_ok = all(
        33 * K * K + 293 * K + 633 <= 256 * (K + 1) ** 2
        for K in range(1, 20_001)
    )
    check(
        "power certificates and generic combinatorial arithmetic",
        power_ok and per_depth_ok and generic_ok,
        "3^7<=2^11, 3^17>=2^27, 3>=4, a (K,d) violating the fixed-depth count, or K>=1 violating the final quadratic comparison",
        "difference=223K^2+219K-377 has value 65 at K=1 and then increases",
    )


def shortcut_step(x: int) -> tuple[int, int]:
    bit = x & 1
    return (((3 * x + 1) // 2) if bit else (x // 2), bit)


def verify_parity_residue_dictionary() -> None:
    rows: list[tuple[int, int]] = []
    ok = True
    for K in range(1, 11):
        seen: set[tuple[int, ...]] = set()
        for residue in range(1 << K):
            x = residue
            bits: list[int] = []
            for _ in range(K):
                x, bit = shortcut_step(x)
                bits.append(bit)
            seen.add(tuple(bits))
        ok &= len(seen) == (1 << K)
        rows.append((K, len(seen)))
    check(
        "independent residue-to-parity dictionary",
        ok,
        "a K<=10 and two residues modulo 2^K with the same K-letter shortcut parity word",
        f"rows={rows}",
    )


def verify_wstar_head(result: dict[str, object]) -> None:
    blocks: list[Block] = result["blocks"]  # type: ignore[assignment]
    word: bytes = result["word"]  # type: ignore[assignment]
    expected_pairs = [(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)]
    expected_word = bytearray()
    for d, m in expected_pairs:
        expected_word.extend([1] * d)
        expected_word.append(0)
        expected_word.extend([1, 0, 0] * m)
    actual_pairs = [(block.depth, block.m) for block in blocks[:6]]
    check(
        "W-star first six blocks match letter-for-letter",
        actual_pairs == expected_pairs
        and word[: len(expected_word)] == bytes(expected_word),
        "a first-six (D_i,m_i) pair or a letter differing from the pinned head",
        f"head={actual_pairs}",
    )


def verify_parameter_injectivity() -> None:
    params = [
        (Fraction(1, 4), 20),
        (Fraction(1, 3), 20),
        (Fraction(1, 2), 20),
        (Fraction(1, 2), 21),
        (Fraction(3, 4), 20),
        (Fraction(1), 20),
        (Fraction(1), 21),
    ]
    schedule_prefixes: dict[tuple[Fraction, int], tuple[int, ...]] = {}
    for a, b in params:
        schedule_prefixes[(a, b)] = tuple(
            b + ceil_scaled_log2(i + 2, a.numerator, a.denominator)
            for i in range(4096)
        )

    analytic_ok = True
    rows: list[tuple[str, str, int, int, int]] = []
    for left_index in range(len(params)):
        for right_index in range(left_index + 1, len(params)):
            a, b = params[left_index]
            ap, bp = params[right_index]
            if a == ap:
                analytic_ok &= b != bp
                witness_log = 1
            else:
                if a > ap:
                    a, ap = ap, a
                    b, bp = bp, b
                delta = ap - a
                witness_log = 1
                while delta * witness_log <= 1 + abs(b - bp):
                    witness_log += 1
            i = (1 << witness_log) - 2
            dl = b + ceil_fraction(a * witness_log)
            dr = bp + ceil_fraction(ap * witness_log)
            analytic_ok &= dl != dr
            equal_prefix = 0
            left_prefix = schedule_prefixes[params[left_index]]
            right_prefix = schedule_prefixes[params[right_index]]
            for x, y in zip(left_prefix, right_prefix):
                if x != y:
                    break
                equal_prefix += 1
            rows.append(
                (
                    f"{params[left_index]}",
                    f"{params[right_index]}",
                    equal_prefix,
                    witness_log,
                    dr - dl,
                )
            )
    check(
        "continuum subfamily parameter injectivity",
        analytic_ok,
        "distinct rational parameter pairs whose power-of-two separation witness still has equal scheduled depths",
        f"pair_rows={rows}",
    )


def main() -> int:
    print("== LOT 1 independent exact reproduction and refutation hunt ==")
    verify_generic_arithmetic()
    verify_parity_residue_dictionary()
    for schedule in SCHEDULES:
        verify_pi(schedule)

    results: dict[str, dict[str, object]] = {}
    for schedule in SCHEDULES:
        word, blocks = build_word(schedule, 50_000)
        results[schedule.name] = verify_greedy_member(schedule, word, blocks)

    verify_wstar_head(results["W-star_ray_a=1_b=20"])
    verify_parameter_injectivity()

    print(f"checks_failed={len(FAILURES)}")
    if FAILURES:
        print(f"failure_names={FAILURES}")
        print("LOT1_REPRODUCTION_VERDICT=refuted-as-stated")
        return 1
    print("LOT1_MATHEMATICAL_ATTACK_VERDICT=refutation-failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
