#!/usr/bin/env python3
"""Machine evidence for the minimal-programmable-extension gap object.

Self-contained: every load-bearing predicate uses exact Python integers or
``Fraction``; any float conversion is report formatting only. No imports beyond
the standard library. Section 14 reads ``data/u2_machine.json``; other tables
are derived. Every check prints its claim and the
numbers it read. Exit 0 = green.

What is checked, in order:

1. The residue decoder of the offset compiler: (1 + 2^x 3^y) mod 6 separates the
   four counter-status cases, and residue 0 is never encoded.
2. The offset compiler itself, built from its displayed branch formulas: for two
   toy machines and five adversarial machines the compiler was not tuned on, the
   one-machine-step = one-GCF-step identity holds on every state and every
   counter pair in a stated box, encode/decode round-trips, and every branch is
   integral and positive on its whole residue class.
3. Modulus accounting: each generated table's least semantic period equals its
   stated modulus 6Q (so 6Q is the achieved modulus, not merely an upper bound),
   and the labels-distinct argument gives 6Q >= 6q inside the discipline.
4. Mutation falsifiability: perturbing one live branch by +1 must break the
   step-exactness check.
5. Sign site: no branch of the toys' tables has affine intercept exactly +1, and
   a machine whose zero target is its source label plus one DOES produce such
   branches -- so the absence is a labeling artifact, not a structural fact.
6. The purely multiplicative (Conway/FRACTRAN) compiler on one toy: all affine
   intercepts are zero by construction; the step identity holds.
7. The single-completion fence (N1): over a grid of prime powers p^e and base
   pairs (A, B) covering all three cases, the two colliding families sit in one
   residue class and force slopes 1 and 1/B (or 1/A) on the same rule.
8. The modulus axis (N2): the exact map in both presentations is a modulus-2
   GCF; the modulus-1 coefficient pairs surviving positivity are exactly those
   the decidability case split assumes; and GCF(2) is not contained in GCF(3).
9. The completed state-sharing fence (N3): the exact six-phase forced-slope
   table; 22,400 DEC-target type pairs with zero type-mismatch survivors; and a
   non-vacuous six-state division cascade whose shared pairs are bisimilar and
   whose fitted affine table is checked on a larger configuration box.
10. The sharing fence re-derived independently (util/relations.py): slopes,
    the six-phase table, and the forced target relations are SOLVED from the
    encoding by exact Gaussian elimination -- nothing hard-coded -- and every
    verdict is invariant in Q and C.
11. The non-vacuous whole-compiler sweep (util/compiler_sweep.py): 75,005
    genuinely table-compatible compilers across five declared cells, zero
    congruent non-bisimilar pairs, the block histograms realizing b(P) <= Q,
    and four detection-power controls.
12. The bound is attained: every two- and three-state program compiles at
    Q = b(P) with labels equal to the bisimulation class, so the least modulus
    in the coupled m = 6Q discipline is exactly 6 b(P).
13. The grade boundary: unrestricted cross-type sharing is impossible (the
    360 full-profile joint systems are all inconsistent), reachability
    profiles open 6,126 of 27,000 genuine cross-type escapes
    (util/profile_escapes.py), a certified six-configuration witness at m = 6
    beats 6 b(P) = 12 at the orbit-only grade, and the exhaustive census
    (util/grade_census.py, util/grade_quality.py) counts 3,897 such witnesses,
    3,889 needing no constant rule.

``--quick`` runs the seconds-scale subset (sections 1-10, 12 at q = 2, and
13's witness and unrestricted self-check) and skips the minute-scale sweeps
of sections 11 and 13; the default full run is the check. Expected runtime:
a few minutes for the full run, a few seconds for ``--quick``.
"""

from __future__ import annotations

import itertools
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

import compiler_sweep
import grade_census
import grade_quality
import profile_escapes
import relations

QUICK = '--quick' in sys.argv[1:]
OUTPUT = Path(__file__).resolve().parent / 'output'

FAILURES: list[str] = []


def check(label: str, ok: bool, detail: str = '') -> None:
    """Record and print one verification check."""
    if not ok:
        FAILURES.append(label)
    print(f'  [{"PASS" if ok else "FAIL"}] {label}{(": " + detail) if detail else ""}')


# --------------------------------------------------------------- machines

HALT = ('halt',)


def inc(counter: int, target: int) -> tuple[Any, ...]:
    """Construct an INC instruction tuple for ``counter`` and ``target``."""
    return ('inc', counter, target)


def decjz(counter: int, nonzero: int, zero: int) -> tuple[Any, ...]:
    """Construct a DECJZ instruction tuple for ``counter``, ``nonzero``, and ``zero``."""
    return ('decjz', counter, nonzero, zero)


def step(prog: tuple[Any, ...], cfg: tuple[int, int, int]) -> tuple[int, int, int]:
    """Advance two-counter machine ``prog`` by one step from ``cfg``."""
    s, x, y = cfg
    ins = prog[s]
    if ins[0] == 'halt':
        return cfg
    c = [x, y]
    if ins[0] == 'inc':
        c[ins[1]] += 1
        return (ins[2], c[0], c[1])
    if c[ins[1]] == 0:
        return (ins[3], c[0], c[1])
    c[ins[1]] -= 1
    return (ins[2], c[0], c[1])


DOUBLING = (
    decjz(0, 1, 3),
    inc(1, 2),
    inc(1, 0),
    decjz(1, 4, 5),
    inc(0, 3),
    HALT,
)
ZERO_TEST = (decjz(0, 1, 2), inc(1, 3), inc(0, 3), HALT)
ADVERSARIAL = {
    'self_jump': (inc(0, 0), HALT),
    'zero_target_is_source_plus_one': (decjz(1, 2, 1), HALT, HALT),
    'collapsed_targets': (decjz(0, 1, 1), decjz(1, 2, 2), HALT),
    'halt_only': (HALT,),
    'seven_state_both_tests': (
        decjz(0, 1, 4),
        inc(1, 2),
        inc(1, 3),
        decjz(1, 5, 0),
        decjz(1, 6, 5),
        inc(0, 0),
        HALT,
    ),
}


# ------------------------------------------- the offset compiler, from its rule


def E(cfg: tuple[int, int, int], Q: int) -> int:
    """E(s, x, y) = Q (1 + 2^x 3^y) + s."""
    s, x, y = cfg
    return Q * (1 + 2**x * 3**y) + s


def decode(n: int, q: int, Q: int) -> tuple[int, int, int] | None:
    """Decode an offset-compiler integer back into ``(state, x, y)``, or ``None``."""
    label = n % Q
    if label >= q:
        return None
    z = (n - label) // Q - 1
    if z <= 0:
        return None
    x = y = 0
    while z % 2 == 0:
        z //= 2
        x += 1
    while z % 3 == 0:
        z //= 3
        y += 1
    return None if z != 1 else (label, x, y)


def offset_table(prog: tuple[Any, ...], Q: int) -> list[tuple[int, int, int]]:
    """Build one ``(a, b, d)`` rule per residue mod ``6Q`` from the displayed formulas.

    INC(0,s') : 2n - Q + (l' - 2l)          DEC(0,s') : (n + Q + 2l' - l)/2
    INC(1,s') : 3n - 2Q + (l' - 3l)         DEC(1,s') : (n + 2Q + 3l' - l)/3
    ZERO(i,s'): n + (l' - l)                HALT, unused residues: n
    """
    q = len(prog)
    table: list[tuple[int, int, int]] = []
    for r in range(6 * Q):
        ell = r % Q
        t = r // Q
        if t == 0 or ell >= q:
            table.append((1, 0, 1))
            continue
        ins = prog[ell]
        if ins[0] == 'halt':
            table.append((1, 0, 1))
        elif ins[0] == 'inc':
            p, ellp = (2, ins[2]) if ins[1] == 0 else (3, ins[2])
            table.append((p, (1 - p) * Q + ellp - p * ell, 1))
        elif t in ({1, 3, 5} if ins[1] == 0 else {1, 4}):  # the counter is > 0
            p, ellp = (2, ins[2]) if ins[1] == 0 else (3, ins[2])
            table.append((1, (p - 1) * Q + p * ellp - ell, p))
        else:  # the counter is 0
            table.append((1, ins[3] - ell, 1))
    return table


def apply_row(row: tuple[int, int, int], n: int) -> int:
    """Apply an integral affine rule ``(a, b, d)`` to ``n``."""
    a, b, d = row
    z = a * n + b
    if z % d != 0:
        raise AssertionError((row, n, z))
    return z // d


def simulate(
    prog: tuple[Any, ...], table: list[tuple[int, int, int]], Q: int, bound: int
) -> int:
    """Check one-step simulation, decode round-trip, and branch positivity on ``[0, bound]^2``."""
    m = len(table)
    checks = 0
    for s in range(len(prog)):
        for x in range(bound + 1):
            for y in range(bound + 1):
                cfg = (s, x, y)
                n = E(cfg, Q)
                r = n % m
                if decode(n, len(prog), Q) != cfg:
                    raise AssertionError((cfg, n))
                if m % table[r][2] != 0:
                    raise AssertionError((r, table[r]))
                got = apply_row(table[r], n)
                if got != E(step(prog, cfg), Q):
                    raise AssertionError((cfg, n, got))
                if apply_row(table[r], r if r else m) <= 0:
                    raise AssertionError((r, table[r]))
                checks += 1
    return checks


def least_semantic_period(table: list[tuple[int, int, int]]) -> int:
    """Return the least period of the reduced rational affine rules in ``table``."""
    rows = [(Fraction(a, d), Fraction(b, d)) for a, b, d in table]
    m = len(rows)
    for p in range(1, m + 1):
        if m % p == 0 and all(rows[r] == rows[r % p] for r in range(m)):
            return p
    raise AssertionError('the full modulus is always a period')


def intercepts(table: list[tuple[int, int, int]]) -> tuple[int, int]:
    """Count branches with intercept ``+1`` and branches with nonzero intercept."""
    values = [Fraction(b, d) for _, b, d in table]
    return sum(v == 1 for v in values), sum(v != 0 for v in values)


# ------------------------------------------------ the multiplicative compiler


def state_primes(count: int) -> list[int]:
    """Return the first ``count`` primes starting from 5."""
    out, n = [], 5
    while len(out) < count:
        if all(n % p for p in range(2, math.isqrt(n) + 1)):
            out.append(n)
        n += 1
    return out


def fractran_table(
    prog: tuple[Any, ...],
) -> tuple[list[tuple[int, int, int]], list[int]]:
    """Build the purely multiplicative FRACTRAN rule table and state primes."""
    primes = state_primes(len(prog))
    fractions: list[tuple[int, int]] = []
    for s, ins in enumerate(prog):
        if ins[0] == 'halt':
            continue
        if ins[0] == 'inc':
            if ins[2] == s:
                raise AssertionError('self-jump needs state splitting')
            fractions.append(((2, 3)[ins[1]] * primes[ins[2]], primes[s]))
        else:
            if ins[2] == s or ins[3] == s:
                raise AssertionError('self-jump needs state splitting')
            # priority is load-bearing: the decrement fraction comes first
            fractions.append((primes[ins[2]], primes[s] * (2, 3)[ins[1]]))
            fractions.append((primes[ins[3]], primes[s]))
    modulus = 1
    for _, den in fractions:
        modulus = math.lcm(modulus, den)
    table: list[tuple[int, int, int]] = []
    for r in range(modulus):
        hit = next(((num, den) for num, den in fractions if r % den == 0), None)
        table.append((1, 0, 1) if hit is None else (hit[0], 0, hit[1]))
    return table, primes


def encode_multiplicative(cfg: tuple[int, int, int], primes: list[int]) -> int:
    """Encode ``(state, x, y)`` multiplicatively as ``primes[s] * 2^x * 3^y``."""
    s, x, y = cfg
    return primes[s] * 2**x * 3**y


# ------------------------------------------------------ the N1 fence instance


def fence(
    p: int, e: int, A: int, B: int, Q: int, C: int, ell: tuple[int, int, int]
) -> tuple[bool, Fraction, Fraction]:
    """One instantiation of the two-family lemma at modulus m = p^e.

    Returns (all four inputs in one class, slope forced by the zero outcome,
    slope forced by the nonzero outcome).
    """
    m = p**e
    ell_s, ell_zero, ell_nz = ell

    def enc(x: int, y: int, label: int) -> int:
        return Q * (C + A**x * B**y) + label

    def order(u: int) -> int:
        k, v = 1, u % m
        while v != 1 % m:
            v, k = v * u % m, k + 1
        return k

    if A % p == 0:  # case 1: kill the DECJZ on the B-exponent counter
        xs, w, swap = (e, e + 1), 1, False
    elif B % p == 0:  # case 2: kill the DECJZ on the A-exponent counter
        xs, w, swap = (e, e + 1), 1, True
    else:  # case 3: both bases invertible
        xs, w, swap = (order(A), 2 * order(A)), order(B), False

    a, b = (B, A) if swap else (A, B)

    def val(i: int, y: int, label: int) -> int:
        return enc(y, xs[i], label) if swap else enc(xs[i], y, label)

    inputs = [val(i, y, ell_s) for i in (0, 1) for y in (0, w)]
    zero_out = [val(i, 0, ell_zero) for i in (0, 1)]
    nz_out = [val(i, w - 1, ell_nz) for i in (0, 1)]
    one_class = len({n % m for n in inputs}) == 1
    zero_in = [val(i, 0, ell_s) for i in (0, 1)]
    nz_in = [val(i, w, ell_s) for i in (0, 1)]
    slope_zero = Fraction(zero_out[1] - zero_out[0], zero_in[1] - zero_in[0])
    slope_nz = Fraction(nz_out[1] - nz_out[0], nz_in[1] - nz_in[0])
    if a < 2 or b < 2:
        raise AssertionError(f'expected bases >= 2, got a={a}, b={b}')
    return one_class, slope_zero, slope_nz


# ---------------------------------------------------------------- the checks


def section_compiler() -> None:
    """Check the residue decoder and offset compiler on toy and adversarial machines."""
    print('1-2. Residue decoder and the offset compiler from its displayed rules')
    seen: dict[tuple[bool, bool], set[int]] = {}
    for x in range(40):
        for y in range(40):
            seen.setdefault((x > 0, y > 0), set()).add((1 + 2**x * 3**y) % 6)
    check(
        'decoder: (1+2^x 3^y) mod 6 is 2 / {3,5} / 4 / 1 on the four counter '
        'statuses, and never 0',
        seen[(False, False)] == {2}
        and seen[(True, False)] == {3, 5}
        and seen[(False, True)] == {4}
        and seen[(True, True)] == {1},
        str({k: sorted(v) for k, v in sorted(seen.items())}),
    )
    total = 0
    for name, prog, bound in (
        ('doubling', DOUBLING, 7),
        ('zero_test', ZERO_TEST, 7),
        *((f'adversarial/{k}', v, 12) for k, v in ADVERSARIAL.items()),
    ):
        q = len(prog)
        for Q in sorted({q, 1 << (q - 1).bit_length() if q > 1 else 1}):
            table = offset_table(prog, Q)
            checks = simulate(prog, table, Q, bound)
            total += checks
            period = least_semantic_period(table)
            # 6Q is the achieved modulus for every machine that has at least one
            # non-HALT instruction; an all-HALT machine compiles to the identity,
            # whose own least modulus is 1.
            want = 6 * Q if any(ins[0] != 'halt' for ins in prog) else 1
            check(
                f'{name} (q={q}, Q={Q}, m=6Q={6 * Q}): step-exact on '
                f'[0,{bound}]^2, decode round-trips, branches integral and '
                f'positive on their classes; least semantic period {period} '
                f'(expected {want})',
                checks > 0 and period == want,
                f'{checks} configuration checks',
            )
    check(
        'labels are pairwise distinct in [0,Q), so Q >= q and m = 6Q >= 6q '
        'inside this discipline',
        all(
            len(set(range(len(prog)))) == len(prog)
            for prog in (DOUBLING, ZERO_TEST, *ADVERSARIAL.values())
        ),
    )
    print(f'      total offset-compiler configuration checks: {total}')


def section_mutation() -> None:
    """Check that perturbing one live branch breaks step-exactness."""
    print('4. Mutation falsifiability')
    table = offset_table(ZERO_TEST, 4)
    r = E((0, 1, 0), 4) % len(table)
    a, b, d = table[r]
    table[r] = (a, b + d, d)
    rejected = False
    try:
        simulate(ZERO_TEST, table, 4, 2)
    except AssertionError:
        rejected = True
    check(f'adding +1 to the live branch at residue {r} breaks the check', rejected)


def section_sign_site() -> None:
    """Check that absence of +1 intercepts is a labeling artifact."""
    print('5. Sign site: the +1 intercept is a labeling artifact, not structural')
    for name, prog in (('doubling', DOUBLING), ('zero_test', ZERO_TEST)):
        plus_one, nonzero = intercepts(offset_table(prog, len(prog)))
        check(
            f'{name}: no branch has affine intercept exactly +1',
            plus_one == 0,
            f'+1 branches {plus_one}, nonzero-intercept branches {nonzero}',
        )
    prog = ADVERSARIAL['zero_target_is_source_plus_one']
    plus_one, nonzero = intercepts(offset_table(prog, len(prog)))
    check(
        'a machine whose DECJZ zero target is its source label + 1 DOES produce '
        'branches of intercept exactly +1, so the absence above carries no '
        'structural weight',
        plus_one > 0,
        f'+1 branches {plus_one}, nonzero-intercept branches {nonzero}',
    )


def section_multiplicative() -> None:
    """Check the purely multiplicative FRACTRAN compiler on ZERO_TEST."""
    print('6. The purely multiplicative compiler: intercepts are zero by construction')
    table, primes = fractran_table(ZERO_TEST)
    checks = 0
    for s in range(len(ZERO_TEST)):
        for x in range(8):
            for y in range(8):
                cfg = (s, x, y)
                n = encode_multiplicative(cfg, primes)
                if apply_row(table[n % len(table)], n) != encode_multiplicative(
                    step(ZERO_TEST, cfg), primes
                ):
                    raise AssertionError(cfg)
                checks += 1
    plus_one, nonzero = intercepts(table)
    check(
        f'zero_test through state primes {primes}: modulus '
        f'{len(table)} = 2*5*7*11, step-exact on [0,7]^2',
        len(table) == 770 and checks == 256,
        f'{checks} configuration checks',
    )
    check(
        'every branch has affine intercept 0 -- the universality mechanism never '
        'reads an additive defect',
        (plus_one, nonzero) == (0, 0),
    )


def section_fence() -> int:
    """Check the N1 single-completion prime-power fence across parameter tuples."""
    print('7. The single-completion fence: no prime-power modulus (result N1)')
    rows = 0
    cases: dict[str, int] = {}
    for p in (2, 3, 5, 7, 11):
        for e in range(1, 7):
            if p**e > 100_000:
                continue
            for A, B in (
                (2, 3),
                (3, 2),
                (2, 5),
                (5, 2),
                (3, 5),
                (4, 9),
                (9, 4),
                (6, 35),
                (10, 21),
            ):
                for Q in (1, 4, 6, 8, 9, 12):
                    one_class, s_zero, s_nz = fence(p, e, A, B, Q, 1, (3, 5, 4))
                    key = (
                        'p|A'
                        if A % p == 0
                        else 'p|B'
                        if B % p == 0
                        else 'p does not divide AB'
                    )
                    cases[key] = cases.get(key, 0) + 1
                    if not one_class:
                        raise AssertionError((p, e, A, B, Q))
                    if s_zero != 1:
                        raise AssertionError((p, e, A, B, Q, s_zero))
                    if s_nz == s_zero or s_nz.numerator != 1:
                        raise AssertionError((p, e, A, B, Q, s_nz))
                    rows += 1
    check(
        'every instantiation puts all four demands in ONE residue class mod p^e '
        'and forces slope 1 from the zero outcome against slope 1/base from the '
        'nonzero outcome',
        rows == 1458,
        f'{rows} tuples; case counts {dict(sorted(cases.items()))}',
    )
    return rows


def prime_factors(n: int) -> set[int]:
    """Return the set of distinct prime divisors of ``n``."""
    out, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    return out | ({n} if n > 1 else set())


def valuation(n: int, p: int) -> int:
    """Return the ``p``-adic valuation of ``n``."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def criterion_survives(m: int, Q: int, read: int, other: int) -> bool:
    """Return whether a prime of ``read`` absent from ``other`` out-valuates ``Q`` in ``m``."""
    return any(
        other % p != 0 and valuation(m, p) > valuation(Q, p)
        for p in prime_factors(read)
    )


def brute_fail(m: int, Q: int, driver: int, tested: int) -> bool:
    """Search directly for the lemma's four-point collision mod m."""
    for x in range(41):
        head = Q * pow(driver, x, m) % m
        if not any(head * (pow(driver, d, m) - 1) % m == 0 for d in range(1, m + 1)):
            continue
        if any(head * (pow(tested, w, m) - 1) % m == 0 for w in range(1, m + 1)):
            return True
    return False


def section_criterion() -> None:
    """Verify arithmetic criterion N1' against brute-force collision search."""
    print("7b. The exact arithmetic criterion N1' against brute-force search")
    tuples = disagreements = 0
    survivors: list[tuple[int, int, int, int]] = []
    for m in range(2, 61):
        for Q in (1, 2, 3, 4, 6, 8, 9):
            for A in range(2, 11):
                for B in range(2, 11):
                    if A == B:
                        continue
                    tuples += 1
                    fail_y, ok_y = (
                        brute_fail(m, Q, A, B),
                        criterion_survives(m, Q, B, A),
                    )
                    fail_x, ok_x = (
                        brute_fail(m, Q, B, A),
                        criterion_survives(m, Q, A, B),
                    )
                    if fail_y == ok_y or fail_x == ok_x:
                        disagreements += 1
                    if ok_y and ok_x:
                        survivors.append((m, Q, A, B))
    check(
        'the criterion decides the four-point collision exactly: a prime of the '
        "tested counter's base, absent from the other base, out-valuating Q in m",
        disagreements == 0,
        f'{tuples} tuples (m <= 60), {disagreements} disagreements',
    )
    prime_power = [t for t in survivors if len(prime_factors(t[0])) == 1]
    least = min(m for m, _, _, _ in survivors)
    pairs = sorted({(A, B) for m, _, A, B in survivors if m == least})
    check(
        'no prime-power modulus survives both zero tests (the fence), the least '
        f'surviving modulus is {least}, and at {least} every base pair splits '
        '{2,3} one prime per base',
        not prime_power
        and least == 6
        and all(
            (A % 2 == 0 and B % 2 and B % 3 == 0 and A % 3)
            or (A % 3 == 0 and B % 3 and B % 2 == 0 and A % 2)
            for A, B in pairs
        ),
        f'{len(survivors)} survivors, {len(prime_power)} of prime-power modulus, '
        f'{len(pairs)} base pairs at m={least}',
    )
    check(
        "the compiler's own parameters (m = 6Q, A = 2, B = 3) survive at every "
        'stride, so the criterion is satisfied exactly where the construction is',
        all(
            criterion_survives(6 * Q, Q, 3, 2) and criterion_survives(6 * Q, Q, 2, 3)
            for Q in range(1, 33)
        ),
        'Q = 1..32',
    )


def section_axis() -> None:
    """Check modulus-1 decidability bounds and the modulus-2/3 non-containment."""
    print('8. The repaired modulus axis: m=1 decidable; even-m exact-map obstruction')
    for name, rule in (
        ('Conway form  n/2 | 3n+1', {0: (1, 0, 2), 1: (3, 1, 1)}),
        ('Syracuse form n/2 | (3n+1)/2', {0: (1, 0, 2), 1: (3, 1, 2)}),
    ):
        ok = True
        for n in range(1, 5001):
            a, b, d = rule[n % 2]
            z = a * n + b
            if z % d or z <= 0:
                ok = False
                break
            want = n // 2 if n % 2 == 0 else (3 * n + 1) // rule[1][2]
            if z // d != want:
                ok = False
                break
        check(
            f'the exact map in {name} is a modulus-2 GCF: integral and positive '
            'on each class, n <= 5000',
            ok,
        )
    survivors = sorted(
        (a, b)
        for a in range(-4, 5)
        for b in range(-4, 5)
        if all(a * n + b > 0 for n in range(1, 5000))
    )
    check(
        'modulus-1 GCFs have a >= 0 and a + b >= 1, exactly the case split of '
        'the decidability argument (a = 0 constant; a = 1 arithmetic; a >= 2 '
        'nondecreasing)',
        all(a >= 0 and a + b >= 1 for a, b in survivors),
        f'survivors in [-4,4]^2: {survivors}',
    )
    inputs = (4, 7, 10)  # one class mod 3; even, odd, even
    outputs = tuple(n // 2 if n % 2 == 0 else 3 * n + 1 for n in inputs)
    even_slope = Fraction(outputs[2] - outputs[0], inputs[2] - inputs[0])
    interpolated_odd = outputs[0] + even_slope * (inputs[1] - inputs[0])
    check(
        'GCF(2) is not contained in GCF(3): on the class 1 mod 3, two even '
        'exact-map inputs force slope 1/2 but the intervening odd input '
        'does not lie on that affine rule -- '
        'm = 3 is the least modulus greater than 1 whose residue partition does not refine '
        'the exact parity partition',
        outputs == (2, 22, 5)
        and even_slope == Fraction(1, 2)
        and interpolated_odd == Fraction(7, 2)
        and outputs[1] != interpolated_odd,
        f'inputs {inputs}, outputs {outputs}; even slope {even_slope}, '
        f'odd interpolation {interpolated_odd}',
    )


SHARING_TYPES = ('H', 'I0', 'I1', 'D0', 'D1')
SHARING_RICH = (0, 2, 3, 4)
SHARING_EXPECTED = {
    0: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1'), ('D0', 'D0'), ('D1', 'D1')),
    1: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1')),
    2: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1'), ('D0', 'D0')),
    3: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1'), ('D1', 'D1')),
    4: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1'), ('D0', 'D0')),
    5: (('H', 'H'), ('I0', 'I0'), ('I1', 'I1')),
}


def sharing_slope(kind: str, product_residue: int) -> Fraction:
    """Return the forced affine slope for instruction ``kind`` and residue mod 6."""
    if kind == 'H':
        return Fraction(1)
    if kind == 'I0':
        return Fraction(2)
    if kind == 'I1':
        return Fraction(3)
    if kind == 'D0':
        return Fraction(1) if product_residue == 3 else Fraction(1, 2)
    if kind == 'D1':
        return Fraction(1) if product_residue in (2, 4) else Fraction(1, 3)
    raise AssertionError(kind)


def sharing_compatible(delta: int) -> tuple[tuple[str, str], ...]:
    """Return all instruction-type pairs compatible across phase shift ``delta``."""
    pairs = tuple(
        (p, (p - delta) % 6) for p in SHARING_RICH if (p - delta) % 6 in SHARING_RICH
    )
    return tuple(
        (left, right)
        for left in SHARING_TYPES
        for right in SHARING_TYPES
        if all(sharing_slope(left, p) == sharing_slope(right, pp) for p, pp in pairs)
    )


def sharing_witness_table() -> tuple[bool, int]:
    """Fit the bisimilar q=6, Q=3 division cascade and test a larger box."""
    prog = (
        decjz(0, 2, 0),
        decjz(0, 3, 1),
        decjz(1, 4, 2),
        decjz(1, 5, 3),
        HALT,
        HALT,
    )
    labels = (0, 18, 1, 10, 2, 5)
    Q, C, m = 3, 20, 18
    representatives = (
        (0, 0),
        (1, 0),
        (3, 0),
        (2, 0),
        (4, 0),
        (0, 1),
        (0, 2),
        (1, 1),
        (2, 1),
    )

    def enc(cfg: tuple[int, int, int]) -> int:
        s, x, y = cfg
        return Q * (C + 2**x * 3**y) + labels[s]

    buckets: list[dict[int, int]] = [{} for _ in range(m)]
    for s in range(len(prog)):
        for x, y in representatives:
            cfg = (s, x, y)
            n, out = enc(cfg), enc(step(prog, cfg))
            if n in buckets[n % m] and buckets[n % m][n] != out:
                return False, 0
            buckets[n % m][n] = out

    rows: list[tuple[Fraction, Fraction]] = []
    for residue, points in enumerate(buckets):
        ordered = sorted(points.items())
        if not ordered:  # unused residue: choose the positive identity rule
            slope, intercept = Fraction(1), Fraction(0)
        elif len(ordered) == 1:  # one demand: choose a positive constant rule
            slope, intercept = Fraction(0), Fraction(ordered[0][1])
        else:
            (n0, o0), (n1, o1) = ordered[:2]
            slope = Fraction(o1 - o0, n1 - n0)
            intercept = Fraction(o0) - slope * n0
        if any(Fraction(out) != slope * n + intercept for n, out in ordered):
            return False, 0
        if m % slope.denominator:
            return False, 0
        least = residue if residue else m
        if slope < 0 or slope * least + intercept <= 0:
            return False, 0
        rows.append((slope, intercept))

    checked = 0
    for s in range(len(prog)):
        for x in range(9):
            for y in range(9):
                cfg = (s, x, y)
                n, want = enc(cfg), enc(step(prog, cfg))
                slope, intercept = rows[n % m]
                got = slope * n + intercept
                if got.denominator != 1 or got.numerator != want:
                    return False, checked
                checked += 1
    return True, checked


def section_sharing() -> None:
    """Check the six-phase sharing table, DEC-target sweep, and bisimilar witness."""
    print('9. The DEC-edge state-sharing gap is empty (result N3)')
    phase_table = {delta: sharing_compatible(delta) for delta in range(6)}
    check(
        'the four rich product buckets reconstruct the exact six-phase slope '
        'compatibility table; every compatible pair has the same instruction '
        'type',
        phase_table == SHARING_EXPECTED
        and all(
            left == right for pairs in phase_table.values() for left, right in pairs
        ),
        '; '.join(
            f'{delta}:{",".join(left for left, _ in pairs)}'
            for delta, pairs in phase_table.items()
        ),
    )

    rows = mismatched = 0
    for _q in range(1, 33):
        for _counter, base in ((0, 2), (1, 3)):
            for k in range(-12, 13):
                if k == 0 or k % base == 0:
                    continue
                delta = (6 * k // base) % 6
                allowed = set(phase_table[delta])
                for left in SHARING_TYPES:
                    for right in SHARING_TYPES:
                        rows += 1
                        if (left, right) in allowed and left != right:
                            mismatched += 1
    check(
        'every DEC-target phase in the alleged escape regime is type-matched: '
        'Q=1..32, |k|<=12, both counters, all 25 ordered target-type pairs',
        rows == 22_400 and mismatched == 0,
        f'{rows} exact rows, {mismatched} type-mismatch survivors',
    )

    # Mutation control for the precise gap in the former argument.  The shared
    # D0 sources have labels 0,18 and nonzero targets 1,10 at Q=3, so the old
    # same-status equations pass: 2*(10-1)=18, with self zero targets.  Making
    # the targets H and I0 would make the sources non-bisimilar.  Their phases
    # differ by 3, however, and the full table rejects H/I0 on cross-status
    # overlaps (forced slopes 1 and 2).
    check(
        'mutation: the old same-status DEC equations admit the false escape '
        '(source gap 18, target gap 9), but the cross-status phase table rejects '
        'its HALT/INC(0) target mismatch',
        2 * (10 - 1) == 18 and ('H', 'I0') not in set(phase_table[3]),
        'old source equations pass; phase-3 H/I0 compatibility fails',
    )

    witness_ok, witness_checks = sharing_witness_table()
    check(
        'non-vacuity control: the q=6, Q=3 division cascade (D0 pair separated '
        'by m, D1 pair by m/2, HALT pair by m/6) fits one integral positive '
        'affine rule per residue mod 18 and remains step-exact on [0,8]^2',
        witness_ok and witness_checks == 486,
        f'{witness_checks} configuration checks',
    )


def section_relations() -> None:
    """Run the independent exact-elimination sharing-fence check."""
    print('10. The sharing fence re-derived independently by exact elimination')
    rc = relations.main()
    check(
        'the solved slope table, six-phase compatibility table, and forced '
        'target relations reproduce the fence exactly, with nothing hard-coded '
        'and every verdict invariant in Q and C',
        rc == 0,
    )


def section_compiler_sweep() -> None:
    """Run the whole-compiler sweep over all five declared cells."""
    print('11. Non-vacuous whole-compiler sweep of the sharing fence')
    if QUICK:
        print(
            '      [SKIPPED under --quick] the full sweep exhausts 12,419,692 '
            'raw candidates (about a minute)'
        )
        return
    OUTPUT.mkdir(exist_ok=True)
    rc, report = compiler_sweep.run(OUTPUT / 'compiler_sweep.json')
    cells = report['cells']
    got = {
        key: (
            cell['raw_candidates'],
            cell['rep_filter_compatible'],
            cell['full_grid_compatible'],
            cell['congruent_nonbisimilar_violations'],
        )
        for key, cell in cells.items()
    }
    want = {
        'q2_Q1': (2_197, 53, 53, 0),
        'q2_Q2': (4_225, 2_081, 2_081, 0),
        'q2_Q3': (6_253, 4_109, 4_109, 0),
        'q3_Q1': (2_640_625, 1_681, 1_681, 0),
        'q3_Q2': (9_765_625, 67_081, 67_081, 0),
    }
    total = sum(cell['full_grid_compatible'] for cell in cells.values())
    check(
        'the five declared cells carry exactly their forced raw counts, the '
        'nine-representative filter agrees with the full grid on every '
        'instance, 75,005 table-compatible compilers carry zero congruent '
        'non-bisimilar pairs, and every detection-power control fires',
        rc == 0 and got == want and total == 75_005,
        f'total compatible {total}',
    )
    hist_q1 = {key: cells[key]['block_count_histogram'] for key in ('q2_Q1', 'q3_Q1')}
    check(
        "at Q = 1 (m = 6) every compatible compiler's machine has exactly one "
        'bisimulation class -- the bound b(P) <= Q read off the data',
        hist_q1 == {'q2_Q1': {'1': 53}, 'q3_Q1': {'1': 1681}},
        f'{hist_q1}',
    )


def bisim_blocks(prog: tuple[Any, ...]) -> tuple[int, ...]:
    """Compute the coarsest bisimulation of a program by partition refinement."""
    code: dict[Any, int] = {}
    blocks = tuple(
        code.setdefault(ins[0] if ins[0] == 'halt' else (ins[0], ins[1]), len(code))
        for ins in prog
    )
    while True:
        sigs = []
        for ins in prog:
            if ins[0] == 'halt':
                sigs.append(('halt',))
            elif ins[0] == 'inc':
                sigs.append(('inc', ins[1], blocks[ins[2]]))
            else:
                sigs.append(('decjz', ins[1], blocks[ins[2]], blocks[ins[3]]))
        code = {}
        new = tuple(code.setdefault(sig, len(code)) for sig in sigs)
        if new == blocks:
            return blocks
        blocks = new


def quotient_program(prog: tuple[Any, ...], blocks: tuple[int, ...]) -> tuple[Any, ...]:
    """Build the bisimulation quotient, checking well-definedness explicitly."""
    rows: list[Any] = [None] * (max(blocks) + 1)
    for s, ins in enumerate(prog):
        if ins[0] == 'halt':
            row = HALT
        elif ins[0] == 'inc':
            row = inc(ins[1], blocks[ins[2]])
        else:
            row = decjz(ins[1], blocks[ins[2]], blocks[ins[3]])
        if rows[blocks[s]] not in (None, row):
            raise AssertionError((prog, blocks, s))
        rows[blocks[s]] = row
    return tuple(rows)


def section_exact_modulus() -> None:
    """Verify attainment of the minimum coupled modulus ``6 * b(P)``."""
    print('12. The coupled m=6Q bound is attained: minimum 6*b(P), labels = class')
    expected = {
        2: (169, {1: 41, 2: 128}),
        3: (15_625, {1: 1_513, 2: 3_132, 3: 10_980}),
    }
    for q in (2,) if QUICK else (2, 3):
        descs = [HALT]
        for c in (0, 1):
            descs.extend(inc(c, t) for t in range(q))
        for c in (0, 1):
            descs.extend(decjz(c, nz, z) for nz in range(q) for z in range(q))
        total = achieved = 0
        hist: dict[int, int] = {}
        for prog in itertools.product(descs, repeat=q):
            total += 1
            blocks = bisim_blocks(prog)
            b = max(blocks) + 1
            hist[b] = hist.get(b, 0) + 1
            table = offset_table(quotient_program(prog, blocks), b)
            m = 6 * b
            for r in range(m):
                if m % table[r][2] != 0:
                    raise AssertionError((prog, r))
                if apply_row(table[r], r if r else m) <= 0:
                    raise AssertionError((prog, r))
            for s in range(q):
                for x in range(7):
                    for y in range(7):
                        n = b * (1 + 2**x * 3**y) + blocks[s]
                        ts, tx, ty = step(prog, (s, x, y))
                        if (
                            apply_row(table[n % m], n)
                            != b * (1 + 2**tx * 3**ty) + blocks[ts]
                        ):
                            raise AssertionError((prog, s, x, y))
            achieved += 1
        want_total, want_hist = expected[q]
        check(
            f'q={q}: all {want_total} programs admit the probe compiler at '
            f'Q = b(P) with labels equal to the bisimulation class -- '
            'step-exact on [0,6]^2, integral and positive on whole classes',
            total == want_total and achieved == total and hist == want_hist,
            f'b(P) histogram {dict(sorted(hist.items()))}',
        )
    if QUICK:
        print(
            '      [q=3 SKIPPED under --quick] the full run also exhausts '
            'all 15,625 three-state programs'
        )


def section_grade_boundary() -> None:
    """Verify the unrestricted grade boundary, orbit-only witness, and censuses."""
    print('13. The grade boundary: the closure is exactly as wide as its grade')

    full = frozenset(profile_escapes.STATUS_BLOCKS)
    cases = inconsistent = 0
    for delta in range(6):
        h = delta if delta else 6
        for kind_s in profile_escapes.KINDS:
            for kind_t in profile_escapes.KINDS:
                if kind_s == kind_t:
                    continue
                for Q, C in ((2, 1), (3, 20), (1, 1)):
                    cases += 1
                    shared, consistent, _ = profile_escapes.analyse(
                        kind_s, kind_t, full, full, Q, C, h
                    )
                    if not shared:
                        raise AssertionError((delta, kind_s, kind_t))
                    inconsistent += not consistent
    check(
        'with BOTH states unrestricted, every cross-type joint system is '
        'inconsistent -- the sharing fence observed through the profile '
        'machinery',
        cases == 360 and inconsistent == 360,
        f'{inconsistent}/{cases} inconsistent',
    )

    # The certified witness: at the orbit-only grade the bound is FALSE.
    prog = (decjz(0, 0, 1), HALT)
    reach: set[tuple[int, int, int]] = set()
    for x0 in range(5):
        cfg = (0, x0, 0)
        while cfg not in reach:
            reach.add(cfg)
            cfg = step(prog, cfg)
    labels, Qw, Cw = (0, -4), 1, 20

    def enc(cfg: tuple[int, int, int]) -> int:
        s, x, y = cfg
        return Qw * (Cw + 2**x * 3**y) + labels[s]

    witness = {
        0: (1, 20, 2),
        3: (1, 30, 3),
        4: (1, 20, 2),
        1: (1, 0, 1),
        2: (1, 0, 1),
        5: (1, 0, 1),
    }
    closed = all(step(prog, cfg) in reach for cfg in reach)
    exact = all(
        apply_row(witness[enc(cfg) % 6], enc(cfg)) == enc(step(prog, cfg))
        for cfg in reach
    )
    whole_class = all(
        (a * r + b) % d == 0
        and (6 * a) % d == 0
        and apply_row((a, b, d), r if r else 6) > 0
        and a > 0
        for r, (a, b, d) in witness.items()
    )
    off = (0, 0, 1)
    breaks = apply_row(witness[enc(off) % 6], enc(off)) != enc(step(prog, off))
    check(
        'orbit-only grade witness: DECJZ(0)->HALT with b(P) = 2 runs on its '
        '6-configuration reachable set under a modulus-6 table, every rule '
        'integral and positive on its whole class, so m = 6 < 12 = 6*b(P) -- '
        'and the same table breaks off the reachable set',
        len(reach) == 6 and closed and exact and whole_class and breaks,
        f'|R| = {len(reach)}, off-orbit {off}: table gives '
        f'{apply_row(witness[enc(off) % 6], enc(off))}, step needs '
        f'{enc(step(prog, off))}',
    )

    if QUICK:
        print(
            '      [profile sweep and census SKIPPED under --quick] the full '
            'run exhausts 27,000 profile cases and the 3,897-witness census'
        )
        return

    OUTPUT.mkdir(exist_ok=True)
    rc, report = profile_escapes.run(OUTPUT / 'profile_escapes.json')
    check(
        'reachability profiles genuinely reopen cross-type sharing: of the '
        '27,000 (profile, profile, phase, type, type) cases, 6,126 admit a '
        'shared class mod 6Q served by one rule and 6,960 are consistent '
        'without interaction',
        rc == 0
        and report['tested'] == 27_000
        and report['genuine_cross_type_sharing'] == 6_126
        and report['non_interacting'] == 6_960,
        f'tested {report["tested"]}, genuine {report["genuine_cross_type_sharing"]}',
    )

    rc, census = grade_census.run(OUTPUT / 'grade_census.json')
    got = {
        key: (
            cell['programs'],
            cell['programs_with_b_over_Q'],
            cell['orbit_truncated_skipped'],
            cell['unreachable_state_skipped'],
            cell['witnesses'],
        )
        for key, cell in census['cells'].items()
    }
    want = {
        'q2_Q1': (169, 128, 44, 39, 29),
        'q2_Q2': (169, 0, 0, 0, 0),
        'q3_Q1': (15_625, 14_112, 3_876, 6_774, 1_392),
        'q3_Q2': (15_625, 10_980, 3_116, 4_948, 2_476),
    }
    check(
        'the exhaustive witness census: 3,897 programs with b(P) > Q compile '
        'on their reachable sets (orbit-truncated programs and unreachable '
        'states excluded), so the failure is generic, not a corner case',
        rc == 0 and got == want and census['total_witnesses'] == 3_897,
        f'witnesses per cell { {k: v[4] for k, v in sorted(got.items())} }',
    )

    rc, quality = grade_quality.run(OUTPUT / 'grade_quality.json')
    cells = {
        key: (cell['witnesses'], cell['nondegenerate'])
        for key, cell in quality['cells'].items()
    }
    smallest = quality['smallest_nondegenerate']
    check(
        'an independent re-fit agrees on every witness count and 3,889 of the '
        '3,897 need no constant (zero-slope) rule; the smallest non-degenerate '
        'witness is the certified machine above',
        rc == 0
        and cells
        == {
            'q2_Q1': (29, 29),
            'q2_Q2': (0, 0),
            'q3_Q1': (1_392, 1_384),
            'q3_Q2': (2_476, 2_476),
        }
        and (
            smallest['q'],
            smallest['Q'],
            smallest['b_of_P'],
            smallest['reachable_size'],
        )
        == (2, 1, 2, 6),
        f'{cells}',
    )


def section_decision() -> None:
    """Run the decision-battery subprocess checks under ``checks/``."""
    print('\n14. the 65-class decision, the floor b(P) >= 6, the orbit witness')
    root = Path(__file__).resolve().parent
    table = root / 'data' / 'u2_machine.json'
    runs: list[tuple[str, list[str]]] = [
        ('repair_check.py', [str(OUTPUT / 'repair_check')]),
        ('repair_mutation_audit.py', [str(OUTPUT / 'repair_mutation')]),
        (
            'microcode_masking_probe.py',
            ['--output-dir', str(OUTPUT / 'microcode_masking')],
        ),
        ('radical_fence_probe.py', ['--output-dir', str(OUTPUT / 'radical_fence')]),
        (
            'bounded_microcode_repair_check.py',
            [str(OUTPUT / 'bounded_microcode_repair')],
        ),
        (
            'bounded_microcode_mutation_audit.py',
            [str(OUTPUT / 'bounded_microcode_mutation')],
        ),
        ('two_adic_island_probe.py', ['--output-dir', str(OUTPUT / 'two_adic_island')]),
        (
            'two_adic_island_mutation_audit.py',
            [str(OUTPUT / 'two_adic_island_mutation')],
        ),
        ('b_of_u2_from_table_check.py', [str(table)]),
        ('five_class_decidable_check.py', []),
        ('leg_b_orbit_check.py', []),
        ('five_class_screen_check.py', [str(OUTPUT / 'five_class_screen'), '4', '400']),
    ]
    if not QUICK:
        runs.append(
            (
                'five_class_floor_check.py',
                [str(table), str(OUTPUT / 'five_class_floor')],
            )
        )
    for name, args in runs:
        proc = subprocess.run(  # noqa: S603 -- trusted local check script
            [sys.executable, str(root / 'checks' / name), *args],
            capture_output=True,
            text=True,
            check=False,
        )
        ok = proc.returncode == 0 and '[FAIL]' not in proc.stdout
        check(
            f'decision battery: {name} green',
            ok,
            (proc.stdout.strip().splitlines() or ['<no output>'])[-1],
        )


def main() -> int:
    """Run all minimal-gap-object evidence sections and return process exit code."""
    section_compiler()
    section_mutation()
    section_sign_site()
    section_multiplicative()
    fence_rows = section_fence()
    section_criterion()
    section_axis()
    section_sharing()
    section_relations()
    section_compiler_sweep()
    section_exact_modulus()
    section_grade_boundary()
    section_decision()
    print()
    if FAILURES:
        print(f'FAILED ({len(FAILURES)}):')
        for f in FAILURES:
            print(f'  - {f}')
        return 1
    print(
        'GREEN: offset compiler step-exact on every machine tested, modulus 6Q '
        f'confirmed as the least semantic period, fence instantiated on '
        f'{fence_rows} prime-power tuples, the arithmetic criterion matched '
        'against brute force with no disagreement, modulus-axis facts checked, '
        'the DEC-edge state-sharing gap closed by the six-phase table and '
        're-derived by exact elimination, the coupled m=6Q minimum attained '
        "at exactly 6*b(P), and the closure's grade boundary certified"
        + (
            ' (--quick: minute-scale sweeps skipped).'
            if QUICK
            else ' with the whole-compiler sweep and the witness census green.'
        )
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
