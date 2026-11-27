"""Exact author probes of the size gate and parity-order repair."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import product
from math import gcd


def require(ok: bool, message: str) -> None:
    """Keep mathematical checks active under optimization."""
    if not ok:
        raise ArithmeticError(message)


def data(word: Sequence[int]) -> tuple[int, int, int]:
    """Compute exact affine data for the prescribed binary word."""
    a, n, q = (1, 0, 1)
    for e in word:
        if e:
            a, n = (3 * a, 3 * n + q)
        q *= 2
    return (a, n, q)


def numerators(word: Sequence[int]) -> tuple[int, list[int]]:
    """Reconstruct every fixed-point numerator and check cyclic parity."""
    a, n, q = data(word)
    d = q - a
    result = []
    x = n
    for e in word:
        require(x % 2 == e, 'unreduced numerator parity')
        result.append(x)
        x = (3 * x + d) // 2 if e else x // 2
    require(x == n, 'numerator closure')
    return (d, result)


def orbit(s: int, start: int) -> list[int]:
    """Reconstruct the declared literal integer cycle without a cached witness."""
    result, seen = ([], set())
    x = start
    while x not in seen:
        seen.add(x)
        result.append(x)
        x = (3 * x + s) // 2 if x % 2 else x // 2
        require(len(result) < 10000, 'declared finite fixture')
    require(x == start, 'fixture starts on cycle')
    return result


def christoffel(p: int, k: int) -> tuple[int, ...]:
    """Form the lower mechanical binary word of the prescribed type."""
    return tuple((i + 1) * k // p - i * k // p for i in range(p))


def is_balanced(word: Sequence[int]) -> bool:
    """Test whether the word is a rotation of its mechanical representative."""
    p, k = (len(word), sum(word))
    base = christoffel(p, k)
    return any(word == base[i:] + base[:i] for i in range(p))


def nearcritical_tests() -> dict[str, object]:
    """Check every near-critical mechanical word through the declared length cap."""
    result, summary = ([], [])
    for k in range(1, 1263):
        p = (3**k).bit_length()
        if p > 2000:
            break
        word = christoffel(p, k)
        _a, n, _q = data(word)
        d, ns = numerators(word)
        common = gcd(p, k)
        primitive_d = 2 ** (p // common) - 3 ** (k // common)
        require(d // gcd(d, n) == primitive_d, 'Christoffel primitive denominator')
        require(
            min(ns) > 0 and max(ns) < 3 * min(ns) + d, 'Christoffel narrow-range check'
        )
        integer = n % d == 0
        require(not integer or p == 2 * k, 'only terminal integer words')
        if p <= 50:
            result.append(
                {
                    'p': p,
                    'k': k,
                    'primitive_d': primitive_d,
                    'min_over_s': str(Fraction(min(ns), d)),
                    'max_over_min': str(Fraction(max(ns), min(ns))),
                    'word': ''.join(map(str, word)),
                    'remainder': n % d,
                }
            )
        summary.append((p, k))
    return {'count': len(summary), 'last': summary[-1], 'small': result}


def small_word_tests() -> dict[str, object]:
    """Exhaust primitive heavy positive necklaces through length sixteen."""
    count, narrow, nonbalanced = (0, 0, 0)
    witnesses = []
    for p in range(1, 17):
        for suffix in product((0, 1), repeat=p - 1):
            word = (0, *suffix)
            k = sum(word)
            if not 2 * k > p or 3**k >= 2**p:
                continue
            if word != min(word[i:] + word[:i] for i in range(p)):
                continue
            if any(p % t == 0 and word == word[:t] * (p // t) for t in range(1, p)):
                continue
            d, ns = numerators(word)
            m, maximum = (min(ns), max(ns))
            count += 1
            if 2 * maximum < 6 * m + d:
                narrow += 1
                require(is_balanced(word), 'separated word is balanced')
                require(gcd(d, ns[0]) == 1, 'primitive separated conductor D')
            if maximum < 4 * m and (not is_balanced(word)):
                nonbalanced += 1
                g = gcd(d, ns[0])
                if g > 1 or len(witnesses) < 3:
                    labels = [n // g for n in ns]
                    i = labels.index(min(labels))
                    labels = labels[i:] + labels[:i]
                    w = word[i:] + word[:i]
                    source = orbit(d // g, labels[0])
                    require(source == labels, 'literal native cycle')
                    witnesses.append(
                        {
                            'p': p,
                            'k': k,
                            'word': ''.join(map(str, w)),
                            's': d // g,
                            'gcd': g,
                            'labels': labels,
                            'min_over_s': str(Fraction(m, d)),
                            'width': str(Fraction(maximum, m)),
                        }
                    )
    return {
        'necklaces': count,
        'narrow': narrow,
        'nonbalanced_width_below_4': nonbalanced,
        'witnesses': witnesses[:50],
    }


def fixture_tests() -> list[dict[str, object]]:
    """Check the source-label recovery of the offset and parity separation."""
    fixtures = []
    for s, start in [
        (1, 1),
        (5, 19),
        (5, 23),
        (7, 5),
        (13, 319),
        (233, 1907),
        (149, 667),
        (991, 6481),
        (2617, 10339),
    ]:
        source = orbit(s, start)
        w = tuple(n % 2 for n in source)
        odd = [n for n in source if n % 2]
        even = [n for n in source if not n % 2]
        separated = max(odd) < min(even)
        if separated:
            require(is_balanced(w), 'separated fixture word balanced')
        for i, n in enumerate(source):
            if n % 2:
                require(
                    2 * source[(i + 1) % len(source)] - 3 * n == s, 'offset recovery'
                )
        fixtures.append(
            {
                's': s,
                'min': min(source),
                'max': max(source),
                'p': len(source),
                'k': sum(w),
                'separated': separated,
                'balanced': is_balanced(w),
                'labels': source,
            }
        )
    return fixtures


def negative_templates() -> list[dict[str, object]]:
    """Check the negative integer templates and their endpoint divisibility."""
    words = [(1,), (1, 1, 0), (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)]
    out = []
    for word in words:
        d, ns = numerators(word)
        require(d < 0 and all(n % d == 0 for n in ns), 'negative integer template')
        labels = [n // d for n in ns]
        residue = labels[0] % 2 ** len(word)
        for q in range(1, 6):
            x = residue + q * 2 ** len(word)
            start = x
            for e in word:
                require(x % 2 == e, 'template source prefix')
                x = (3 * x + 1) // 2 if e else x // 2
            require((x - start) % abs(d) == 0, 'endpoint transfer of integral template')
        out.append(
            {
                'word': ''.join(map(str, word)),
                'd': d,
                'labels': labels,
                'positive_start': residue + 2 ** len(word),
            }
        )
    return out
