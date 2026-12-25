"""Check the identification of three-jump words and single-lift words.

Run it from the repository root; _index.md in this folder gives the command.

Cells are the pairs (n, E) with gcd(n, E) = 1, n < E < 2n and
2^E > 3^n. All arithmetic is on Python integers. The full run takes
under half a minute; --quick uses smaller ranges and takes about a
second. The checks test the statement at the listed cells and the
counts quoted from L1064 and L1065; the proof covers every cell.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


def cells(lo: int, hi: int) -> list[tuple[int, int]]:
    """List the coprime cells with lo <= n < hi, n < E < 2n and D > 0."""
    return [
        (n, e)
        for n in range(lo, hi)
        for e in range(n + 1, 2 * n)
        if gcd(n, e) == 1 and 2**e > 3**n
    ]


def mechanical(n: int, e: int) -> list[int]:
    """Return the lower mechanical word b_j = floor((j+1)E/n) - floor(jE/n)."""
    return [((j + 1) * e) // n - (j * e) // n for j in range(n)]


def canon(w: list[int]) -> tuple[int, ...]:
    """Return the least rotation of w, a complete necklace invariant."""
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))


def jumps(w: list[int], e: int) -> list[int]:
    """Return the jumps f(r) - f(r-1), 0 <= r < n, with f(-1) = f(n-1) - 1."""
    n = len(w)
    f = [0] * n
    total = 0
    for j in range(n):
        f[(j * e) % n] = total - (j * e) // n
        total += w[j]
    return [f[r] - (f[r - 1] if r else f[n - 1] - 1) for r in range(n)]


def support(w: list[int], e: int) -> list[tuple[int, int]]:
    """Return the nonzero jumps as (position, value) pairs."""
    return [(r, x) for r, x in enumerate(jumps(w, e)) if x]


def lift(n: int, e: int, low: int, high: int) -> list[int]:
    """Return the single-lift word of L10997 for the interval [low, high)."""
    b = mechanical(n, e)
    k = [1 if low <= (e * j) % n < high else 0 for j in range(n)]
    return [b[j] + k[j] - k[(j + 1) % n] for j in range(n)]


def raised(n: int, e: int, u: int, v: int) -> list[int]:
    """Return the word whose prefixes are floor(jE/n) + 1_[u,v)(jE mod n)."""
    prefix = [(j * e) // n + (1 if u <= (j * e) % n < v else 0) for j in range(n)]
    prefix.append(e)
    return [prefix[j + 1] - prefix[j] for j in range(n)]


def numerator(w: list[int]) -> int:
    """Return rho(w) = sum_j 3^(n-1-j) 2^(A_j)."""
    n, total, rho = len(w), 0, 0
    for j in range(n):
        rho += 3 ** (n - 1 - j) * 2**total
        total += w[j]
    return rho


def compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    """Yield every word of positive integers with the given length and sum."""
    if parts == 1:
        yield (total,)
        return
    for a in range(1, total - parts + 2):
        for rest in compositions(total - a, parts - 1):
            yield (a, *rest)


def lift_class(sup: list[tuple[int, int]], n: int) -> tuple[int, int] | None:
    """Return (l, d) for the jump pattern +1, -1, +1 read from its first +1."""
    neg = next(r for r, x in sup if x == -1)
    pos = [r for r, x in sup if x == 1]
    for p in pos:
        other = next(q for q in pos if q != p)
        if (neg - p) % n < (other - p) % n:
            return (neg - p) % n, (other - p) % n
    return None


def check_five_jumps(chk: Checker) -> None:
    """At (5, 9) only one of three five-jump necklaces has two lift intervals."""
    n, e = 5, 9
    five = {canon(list(w)) for w in compositions(e, n) if len(support(list(w), e)) == 5}
    b = mechanical(n, e)
    two = set()
    for size in range(1, e - n):
        for subset in combinations(range(1, e - n), size):
            k = [1 if (e * j) % n in subset else 0 for j in range(n)]
            runs = sum(1 for q in subset if q - 1 not in subset)
            if runs == 2:
                two.add(canon([b[j] + k[j] - k[(j + 1) % n] for j in range(n)]))
    chk.check(
        'at (5, 9): five-jump necklaces 11115, 11133, 11313; two intervals: 11313',
        five == {(1, 1, 1, 1, 5), (1, 1, 1, 3, 3), (1, 1, 3, 1, 3)}
        and two == {(1, 1, 3, 1, 3)},
    )


def check_lift_side(chk: Checker, grid: list[tuple[int, int]]) -> None:
    """Lift words have three jumps; (u, v) = (n-d, n-d+l) and L1065 agree."""
    jump_ok = form_ok = count_ok = range_ok = binary_ok = residue_ok = True
    for n, e in grid:
        r0 = e - n
        d = 2**e - 3**n
        # the residue y with y^n = 2 and y^E = 3 modulo D
        u = pow(e, -1, n)
        y = pow(3, u, d) * pow(2, -((u * e - 1) // n), d) % d
        residue_ok &= pow(y, n, d) == 2 and pow(y, e, d) == 3
        seen = set()
        for low, high in combinations(range(1, r0 + 1), 2):
            w = lift(n, e, low, high)
            jump_ok &= min(w) >= 1 and sum(w) == e
            jump_ok &= support(w, e) == [(0, 1), (low, -1), (high, 1)]
            u, v = n - high, n - high + low
            # L1065 uses s = u, L = v - u, p = n - v = d - l, q = n - u = d
            form_ok &= canon(raised(n, e, u, v)) == canon(w)
            form_ok &= (n - v, n - u) == (high - low, high)
            binary_ok &= (max(w) <= 2) == (high <= 2 * n - e)
            value = (1 - pow(y, high - low, d) + pow(y, high, d)) % d
            residue_ok &= gcd(d, numerator(w)) == gcd(d, value)
            seen.add(canon(w))
        count_ok &= len(seen) == comb(r0, 2)
        for u in range(1, n):
            for v in range(u + 1, n):
                range_ok &= (min(raised(n, e, u, v)) >= 1) == (u >= 2 * n - e)
    chk.check('lift words are positive with jumps +1 at 0, -1 at l, +1 at d', jump_ok)
    chk.check('the interval form (n-d, n-d+l) gives the same necklace', form_ok)
    chk.check('distinct (l, d) give C(E-n, 2) distinct necklaces', count_ok)
    chk.check('an interval form 1 <= u < v < n is positive iff u >= 2n-E', range_ok)
    chk.check('W(l, d) has letters 1 and 2 only iff d <= 2n-E', binary_ok)
    chk.check('gcd(D, rho(W(l, d))) = gcd(D, 1 - y^(d-l) + y^d)', residue_ok)


def check_all_words(chk: Checker, grid: list[tuple[int, int]]) -> int:
    """Enumerate every positive word and compare the two necklace sets."""
    equal = no_two = True
    four = {}
    for n, e in grid:
        three = set()
        four[n, e] = set()
        for w in compositions(e, n):
            size = len(support(list(w), e))
            no_two &= size != 2
            if size == 3:
                three.add(canon(list(w)))
            if size == 4:
                four[n, e].add(canon(list(w)))
        lifts = {
            canon(lift(n, e, low, high))
            for low, high in combinations(range(1, e - n + 1), 2)
        }
        equal &= three == lifts
    chk.check('three-jump necklaces equal lift necklaces in every cell', equal)
    chk.check('no positive word has exactly two jumps', no_two)
    chk.check(
        'four-jump words exist in every enumerated cell except (3, 5)',
        all(bool(four[c]) == (c != (3, 5)) for c in grid),
    )
    return len(grid)


def check_four_jumps(chk: Checker) -> None:
    """Witnesses for four jumps at (4, 7) and (5, 8)."""
    chk.check(
        'at (4, 7): 1114 is positive with jumps +1, -2, +1, +1',
        support([1, 1, 1, 4], 7) == [(0, 1), (1, -2), (2, 1), (3, 1)],
    )
    b = mechanical(5, 8)
    double = set()
    for i, j in combinations(range(5), 2):
        for x in (1, -1):
            for y in (1, -1):
                w = b[:]
                w[i] += x
                w[(i + 1) % 5] -= x
                w[j] += y
                w[(j + 1) % 5] -= y
                if min(w) >= 1:
                    double.add(canon(w))
    four = {canon(list(w)) for w in compositions(8, 5) if len(support(list(w), 8)) == 4}
    chk.check(
        'at (5, 8): the four-jump necklaces 11123, 11132 are double moves of 12122',
        four == {(1, 1, 1, 2, 3), (1, 1, 1, 3, 2)} and four <= double,
    )


def check_deviation_runs(chk: Checker, grid: list[tuple[int, int]]) -> None:
    """Two-level one-run deviation words are the lift necklaces."""
    ok = True
    for k, a in grid:
        t = a - k - 1
        base = [(s * a + t) // k for s in range(k)]
        index = [k - 1 - ((s * a + t) % k) for s in range(k)]
        lifts = {
            canon(lift(k, a, low, high))
            for low, high in combinations(range(1, a - k + 1), 2)
        }
        runs, found = set(), set()
        for low in range(1, k):
            for high in range(low + 1, k):
                for c in range(-3, 3):
                    q = [base[s] + c + (low <= index[s] < high) for s in range(k)]
                    if (
                        q[0] < 0
                        or q[-1] >= a
                        or any(q[i] >= q[i + 1] for i in range(k - 1))
                    ):
                        continue
                    runs.add((low, high))
                    found.add(
                        canon(
                            [q[i + 1] - q[i] for i in range(k - 1)] + [a - q[-1] + q[0]]
                        )
                    )
        expected = {(x, z) for x in range(1, k) for z in range(x + 1, k) if z <= a - k}
        ok &= runs == expected and found == lifts
    chk.check(
        'two-level one-run deviation words: run [a, b) iff b <= A-K, lift necklaces', ok
    )


def check_swaps(chk: Checker, grid: list[tuple[int, int]]) -> list[int]:
    """Classify every letter-valid single swap of the mechanical word."""
    counts_ok = predicted_ok = exceptions_ok = union_ok = unit_ok = True
    totals = [0, 0, 0]
    for n, e in grid:
        b = mechanical(n, e)
        base = canon(b)
        r0 = e - n
        d = 2**e - 3**n
        valid = 0
        hit = set()
        for i in range(n):
            for sigma in (1, -1):
                w = b[:]
                w[i] += sigma
                w[(i + 1) % n] -= sigma
                if min(w) < 1:
                    continue
                valid += 1
                k = ((i + 1) * e) % n
                if canon(w) == base:
                    totals[2] += 1
                    exceptions_ok &= len(support(w, e)) == 1
                    exceptions_ok &= (i == n - 1 and sigma == -1) or (
                        i < n - 1 and sigma == 1 and k == n - 1
                    )
                    unit_ok &= gcd(d, numerator(w)) == 1
                    continue
                totals[1] += 1
                pair = (k, k + 1) if sigma == -1 else (1, n - k)
                predicted_ok &= i < n - 1 and 1 <= pair[0] < pair[1] <= r0
                predicted_ok &= canon(lift(n, e, *pair)) == canon(w)
                hit.add(pair)
        totals[0] += valid
        counts_ok &= valid == 2 * r0
        union_ok &= len(hit) == 2 * r0 - 3
    chk.check('each cell has exactly 2(E-n) letter-valid single swaps', counts_ok)
    chk.check('interior swaps give (k, k+1) for -1 and (1, n-k) for +1', predicted_ok)
    chk.check(
        'exactly the two predicted swaps give the mechanical necklace', exceptions_ok
    )
    chk.check('the two mechanical swaps have numerator coprime to D', unit_ok)
    chk.check('the swaps reach exactly 2(E-n)-3 lift necklaces', union_ok)
    return totals


def check_first_cells(chk: Checker) -> None:
    """Recount the 305 cells K < 500 with A = bitlength(3^K) from the swaps."""
    plus = minus = pairs = number = rotations = 0
    for n in range(2, 500):
        e = (3**n).bit_length()
        if gcd(n, e) != 1:
            continue
        number += 1
        b = mechanical(n, e)
        for p in range(1, n):
            plus += b[p] - 1 >= 1
            minus += b[p - 1] - 1 >= 1
            rotations += b[p] - 1 >= 1 and (p * e) % n == n - 1
        pairs += comb(e - n, 2)
    chk.check(
        'L1064 and L1065 counts: 305 cells, 44864 and 44559 carries, 4347724 pairs',
        (number, plus, minus, pairs) == (305, 44864, 44559, 4347724),
        f'{(number, plus, minus, pairs)}',
    )
    chk.check(
        'exactly one positive carry per cell has pA = -1 mod K: 305 in all',
        rotations == number == 305,
        f'{rotations}',
    )


def single_swaps(base: list[int]) -> list[list[int]]:
    """Return the letter-valid words base + sigma e_i - sigma e_(i+1)."""
    n = len(base)
    out = []
    for i in range(n):
        for sigma in (1, -1):
            w = base[:]
            w[i] += sigma
            w[(i + 1) % n] -= sigma
            if min(w) >= 1:
                out.append(w)
    return out


def check_convergents(
    chk: Checker, levels: tuple[int, ...], all_rotations: bool
) -> None:
    """Check the one-move shell of s_j at convergent levels with D_j > 0."""
    quotients = [1, 1, 1, 2, 2, 3, 1, 5, 2]
    p, q = [1, 2], [1, 1]
    words = [[1], [2]]
    for j in range(2, max(levels) + 1):
        p.append(quotients[j] * p[j - 1] + p[j - 2])
        q.append(quotients[j] * q[j - 1] + q[j - 2])
        words.append(words[j - 1] * quotients[j] + words[j - 2])
    rotation_ok = shell_ok = match_ok = True
    for j in levels:
        n, e, s = q[j], p[j], words[j]
        rotation_ok &= 2**e > 3**n and canon(s) == canon(mechanical(n, e))
        # each rotation of s is b rotated by some t, and its one-move
        # words are the swaps of b rotated by the same t
        b = mechanical(n, e)
        swaps = single_swaps(b)
        starts = range(n) if all_rotations else range(1)
        for start in starts:
            base = s[start:] + s[:start]
            shifts = [t for t in range(n) if b[t:] + b[:t] == base]
            moved = single_swaps(base)
            match_ok &= len(shifts) == 1 and len(moved) == 2 * (e - n)
            for t in shifts:
                match_ok &= sorted(map(tuple, moved)) == sorted(
                    tuple(w[t:] + w[:t]) for w in swaps
                )
            mech_count = 0
            for i in range(n):
                for sigma in (1, -1):
                    w = base[:]
                    w[i] += sigma
                    w[(i + 1) % n] -= sigma
                    if min(w) < 1:
                        continue
                    sup = support(w, e)
                    if len(sup) == 1:
                        mech_count += 1
                        continue
                    pair = lift_class(sup, n) if len(sup) == 3 else None
                    shell_ok &= pair is not None and 1 <= pair[0] < pair[1] <= e - n
            shell_ok &= mech_count == 2
    chk.check('s_j is a rotation of the mechanical word with D_j > 0', rotation_ok)
    chk.check('one-move words of s_j are lift words except two per rotation', shell_ok)
    chk.check(
        'rotations of s_j are b rotated by t, one-move words the swaps rotated by t',
        match_ok,
    )


def main() -> int:
    """Run the checks."""
    args = evidence_parser(__doc__ or 'Check three-jump words.').parse_args()
    chk = Checker()
    quick = args.quick
    w = mechanical(5, 8)
    chk.check('witness: mechanical word at (5, 8) is 12122', w == [1, 2, 1, 2, 2])
    chk.check(
        'witness: lift words at (5, 8) are 11222, 11213, 12113',
        [lift(5, 8, a, c) for a, c in ((1, 2), (1, 3), (2, 3))]
        == [[1, 1, 2, 2, 2], [1, 1, 2, 1, 3], [1, 2, 1, 1, 3]],
    )
    chk.check(
        'witness: the +1 swap at positions 2, 3 of 12122 is a rotation',
        canon([1, 2, 2, 1, 2]) == canon(w) and len(support([1, 2, 2, 1, 2], 8)) == 1,
    )
    check_lift_side(chk, cells(3, 25 if quick else 41))
    number = check_all_words(chk, cells(3, 9 if quick else 11))
    print(f'  all positive words enumerated in {number} cells')
    totals = check_swaps(chk, cells(3, 16 if quick else 30))
    print(f'  swaps: {totals[0]} valid, {totals[1]} lift, {totals[2]} mechanical')
    if not quick:
        chk.check(
            'swap totals over 3 <= n < 30: 112 cells, 3534 = 3310 + 224',
            (len(cells(3, 30)), *totals) == (112, 3534, 3310, 224),
        )
        check_first_cells(chk)
    check_convergents(chk, (3, 5) if quick else (3, 5, 7), all_rotations=not quick)
    check_deviation_runs(chk, cells(3, 12 if quick else 16))
    check_four_jumps(chk)
    check_five_jumps(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
