"""Exact finite controls for the bounded-depth SAT sketch.

From the repository root, use uv run --no-sync python with this path.
Only stdlib and tools are needed; no files are written; default and
--quick agree and run in well under a minute. The checks cover the
depth-preserving convergent completion, the block coordinates, the B=2
density forcing and its code witness, an integer realizing the whole
coded witness with its carry defects and zero counts, the refuel
thresholds of the potential neutral on P, the negative-cycle
sign-site, the two-completion partial sums, the moving-base telescope
F3, the carry-column defect, the quantitative word-count tail, finite
actual floor windows, transported two-sided spacings, capped inverse
predecessors and their reciprocal mass, the exact
leading/parity overlap boundary, finite floored shadow realizers,
and the integer-rounding shadow consumer with its periodic rational
control. No finite
prefix is treated as a certificate of infinite survival or a global
floor.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map once; also valid on negative integers."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def val2(x: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    x = abs(x)
    return (x & -x).bit_length() - 1


def parity_word(x: int, length: int) -> tuple[int, ...]:
    """Return the first parities of the shortcut orbit."""
    bits = []
    for _ in range(length):
        bits.append(x % 2)
        x = step(x)
    return tuple(bits)


def avoids(word: tuple[int, ...], bound: int) -> bool:
    """Test that no run of ones exceeds the ceiling."""
    run = 0
    for bit in word:
        run = run + 1 if bit else 0
        if run > bound:
            return False
    return True


def carry_data(x: int) -> tuple[int, int]:
    """Return carries and carry-free columns above t in 2x+(x+1)."""
    t = val2(x + 1)
    a, b = 2 * x, x + 1
    incoming = carries = free = 0
    column = 0
    while a or b or incoming:
        incoming = ((a & 1) + (b & 1) + incoming) // 2
        carries += incoming
        if t < column <= x.bit_length() and not incoming:
            free += 1
        a >>= 1
        b >>= 1
        column += 1
    return carries, free


def completion(u: tuple[int, ...]) -> int:
    """Return the L582 realizer of u ending in a power of two."""
    n_len, ones = len(u), sum(u)
    if ones == 0:
        return 2 ** (n_len + 2)
    c, seen = 0, 0
    for j, bit in enumerate(u):
        if bit:
            seen += 1
            c += 3 ** (ones - seen) * 2**j
    exponent = n_len + 2
    while pow(2, exponent, 3**ones) != c % 3**ones or 2**exponent <= c:
        exponent += 1
    return (2**exponent - c) // 3**ones


def affine_word(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return a,c,d for the branch map (a*x+c)/d of a finite word."""
    a, c, d = 1, 0, 1
    for bit in word:
        a *= 3**bit
        c = 3**bit * c + bit * d
        d *= 2
    return a, c, d


def nearest(x: Fraction) -> int:
    """Round to the nearest integer, taking the larger at a tie."""
    shifted = x + Fraction(1, 2)
    return shifted.numerator // shifted.denominator


def check_shadow_overlap(checks: Checker) -> None:
    """Check overlap, finite floors and rounding; no infinite realizer is used."""
    overlap = True
    cells = 0
    for length in range(2, 10):
        for k in range(1, length + 1):
            for m in range(1, length + 2):
                for top in range(2 ** (k - 1), 2**k):
                    lo = top * 2 ** (length - k)
                    hi = (top + 1) * 2 ** (length - k)
                    counts: dict[tuple[int, ...], int] = {}
                    for value in range(lo, hi):
                        word = parity_word(value, m)
                        counts[word] = counts.get(word, 0) + 1
                    if k + m <= length:
                        overlap &= len(counts) == 2**m and set(counts.values()) == {
                            2 ** (length - k - m)
                        }
                    else:
                        overlap &= len(counts) == hi - lo and max(counts.values()) == 1
                    cells += 1
    checks.check(
        'leading/parity counts on all cells L=2..9, k=1..L, m=1..L+1',
        overlap
        and cells == sum((length + 1) * (2**length - 1) for length in range(2, 10)),
        f'{cells} cells',
    )
    checks.check(
        'overlap already occurs before m=L: leading 100 versus 101 at L=4',
        [parity_word(x, 2) for x in range(8, 12)] == [(0, 0), (1, 0), (0, 1), (1, 1)],
    )

    period = tuple(map(int, '110' * 3 + '10'))
    a, c, d = affine_word(period)
    shadow = Fraction(c, a - d)
    first_shadow = shadow
    growth = Fraction(257, 256)
    bound = growth / (3 * (growth - 1))
    ratio = Fraction(1)
    numerators, defects, distances = [], [], []
    weighted = Fraction(0)
    floors = True
    for bit in period:
        numerators.append(shadow * 139)
        distances.append(abs(shadow - nearest(shadow)))
        later = (3**bit * shadow - bit) / 2
        defect = 3**bit * nearest(shadow) - bit - 2 * nearest(later)
        defects.append(defect)
        weighted += Fraction(defect, 3**bit) / ratio
        ratio *= Fraction(3**bit, 2)
        floors &= ratio >= growth ** len(defects)
        floors &= 0 < shadow <= bound
        shadow = later
    checks.check(
        'PPPQ rational shadow is periodic, bounded, floored, and leaves the 1/5 tube',
        (a, c, d) == (2187, 3767, 2048)
        and first_shadow == Fraction(3767, 139)
        and shadow == first_shadow
        and numerators
        == [3767, 5581, 8302, 4151, 6157, 9166, 4583, 6805, 10138, 5069, 7534]
        and max(distances) == Fraction(65, 139)
        and floors,
    )
    checks.check(
        'periodic rounding defects have density 5/11 and a finite signed budget',
        defects == [0, -1, 0, 1, -1, 0, 0, 0, 1, -1, 0]
        and sum(value != 0 for value in defects) == 5
        and weighted == Fraction(-14, 2187)
        and weighted / (1 - 1 / ratio) == Fraction(-14, 139),
    )

    realizers = True
    for copies in range(1, 9):
        word = period * copies
        a, c, d = affine_word(word)
        seed = (-c * pow(a, -1, d)) % d
        value, prod = seed, Fraction(1)
        realizers &= 0 < seed < d and seed.bit_length() <= len(word)
        for s, bit in enumerate(word):
            realizers &= value % 2 == bit and val2(value + 1) <= 2
            if bit:
                prod *= 1 + Fraction(1, 3 * value)
            value = step(value)
            a_s, c_s, d_s = affine_word(word[: s + 1])
            r_s = Fraction(a_s, d_s)
            partial = Fraction(c_s, a_s)
            realizers &= value == r_s * (seed + partial)
            realizers &= r_s >= growth ** (s + 1)
            realizers &= value >= seed * growth ** (s + 1)
            realizers &= seed * (prod - 1) == partial <= bound
    checks.check(
        'eight finite integer realizers have a floor, depth cap, overlap, and bounded truncated shadow',
        realizers,
    )

    rounding = True
    accepted = 0
    for denominator in (20, 40):
        for numerator in range(1, 80 * denominator):
            value = Fraction(numerator, denominator)
            for bit in (0, 1):
                later = (3**bit * value - bit) / 2
                p, q = nearest(value), nearest(later)
                if abs(value - p) <= Fraction(1, 10) and abs(later - q) <= Fraction(
                    1, 10
                ):
                    rounding &= p % 2 == bit and 2 * q == 3**bit * p - bit
                    accepted += 1
    checks.check(
        'adjacent 1/10-near shadows force integer parity and the signed map',
        rounding and accepted == 878,
        f'{accepted} accepted grid pairs',
    )
    value, later = Fraction(31, 5), Fraction(44, 5)
    checks.check(
        'the strict 1/5 boundary matters: nearest integers 6 and 9 have wrong parity',
        later == (3 * value - 1) / 2
        and abs(value - nearest(value)) == abs(later - nearest(later)) == Fraction(1, 5)
        and nearest(value) % 2 == 0
        and 3 * nearest(value) - 1 - 2 * nearest(later) == -1,
    )


def check_inverse_mass(checks: Checker) -> None:
    """Check the convergent S_2 family and exact tail bounds for its predecessors."""
    survivors = bounds = True
    allowed = excluded = 0
    for r in range(9):
        k = 5 + 9 * r
        y = (2 * 4**k - 5) // 9
        later = (4**k - 1) // 3
        survivors &= 9 * y == 2 * 4**k - 5
        survivors &= y % 3 == 2 and val2(y + 1) == 2
        survivors &= step(y) == later and val2(later + 1) == 1
        survivors &= 3 * later + 1 == 2 ** (2 * k)
        partial = Fraction(0)
        for exponent in range(1, 34, 2):
            x = (2**exponent * y - 1) // 3
            survivors &= 3 * x + 1 == 2**exponent * y
            survivors &= val2(3 * x + 1) == exponent
            if exponent == 1:
                excluded += 1
                survivors &= val2(x + 1) == 3
            else:
                allowed += 1
                survivors &= val2(x + 1) == 1
                partial += Fraction(1, x)
        # The remaining odd exponents start at 35. Both bounds come
        # from summing geometric majorants/minorants, not truncation.
        tail_lower = Fraction(4, 2**35 * y)
        tail_upper = Fraction(4, 2**35 * y - 1)
        bounds &= Fraction(1, 2 * y) < partial + tail_lower
        bounds &= partial + tail_upper < 1 / (2 * (y - Fraction(1, 8)))
        bounds &= 1 / (2 * (y - Fraction(1, 8))) < Fraction(1, y)
    checks.check(
        'nine convergent S_2 roots: 144 capped inverse branches and nine depth-3 exclusions',
        survivors and allowed == 144 and excluded == 9,
    )
    checks.check(
        'inverse mass is between 1/(2y) and 1/(2(y-1/8)), strictly below 1/y',
        bounds,
    )


def main() -> int:
    """Run the controls and propagate the explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()

    # depth-preserving completion of every capped finite word
    for bound in range(1, 5):
        words = ok = 0
        for length in range(1, 11):
            for u in product((0, 1), repeat=length):
                if not avoids(u, bound):
                    continue
                words += 1
                n = completion(u)
                z, capped = n, True
                for _ in range(length):
                    capped &= val2(z + 1) <= bound
                    z = step(z)
                end_power = z > 0 and z & (z - 1) == 0
                while z != 1:
                    capped &= val2(z + 1) <= bound
                    z = step(z)
                ok += parity_word(n, length) == u and end_power and capped
        expected = sum(
            sum(avoids(w, bound) for w in product((0, 1), repeat=k))
            for k in range(1, 11)
        )
        checks.check(
            f'B={bound}: every capped word of length <=10 completes '
            'with the full depth cap through a power of two',
            words == expected and ok == words,
            f'{ok}/{words}',
        )

    # block coordinates: the U map and the B=2 map in e=x+5
    block_u = block_e = True
    for x in range(1, 2**14):
        a = 0 if x % 2 == 0 else val2(x + 1)
        y = x
        for _ in range(a + 1):
            y = step(y)
        big_x = x + 1
        block_u &= y + 1 == (3**a * (big_x >> a) + 1) // 2
        e = x + 5
        if e % 8 == 0:
            block_e &= a == 2 and parity_word(x, 3) == (1, 1, 0)
            block_e &= step(step(step(x))) + 5 == 9 * e // 8
        elif e % 4 == 2:
            block_e &= a == 1 and parity_word(x, 2) == (1, 0)
            block_e &= step(step(x)) + 5 == 3 * (e + 2) // 4
        elif e % 2 == 1:
            block_e &= x % 2 == 0 and step(x) + 5 == (e + 5) // 2
        else:
            block_e &= a >= 3
    checks.check('block map b_a equals U(X)=(3^a X/2^a+1)/2 in X=x+1', block_u)
    checks.check('B=2 block orbit in e=x+5 and the forbidden class 4 mod 8', block_e)

    # density forcing at B=2: P-runs of at most two cap the density at 5/8
    cap = True
    letters = {'P': (3, 2), 'Q': (2, 1), 'Z': (1, 0)}
    for size in range(1, 11):
        for cyc in product('PQZ', repeat=size):
            text = ''.join(cyc)
            if 'PPP' in text + text[:2] or set(text) == {'P'}:
                continue
            length = sum(letters[c][0] for c in cyc)
            ones = sum(letters[c][1] for c in cyc)
            cap &= 8 * ones <= 5 * length
    checks.check('cyclic block words with P-runs <=2 have density <=5/8', cap)
    checks.check(
        '5/8 subcritical, 7/11 and 12/19 supercritical (exact)',
        3**5 < 2**8 and 3**7 > 2**11 and 3**12 > 2**19,
    )

    # the code witness: Thue-Morse coded by PPPQ and PPPQPPQ
    tm = [bin(k).count('1') % 2 for k in range(128)]
    code = {0: 'PPPQ', 1: 'PPPQPPQ'}
    blocks = ''.join(code[b] for b in tm)
    expand = {'P': '110', 'Q': '10'}
    word = ''.join(expand[c] for c in blocks)
    decoded, i = [], 0
    while i < len(blocks):
        if blocks.startswith('PPPQPPQ', i) and not blocks.startswith('PPPQPPP', i):
            decoded.append(1)
            i += 7
        else:
            decoded.append(0)
            i += 4
    worst = 0
    for r in range(len(word)):
        ones = 0
        for n_len in range(1, len(word) - r + 1):
            ones += word[r + n_len - 1] == '1'
            deficit = 0
            while 3**ones * 2**deficit < 2**n_len:
                deficit += 1
            worst = max(worst, deficit)
    checks.check(
        'code witness avoids 111 and (110)^4 and decodes to Thue-Morse',
        '111' not in word and '110' * 4 not in word and decoded == tm,
    )
    checks.check(
        'code witness is uniformly supercritical from every base',
        worst <= 4,
        f'largest deficit {worst}',
    )

    # realize the whole coded word by an integer and record E and Z
    modulus = 2 ** len(word)
    inverse_three = pow(3, -1, modulus)
    realizer, power = 0, inverse_three
    for position, letter in enumerate(word):
        if letter == '1':
            realizer = (realizer - 2**position * power) % modulus
            power = power * inverse_three % modulus
    z, follows, rows = realizer, True, []
    for letter in word:
        follows &= z % 2 == int(letter)
        if z % 2:
            length = z.bit_length()
            rows.append((length, carry_data(z)[1], length - z.bit_count(), val2(z + 1)))
        z = step(z)
    checks.check(
        'the realizer of the 1920-letter coded word follows it, depths <=2',
        follows
        and len(word) == 1920
        and realizer.bit_length() == 1920
        and len(rows) == 1216
        and max(row[3] for row in rows) == 2,
    )
    checks.check(
        'pinned defects on the realized prefix: min E=828, min Z=885, '
        'and 2L<=5E,5Z<=3L at every odd point',
        min(row[1] for row in rows) == 828
        and min(row[2] for row in rows) == 885
        and all(
            2 * a <= 5 * b <= 3 * a and 2 * a <= 5 * c <= 3 * a for a, b, c, _ in rows
        ),
    )

    # refuel thresholds of the potential log2(x+5)+v2(x+5)log2(9/8)/3
    refuel = True
    for x in range(1, 2**16, 4):
        e_next = step(step(x)) + 5
        refuel &= (val2(e_next) >= 9) == ((x + 7) % 2**11 == 0)
    for x in range(2, 2**21, 2):
        e_next = step(x) + 5
        refuel &= (val2(e_next) >= 18) == ((x + 10) % 2**19 == 0)
    checks.check(
        'refuel thresholds (9/8)^7<64/27<(9/8)^8, (9/8)^17<8<(9/8)^18 '
        'and refuel classes x=-7 mod 2^11, x=-10 mod 2^19',
        27 * 9**7 < 64 * 8**7
        and 27 * 9**8 > 64 * 8**8
        and 9**17 < 8 * 8**17
        and 9**18 > 8 * 8**18
        and refuel,
    )

    # sign-site: the negative cycle -5,-7,-10
    cyc = [-5]
    for _ in range(3):
        cyc.append(step(cyc[-1]))
    checks.check(
        'negative cycle -5,-7,-10 with word 110, depths <=2, 3^2>2^3',
        cyc == [-5, -7, -10, -5]
        and [c % 2 for c in cyc[:3]] == [1, 1, 0]
        and max(val2(c + 1) for c in cyc[:3]) == 2
        and 9 > 8,
    )

    # two-completion partial sums on actual orbits
    completion_ok = True
    for n in (27, 255, 703, 6171):
        z = [n]
        for _ in range(80):
            z.append(step(z[-1]))
        for base in (0, 3, 11):
            partial = []
            for horizon in range(0, 60):
                ones = [j for j in range(horizon) if z[base + j] % 2]
                value = sum(Fraction(2**e, 3 ** (k + 1)) for k, e in enumerate(ones))
                prod = Fraction(1)
                for v in z[base : base + horizon]:
                    if v % 2:
                        prod *= 1 + Fraction(1, 3 * v)
                completion_ok &= value == z[base] * (prod - 1)
                lower = 1 - Fraction(2, 3) ** len(ones)
                completion_ok &= value >= lower
                partial.append(value)
            completion_ok &= all(p <= q for p, q in pairwise(partial))
            w = z[base] % 2
            for horizon in range(1, 60):
                ones_now = [j for j in range(horizon) if z[base + j] % 2]
                ones_next = [j for j in range(horizon - 1) if z[base + 1 + j] % 2]
                now = sum(Fraction(2**e, 3 ** (k + 1)) for k, e in enumerate(ones_now))
                nxt = sum(Fraction(2**e, 3 ** (k + 1)) for k, e in enumerate(ones_next))
                completion_ok &= now == Fraction(w, 3) + Fraction(2, 3**w) * nxt
    checks.check(
        'partial sums equal z_N(prod-1), increase, exceed 1-(2/3)^k, '
        'and obey the 3x-1 recursion',
        completion_ok,
    )

    # F3 at moving bases and the carry-column defect
    telescope = defect = ledger = True
    for seed in (27, 255, 703, 871, 6171, 77671):
        x = seed
        pts = []
        for _ in range(200):
            pts.append(x)
            x = (3 * x + 1) >> val2(3 * x + 1)
        for i in range(120):
            length = pts[i].bit_length()
            h = 0
            while 2**h < (length + 2) ** 2:
                h += 1
            total = Fraction(0)
            for j in range(h):
                c, _ = carry_data(pts[i + j])
                total += Fraction(val2(pts[i + j] + 1) + c - 1, 2 ** (j + 1))
            boundary = Fraction(pts[i + h].bit_count(), 2**h)
            telescope &= pts[i].bit_count() == total + boundary
            telescope &= boundary <= Fraction(length + h, (length + 2) ** 2)
            telescope &= pts[i + 1].bit_length() <= length + 1
            c, free = carry_data(pts[i])
            zeros = length - pts[i].bit_count()
            nxt = pts[i + 1]
            ledger &= (
                nxt.bit_length() - nxt.bit_count()
                == 2 * zeros + nxt.bit_length() - length - free
            )
    for x in range(1, 2**14, 2):
        t = val2(x + 1)
        c, free = carry_data(x)
        above = bin(x)[2:][: x.bit_length() - t]
        defect &= c == x.bit_length() - t + 1 - free
        defect &= (free == 0) == ('00' not in above)
    checks.check(
        'F3 exact at horizon ceil(2 log2(L+2)) with the stated bound', telescope
    )
    checks.check('c=L-t+1-E and E=0 exactly on the 00-free stratum', defect)
    checks.check('zero-count ledger Z_(i+1)=2Z_i+l_i-E_i', ledger)
    checks.check('mutation: one run PPP already breaks the 5/8 cap', 8 * 7 > 5 * 11)
    checks.check(
        'mutation: x=9 has a carry-free column and a 00 above t',
        carry_data(9)[1] > 0 and '00' in bin(9)[2:],
    )
    checks.check(
        'mutation: the completion keeps no word containing 1^(B+1)',
        not avoids((1, 1, 1), 2) and avoids((1, 1, 0), 2),
    )

    # Quantitative tail bound: exact rational constants, not sampled asymptotics.
    recurrence_bound = geometric = True
    for bound in range(1, 9):
        rho = 2 - Fraction(1, 2 ** (bound + 1))
        constant = (2 / rho) ** bound
        geometric &= sum(rho ** (-k) for k in range(1, bound + 2)) < 1
        counts = [2**j for j in range(bound + 1)]
        for _ in range(bound + 1, 257):
            counts.append(sum(counts[-bound - 1 :]))
        for j, count in enumerate(counts):
            recurrence_bound &= count <= constant * rho**j
        for base in (0, 1, 8, 32, 64):
            actual_tail = sum(
                Fraction(counts[j], 2**j) for j in range(base, len(counts))
            )
            geometric_tail = constant * (rho / 2) ** base / (1 - rho / 2)
            geometric &= actual_tail <= geometric_tail
    checks.check(
        'F_B(j)<=A_B rho_B^j for B<=8, j<=256 (exact rationals)', recurrence_bound
    )
    checks.check('rho_B recurrence bound and geometric mass-tail controls', geometric)

    # These are finite actual windows only; no global-floor assertion is tested.
    floor_windows = shifted_windows = 0
    floor_control = True
    for seed in range(3, 2**12, 4):
        values = [seed]
        for _ in range(32):
            values.append(step(values[-1]))
        if min(values) < seed:
            continue
        depths = [val2(z + 1) for z in values]
        bound = max(depths)
        if bound > 8:
            continue
        floor_windows += 1
        distance = 3 * (bound - 2) // 2
        shift = max(range(len(values)), key=lambda j: 3 * depths[j] - 2 * j)
        shifted_windows += shift > 0
        floor_control &= shift <= distance and depths[shift] >= 2
        floor_control &= all(
            3 * depths[shift] >= 3 * depths[j] - 2 * (j - shift)
            for j in range(shift, len(values))
        )
        floor_control &= all(2**distance * z >= values[shift] for z in values[shift:])
    checks.check(
        'pd maximizer and relative floor on finite actual minimum windows',
        floor_control and floor_windows > 0 and shifted_windows > 0,
        f'windows {floor_windows}; nonzero shifts {shifted_windows}',
    )

    spacings = True
    for past in range(9):
        for future in range(9):
            for initial in range(1, 65):
                other = initial + 2 ** (past + future)
                x, y = initial, other
                odds = 0
                for _ in range(past):
                    spacings &= x % 2 == y % 2
                    odds += x % 2
                    x, y = step(x), step(y)
                spacings &= parity_word(x, future) == parity_word(y, future)
                spacings &= Fraction(y - x, 3**odds * 2**future) == 1
                spacings &= 2**past * (y - x) == 3**odds * (other - initial)
    checks.check(
        'two-sided normalized spacing equals the longer forward spacing', spacings
    )
    check_shadow_overlap(checks)
    check_inverse_mass(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
