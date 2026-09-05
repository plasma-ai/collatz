#!/usr/bin/env python3
"""Independent exact-arithmetic verification harness for the frozen L557 row.

Verifier: verify_l557 (fresh-context adversarial pass; pinned commit
ad19553d879e3e6fa09c922a75dd2da959ef9a69). This harness is structurally
disjoint from the author's ``evidence/main.py``:

* c_w is recovered from ACTUAL plus-map Syracuse orbits: the follower x is
  constructed by 2-adic lifting against the real map S(x)=(3x+1)/2^{v_2(3x+1)}
  (candidate residues are kept only if direct integer simulation reproduces
  the word's valuations), and c_w is read off as 2^{A_tau}S^tau(x)-3^tau x.
  The author instead evaluates the defining carry sum by a Horner recurrence
  and never touches an orbit.
* Clause (a)'s congruence is checked as a denominator-cleared EXACT INTEGER
  identity, c_w + 5*2^{A_tau} = 5*3^tau + sum_j 3^{v_j} 2^{A_tau-u_j}, with no
  modular reduction anywhere; the author checks a residue built from
  ``pow(2,-e,3^tau)`` inverses.
* Least positive representatives are produced by base-3 digit lifting (only
  the trivial inverse of 2^A modulo 3 is used); the author uses Python's
  built-in modular inverse.
* The conductor fence is scanned q-first (is 3^q+1 a power of two, via
  ``int.bit_count``) with an (A,H)-box crosscheck whose power-of-three test is
  base-3 digit expansion; the author sweeps the (A,H) box with a
  ``v&(v-1)`` test.
* The subgroup index is certified by order identities under modular
  exponentiation (2 and 8 attain orders 2*3^{n-1} and 2*3^{n-2}); the author
  enumerates subgroups as Python sets.
* The run-fraction constants are certified by RATIONAL ENCLOSURES: atanh
  series partial sums with explicit remainder bounds in ``Fraction``
  arithmetic — no floats, no ``Decimal``, no tolerance constants. The
  displayed decimal digit strings of clause (d) are certified as exact
  truncations, a check absent from the author's evidence.

Domains are printed at run time. Exit status is nonzero on any falsifying
input. ``--quick`` shrinks the finite ranges; ``--selftest`` additionally
plants one deliberate defect per leg and requires the leg to go red (a leg
that cannot fail is decoration).

Named falsifying inputs (what would make each leg fail): a word family
counterexample such as ks=(1,0) breaking the integer identity (leg A), the
representative identity (leg B), or the factored structure (leg C); a power
3^q (q>=2) of the form |2^A-3^H| inside the scanned box (leg E); any wrong
digit in the displayed decimals 0.2695772896/0.3690702464 (leg F).
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from itertools import product

CHECKS = 0
FAILURES: list[str] = []


def require(condition: bool, label: str) -> None:
    global CHECKS
    if condition:
        CHECKS += 1
    else:
        FAILURES.append(label)
        print(f'FALSIFIED: {label}', file=sys.stderr)


class Falsified(Exception):
    pass


def require_hard(condition: bool, label: str) -> None:
    """Internal consistency requirement: abort the leg loudly if broken."""

    if not condition:
        raise Falsified(label)


# ---------------------------------------------------------------------------
# The actual plus-map orbit machinery (verifier's route to c_w).


def syracuse_valuations(x: int, steps: int) -> tuple[list[int], int]:
    """Iterate the real map, returning the exact valuations and end value."""

    vals = []
    for _ in range(steps):
        y = 3 * x + 1
        a = (y & -y).bit_length() - 1
        vals.append(a)
        x = y >> a
    return vals, x


def follower(word: list[int]) -> int:
    """2-adic-lift a positive odd x whose first |word| valuations are word.

    Maintains the invariant that x's first i valuations equal word[:i], with
    candidates tested by DIRECT integer simulation of the map — no carry sums,
    no closed forms.
    """

    x = 1
    bits = 1  # x is pinned modulo 2^bits; the first i valuations are
    # class-determined exactly at modulus 2^{A_i+1}, so each letter is lifted
    # by enumerating all 2^{a_i} refinements at once and simulating each.
    for i in range(len(word)):
        target_bits = sum(word[: i + 1]) + 1
        span = target_bits - bits
        matches = []
        for t in range(1 << span):
            cand = x + (t << bits)
            vals, _ = syracuse_valuations(cand, i + 1)
            if vals == word[: i + 1]:
                matches.append(cand)
        require_hard(
            len(matches) == 1, f'follower class not unique at step {i}: {matches}'
        )
        x = matches[0]
        bits = target_bits
    return x


def orbit_carry(word: list[int]) -> tuple[int, int]:
    """Recover (A_tau, c_w) from a real orbit following ``word``."""

    x = follower(word)
    vals, end = syracuse_valuations(x, len(word))
    require_hard(vals == word, 'follower does not follow its word')
    budget = sum(vals)
    carry = (1 << budget) * end - 3 ** len(word) * x
    require_hard(carry > 0, 'orbit carry not positive')
    return budget, carry


# ---------------------------------------------------------------------------
# Base-3 digit lifting for least positive representatives (no pow(,-1,)).


def rep_lift(two_exp: int, rhs: int, tau: int) -> int:
    """Least positive m with 2^{two_exp} * m == rhs (mod 3^tau), by digits."""

    inv2_mod3 = 2  # 2*2=4==1 (mod 3)
    inv_pow = pow(inv2_mod3, two_exp, 3)  # (2^A)^{-1} mod 3
    m = 0
    p = 1  # 3^i
    for _ in range(tau):
        deficit = (rhs - (1 << two_exp) * m) // p % 3
        digit = deficit * inv_pow % 3
        m += digit * p
        p *= 3
    require_hard((((1 << two_exp) * m - rhs) % (3**tau)) == 0, 'digit lift wrong')
    require_hard(m != 0, 'zero residue has no least positive representative')
    return m


# ---------------------------------------------------------------------------
# The L557 word family.


def build_word(ks: list[int]) -> list[int]:
    word = [1, 2] * ks[0]
    for k in ks[1:]:
        word += [2] + [1, 2] * k
    return word


def family_case(ks: list[int], planted: str | None = None) -> None:
    """Check clauses (a)-(b) on one word, from a real orbit."""

    f = len(ks) - 1
    K = sum(ks)
    kf = ks[-1]
    tau = 2 * K + f
    word = build_word(ks)
    require_hard(len(word) == tau, 'tau bookkeeping')

    budget, carry = orbit_carry(word)
    require(budget == 3 * K + 2 * f, f'A_tau formula at ks={ks}')

    # Clause (a), congruence — denominator-cleared exact integer identity.
    rhs = 5 * 3**tau
    for j in range(1, f + 1):
        S_j = sum(ks[j:])
        v_j = 2 * S_j + f - j + 1
        u_j = 3 * S_j + 2 * (f - j) + 1
        require_hard(u_j <= budget, 'denominator exceeds budget')
        term = 3**v_j * (1 << (budget - u_j))
        if planted == 'A' and j == f:
            term *= 3  # deliberate defect: shift the last exponent
        rhs += term
    require(carry + 5 * (1 << budget) == rhs, f'integer identity at ks={ks}')

    # Clause (a), exact representative identity, via digit lifting.
    modulus = 3**tau
    m = rep_lift(budget, carry, tau)
    h_numerator = rhs - 5 * 3**tau  # = sum_j 3^{v_j} 2^{A-u_j} exactly
    r = rep_lift(budget, h_numerator % modulus, tau)
    if planted == 'B':
        m += 1  # deliberate defect
    require(m + 5 == r, f'representative identity m+5=R at ks={ks}')

    # Clause (b), factored structure.
    e = 2 * kf + 1
    q = tau - e
    require(q == 2 * (K - kf) + f - 1 and q >= f + 1 >= 2, f'q bookkeeping at ks={ks}')
    value = r
    val3 = 0
    while value % 3 == 0:
        value //= 3
        val3 += 1
    if planted == 'C':
        val3 += 1  # deliberate defect
    require(val3 == e, f'exact valuation e=2k_f+1 at ks={ks}')
    unit = r // 3**e
    require(1 <= unit < 3**q and unit % 3 != 0, f'unit range at ks={ks}')
    expected_mod3 = 2 if kf % 2 == 0 else 1  # 2^{-(3k_f+1)} == (-1)^{k_f+1} mod 3
    require(unit % 3 == expected_mod3, f'unit leading digit at ks={ks}')
    require(r >= 6, f'wrap floor R_w>=6 at ks={ks}')

    # Specializations.
    if f == 1:
        k0, k1 = ks
        inner = rep_lift(3 * k1 + 1, 1, 2 * k0)  # rep_{3^{2k0}}(2^{-(3k1+1)})
        require(m + 5 == 3 ** (2 * k1 + 1) * inner, f'f=1 specialization at ks={ks}')
        if k0 <= 3:
            cmod = 3 ** (2 * k0)
            coset = {4 * pow(8, t, cmod) % cmod for t in range(2 * 3 ** max(2 * k0 - 2, 0))}
            require(inner in coset, f'f=1 coset 4<8> membership at ks={ks}')
    if f == 2:
        k0, k1, k2 = ks
        cq = 2 * (k0 + k1) + 1
        base = rep_lift(3 * k2 + 1, 1, cq)
        pert = 1 + 3 ** (2 * k1 + 1) * rep_lift(3 * k1 + 2, 1, cq)
        expected = base * pert % 3**cq
        require(unit == expected, f'f=2 perturbation at ks={ks}')


def leg_family(quick: bool) -> str:
    grid_defects, grid_run = (3, 2) if quick else (4, 3)
    tested = 0
    for f in range(1, grid_defects + 1):
        for ks in product(*([range(1, grid_run + 1)] + [range(grid_run + 1)] * f)):
            family_case(list(ks))
            tested += 1
    # deeper f=1/f=2 slab (exact specializations under larger runs)
    slab = 4 if quick else 7
    for k0 in range(1, slab + 1):
        for k1 in range(slab + 1):
            family_case([k0, k1])
            tested += 1
    # deterministic off-grid cases from a private LCG (not Python's random)
    state = 0xB5D57
    n_random = 12 if quick else 48
    for _ in range(n_random):
        state = (1103515245 * state + 12345) % (1 << 31)
        f = 1 + state % 6
        ks = []
        for i in range(f + 1):
            state = (1103515245 * state + 12345) % (1 << 31)
            ks.append(1 + state % 12 if i == 0 else state % 12)
        family_case(ks)
        tested += 1
    return (
        f'{tested} words: exhaustive f<={grid_defects}, k_i<={grid_run} (k_0>=1); '
        f'f=1 slab k<= {slab}; {n_random} LCG off-grid words (f<=6, k<=11)'
    )


# ---------------------------------------------------------------------------
# Clause (c): conductor fence and subgroup index.


def is_power_of_three(n: int) -> int | None:
    """Return q>=1 if n==3^q, else None, via base-3 digit expansion."""

    if n < 3:
        return None
    digits = []
    while n:
        digits.append(n % 3)
        n //= 3
    if digits[-1] == 1 and all(d == 0 for d in digits[:-1]):
        return len(digits) - 1
    return None


def leg_conductor(quick: bool, planted: bool = False) -> str:
    q_bound = 120 if quick else 400
    # q-first scan: |2^A - 3^H| = 3^q with q>=1 forces H=0 and 2^A = 1+3^q.
    hits = []
    for q in range(1, q_bound + 1):
        t = 3**q + 1
        if planted and q == 2:
            t = 4  # deliberate defect: pretend 3^2+1 were a power of two
        if t.bit_count() == 1:
            hits.append(q)
    require(hits == [1], f'q-first conductor scan hits {hits}')
    # (A,H)-box crosscheck with the base-3 digit test.
    box = 40 if quick else 80
    matches = sorted(
        (qq, a, h)
        for a in range(box + 1)
        for h in range(box + 1)
        if (qq := is_power_of_three(abs((1 << a) - 3**h))) is not None
    )
    require(matches == [(1, 2, 0)], f'box crosscheck matches {matches}')

    # Subgroup index by order identities (no set enumeration).
    n_bound = 8 if quick else 12
    for n in range(2, n_bound + 1):
        mod = 3**n
        full = 2 * 3 ** (n - 1)
        require(
            pow(2, full, mod) == 1 and pow(2, full // 3, mod) != 1,
            f'ord(2) mod 3^{n} is 2*3^{n - 1}',
        )
        require(
            pow(8, full // 3, mod) == 1 and (n == 2 or pow(8, full // 9, mod) != 1),
            f'ord(8) mod 3^{n} is 2*3^{n - 2}',
        )
    return (
        f'q<={q_bound} q-first scan (sole hit q=1); (A,H)<=({box},{box}) box '
        f'crosscheck (sole match (1,2,0)); order identities through 3^{n_bound}'
    )


# ---------------------------------------------------------------------------
# Clause (d): certified rational enclosures of the displayed constants.


def atanh_enclosure(inv: int, terms: int) -> tuple[Fraction, Fraction]:
    """Certified enclosure of atanh(1/inv) by partial sums plus remainder."""

    x = Fraction(1, inv)
    total = Fraction(0)
    for k in range(terms):
        total += x ** (2 * k + 1) / (2 * k + 1)
    remainder = x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return total, total + remainder


def leg_decimals(planted: bool = False) -> str:
    terms = 70
    ln3_lo, ln3_hi = (2 * b for b in atanh_enclosure(2, terms))
    ln2_lo, ln2_hi = (2 * b for b in atanh_enclosure(3, terms))
    # log2(3) enclosure; all quantities positive.
    log23_lo, log23_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
    require_hard(log23_hi - log23_lo < Fraction(1, 10**25), 'enclosure too wide')
    L_lo, L_hi = log23_lo - 1, log23_hi - 1

    def digits_certified(lo: Fraction, hi: Fraction, display: str) -> bool:
        scale = 10 ** (len(display.split('.')[1]))
        d = Fraction(int(display.replace('.', '')), scale)
        return d <= lo and hi < d + Fraction(1, scale)

    # upper endpoint L/log2(3), displayed 0.3690702464...
    upper_lo, upper_hi = L_lo / log23_hi, L_hi / log23_lo
    # lower endpoint L/(2log2(3)-1), displayed 0.2695772896...
    lower_lo = L_lo / (2 * log23_hi - 1)
    lower_hi = L_hi / (2 * log23_lo - 1)
    upper_display = '0.3690702465' if planted else '0.3690702464'
    require(
        digits_certified(upper_lo, upper_hi, upper_display),
        f'displayed upper endpoint digits {upper_display}',
    )
    require(
        digits_certified(lower_lo, lower_hi, '0.2695772896'),
        'displayed lower endpoint digits 0.2695772896',
    )
    # alpha=3ell/2 sample value equals (2/3)L/(1+(2/3)L): algebraic identity,
    # certified here as an enclosure statement about the same L.
    second_lo = Fraction(2, 3) * L_lo / (1 + Fraction(2, 3) * L_hi)
    second_hi = Fraction(2, 3) * L_hi / (1 + Fraction(2, 3) * L_lo)
    coeff_lo = L_lo / (Fraction(3, 2) + L_hi)
    coeff_hi = L_hi / (Fraction(3, 2) + L_lo)
    require(
        coeff_lo <= second_hi and second_lo <= coeff_hi,
        'alpha=3ell/2 sample equals (2/3)L/(1+(2/3)L)',
    )
    # Strict decrease in alpha and interval endpoints are pure algebra for
    # L>0: verified on a rational grid with the certified L bracket.
    prev = None
    for alpha_num in range(10, 16):  # alpha/ell in [1, 1.5849...) sampled at /10
        alpha = Fraction(alpha_num, 10)
        c_lo, c_hi = L_lo / (alpha + L_hi), L_hi / (alpha + L_lo)
        require(
            lower_lo < c_lo and c_hi <= upper_hi,
            f'coefficient inside displayed interval at alpha/ell={alpha}',
        )
        if prev is not None:
            require(c_hi < prev, f'strict decrease at alpha/ell={alpha}')
        prev = c_lo
    return (
        f'atanh-series enclosures ({terms} terms, certified remainders); '
        f'log2(3) bracket width < 1e-25; both displayed 10-digit endpoint '
        f'truncations certified; sampled alpha/ell grid 1.0..1.5'
    )


# ---------------------------------------------------------------------------


def run(quick: bool) -> int:
    legs = [
        ('A/B/C word family from real orbits', lambda: leg_family(quick)),
        ('conductor fence and subgroup index', lambda: leg_conductor(quick)),
        ('displayed decimal certification', leg_decimals),
    ]
    for name, fn in legs:
        before = CHECKS
        try:
            detail = fn()
        except Falsified as err:
            FAILURES.append(f'{name}: {err}')
            print(f'FALSIFIED (hard) in {name}: {err}', file=sys.stderr)
            continue
        print(f'leg {name}: {CHECKS - before} checks ok\n    {detail}')
    print(
        f'L557 independent harness: {CHECKS} checks passed, '
        f'{len(FAILURES)} falsifications, mode={"quick" if quick else "full"}'
    )
    return 1 if FAILURES else 0


def selftest() -> int:
    """Every leg must go red under a planted defect (each case >=1 failure)."""

    cases = [
        ('closed-form exponent shift', lambda: family_case([1, 0], planted='A')),
        ('representative off by one', lambda: family_case([1, 0], planted='B')),
        ('valuation off by one', lambda: family_case([1, 1], planted='C')),
        ('fake power-of-two hit at q=2', lambda: leg_conductor(True, planted=True)),
        ('wrong displayed decimal digit', lambda: leg_decimals(planted=True)),
    ]
    ok = True
    for name, case in cases:
        before = len(FAILURES)
        case()
        went_red = len(FAILURES) > before
        del FAILURES[before:]
        print(f'selftest [{name}]: {"red as required" if went_red else "STAYED GREEN"}')
        ok = ok and went_red
    if not ok:
        print('SELFTEST FAILED: some leg cannot fail', file=sys.stderr)
        return 1
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='reduced ranges')
    parser.add_argument('--selftest', action='store_true', help='planted-defect check')
    args = parser.parse_args()
    status = 0
    if args.selftest:
        status |= selftest()
    status |= run(args.quick)
    sys.exit(status)


if __name__ == '__main__':
    main()
