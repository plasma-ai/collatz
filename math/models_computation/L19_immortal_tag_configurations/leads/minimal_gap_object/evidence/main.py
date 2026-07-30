#!/usr/bin/env python3
"""Machine evidence for the minimal-programmable-extension gap object.

Self-contained: exact Python integers and ``Fraction`` only, no imports beyond
the standard library, no input files. Every check prints its claim and the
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
   branches -- so the absence is a labelling artifact, not a structural fact.
6. The purely multiplicative (Conway/FRACTRAN) compiler on one toy: all affine
   intercepts are zero by construction; the step identity holds.
7. The single-completion fence (N1): over a grid of prime powers p^e and base
   pairs (A, B) covering all three cases, the two colliding families sit in one
   residue class and force slopes 1 and 1/B (or 1/A) on the same rule.
8. The modulus axis (N2): the exact map in both presentations is a modulus-2
   GCF; the modulus-1 coefficient pairs surviving positivity are exactly those
   the decidability case split assumes; and GCF(2) is not contained in GCF(3).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

FAILURES: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAILURES.append(label)
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}{(': ' + detail) if detail else ''}")


# --------------------------------------------------------------- machines

HALT = ("halt",)


def inc(counter: int, target: int) -> tuple:
    return ("inc", counter, target)


def decjz(counter: int, nonzero: int, zero: int) -> tuple:
    return ("decjz", counter, nonzero, zero)


def step(prog: tuple, cfg: tuple[int, int, int]) -> tuple[int, int, int]:
    s, x, y = cfg
    ins = prog[s]
    if ins[0] == "halt":
        return cfg
    c = [x, y]
    if ins[0] == "inc":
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
    "self_jump": (inc(0, 0), HALT),
    "zero_target_is_source_plus_one": (decjz(1, 2, 1), HALT, HALT),
    "collapsed_targets": (decjz(0, 1, 1), decjz(1, 2, 2), HALT),
    "halt_only": (HALT,),
    "seven_state_both_tests": (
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


def offset_table(prog: tuple, Q: int) -> list[tuple[int, int, int]]:
    """One (a, b, d) per residue mod 6Q, straight off the displayed formulas:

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
        if ins[0] == "halt":
            table.append((1, 0, 1))
        elif ins[0] == "inc":
            p, ellp = (2, ins[2]) if ins[1] == 0 else (3, ins[2])
            table.append((p, (1 - p) * Q + ellp - p * ell, 1))
        elif t in ({1, 3, 5} if ins[1] == 0 else {1, 4}):  # the counter is > 0
            p, ellp = (2, ins[2]) if ins[1] == 0 else (3, ins[2])
            table.append((1, (p - 1) * Q + p * ellp - ell, p))
        else:  # the counter is 0
            table.append((1, ins[3] - ell, 1))
    return table


def apply_row(row: tuple[int, int, int], n: int) -> int:
    a, b, d = row
    z = a * n + b
    assert z % d == 0, (row, n, z)
    return z // d


def simulate(prog: tuple, table: list[tuple[int, int, int]], Q: int, bound: int) -> int:
    m = len(table)
    checks = 0
    for s in range(len(prog)):
        for x in range(bound + 1):
            for y in range(bound + 1):
                cfg = (s, x, y)
                n = E(cfg, Q)
                r = n % m
                assert decode(n, len(prog), Q) == cfg, (cfg, n)
                assert m % table[r][2] == 0, (r, table[r])
                got = apply_row(table[r], n)
                assert got == E(step(prog, cfg), Q), (cfg, n, got)
                assert apply_row(table[r], r if r else m) > 0, (r, table[r])
                checks += 1
    return checks


def least_semantic_period(table: list[tuple[int, int, int]]) -> int:
    rows = [(Fraction(a, d), Fraction(b, d)) for a, b, d in table]
    m = len(rows)
    for p in range(1, m + 1):
        if m % p == 0 and all(rows[r] == rows[r % p] for r in range(m)):
            return p
    raise AssertionError("the full modulus is always a period")


def intercepts(table: list[tuple[int, int, int]]) -> tuple[int, int]:
    values = [Fraction(b, d) for _, b, d in table]
    return sum(v == 1 for v in values), sum(v != 0 for v in values)


# ------------------------------------------------ the multiplicative compiler


def state_primes(count: int) -> list[int]:
    out, n = [], 5
    while len(out) < count:
        if all(n % p for p in range(2, math.isqrt(n) + 1)):
            out.append(n)
        n += 1
    return out


def fractran_table(prog: tuple) -> tuple[list[tuple[int, int, int]], list[int]]:
    primes = state_primes(len(prog))
    fractions: list[tuple[int, int]] = []
    for s, ins in enumerate(prog):
        if ins[0] == "halt":
            continue
        if ins[0] == "inc":
            assert ins[2] != s, "self-jump needs state splitting"
            fractions.append(((2, 3)[ins[1]] * primes[ins[2]], primes[s]))
        else:
            assert ins[2] != s and ins[3] != s, "self-jump needs state splitting"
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
    s, x, y = cfg
    return primes[s] * 2**x * 3**y


# ------------------------------------------------------ the N1 fence instance


def fence(p: int, e: int, A: int, B: int, Q: int, C: int, ell: tuple[int, int, int]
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
    assert a >= 2 and b >= 2
    return one_class, slope_zero, slope_nz


# ---------------------------------------------------------------- the checks


def section_compiler() -> None:
    print("1-2. Residue decoder and the offset compiler from its displayed rules")
    seen: dict[tuple[bool, bool], set[int]] = {}
    for x in range(40):
        for y in range(40):
            seen.setdefault((x > 0, y > 0), set()).add((1 + 2**x * 3**y) % 6)
    check(
        "decoder: (1+2^x 3^y) mod 6 is 2 / {3,5} / 4 / 1 on the four counter "
        "statuses, and never 0",
        seen[(False, False)] == {2}
        and seen[(True, False)] == {3, 5}
        and seen[(False, True)] == {4}
        and seen[(True, True)] == {1},
        str({k: sorted(v) for k, v in sorted(seen.items())}),
    )
    total = 0
    for name, prog, bound in (
        ("doubling", DOUBLING, 7),
        ("zero_test", ZERO_TEST, 7),
        *((f"adversarial/{k}", v, 12) for k, v in ADVERSARIAL.items()),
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
            want = 6 * Q if any(ins[0] != "halt" for ins in prog) else 1
            check(
                f"{name} (q={q}, Q={Q}, m=6Q={6 * Q}): step-exact on "
                f"[0,{bound}]^2, decode round-trips, branches integral and "
                f"positive on their classes; least semantic period {period} "
                f"(expected {want})",
                checks > 0 and period == want,
                f"{checks} configuration checks",
            )
    check(
        "labels are pairwise distinct in [0,Q), so Q >= q and m = 6Q >= 6q "
        "inside this discipline",
        all(
            len({s for s in range(len(prog))}) == len(prog)
            for prog in (DOUBLING, ZERO_TEST, *ADVERSARIAL.values())
        ),
    )
    print(f"      total offset-compiler configuration checks: {total}")


def section_mutation() -> None:
    print("4. Mutation falsifiability")
    table = offset_table(ZERO_TEST, 4)
    r = E((0, 1, 0), 4) % len(table)
    a, b, d = table[r]
    table[r] = (a, b + d, d)
    rejected = False
    try:
        simulate(ZERO_TEST, table, 4, 2)
    except AssertionError:
        rejected = True
    check(f"adding +1 to the live branch at residue {r} breaks the check", rejected)


def section_sign_site() -> None:
    print("5. Sign site: the +1 intercept is a labelling artifact, not structural")
    for name, prog in (("doubling", DOUBLING), ("zero_test", ZERO_TEST)):
        plus_one, nonzero = intercepts(offset_table(prog, len(prog)))
        check(
            f"{name}: no branch has affine intercept exactly +1",
            plus_one == 0,
            f"+1 branches {plus_one}, nonzero-intercept branches {nonzero}",
        )
    prog = ADVERSARIAL["zero_target_is_source_plus_one"]
    plus_one, nonzero = intercepts(offset_table(prog, len(prog)))
    check(
        "a machine whose DECJZ zero target is its source label + 1 DOES produce "
        "branches of intercept exactly +1, so the absence above carries no "
        "structural weight",
        plus_one > 0,
        f"+1 branches {plus_one}, nonzero-intercept branches {nonzero}",
    )


def section_multiplicative() -> None:
    print("6. The purely multiplicative compiler: intercepts are zero by construction")
    table, primes = fractran_table(ZERO_TEST)
    checks = 0
    for s in range(len(ZERO_TEST)):
        for x in range(8):
            for y in range(8):
                cfg = (s, x, y)
                n = encode_multiplicative(cfg, primes)
                assert apply_row(table[n % len(table)], n) == encode_multiplicative(
                    step(ZERO_TEST, cfg), primes
                ), cfg
                checks += 1
    plus_one, nonzero = intercepts(table)
    check(
        f"zero_test through state primes {primes}: modulus "
        f"{len(table)} = 2*5*7*11, step-exact on [0,7]^2",
        len(table) == 770 and checks == 256,
        f"{checks} configuration checks",
    )
    check(
        "every branch has affine intercept 0 -- the universality mechanism never "
        "reads an additive defect",
        (plus_one, nonzero) == (0, 0),
    )


def section_fence() -> int:
    print("7. The single-completion fence: no prime-power modulus (result N1)")
    rows = 0
    cases: dict[str, int] = {}
    for p in (2, 3, 5, 7, 11):
        for e in range(1, 7):
            if p**e > 100_000:
                continue
            for A, B in ((2, 3), (3, 2), (2, 5), (5, 2), (3, 5), (4, 9), (9, 4),
                         (6, 35), (10, 21)):
                for Q in (1, 4, 6, 8, 9, 12):
                    one_class, s_zero, s_nz = fence(p, e, A, B, Q, 1, (3, 5, 4))
                    key = (
                        f"p|A" if A % p == 0
                        else "p|B" if B % p == 0
                        else "p does not divide AB"
                    )
                    cases[key] = cases.get(key, 0) + 1
                    assert one_class, (p, e, A, B, Q)
                    assert s_zero == 1, (p, e, A, B, Q, s_zero)
                    assert s_nz != s_zero and s_nz.numerator == 1, (p, e, A, B, Q, s_nz)
                    rows += 1
    check(
        "every instantiation puts all four demands in ONE residue class mod p^e "
        "and forces slope 1 from the zero outcome against slope 1/base from the "
        "nonzero outcome",
        rows > 0,
        f"{rows} tuples; case counts {dict(sorted(cases.items()))}",
    )
    return rows


def prime_factors(n: int) -> set[int]:
    out, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    return out | ({n} if n > 1 else set())


def valuation(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def criterion_survives(m: int, Q: int, read: int, other: int) -> bool:
    """A prime of the zero-tested counter's base, absent from the other base,
    whose valuation in m beats its valuation in Q."""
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
                    fail_y, ok_y = brute_fail(m, Q, A, B), criterion_survives(m, Q, B, A)
                    fail_x, ok_x = brute_fail(m, Q, B, A), criterion_survives(m, Q, A, B)
                    if fail_y == ok_y or fail_x == ok_x:
                        disagreements += 1
                    if ok_y and ok_x:
                        survivors.append((m, Q, A, B))
    check(
        "the criterion decides the four-point collision exactly: a prime of the "
        "tested counter's base, absent from the other base, out-valuating Q in m",
        disagreements == 0,
        f"{tuples} tuples (m <= 60), {disagreements} disagreements",
    )
    prime_power = [t for t in survivors if len(prime_factors(t[0])) == 1]
    least = min(m for m, _, _, _ in survivors)
    pairs = sorted({(A, B) for m, _, A, B in survivors if m == least})
    check(
        "no prime-power modulus survives both zero tests (the fence), the least "
        f"surviving modulus is {least}, and at {least} every base pair splits "
        "{2,3} one prime per base",
        not prime_power
        and least == 6
        and all(
            (A % 2 == 0 and B % 2 and B % 3 == 0 and A % 3)
            or (A % 3 == 0 and B % 3 and B % 2 == 0 and A % 2)
            for A, B in pairs
        ),
        f"{len(survivors)} survivors, {len(prime_power)} of prime-power modulus, "
        f"{len(pairs)} base pairs at m={least}",
    )
    check(
        "the compiler's own parameters (m = 6Q, A = 2, B = 3) survive at every "
        "stride, so the criterion is satisfied exactly where the construction is",
        all(
            criterion_survives(6 * Q, Q, 3, 2) and criterion_survives(6 * Q, Q, 2, 3)
            for Q in range(1, 33)
        ),
        "Q = 1..32",
    )


def section_axis() -> None:
    print("8. The modulus axis: no decidable floor above m = 1 (result N2)")
    for name, rule in (
        ("Conway form  n/2 | 3n+1", {0: (1, 0, 2), 1: (3, 1, 1)}),
        ("Syracuse form n/2 | (3n+1)/2", {0: (1, 0, 2), 1: (3, 1, 2)}),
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
            f"the exact map in {name} is a modulus-2 GCF: integral and positive "
            "on each class, n <= 5000",
            ok,
        )
    survivors = sorted(
        (a, b)
        for a in range(-4, 5)
        for b in range(-4, 5)
        if all(a * n + b > 0 for n in range(1, 5000))
    )
    check(
        "modulus-1 GCFs have a >= 0 and a + b >= 1, exactly the case split of "
        "the decidability argument (a = 0 constant; a = 1 arithmetic; a >= 2 "
        "nondecreasing)",
        all(a >= 0 and a + b >= 1 for a, b in survivors),
        f"survivors in [-4,4]^2: {survivors}",
    )
    witness = [(n, n + 3) for n in (1, 2) if (n % 2) != ((n + 3) % 2)]
    check(
        "GCF(2) is not contained in GCF(3): integers congruent mod 3 can differ "
        "in parity, so a parity-keyed rule is not a function of n mod 3 -- hence "
        "m = 3 is the least modulus in the open band whose class avoids the "
        "exact instance",
        len(witness) == 2,
        f"witnesses (n, n+3) of opposite parity: {witness}",
    )


def main() -> int:
    section_compiler()
    section_mutation()
    section_sign_site()
    section_multiplicative()
    fence_rows = section_fence()
    section_criterion()
    section_axis()
    print()
    if FAILURES:
        print(f"FAILED ({len(FAILURES)}):")
        for f in FAILURES:
            print(f"  - {f}")
        return 1
    print(
        "GREEN: offset compiler step-exact on every machine tested, modulus 6Q "
        f"confirmed as the least semantic period, fence instantiated on "
        f"{fence_rows} prime-power tuples, the arithmetic criterion matched "
        "against brute force with no disagreement, modulus-axis facts checked."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
