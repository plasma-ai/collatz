"""Exact author controls of the crossing slice and failed CRT comparison.

The universal reductions rest on the accompanying proofs. These checks
enumerate short words, reconstruct the named counterexample with integers,
and preserve its actual offsets. No phase estimate is inferred from a scan.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd


def carry(word: tuple[int, ...]) -> int:
    """Evaluate the literal monomial sum from the final position backwards."""
    value = 0
    suffix = 1
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            value += 2**i * suffix
            suffix *= 3
    return value


def choose(n: int, k: int) -> int:
    """Use zero for invalid fixed-weight cells."""
    return comb(n, k) if 0 <= k <= n else 0


def family(length: int, weight: int) -> list[tuple[int, ...]]:
    """Enumerate a complete fixed-weight word family."""
    words = []
    for positions in combinations(range(length), weight):
        word = [0] * length
        for i in positions:
            word[i] = 1
        words.append(tuple(word))
    return words


def crossing_checks() -> dict[str, bool]:
    """All cuts and words of lengths two through twelve, both conductor signs."""
    criterion = law = cover = mass = shifted = True
    wrong_dilation = False
    cut_words = 0
    for length in range(2, 13):
        hits: Counter[tuple[int, int]] = Counter()
        outside: Counter[tuple[int, int]] = Counter()
        slice_sizes: Counter[tuple[int, int]] = Counter()
        total_hits: Counter[int] = Counter()
        for word in product((0, 1), repeat=length):
            k, s = sum(word), carry(word)
            d = abs(2**length - 3**k)
            closing = k > 0 and s % d == 0
            total_hits[k] += int(closing)
            doubled = word + word
            for a in range(1, length):
                b, j, g = length - a, a * k // length, gcd(length, a)
                windows = [sum(doubled[i:i+a]) for i in range(length)]
                crossing = any(windows[i] == j and not word[i]
                               and word[(i+a) % length] for i in range(length))
                periodic = all(word[i] == word[(i+g) % length]
                               for i in range(length))
                criterion &= crossing == (not periodic)
                criterion &= sum(windows) == a * k
                cut_words += 1
                outside[a, k] += int(closing and not periodic)
                if word[0] or not word[a] or sum(word[:a]) != j:
                    continue
                u, v = word[1:a], word[a+1:]
                alpha, beta = 3**(k-j), 2**a
                offset = 2**(a-1) * 3**(k-j-1)
                divided = alpha * carry(u) + beta * carry(v) + offset
                law &= s == 2 * divided and (s % d == 0) == (divided % d == 0)
                law &= sum(u) == j and sum(v) == k-j-1
                wrong_dilation |= s != 2 * (alpha * carry(u) + 2**b * carry(v) + offset)
                slice_sizes[a, k] += 1
                hits[a, k] += int(closing)
        for a in range(1, length):
            for k in range(1, length):
                b, j = length - a, a * k // length
                mass &= slice_sizes[a, k] == choose(a-1, j) * choose(b-1, k-j-1)
                cover &= hits[a, k] <= outside[a, k] <= length * hits[a, k]
                if length % 2 == 0 and a == length // 2 - 1:
                    if 7*k > 4*length and 3**k < 2**length:
                        shifted &= outside[a, k] == total_hits[k]
                        shifted &= j == k // 2 - 1
    return {
        'all-cut central crossing criterion and exact periodic exception':
            criterion and cut_words == sum((n-1)*2**n for n in range(2, 13)),
        'literal crossing product law, offsets and both conductor signs': law and mass,
        'rotation count cover, including repetitions and unequal cuts': cover and shifted,
        'crossing-law mutation of the second dilation is detected': wrong_dilation,
    }


def entropy_checks() -> bool:
    """Equations (34)-(35) at both cuts for all strip cells with 20<=A<=80."""
    ok = True
    cells = 0
    for length in range(20, 81):
        for k in range(1, length):
            if 7*k <= 4*length or 3**k >= 2**length:
                continue
            cuts = {length // 2}
            if length % 2 == 0:
                cuts.add(length // 2 - 1)
            for a in cuts:
                b, j = length-a, a*k // length
                for size, weight in ((a-1, j), (b-1, k-j-1)):
                    ok &= size <= 2*weight and 4*weight <= 3*size
                    ok &= choose(size, weight)**4 * (size+1)**4 >= 2**(3*size)
                cells += 1
    return ok and cells == 267 and 3**3 < 2**5


def first_difference_checks() -> bool:
    """All 17066 ordered unequal equal-weight pairs of half-length at most eight."""
    ok = True
    pairs = 0
    for a in range(1, 9):
        q = 2**a
        for k in range(a+1):
            words = family(a, k)
            b = 3**k
            weighted_count = 0
            for m in range(a):
                n = a-m-1
                for ell in range(m+1):
                    r = k-ell
                    weighted_count += 2 * choose(m, ell) * choose(n, r) * choose(n, r-1)
            ok &= weighted_count == len(words) * (len(words)-1)
            for u in words:
                for v in words:
                    if u == v:
                        continue
                    m = next(i for i in range(a) if u[i] != v[i])
                    r = k-sum(u[:m])
                    offset = 2**m * 3**(r-1) * (b*u[m]+q*v[m])
                    expanded = (q+b) * 3**r * carry(u[:m]) + offset
                    expanded += 2**(m+1) * (b*carry(u[m+1:])+q*carry(v[m+1:]))
                    ok &= expanded == carry(u+v)
                    difference = abs(carry(u)-carry(v))
                    ok &= difference % 2**m == 0 and (difference // 2**m) % 2 == 1
                    ok &= difference * 2**r < q * 3**r
                    pairs += 1
    return ok and pairs == 17066


def repeated_graph_checks() -> bool:
    """Every 0u1 of length two through ten, not just words that close."""
    ok = True
    count = 0
    for m in range(2, 11):
        q = 2**m
        for u in product((0, 1), repeat=m-2):
            k, b = sum(u)+1, 3**(sum(u)+1)
            p = (0, *u, 1)
            divided = 3**(k+1)*carry(u) + 2**(m-1)*carry(p) + 2**(m-2)*b
            ok &= 2*divided == carry(p+p)
            ok &= divided == (q+b)*(3*carry(u)+2**(m-2))
            ok &= (divided % abs(q*q-b*b) == 0) == (carry(p) % abs(q-b) == 0)
            count += 1
    return ok and count == 511


def correlation_counterexample() -> bool:
    """Recount all 6012006 actual pinned pairs in the displayed (30,18) cell."""
    left = [(carry(w), w) for w in family(15, 9) if not w[0]]
    right = [(carry(w), w) for w in family(15, 9) if w[0]]
    q, b = 2**15, 3**9
    d, r = q-b, q+b
    plus = band = joint = zero = 0
    for s, _ in left:
        for t, _ in right:
            same = (s-t) % r == 0
            residue = (s+t) % d
            plus += same
            band += residue < d // 4
            joint += same and residue < d // 4
            zero += same and residue == 0
    total = len(left) * len(right)
    u_positions = (1, 2, 3, 4, 5, 6, 7, 9, 13)
    v_positions = (0, 3, 4, 5, 6, 7, 11, 12, 14)
    u = tuple(int(i in u_positions) for i in range(15))
    v = tuple(int(i in v_positions) for i in range(15))
    return (
        (len(left), len(right), total, plus, band, joint, zero)
        == (2002, 3003, 6012006, 61, 1503090, 18, 0)
        and (d, r, d*r) == (13085, 52451, 686321335)
        and 2*d*r >= 2**30 and 7*18 > 4*30 and 3**18 < 2**30
        and joint*total-plus*band == 16527618
        and Fraction(joint*total, plus*band) == Fraction(2004002, 1697935)
        and (carry(u), carry(v)) == (46790, 99241)
        and carry(u)-carry(v) == -r and (carry(u)+carry(v)) % d == 2096
    )


def crossing_controls() -> bool:
    """The forced offset and rotation use the literal phase, not a translate."""
    tail = [carry(w) for w in family(2, 1)]
    actual = [9*u+8*v+12 for u in tail for v in tail]
    deleted = [9*u+8*v for u in tail for v in tail]
    ok = sum(s % 37 == 0 for s in actual) == 1
    ok &= not any(s % 37 == 0 for s in deleted)
    word = (1, 0, 0)
    rotated = word[1:] + word[:1]
    ok &= (carry(word)-1) % 5 == 0 and (carry(rotated)-1) % 5 != 0
    x, bits = -17, []
    for _ in range(11):
        bit = x % 2
        bits.append(bit)
        x = (3*x+1)//2 if bit else x//2
    word = tuple(bits)
    witnesses = []
    for i in range(11):
        rotated = word[i:]+word[:i]
        if not rotated[0] and rotated[5] and sum(rotated[:5]) == 3:
            divided = 81*carry(rotated[1:5])+32*carry(rotated[6:])+432
            witnesses.append(divided % 139 == 0 and 2*divided == carry(rotated))
    return ok and x == -17 and sum(word) == 7 and bool(witnesses) and all(witnesses)
