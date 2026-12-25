"""Exact checks for L15010 (two-seam words at coprime cells).

Run from the repository root:

    nice -n 19 uv run --no-sync python \
        wiki/theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence/main.py

Checks, all in exact integer arithmetic:

1. Clause (i): every two-seam word at every coprime cell with
   2 <= r <= 430 (quick: r <= 100) is tested for D | 2N. The hits must be
   exactly the four words at (2, 3) (where |D| = 1), two at (3, 5) and four
   at (5, 8). The cell and word counts are pinned, and a brute-force pass
   over all words for r <= 30 (quick: r <= 16) must give the same hits.
2. Clause (ii), steps of the proof: the unit Y and the identity
   P(Y) = 2(1 - Y)(2N)/3^(r-1) mod D; for every word at sample cells, the
   support, the coefficient sum W <= 18, P(1) in {1, 2, 4}, the class
   description of coefficients divisible by 3, the lifted integer M of a
   largest gap with M = unit * P(Y) mod D, the bound
   |M| 3^r < 2W 3^(r-G) max(3^r, 2^A), the residue of M modulo 3, and
   |M| < |D| when the gap qualifies. The bound
   (523 r^(133/10)) |D| > max(3^r, 2^A) that L328 gives is tested at every
   cell of the census range, and the threshold r >= 406 is checked with
   exact tenth powers.
3. Clause (iii): the partial quotients of log2(3) through level 11, the
   rotation of s_j onto the lower Christoffel word, a definition-first
   test of all two-defect words of every rotation of s_j at j = 3..6
   (quick: j = 3..5), and a census of the cells (q_j, p_j) for j = 8..11
   (quick: j = 8, 9).

Runtime: five to ten minutes at full range at low priority, by the
machine's load, under a minute with --quick, in one process with modest
memory. Standard library only, besides the shared checker.
"""

from __future__ import annotations

import sys
from math import gcd

from tools import Checker, evidence_parser

# low 64 bits used as a hash key; every candidate is confirmed exactly
MASK = (1 << 64) - 1

# partial quotients of log2(3) with the indexing of L576 (p_0/q_0 = 1/1)
PARTIAL_QUOTIENTS = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2]

# the closing words with r <= 430, as (r, A) -> set of words
EXPECTED_HITS = {
    (2, 3): {
        ((0, -1), (1, -1)),
        ((0, -1), (1, 1)),
        ((0, 1), (1, -1)),
        ((0, 1), (1, 1)),
    },
    (3, 5): {((0, 1), (2, 1)), ((1, 1), (2, -1))},
    (5, 8): {
        ((0, 1), (2, -1)),
        ((1, -1), (2, 1)),
        ((1, -1), (4, -1)),
        ((2, 1), (4, 1)),
    },
}


def residues_t(r: int, a: int, m: int) -> list[int]:
    """Return T_j mod m for 0 <= j < r, by T_(j+1) = T_j 2^(e_j) / 3."""
    inv_m3 = pow(m % 3, -1, 3)
    t = pow(3, r - 1, m)
    out = [t]
    prev = 0
    for j in range(1, r):
        cur = (j * a) // r
        t <<= cur - prev
        prev = cur
        while t >= m:
            t -= m
        k = (-(t % 3) * inv_m3) % 3
        t = (t + k * m) // 3
        out.append(t)
    return out


def seam_value(t: int, d: int, m: int) -> int:
    """Return the residue of (2^(d+1) - 2) T_s mod m from t = T_s mod m."""
    if d == 1:
        v = t << 1
        return v - m if v >= m else v
    return m - t if t else 0


def cell_hits(r: int, a: int) -> set[tuple[tuple[int, int], tuple[int, int]]]:
    """Return every closing two-seam word at (r, a) by a hash join."""
    m = abs((1 << a) - 3**r)
    if m == 1:
        return {
            ((s1, d1), (s2, d2))
            for s1 in range(r)
            for s2 in range(s1 + 1, r)
            for d1 in (1, -1)
            for d2 in (1, -1)
        }
    t = residues_t(r, a, m)
    # 2N = 2 sum T + h(s1, d1) + h(s2, d2); a word closes when the two
    # seam values add to t0 or t0 + m as integers in [0, 2m)
    t0 = (-2 * sum(t)) % m
    table: dict[int, list[tuple[int, int]]] = {}
    for j, tj in enumerate(t):
        for d in (1, -1):
            table.setdefault(seam_value(tj, d, m) & MASK, []).append((j, d))
    hits = set()
    for j, tj in enumerate(t):
        for d in (1, -1):
            v = seam_value(tj, d, m)
            for target in (t0, t0 + m):
                for j2, d2 in table.get((target - v) & MASK, ()):
                    if j2 != j and v + seam_value(t[j2], d2, m) == target:
                        hits.add(tuple(sorted(((j, d), (j2, d2)))))
    return hits


def two_n(r: int, a: int, word: tuple[tuple[int, int], ...]) -> int:
    """Return the integer 2N of a two-seam word, from its definition."""
    total = 0
    for j in range(r):
        e = (j * a) // r
        for s, d in word:
            if s == j:
                e += d
        # 2 * 3^(r-1-j) * 2^e, an integer since e >= -1
        total += 3 ** (r - 1 - j) << (e + 1)
    return total


def brute_hits(r: int, a: int) -> set[tuple[tuple[int, int], tuple[int, int]]]:
    """Return every closing two-seam word at (r, a) by direct evaluation."""
    dd = (1 << a) - 3**r
    hits = set()
    for s1 in range(r):
        for s2 in range(s1 + 1, r):
            for d1 in (1, -1):
                for d2 in (1, -1):
                    word = ((s1, d1), (s2, d2))
                    if two_n(r, a, word) % dd == 0:
                        hits.add(word)
    return hits


def coprime_cells(lo: int, hi: int) -> list[tuple[int, int]]:
    """Return the coprime cells (r, A) with lo <= r <= hi and r < A < 2r."""
    return [
        (r, a) for r in range(lo, hi + 1) for a in range(r + 1, 2 * r) if gcd(r, a) == 1
    ]


def check_census(checker: Checker, top: int, brute_top: int) -> None:
    """Clause (i): the census of every coprime cell with 2 <= r <= top."""
    found: dict[tuple[int, int], set] = {}
    for r, a in coprime_cells(2, top):
        hits = cell_hits(r, a)
        if hits:
            found[(r, a)] = hits
    checker.check(
        f'census 2 <= r <= {top}: hits exactly at (2,3), (3,5), (5,8) as listed',
        found == EXPECTED_HITS,
        f'found {sorted(found)}',
    )
    cells = coprime_cells(4, top)
    words = sum(2 * r * (r - 1) for r, _ in cells)
    expected = {430: (56206, 10362289704), 100: (3040, 30083696)}[top]
    checker.check(
        f'census 4 <= r <= {top}: {expected[0]} cells and {expected[1]} words',
        (len(cells), words) == expected,
        f'got {(len(cells), words)}',
    )
    agree = all(
        brute_hits(r, a) == cell_hits(r, a) for r, a in coprime_cells(2, brute_top)
    )
    checker.check(
        f'brute force over all words agrees with the census for r <= {brute_top}',
        agree,
    )
    witnesses = all(
        two_n(5, 8, w) % 13 == 0 and two_n(5, 8, w) // 13 != 0
        for w in EXPECTED_HITS[(5, 8)]
    )
    checker.check('the four words at (5, 8) close by direct evaluation', witnesses)


def unit_y(r: int, a: int, m: int) -> int:
    """Return Y = 2^(-u) 3^(-v) mod m for u r + v a = 1."""
    old_r, rr = r, a
    old_s, s = 1, 0
    while rr:
        q = old_r // rr
        old_r, rr = rr, old_r - q * rr
        old_s, s = s, old_s - q * s
    u = old_s
    v = (1 - u * r) // a
    return pow(2, -u, m) * pow(3, -v, m) % m


def poly_coefficients(r: int, a: int, word: tuple[tuple[int, int], ...]) -> dict:
    """Return the nonzero coefficients of P by phase."""
    coef = {0: 2}
    for s, d in word:
        q = (a * s) % r
        c = 2 if d == 1 else -1
        coef[q] = coef.get(q, 0) + 2 * c
        if q + 1 < r:
            coef[q + 1] = coef.get(q + 1, 0) - 2 * c
        else:
            coef[0] -= c
    return {q: b for q, b in coef.items() if b}


def in_residual_class(r: int, a: int, word: tuple[tuple[int, int], ...]) -> bool:
    """Return whether the word lies in class (a), (b) or (c) of the claim."""
    (s1, d1), (s2, d2) = word
    q1, q2 = (a * s1) % r, (a * s2) % r
    if d1 != d2 and abs(q1 - q2) == 1:
        return True
    for (qa, da), qb in (((q1, d1), q2), ((q2, d2), q1)):
        if da == -1 and qa == r - 1 and qb != 0:
            return True
        if da == 1 and qa == 0 and qb != r - 1:
            return True
    return False


def lifted_integer(r: int, a: int, coef: dict) -> tuple[int, int, int, int, int]:
    """Return (M, G, l, s, b_tau) for the first largest gap of the support."""
    inv_a = pow(a, -1, r)
    times = sorted(((inv_a * q) % r, b) for q, b in coef.items())
    best_gap, best_i = -1, 0
    for i, (t, _) in enumerate(times):
        nxt = times[(i + 1) % len(times)][0]
        gap = (nxt - t) % r or r
        if gap > best_gap:
            best_gap, best_i = gap, i
    tau = times[best_i][0]
    length = r - best_gap
    s = (tau + best_gap) % r
    base = (s * a) // r
    total = 0
    for t, b in times:
        lift = s + (t - s) % r
        total += b * 3 ** (length - (lift - s)) * 2 ** ((lift * a) // r - base)
    return total, best_gap, length, s, times[best_i][1]


def least_gaps(r: int) -> dict[int, int]:
    """Return, for each W <= 18, the least G with 3^G > 1046 W r^(133/10)."""
    out = {}
    for w_sum in range(1, 19):
        g = 1
        while not 3 ** (10 * g) > (1046 * w_sum) ** 10 * r**133:
            g += 1
        out[w_sum] = g
    return out


def reached(r: int, a: int, coef: dict, gmin: dict[int, int]) -> bool:
    """Return whether some qualifying gap starts at a coefficient prime to 3."""
    inv_a = pow(a, -1, r)
    need = gmin[sum(abs(b) for b in coef.values())]
    times = sorted(((inv_a * q) % r, b) for q, b in coef.items())
    for i, (t, b) in enumerate(times):
        gap = (times[(i + 1) % len(times)][0] - t) % r or r
        if b % 3 and gap >= need:
            return True
    return False


def check_cell_steps(r: int, a: int) -> tuple[bool, str, int, int]:
    """Check every proof step of clause (ii) on every word at (r, a).

    Also return the number of words in classes (a), (b), (c) and the
    number of words that the criterion of clause (ii) does not reach.
    """
    dd = (1 << a) - 3**r
    m = abs(dd)
    y = unit_y(r, a, m)
    if pow(y, r, m) * 2 % m != 1 or pow(y, a, m) * 3 % m != 1:
        return False, 'unit Y', 0, 0
    t = residues_t(r, a, m)
    if any(t[j] != 3 ** (r - 1) * pow(y, (a * j) % r, m) % m for j in range(r)):
        return False, 'T_j = 3^(r-1) Y^(Aj mod r)', 0, 0
    s_total = sum(t) % m
    big = max(3**r, 1 << a)
    inv3 = pow(3, -(r - 1), m)
    one_minus_y = (1 - y) % m
    ceil5 = -(-r // 5)
    ypow = [pow(y, q, m) for q in range(r)]
    residual = unreached = 0
    gmin = least_gaps(r)
    for s1 in range(r):
        for s2 in range(s1 + 1, r):
            for d1 in (1, -1):
                for d2 in (1, -1):
                    word = ((s1, d1), (s2, d2))
                    coef = poly_coefficients(r, a, word)
                    w_sum = sum(abs(b) for b in coef.values())
                    p_one = sum(coef.values())
                    if len(coef) > 5 or w_sum > 18 or p_one not in (1, 2, 4):
                        return False, f'support or W or P(1) at {word}', 0, 0
                    has3 = any(b % 3 == 0 for b in coef.values())
                    residual += has3
                    unreached += not reached(r, a, coef, gmin)
                    if has3 != in_residual_class(r, a, word):
                        return False, f'class description at {word}', 0, 0
                    n2 = (
                        2 * s_total
                        + seam_value(t[s1], d1, m)
                        + seam_value(t[s2], d2, m)
                    ) % m
                    p_y = sum(b * ypow[q] for q, b in coef.items()) % m
                    if p_y != 2 * one_minus_y * n2 * inv3 % m:
                        return False, f'P(Y) identity at {word}', 0, 0
                    lifted, gap, length, s, b_tau = lifted_integer(r, a, coef)
                    unit = pow(3, length + s, m) * pow(2, -((s * a) // r), m) % m
                    if lifted % m != unit * p_y % m:
                        return False, f'M = unit P(Y) at {word}', 0, 0
                    if gap < ceil5:
                        return False, f'largest gap below ceil(r/5) at {word}', 0, 0
                    if not abs(lifted) * 3**r < 2 * w_sum * 3**length * big:
                        return False, f'size bound at {word}', 0, 0
                    if b_tau % 3 and lifted % 3 == 0:
                        return False, f'residue mod 3 at {word}', 0, 0
                    qualifies = gap >= gmin[w_sum]
                    if qualifies and not abs(lifted) < m:
                        return False, f'|M| < |D| at {word}', 0, 0
                    if (lifted % m == 0) != (n2 == 0):
                        return False, f'D | M versus D | 2N at {word}', 0, 0
    return True, '', residual, unreached


def check_proof_steps(checker: Checker, quick: bool, top: int) -> None:
    """Clause (ii): the proof's steps at sample cells and the threshold."""
    small = coprime_cells(3, 14 if quick else 24)
    # Words for which no qualifying gap starts with a coefficient prime to 3.
    big = {(406, 643): 2}
    if not quick:
        big.update({(406, 645): 44, (431, 647): 168, (433, 700): 284, (665, 1054): 2})
    ok_small = True
    detail = ''
    for r, a in small:
        ok, why, residual, _ = check_cell_steps(r, a)
        if ok and residual != 6 * r - 12:
            ok, why = False, f'{residual} residual words'
        if not ok:
            ok_small, detail = False, f'{(r, a)}: {why}'
            break
    checker.check(
        f'proof steps of (ii) hold on every word at all {len(small)} cells '
        f'with 3 <= r <= {small[-1][0]}, with 6r - 12 residual words',
        ok_small,
        detail,
    )
    for (r, a), expected in big.items():
        ok, why, residual, unreached = check_cell_steps(r, a)
        checker.check(
            f'proof steps of (ii) hold on every word at {(r, a)}; '
            f'{6 * r - 12} residual words, {expected} missed by the unit test',
            ok and residual == 6 * r - 12 and unreached == expected,
            f'{why} residual {residual} unreached {unreached}',
        )
        checker.check(f'no closing word at sample cell {(r, a)}', not cell_hits(r, a))
    # the consequence of L328: 523 r^(133/10) |D| > max(3^r, 2^A)
    ok_l328 = all(
        523**10 * r**133 * ((1 << a) - 3**r) ** 10 > max(3**r, 1 << a) ** 10
        for r, a in coprime_cells(2, top)
    )
    checker.check(
        f'523 r^(133/10) |D| > max(3^r, 2^A) at every coprime cell with r <= {top}',
        ok_l328,
    )
    # exact rational steps of the lower bound for 1 - 2^(-|delta|)
    from fractions import Fraction

    ln2_lower = sum(Fraction(1, n * 2**n) for n in range(1, 7))
    checker.check(
        'ln 2 > sum_(n<=6) 1/(n 2^n) = 1327/1920 > 69/100, and 69 + 36000 < 523 * 69',
        ln2_lower == Fraction(1327, 1920)
        and ln2_lower > Fraction(69, 100)
        and 69 + 36000 < 523 * 69,
    )
    # the threshold: 3^(ceil(r/5)) > 1046 * 18 * r^(133/10) for r >= 406
    c10 = (1046 * 18) ** 10

    def holds(r: int) -> bool:
        return 3 ** (10 * (-(-r // 5))) > c10 * r**133

    checker.check(
        'threshold fails at r = 405 and holds at r = 406, 407, 408',
        not holds(405) and all(holds(r) for r in (406, 407, 408)),
    )
    checker.check(
        'tail base: 3^(2*409) > 18828^10 409^133 and 410^133 < 9 * 409^133',
        c10 * 409**133 < 3 ** (2 * 409) and 410**133 < 9 * 409**133,
    )
    checker.check(
        'threshold holds at every r with 406 <= r <= 3000 (direct)',
        all(holds(r) for r in range(406, 3001)),
    )
    # context for the card: the two-move bound of L13575 (3b),
    # 3 (14.3 log2 r + 13.028) <= A, holds for all A > r once r >= 411
    # (sufficient: 2^(10(r+1) - 391) >= r^429) and fails at (410, 411)
    # (sufficient: 2^(4110 - 390) < 410^429)
    checker.check(
        'L13575 (3b) at two moves: holds for 411 <= r <= 3000, fails at (410, 411)',
        all(2 ** (10 * (r + 1) - 391) >= r**429 for r in range(411, 3001))
        and 2 ** (4110 - 390) < 410**429,
    )


def convergents() -> list[tuple[int, int]]:
    """Return (p_j, q_j) for 0 <= j <= 11 from the partial quotients."""
    p_prev, q_prev, p, q = 1, 0, PARTIAL_QUOTIENTS[0], 1
    out = [(p, q)]
    for a_j in PARTIAL_QUOTIENTS[1:]:
        p_prev, q_prev, p, q = p, q, a_j * p + p_prev, a_j * q + q_prev
        out.append((p, q))
    return out


def standard_words(convs: list[tuple[int, int]]) -> list[bytes]:
    """Return s_0, ..., s_11 over the letters 1, 2."""
    words = [bytes([1]), bytes([2])]
    for j in range(2, len(convs)):
        words.append(words[j - 1] * PARTIAL_QUOTIENTS[j] + words[j - 2])
    return words


def rho_times_four(word: list[int]) -> int:
    """Return 4 rho(word) for a formal word whose prefix sums are >= -2."""
    k = len(word)
    total = 0
    height = 0
    for m in range(k):
        total += 3 ** (k - 1 - m) << (height + 2)
        height += word[m]
    return total


def definition_first(
    j: int, convs: list[tuple[int, int]], words: list[bytes]
) -> tuple[int, int, int]:
    """Return (tested, hits, letter-valid hits) at level j by definition."""
    p, q = convs[j]
    dd = (1 << p) - 3**q
    base = list(words[j])
    tested = hits = valid_hits = 0
    for rot in range(q):
        u = base[rot:] + base[:rot]
        for s1 in range(q):
            for s2 in range(s1 + 1, q):
                for d1 in (1, -1):
                    for d2 in (1, -1):
                        w = list(u)
                        for s, d in ((s1, d1), (s2, d2)):
                            w[(s - 1) % q] += d
                            w[s] -= d
                        tested += 1
                        if rho_times_four(w) % dd == 0:
                            hits += 1
                            valid_hits += min(w) > 0
    return tested, hits, valid_hits


def check_levels(checker: Checker, quick: bool) -> None:
    """Clause (iii): the convergent levels 4 <= j <= 11 of L576."""
    convs = convergents()
    # [a_0; ..., a_11] starts the expansion of log2(3) exactly when log2(3)
    # lies strictly between p_11/q_11 and (p_11 + p_10)/(q_11 + q_10)
    (p10, q10), (p11, q11) = convs[10], convs[11]
    lo_side = (1 << p11) - 3**q11
    hi_side = (1 << (p11 + p10)) - 3 ** (q11 + q10)
    checker.check(
        'partial quotients 1,1,1,2,2,3,1,5,2,23,2,2 begin the expansion of log2(3)',
        lo_side * hi_side < 0
        and convs[8] == (1054, 665)
        and convs[11] == (125743, 79335),
    )
    words = standard_words(convs)
    rot_ok = True
    for j in range(2, 12):
        p, q = convs[j]
        lower = bytes(((i + 1) * p) // q - (i * p) // q for i in range(q))
        rot_ok = rot_ok and len(words[j]) == q and (lower + lower).find(words[j]) >= 0
    checker.check(
        's_j is a rotation of the lower Christoffel word for 2 <= j <= 11', rot_ok
    )
    tested3, hits3, valid3 = definition_first(3, convs, words)
    checker.check(
        'level 3 by definition: 20 hits over 5 rotations, none letter-valid',
        (tested3, hits3, valid3) == (5 * 40, 20, 0),
        f'got {(tested3, hits3, valid3)}',
    )
    top_def = 5 if quick else 6
    counts = {4: 12 * 264, 5: 41 * 3280, 6: 53 * 5512}
    for j in range(4, top_def + 1):
        tested, hits, _ = definition_first(j, convs, words)
        checker.check(
            f'level {j} by definition: no hit among all {counts[j]} '
            f'(rotation, word) pairs',
            tested == counts[j] and hits == 0,
            f'got {(tested, hits)}',
        )
    top_cell = 9 if quick else 11
    for j in range(8, top_cell + 1):
        p, q = convs[j]
        checker.check(
            f'census of the cell (q_{j}, p_{j}) = ({q}, {p}): no closing word',
            not cell_hits(q, p),
        )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    top = 100 if args.quick else 430
    check_census(checker, top, 16 if args.quick else 30)
    check_proof_steps(checker, args.quick, top)
    check_levels(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
