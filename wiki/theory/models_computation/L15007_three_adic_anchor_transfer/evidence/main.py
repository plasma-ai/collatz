"""Check the three-adic transfer between two starts of one inverse word.

From the repository root give the command
nice -n 19 uv run --no-sync python
the path of this file:
wiki/theory/models_computation/L15007_three_adic_anchor_transfer/evidence/main.py

All arithmetic is exact (Python integers and fractions). The program
walks inverse words letter by letter and compares the result with the
four clauses of the claim: the one coset on which a word is legal, the
two sides of the ternary budget, the actual predecessors found by
forward iteration, and a word one division past the budget. It then
replays the start, the word and the anchor of selected cards that use the
step. Allow under half a minute, and a few seconds with --quick.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

# an inverse letter (b, s, c) is the map y -> (2^b y + c) / 3^s
Letter = tuple[int, int, int]
Word = tuple[Letter, ...]

EVEN, ODD = (1, 0, 0), (1, 1, -1)
P, U, V = (2, 0, 2), (2, 1, 0), (1, 1, -1)
SHORTCUT = (EVEN, ODD)
SECTION = (P, U, V)
SYRACUSE = tuple((b, 1, -1) for b in range(1, 9))
SHIFTED = ((1, 0, -1), (1, 1, 0))
MIXED = ((0, 0, 1), (2, 1, 4), (1, 2, -5))
MAPS = {SHORTCUT: 'T', SECTION: 'S', SYRACUSE: 'U'}
INFINITY = 10**9

POINTS = [Fraction(z) for z in (-17, -5, -3, -1, 0, 1, 2, 7, 10, 19, 27, 55, 82)] + [
    Fraction(p, q)
    for p, q in ((1, 2), (5, 8), (-3, 4), (13, 7), (-47, 3), (1, 3), (10, 9), (28, 27))
]


def valuation(x: Fraction) -> int:
    """Return the exponent of three in x."""
    if x == 0:
        return INFINITY
    count, num, den = 0, x.numerator, x.denominator
    while num % 3 == 0:
        num //= 3
        count += 1
    while den % 3 == 0:
        den //= 3
        count -= 1
    return count


def undo(letter: Letter, y: Fraction) -> Fraction:
    """Apply an inverse letter."""
    b, s, c = letter
    return (2**b * y + c) / Fraction(3**s)


def redo(letter: Letter, x: Fraction) -> Fraction:
    """Apply the forward letter."""
    b, s, c = letter
    return (3**s * x - c) / Fraction(2**b)


def forward(word: Word, x: Fraction) -> Fraction:
    """Apply a word of forward letters."""
    for letter in word:
        x = redo(letter, x)
    return x


def chain(word: Word, y: Fraction) -> tuple[bool, Fraction]:
    """Undo a word, testing three-adic integrality at every value."""
    legal = y.denominator % 3 != 0
    for letter in word:
        y = undo(letter, y)
        legal = legal and y.denominator % 3 != 0
    return legal, y


def totals(word: Word) -> tuple[int, int]:
    """Return the total binary exponent and the number of divisions."""
    return sum(b for b, _, _ in word), sum(s for _, s, _ in word)


def slope(w: Word, inverse: Word) -> Fraction:
    """Return 2^(L'-L) 3^(k-k')."""
    (length, k), (length_2, k_2) = totals(w), totals(inverse)
    return Fraction(2) ** (length_2 - length) * Fraction(3) ** (k - k_2)


def words(letters: tuple[Letter, ...], longest: int) -> list[Word]:
    """List every word through a length."""
    return [w for n in range(longest + 1) for w in product(letters, repeat=n)]


def deep_word(letters: tuple[Letter, ...], y: Fraction, divisions: int) -> Word:
    """Build a word legal at y with exactly the given number of divisions."""
    word: list[Letter] = []
    while divisions:
        if letters == SECTION:
            residue = y.numerator * pow(y.denominator, -1, 3) % 3
            step = [(U,), (P,), (V,)][residue]
        elif letters == SHORTCUT:
            step = next(
                w
                for n in range(6)
                for w in [(EVEN,) * n + (ODD,)]
                if chain(w, y)[0] and valuation(chain(w, y)[1]) == 0
            )
        else:
            step = next(
                (x,)
                for x in SYRACUSE
                if chain((x,), y)[0] and valuation(undo(x, y)) == 0
            )
        for letter in step:
            y = undo(letter, y)
            word.append(letter)
            divisions -= letter[1]
    return tuple(word)


def cosets(check: Checker, name: str, letters: tuple[Letter, ...], size: int) -> None:
    """Test clause (i): one coset, read at the endpoint alone."""
    inside = [Fraction(t) for t in (0, 1, -2, Fraction(1, 2), Fraction(-5, 7), 9)]
    outside = [Fraction(1, 3), Fraction(2, 3), Fraction(-4, 9), Fraction(5, 27)]
    good = True
    for w in words(letters, 2):
        for inverse in words(letters, size):
            rho = slope(w, inverse)
            beta = chain(inverse, forward(w, Fraction(0)))[1]
            root, radius = -beta / rho, Fraction(3) ** valuation(1 / rho)
            for t in inside:
                good &= chain(inverse, forward(w, root + radius * t))[0]
            for t in outside:
                good &= not chain(inverse, forward(w, root + radius * t))[0]
    check.check(f'(i) one coset of the stated radius, {name}', good)


def transfers(
    check: Checker, name: str, letters: tuple[Letter, ...], size: int
) -> None:
    """Test clauses (i) and (ii) for every pair of listed points."""
    inverses = words(letters, size)
    endpoint = affine = shared = excluded = True
    both = split = 0
    for w in words(letters, 2):
        k = totals(w)[1]
        data = [(slope(w, v), totals(v)[1]) for v in inverses]
        table = {x: [chain(v, forward(w, x)) for v in inverses] for x in POINTS}
        for row in table.values():
            endpoint &= all(ok == (y.denominator % 3 != 0) for ok, y in row)
        for i, x in enumerate(POINTS):
            for a in POINTS[:i]:
                v = valuation(x - a)
                for (rho, k_2), (ok_x, h_x), (ok_a, h_a) in zip(
                    data, table[x], table[a], strict=True
                ):
                    affine &= h_x == h_a + rho * (x - a)
                    if k_2 <= k + v:
                        shared &= ok_x == ok_a
                        both += ok_x
                    else:
                        excluded &= not (ok_x and ok_a)
                        split += ok_x != ok_a
    check.check(f'(i) endpoint decides legality, {name}', endpoint)
    check.check(f'(ii) endpoint formula, {name}', affine)
    check.check(f'(ii) within the budget both or neither, {name}', shared)
    check.check(f'(ii) past the budget not both, {name}', excluded)
    check.check(f'both regimes occur, {name}', both > 0 and split > 0)
    print(f'       legal at both {both}, legal at exactly one past the budget {split}')


def branch(name: str, x: int) -> tuple[Letter, int]:
    """Take one forward step of T, U or S with the letter used."""
    if name == 'T':
        return (ODD, (3 * x + 1) // 2) if x % 2 else (EVEN, x // 2)
    if name == 'S':
        if x % 2:
            return V, (3 * x + 1) // 2
        return (U, 3 * x // 4) if x % 4 == 0 else (P, (x - 2) // 4)
    y, b = 3 * x + 1, 0
    while y % 2 == 0:
        y, b = y // 2, b + 1
    return (b, 1, -1), y


def predecessors(
    check: Checker, name: str, letters: tuple[Letter, ...], sizes: tuple[int, int, int]
) -> None:
    """Compare clause (iii) with a forward search over all small starts."""
    starts, depth, height = sizes
    first = 0 if name == 'S' else 1
    stride = 2 if name == 'U' else 1
    # list all small h by endpoint, with the reversal of their word
    arrivals: dict[tuple[int, int], set[tuple[Word, int]]] = {}
    for h in range(first, height + 1, stride):
        y, path = h, []
        for length in range(depth + 1):
            if all(letter in letters for letter in path):
                key = (length, y)
                arrivals.setdefault(key, set()).add((tuple(path[::-1]), h))
            letter, y = branch(name, y)
            path.append(letter)
    inverses = words(letters, depth)
    direct = anchored = True
    found = 0
    for n in range(first, starts + 1, stride):
        y, path = n, []
        for _ in range(3):
            w = tuple(path)
            seen = {
                pair for m in range(depth + 1) for pair in arrivals.get((m, y), set())
            }
            row = [(v, *chain(v, Fraction(y))) for v in inverses]
            data = [(slope(w, v), totals(v)[1]) for v in inverses]
            legal = {(v, h) for v, ok, h in row if ok}
            direct &= {(v, h) for v, h in legal if h <= height} == seen
            direct &= all(h.denominator == 1 and h >= first for _, h in legal)
            found += len(seen)
            # predict the same set from every anchor
            for a in POINTS:
                if a == n:
                    continue
                budget = totals(w)[1] + valuation(n - a)
                start = forward(w, a)
                for (v, ok, h), (rho, k_2) in zip(row, data, strict=True):
                    if k_2 <= budget:
                        ok_a, h_a = chain(v, start)
                        anchored &= ok == ok_a
                        anchored &= h == h_a + rho * (n - a)
            letter, y = branch(name, y)
            path.append(letter)
    check.check(f'(iii) legal words are the actual predecessors, {name}', direct)
    check.check(f'(iii) anchors predict the predecessors, {name}', anchored)
    check.check(f'(iii) predecessors occur, {name}', found > 0)


def sharpness(check: Checker, name: str, letters: tuple[Letter, ...]) -> None:
    """Test clause (iv): one division past the budget separates the points."""
    good = exception = True
    cases = 0
    for w in words(letters[:4], 2):
        for i, x in enumerate(POINTS):
            for a in POINTS[:i]:
                ends = [forward(w, x), forward(w, a)]
                depths = [valuation(y) for y in ends]
                if max(depths) < 0:
                    continue
                if letters != SECTION and min(depths) > 0:
                    exception &= not any(
                        chain(v, y)[0]
                        for v in words(letters, 4)
                        for y in ends
                        if totals(v)[1] > 0
                    )
                    continue
                divisions = max(0, totals(w)[1] + valuation(x - a) + 1)
                # start from a value where a division can be reached
                usable = [
                    y
                    for y, d in zip(ends, depths, strict=True)
                    if d == 0 or (d > 0 and letters == SECTION) or divisions == 0 <= d
                ]
                v = deep_word(letters, usable[0], divisions)
                good &= totals(v)[1] == divisions
                good &= [chain(v, y)[0] for y in ends].count(True) == 1
                cases += 1
    check.check(f'(iv) a word one division past the budget, {name}', good and cases > 0)
    if letters != SECTION:
        check.check(f'(iv) no division from multiples of three, {name}', exception)


def crt(r: int, m: int, s: int, n: int) -> int:
    """Return the least positive integer that is r mod m and s mod n."""
    return (r + m * ((s - r) * pow(m, -1, n) % n)) or m * n


def source(word: Word) -> tuple[int, int]:
    """Return the residue and modulus of the shortcut starts of a word."""
    residue, modulus = 0, 1
    for i in range(1, len(word) + 1):
        for x in (residue, residue + modulus):
            y, path = x or 2 * modulus, []
            for _ in range(i):
                letter, y = branch('T', y)
                path.append(letter)
            if tuple(path) == word[:i]:
                residue = x
                break
        modulus *= 2
    return residue, modulus


def cards(check: Checker) -> None:
    """Replay the start, word, anchor and budget of the cards."""
    rows: list[tuple[str, tuple[Letter, ...], Fraction, Word, Fraction, int]] = []

    def add(
        name: str,
        letters: tuple[Letter, ...],
        start: Fraction | int,
        w: Word,
        anchor: Fraction | int,
        budget: int,
    ) -> None:
        rows.append((name, letters, Fraction(start), w, Fraction(anchor), budget))

    w = (ODD, ODD, EVEN) * 2
    n = crt(-5 % 2**6, 2**6, 18, 27)
    add('L5483, anchor 0', SHORTCUT, n, w, 0, 4 + 2)
    n = crt(-1 % 2**4, 2**4, 9, 27)
    add('L8230, anchor 0', SHORTCUT, n, (ODD,) * 4, 0, 4 + 2)
    big = (ODD, ODD, ODD, ODD, EVEN, ODD, ODD, ODD, EVEN, EVEN, EVEN)
    m = next(m for m in range(1, 99, 2) if 2**14 * m % 9 == 2)
    n = (2**14 * m - 47) // 3
    z = 3**8 * m - 17
    check.check('L8233 exit', forward((ODD, ODD, EVEN, *big), Fraction(n)) == z)
    add('L8233, anchor -47/3', SHORTCUT, n, (ODD, ODD, EVEN, *big), Fraction(-47, 3), 8)
    add('L8233, anchor -17', SHORTCUT, z, (), -17, 8)
    # eight further odd letters take -17 to -97711/8192
    after = (EVEN, ODD, *big)
    residue, modulus = source(after)
    z = crt(residue, modulus, -17 % 3**106, 3**106)
    z += modulus * 3**106 * ((z + 17) // 3**106 % 3 == 0)
    anchor = forward(after, Fraction(-17))
    check.check('L8239 anchor', anchor == Fraction(-97711, 8192))
    add('L8239', SHORTCUT, forward(after, Fraction(z)), (), anchor, 114)
    long = (ODD, ODD, EVEN) * 10 + (EVEN, ODD, ODD, ODD)
    zero = forward(long, Fraction(0))
    check.check('L10017 value at zero', zero == Fraction(366562937207, 2**34))
    check.check('L10812 value at zero', zero + 1 == Fraction(383742806391, 2**34))
    residue, modulus = source(long)
    n = crt(residue, modulus, 27, 81)
    add('L10017 and L10812, anchor 0', SHORTCUT, n, long, 0, 23 + 3)
    n = 27 + 3**6
    add('L10814, anchor 55', SHORTCUT, 2 * n + 1, (), 55, 6)
    n = crt(-1 % 2**5, 2**5, 1 + 27, 81)
    add('L12008, anchor 1', SHORTCUT, n, (ODD,) * 5, 1, 5 + 3)
    # the zero shadow of (110)^2, with 3^2 dividing the start
    exponent = next(k for k in range(7, 999) if 2**k % 3**6 == 85)
    n = (2**exponent - 85) // 3**4
    check.check('L8398 source', n % 9 == 0)
    w = (ODD, ODD, EVEN) * 2
    add('L8398, anchor 0', SHORTCUT, n, w, 0, 4 + valuation(Fraction(n)))
    # n = 2^4 37-5 merges with p = 2 37-1 through the shadow -7/2 of -5
    packet, tail = (ODD, ODD, EVEN, ODD, EVEN), (EVEN,) * 4 + (ODD,)
    shadow = forward(packet, Fraction(-5))
    returned = chain((EVEN, EVEN, ODD, ODD, ODD, EVEN), forward(tail, shadow))
    check.check('L5481 shadow', (shadow, *returned) == (Fraction(-7, 2), True, -1))
    ends = chain((EVEN, EVEN, ODD, ODD, ODD, EVEN, ODD), forward(packet + tail, 587))
    check.check('L5481 companion', ends == (True, 73))
    add('L5481, anchor -5', SHORTCUT, 587, packet + tail, -5, 2 + 1 + 1)
    x = 5 * 3**4
    add('L9769, anchor 11', SYRACUSE, 2**3 * x + 11, (), 11, 4)
    once = (1, 1, -1)
    for a in (0, 1):
        y = crt(-1 % 2**7, 2**7, a + 9, 27)
        add(f'L832, anchor {a}', SYRACUSE, y, (once,) * 5, a, 5 + 2)
    y = 2**7 * 5 - 1
    add('L832, signed shadow', SYRACUSE, forward((once,) * 5, Fraction(y)), (), -1, 5)
    n = 8**3 - 3
    pack = (V, U) * 3
    tail = (P, V)
    add('L5867, L5869 and L9251, anchor -3', SECTION, n, pack + tail, -3, 2 * 3 + 1)
    # the packet of 60 8^4-3, then a word that returns to the shadow -3
    n, leave, head = 60 * 8**4 - 3, (V, P, V, U, P, P), (V, P, P, V, U)
    w = (V, U) * 4 + leave
    check.check('L5825 head', chain(head, forward(leave, Fraction(-3))) == (True, -3))
    ends = chain(head + (U, V) * 4, forward(w, Fraction(n)))
    check.check('L5825 capture', ends == (True, 15 * 8**4 - 3))
    add('L5825 and L9234, anchor -3', SECTION, n, w, -3, 2 * 4 + 1 + 3)
    add('L5856, anchor 7', SECTION, 7 + 3**4, (), 7, 4)
    n = crt(-3 % 8**3, 8**3, 7 + 27, 81)
    add('L5864, anchor 7', SECTION, n, pack, 7, 2 * 3 + 3)
    start = Fraction(-1 - 3) - Fraction(3**4, 2**7)
    add('L9246, anchor -4', SECTION, start, (), -4, 4)
    n = crt(-1 % 2**4, 2**4, 1 + 9, 27)
    add('L5829, anchor 1', SECTION, n, (V,) * 4, 1, 4 + 2)
    for name, letters, x, w, a, budget in rows:
        ok = totals(w)[1] + valuation(x - a) == budget
        # every nonempty word is the actual word of the start
        if w:
            y, path = int(x), []
            for _ in w:
                letter, y = branch(MAPS[letters], y)
                path.append(letter)
            ok &= tuple(path) == w
        ends = [forward(w, x), forward(w, a)]
        for y in ends:
            if letters == SECTION or valuation(y) == 0:
                at = deep_word(letters, y, budget)
                past = deep_word(letters, y, budget + 1)
                ok &= all(chain(at, z)[0] for z in ends)
                ok &= [chain(past, z)[0] for z in ends].count(True) == 1
        for v in words(letters[:4], 6):
            if totals(v)[1] <= budget:
                ok &= chain(v, ends[0])[0] == chain(v, ends[1])[0]
        check.check(f'{name}: budget {budget}', ok)
    # the last division of these words exceeds the budget v3(x+3) by one
    r = 816
    n, x = 12 * 8**r - 3, Fraction(12 * 9**r - 3)
    word = (U, V) * (r - 2) + (P, V, P, P, U, V, V, V)
    ok = totals(word)[1] == valuation(x + 3) == 2 * r + 1
    ok &= chain(word, Fraction(-3)) == (True, -41) and chain(word, x)[0]
    ok &= chain((*word, V), x)[0] and not chain((*word, V), Fraction(-3))[0]
    m = Fraction(16384 * n - 1251, 19683)
    ok &= chain(word + (V,) * 8, x) == (True, m)
    check.check('L5828: a word one division past the budget', ok)
    x = Fraction(12 * 8**249 - 3)
    word = (P, V, P)
    ok = totals(word)[1] == valuation(x + 3) == 1
    ok &= chain((*word, V), x)[0] and not chain((*word, V), Fraction(-3))[0]
    check.check('L5834: a word one division past the budget', ok)
    # the donor transplant printed on L6022
    word = tuple(ODD if bit == '1' else EVEN for bit in '1101111101')
    ok = forward(word, Fraction(1051)) == 6743
    ok &= chain(word[::-1], Fraction(182)) == (True, Fraction(27))
    ok &= (
        not chain((EVEN, ODD, EVEN, ODD), Fraction(8))[0]
        and chain((EVEN, ODD, EVEN, ODD), Fraction(10))[0]
    )
    check.check('L6022: donors 1051 and 17', ok)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the transfer.').parse_args()
    check = Checker()
    size = 4 if args.quick else 6
    alphabets = [
        ('T', SHORTCUT, size),
        ('S', SECTION, size - 2),
        ('U', SYRACUSE[:4], size // 2),
        ('shifted T', SHIFTED, size),
        ('mixed letters', MIXED, size - 2),
    ]
    for name, letters, length in alphabets:
        cosets(check, name, letters, length)
        transfers(check, name, letters, length)
    limits = (40, 5, 2000) if args.quick else (60, 7, 30000)
    predecessors(check, 'T', SHORTCUT, limits)
    predecessors(check, 'S', SECTION, (limits[0], limits[1] - 2, limits[2]))
    predecessors(check, 'U', SYRACUSE, (limits[0], 2 if args.quick else 3, limits[2]))
    for name, letters in (('T', SHORTCUT), ('S', SECTION), ('U', SYRACUSE)):
        sharpness(check, name, letters)
    # the printed example: 2 = v3(1-19), and three odd letters part 1 and 19
    word = (EVEN, ODD, EVEN, EVEN, EVEN, ODD, ODD)
    ok = chain(word, Fraction(1)) == (True, Fraction(3))
    ok &= chain(word, Fraction(19)) == (False, Fraction(265, 3))
    check.check('example at 1 and 19', ok and valuation(Fraction(18)) == 2)
    cards(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
