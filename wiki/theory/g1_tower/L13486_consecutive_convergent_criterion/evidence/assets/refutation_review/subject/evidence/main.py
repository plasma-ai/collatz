#!/usr/bin/env python3
"""Exact checks of L13486 (two-convergent criterion) on true integer orbits.

Setting of the claim: depth d >= 7, a = floor(d log2 3) - 2, G = a - d,
q = 2^a / 3^d, u = 2^d / 3^d, blocks 1^d 0^(G + b) with b in {0, 1}, s_i
the number of long gaps (b = 1) among the first i blocks, c_i = 2^(s_i)
and H(z) = sum_(i <= n) c_i z^i for a window of n blocks.

Instances: words of n = 16..96 blocks (random pair words in {01,10}^*,
iid words, Thue-Morse pair words, periodic words with two defects, a
Sturmian word) at depths 7, 8, 10, 12, 14, drawn with a fixed seed. For
each word the least integer y >= 2^8 that follows the window is built
from its congruence class modulo 2^(total length), and its T-orbit is
iterated step by step to confirm the parity word. Convergents are
computed from their definition: for each m with 2m <= n, the m x (m+1)
matrix T_m is built, and a convergent of degree m exists exactly when T_m
has rank m and its vector of signed maximal minors gives a coprime pair
of degree m (clause (i) proves one direction; the other is the
definition, since that vector then spans every pair of degree at most m
and contact at least 2m+1).

All arithmetic is exact (integers, rationals, flint integer matrices and
polynomials). Inequalities with logarithms are decided in certified ball
arithmetic (python-flint arb, 256 bits); a comparison counts only when it
is certain. Checks:

1. The window identity y_0 + eta_N = 2^(aN + s_N) 3^(-dN) y_N with
   1 - u <= eta_N < 2, at every N <= n.
2. Clause (i): T_m has rank m at each convergent degree; consecutive
   convergents of degrees m < m' have exact contact m + m' and cross
   determinant kappa z^(m+m') with kappa != 0; the last convergent of
   degree m with 2m+1 <= n has contact at least min(m + ceil(n/2), n).
3. Clause (ii): for slopes rho = 0, 1/2, 1 and s_n/n, every coordinate of
   the minor vector obeys the size and 2-adic bounds; and the height
   h_N = log2 |Q|_q + s_N - min_k (v2 Q_k + s_(N-k)) is below ht(m) at
   N = 2m+1 and at N = min(contact, n).
4. Clause (iii): for each convergent and those N, the cleared integer
   I = 3^(d(m+1)) (y_0 Q(q) + (1-u) P(q)) is 0 or has
   v2(I) >= aN + min_k (v2 Q_k + s_(N-k)); |I| is below
   3^(d(m+1)) (y_0 + 2) |Q|_q; and (A) never holds while I != 0. On
   these orbits I is in fact never 0 and (A) never holds; this is
   recorded as an observation, since the card states it.
5. Clause (iv) on every instance, and log2((y+2)/(y+1-u)) < 1/100 for
   y >= 2^8 at every depth 7..60.
6. Controls: (a) without its spread term the height bound fails on some
   iid word; (b) one past the exact contact the valuation bound of (iii)
   fails; (c) two convergents that are not consecutive can have a cross
   determinant that is not a monomial.
7. The card's table: for M = 2^(d-6), slope 1/2, Delta = 1 and entering
   value below 2^(3M+2), the least m with 2m+3 <= M at which (A) holds
   at degrees m and m+1 (contacts 2m+1 and 2m+3), and that it holds at
   every degree from there up to (M-1)/2.

Run from the repository root:

    uv run --no-sync python \\
        wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py

Runtime: a few seconds with --quick (depths 7, 10, 14, lengths up to 48,
the table to d = 16), about 25 s full.
"""

import random
import sys
from fractions import Fraction

from flint import arb, ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

# depths, window lengths and words per class of checks 1-6
FULL_DEPTHS = (7, 8, 10, 12, 14)
QUICK_DEPTHS = (7, 10, 14)
FULL_LENGTHS = (16, 24, 32, 48, 64, 96)
QUICK_LENGTHS = (16, 32, 48)
WORDS = 3
# the card's table: least degree with both inequalities, or None
TABLE = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183, 20: 2376}
QUICK_TABLE = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183}
SEED = 13486


def params(d: int) -> tuple[int, int, Fraction, Fraction]:
    """Return (a, G, q, 1 - u) for depth d."""
    a = (3**d).bit_length() - 1 - 2
    return a, a - d, Fraction(1 << a, 3**d), Fraction(3**d - 2**d, 3**d)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def prefix(word: list[int]) -> list[int]:
    """Return s_0, ..., s_n for a choice word."""
    s = [0]
    for letter in word:
        s.append(s[-1] + letter)
    return s


def realize(d: int, word: list[int]) -> list[int] | None:
    """Return the block values of the least y >= 2^8 following the word.

    The orbit is iterated step by step under T; None is returned when a
    parity disagrees with the word (which the theory excludes).
    """
    a, big_g, _, _ = params(d)
    c = 3**d - 2**d
    const, length = 0, 0
    for letter in word:
        const = 3**d * const + c * (1 << length)
        length += a + letter
    mod = 1 << length
    y = (-const * pow(3 ** (d * len(word)), -1, mod)) % mod
    if y < 256:
        y += mod
    values = [y]
    x = y
    for letter in word:
        for _ in range(d):
            if x % 2 == 0:
                return None
            x = (3 * x + 1) // 2
        for _ in range(big_g + letter):
            if x % 2 == 1:
                return None
            x //= 2
        values.append(x)
    return values


def mul_trunc(qc: list[int], c: list[int], top: int) -> list[int]:
    """Return the coefficients 0..top of Q(z) H(z)."""
    return [
        sum(qc[k] * c[i - k] for k in range(min(i, len(qc) - 1) + 1))
        for i in range(top + 1)
    ]


def contact(qc: list[int], pc: list[int], c: list[int], n: int) -> int:
    """Return the contact of (Q, P) read from c_0..c_n (n + 1 if larger)."""
    prod = mul_trunc(qc, c, n)
    for i in range(n + 1):
        if prod[i] != (pc[i] if i < len(pc) else 0):
            return i
    return n + 1


def degree(poly: list[int]) -> int:
    """Return the degree of a coefficient list (-1 for zero)."""
    for k in range(len(poly) - 1, -1, -1):
        if poly[k]:
            return k
    return -1


def matrix(c: list[int], m: int) -> list[list[int]]:
    """Return the m x (m+1) matrix T_m = (c_(r-k)), m+1 <= r <= 2m."""
    return [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]


def convergents(c: list[int], n: int) -> list[dict]:
    """Return the convergents of degree m with 2m <= n, from the definition."""
    out = [dict(m=0, Q=[1], P=[1])]
    for m in range(1, n // 2 + 1):
        rows = matrix(c, m)
        if fmpz_mat(rows).rank() < m:
            continue
        qhat = []
        for k in range(m + 1):
            minor = [[row[j] for j in range(m + 1) if j != k] for row in rows]
            qhat.append((-1) ** k * int(fmpz_mat(minor).det()))
        pc = mul_trunc(qhat, c, m)
        coprime = fmpz_poly(qhat).gcd(fmpz_poly(pc)).degree() == 0
        if coprime and max(degree(qhat), degree(pc)) == m:
            out.append(dict(m=m, Q=qhat, P=pc))
    for cv in out:
        cv["contact"] = contact(cv["Q"], cv["P"], c, n)
    return out


def cross(first: dict, second: dict) -> fmpz_poly:
    """Return Q P' - Q' P for two pairs."""
    return fmpz_poly(first["Q"]) * fmpz_poly(second["P"]) - fmpz_poly(
        second["Q"]
    ) * fmpz_poly(first["P"])


def ht(m: int, spread: Fraction) -> arb:
    """Return ht(m) = 1 + (m/2) log2 m + (m+1) Delta as a ball."""
    log_term = arb(0) if m <= 1 else arb(m) * arb(m).log() / (2 * arb(2).log())
    return 1 + log_term + (m + 1) * arb(spread.numerator) / spread.denominator


def log2(value: int | Fraction) -> arb:
    """Return log2 of a positive integer or rational as a ball."""
    value = Fraction(value)
    return (arb(value.numerator).log() - arb(value.denominator).log()) / arb(2).log()


def less_pow(lhs: Fraction, m: int, exponent: Fraction, strict: bool) -> bool:
    """Decide lhs < m^(m/2) 2^exponent (or <=) exactly, for lhs >= 0."""
    den = exponent.denominator
    left = lhs ** (2 * den)
    shift = 2 * den * exponent
    right = Fraction(m ** (m * den))
    if shift >= 0:
        right *= 1 << int(shift)
    else:
        left *= 1 << int(-shift)
    return left < right if strict else left <= right


def mu(qc: list[int], s: list[int], big_n: int) -> int:
    """Return min over k with Q_k != 0 of v2(Q_k) + s_(N-k)."""
    return min(v2(qc[k]) + s[big_n - k] for k in range(len(qc)) if qc[k])


def cleared(d: int, a: int, y0: int, qc: list[int], pc: list[int], m: int) -> int:
    """Return I = 3^(d(m+1)) (y_0 Q(q) + (1-u) P(q)) as an integer."""
    q_h = sum(qc[k] * (1 << (a * k)) * 3 ** (d * (m - k)) for k in range(len(qc)))
    p_h = sum(pc[k] * (1 << (a * k)) * 3 ** (d * (m - k)) for k in range(len(pc)))
    return 3**d * y0 * q_h + (3**d - 2**d) * p_h


def pairs_word(eps: list[int]) -> list[int]:
    """Return the pair word with pair (1, 0) for 1 and (0, 1) for 0."""
    return [x for e in eps for x in ((1, 0) if e else (0, 1))]


def word_classes(n: int, rng: random.Random) -> list[tuple[str, list[int]]]:
    """Return the sampled choice words of n blocks."""
    words = []
    for i in range(WORDS):
        eps = [rng.randint(0, 1) for _ in range(n // 2)]
        words.append((f"pairs#{i}", pairs_word(eps)))
        words.append((f"iid#{i}", [rng.randint(0, 1) for _ in range(n)]))
    thue_morse = [bin(i).count("1") % 2 for i in range(n // 2)]
    words.append(("pairs_thue_morse", pairs_word(thue_morse)))
    period = [rng.randint(0, 1) for _ in range(rng.randint(3, 7))]
    periodic = [period[i % len(period)] for i in range(n)]
    for _ in range(2):
        periodic[rng.randrange(n // 2, n)] ^= 1
    words.append(("periodic_defects", periodic))
    alpha = Fraction(618034, 1000000)
    sturmian = [int((i + 1) * alpha) - int(i * alpha) for i in range(n)]
    words.append(("sturmian", sturmian))
    return words


NAMES = (
    "literal T-orbit follows the window",
    "window identity with 1-u <= eta_N < 2",
    "(i) rank m at every convergent degree",
    "(i) consecutive convergents: exact contact m+m'",
    "(i) consecutive convergents: cross determinant kappa z^(m+m')",
    "(i) last convergent: contact >= min(m + ceil(n/2), n)",
    "(ii) size bound on minor coordinates",
    "(ii) 2-adic bound on minor coordinates",
    "(ii) consequence h_N < ht(m)",
    "(iii) valuation bound v2(I) >= aN + mu_N",
    "(iii) size bound |I| < 3^(d(m+1)) (y_0+2) |Q|_q",
    "(iii) (A) never holds while I != 0",
    "(iv) no two consecutive convergents both satisfy (A)",
    "observation: I != 0 and (A) fails on every case of these orbits",
)


class Tally:
    """Counts of cases and failures per named check, and control counts."""

    def __init__(self) -> None:
        """Start every count at zero."""
        self.bad = dict.fromkeys(NAMES, 0)
        self.seen = dict.fromkeys(NAMES, 0)
        self.spread_free = self.order = self.nonmonomial = 0

    def record(self, name: str, ok: bool) -> None:
        """Record one case of a named check."""
        self.seen[name] += 1
        self.bad[name] += not ok


def check_heights(tally: Tally, cv: dict, s: list[int], q: Fraction, n: int) -> None:
    """Check clause (ii) and its consequence on one convergent."""
    m, qc = cv["m"], cv["Q"]
    top = min(cv["contact"], n)
    norm_q = sum(abs(qc[k]) * q**k for k in range(m + 1))
    for rho in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(s[n], n)):
        e = [s[i] - rho * i for i in range(n + 1)]
        e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
        size_ok = val_ok = True
        for k in range(m + 1):
            if qc[k] == 0:
                continue
            exponent = rho * (m * m + k) + m * e_hi
            size_ok &= less_pow(Fraction(abs(qc[k])), m, exponent, False)
            val_ok &= v2(qc[k]) >= rho * (m * m + k) + m * e_lo
        tally.record("(ii) size bound on minor coordinates", size_ok)
        tally.record("(ii) 2-adic bound on minor coordinates", val_ok)
        spread = max(e) - min(e)
        for big_n in sorted({2 * m + 1, top}):
            # h_N < 1 + (m/2) log2 m + (m+1) Delta, decided exactly
            exponent = Fraction(1 - s[big_n] + mu(qc, s, big_n)) + (m + 1) * spread
            tally.record("(ii) consequence h_N < ht(m)", less_pow(norm_q, m, exponent, True))
    if cv["label"].startswith("iid") and m >= 2:
        # control (a): the bound without its spread term
        exponent = Fraction(1 - s[2 * m + 1] + mu(qc, s, 2 * m + 1))
        tally.spread_free += not less_pow(norm_q, m, exponent, True)


def check_instances(checker: Checker, depths: tuple, lengths: tuple) -> None:
    """Run checks 1-4, clause (iv) and controls (a)-(c) on true orbits."""
    rng = random.Random(SEED)
    tally = Tally()
    worst = None
    for d in depths:
        a, _, q, one_u = params(d)
        log3d = d * arb(3).log() / arb(2).log()
        for n in lengths:
            for label, word in word_classes(n, rng):
                ys = realize(d, word)
                tally.record("literal T-orbit follows the window", ys is not None)
                if ys is None:
                    continue
                s = prefix(word)
                c = [1 << si for si in s]
                y0 = ys[0]
                ok = True
                eta = Fraction(0)
                for big_n in range(1, n + 1):
                    eta += one_u * c[big_n - 1] * q ** (big_n - 1)
                    lifted = (1 << (a * big_n + s[big_n])) * ys[big_n]
                    rhs = Fraction(lifted, 3 ** (d * big_n))
                    ok &= (y0 + eta == rhs) and (one_u <= eta < 2)
                tally.record("window identity with 1-u <= eta_N < 2", ok)
                convs = convergents(c, n)
                for cv in convs:
                    cv["label"] = label
                for cv in convs[1:]:
                    rank = fmpz_mat(matrix(c, cv["m"])).rank()
                    tally.record("(i) rank m at every convergent degree", rank == cv["m"])
                for first, second in zip(convs, convs[1:]):
                    total = first["m"] + second["m"]
                    tally.record(
                        "(i) consecutive convergents: exact contact m+m'",
                        first["contact"] == total,
                    )
                    det = cross(first, second)
                    coeffs = [int(x) for x in det.coeffs()]
                    tally.record(
                        "(i) consecutive convergents: cross determinant kappa z^(m+m')",
                        det.degree() == total and not any(coeffs[:total]),
                    )
                for first, third in zip(convs, convs[2:]):
                    coeffs = [int(x) for x in cross(first, third).coeffs()]
                    tally.nonmonomial += sum(1 for x in coeffs if x) > 1
                usable = [cv for cv in convs if 2 * cv["m"] + 1 <= n]
                last = usable[-1]
                tally.record(
                    "(i) last convergent: contact >= min(m + ceil(n/2), n)",
                    last["contact"] >= min(last["m"] + (n + 1) // 2, n),
                )
                e = [s[i] - Fraction(1, 2) * i for i in range(n + 1)]
                spread = max(e) - min(e)
                affordable = []
                for cv in usable:
                    m, qc, pc = cv["m"], cv["Q"], cv["P"]
                    if m >= 1:
                        check_heights(tally, cv, s, q, n)
                    big_i = cleared(d, a, y0, qc, pc, m)
                    bound = (y0 + 2) * sum(
                        abs(qc[k]) * (1 << (a * k)) * 3 ** (d * (m + 1 - k))
                        for k in range(m + 1)
                    )
                    passes = False
                    for big_n in sorted({2 * m + 1, min(cv["contact"], n)}):
                        if big_i != 0:
                            tally.record(
                                "(iii) valuation bound v2(I) >= aN + mu_N",
                                v2(big_i) >= a * big_n + mu(qc, s, big_n),
                            )
                        tally.record(
                            "(iii) size bound |I| < 3^(d(m+1)) (y_0+2) |Q|_q",
                            abs(big_i) < bound,
                        )
                        margin = log3d * (big_n - m - 1) - log2(ys[big_n])
                        margin -= ht(m, spread) + arb(1) / 100
                        holds = bool(margin > 0)
                        passes |= holds
                        tally.record(
                            "(iii) (A) never holds while I != 0",
                            (not holds) or big_i == 0,
                        )
                        tally.record(
                            "observation: I != 0 and (A) fails on every case of these orbits",
                            big_i != 0 and bool(margin < 0),
                        )
                        if worst is None or bool(margin > worst):
                            worst = margin
                    affordable.append(passes)
                    if cv["contact"] < n:
                        # control (b): one past the exact contact
                        big_n = cv["contact"] + 1
                        floor = a * big_n + mu(qc, s, big_n)
                        tally.order += (big_i != 0) and v2(big_i) < floor
                tally.record(
                    "(iv) no two consecutive convergents both satisfy (A)",
                    not any(x and y for x, y in zip(affordable, affordable[1:])),
                )
    for name in NAMES:
        checker.check(
            f"{name} ({tally.seen[name]} cases)",
            (tally.seen[name] > 0) and (tally.bad[name] == 0),
            f"{tally.bad[name]} of {tally.seen[name]} failed",
        )
    print(f"  largest margin of (A) on these orbits: {worst.mid().str(6, radius=False)}")
    checker.check(
        f"control (a): the height bound without its spread term fails"
        f" ({tally.spread_free} cases)",
        tally.spread_free > 0,
    )
    checker.check(
        f"control (b): the valuation bound fails one past the exact contact"
        f" ({tally.order} cases)",
        tally.order > 0,
    )
    checker.check(
        f"control (c): non-consecutive convergents, non-monomial determinant"
        f" ({tally.nonmonomial} cases)",
        tally.nonmonomial > 0,
    )


def check_epsilon(checker: Checker) -> None:
    """Check log2((y+2)/(y+1-u)) < 1/100 for y >= 2^8, as (258/(257-u))^100 < 2."""
    depths = range(7, 61)
    ok = all((Fraction(258) / (257 - Fraction(2**d, 3**d))) ** 100 < 2 for d in depths)
    checker.check("log2((y+2)/(y+1-u)) < 1/100 for y >= 2^8, d = 7..60", ok)


def check_table(checker: Checker, table: dict) -> None:
    """Recompute the card's table of least degrees."""
    for d, expected in table.items():
        a, _, _, _ = params(d)
        big_m = 1 << (d - 6)
        log3d = d * arb(3).log() / arb(2).log()
        g = log3d - a - arb(1) / 2
        start = 3 * big_m + 2

        def holds(m: int, big_n: int) -> bool | None:
            margin = log3d * (big_n - m - 1) - (start + g * big_n + 1 + arb(1) / 100)
            margin -= ht(m, Fraction(1)) + arb(1) / 100
            if margin > 0:
                return True
            if margin < 0:
                return False
            return None

        found = None
        uncertain = False
        results = []
        for m in range(1, (big_m - 3) // 2 + 1):
            both = holds(m, 2 * m + 1), holds(m + 1, 2 * m + 3)
            uncertain |= None in both
            results.append(both == (True, True))
            if found is None and both == (True, True):
                found = m
        after = found is None or all(results[found - 1 :])
        checker.check(
            f"table: d = {d}, least degree {expected}, then every degree to (M-1)/2",
            (found == expected) and after and not uncertain,
            f"computed {found}; all later hold: {after}; uncertain: {uncertain}",
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    depths = QUICK_DEPTHS if args.quick else FULL_DEPTHS
    lengths = QUICK_LENGTHS if args.quick else FULL_LENGTHS
    check_instances(checker, depths, lengths)
    check_epsilon(checker)
    check_table(checker, QUICK_TABLE if args.quick else TABLE)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
