"""Exact pencil, root-division, and primitive coset-lift witnesses.

Called by the owner's main.py. Retained inputs are source_pencil.json.
All arithmetic deciding a check is integral or rational. Large discovery
searches are not rerun; the small 4680-word kernel test is exhaustive.
No finite test proves a universal supplier or excludes an infinite orbit.
"""

from __future__ import annotations

import itertools
import json
import math
from collections.abc import Sequence
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat, fmpz_poly

from tools import Checker

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
P, Q, R = 243, 128, 115
RHO, SIGMA = F(P, Q), F(Q, P)


def require(name: str, condition: bool) -> None:
    """Keep obligations active under optimization and stop unsafe follow-ons."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def bits(word: str) -> list[int]:
    """Decode a literal, nonempty binary input."""
    require('literal binary word', bool(word) and set(word) <= {'0', '1'})
    return [int(x) for x in word]


def mass(c: Sequence[int]) -> int:
    """Larger signed coefficient mass."""
    return max(sum(max(x, 0) for x in c), sum(max(-x, 0) for x in c))


def value(c: Sequence[int], x: F) -> F:
    """Polynomial evaluation in low-degree-first notation."""
    result = F(0)
    for a in reversed(c):
        result = result * x + a
    return result


def mul(a: Sequence[int], b: Sequence[int]) -> list[int]:
    """Integral polynomial product."""
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def fits(c: Sequence[int], w: Sequence[int], s: int) -> bool:
    """Every specified residual, including its full literal horizon."""
    require('fit inside horizon', len(c) + s - 1 <= len(w))
    return all(sum(a * w[i + j] for i, a in enumerate(c)) == 0 for j in range(s))


def ns(c: Sequence[int], w: Sequence[int], p: int = P) -> tuple[int, int]:
    """Pencil coordinates at the explicitly padded degree."""
    d = len(c) - 1
    n = sum(a * p**i * Q ** (d - i) for i, a in enumerate(c))
    t = sum(
        w[k]
        * sum(c[i] * p ** (i - k - 1) * Q ** (d - i + k) for i in range(k + 1, d + 1))
        for k in range(d)
    )
    return n, t


def ba(c: Sequence[int], w: Sequence[int]) -> tuple[list[int], list[int]]:
    """Reversed denominator and truncated numerator, without core reduction."""
    d = len(c) - 1
    b = list(reversed(c))
    a = mul(b, w)[:d]
    return b, a


def orbit(
    source: int, w: Sequence[int], p: int = P, sign: int = 1, coset: int = 106
) -> list[int]:
    """Keep one full ordinary positive source through every tested form."""
    r = p - Q
    require(
        'positive ordinary source and coset',
        type(source) is int and source > 0 and source % r == coset,
    )
    ys = [source]
    for e in w:
        numerator = p * ys[-1] + sign * r * e
        require('literal integral transition', e in (0, 1) and numerator % Q == 0)
        ys.append(numerator // Q)
    require('preserved positive coset', all(y > 0 and y % r == coset for y in ys))
    return ys


def realizer(w: Sequence[int]) -> int:
    """Least positive coset-106 realizer for a finite binary word."""
    modulus = Q ** len(w)
    a = sum(e * P ** (len(w) - j - 1) * Q**j for j, e in enumerate(w))
    residue = -R * a * pow(P, -len(w), modulus) % modulus
    return residue + modulus * ((106 - residue) * pow(modulus, -1, R) % R)


def form(
    c: Sequence[int],
    w: Sequence[int],
    ys: Sequence[int],
    s: int,
    p: int = P,
    sign: int = 1,
) -> tuple[int, int, int, F]:
    """Fit, two-place identity, divisibility and complete source price."""
    require('nonzero integer coefficients', any(c) and all(type(x) is int for x in c))
    require('residual fit', fits(c, w, s))
    d = len(c) - 1
    n, t = ns(c, w, p)
    y = sum(a * ys[i] for i, a in enumerate(c))
    require('source pencil', Q**d * y == n * ys[0] + sign * (p - Q) * t)
    require('ordinary binary precision', y % Q**s == 0)
    b, a = ba(c, w)
    sigma = F(Q, p)
    require(
        'two-place coordinates',
        n == p**d * value(b, sigma) and t == F(p) ** (d - 1) * value(a, sigma),
    )
    bill = (ys[0] + 1) * abs(F(n, Q**d)) + sigma**s * mass(c)
    terminal = F(ys[-1]) * sigma ** len(w)
    require(
        'terminal finite shadow', abs(y - terminal * F(n, Q**d)) <= sigma**s * mass(c)
    )
    require(
        'finite price never falsely excludes a nonzero form', y == 0 or bill >= Q**s
    )
    return n, t, y, bill / Q**s


def envelope(bound: int, d: int, s: int, h: int | F) -> F:
    """Normalized complete coefficient envelope."""
    return bound * h * (RHO ** (d + 1) - 1) / ((RHO - 1) * Q**s) + F((d + 1) * h, P**s)


def strip(c: Sequence[int], w: Sequence[int], s: int) -> tuple[list[int], int, int]:
    """Divide exact roots only when the residual-size condition is paid."""
    out = list(c)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    count = 0
    while value(out, RHO) == 0:
        quotient = []
        previous = 0
        for a in out[:-1]:
            numerator = Q * previous - a
            require('integral root quotient', numerator % P == 0)
            previous = numerator // P
            quotient.append(previous)
        require('exact root factorization', mul([-P, Q], quotient) == out)
        require(
            'strict height contraction',
            R * max(map(abs, quotient)) < max(map(abs, out)),
        )
        require('residual bound licenses division', mass(quotient) < Q**s)
        require('one additional fitted residual', fits(quotient, w, s + 1))
        out, s, count = quotient, s + 1, count + 1
    return out, s, count


def wronskian(
    c: Sequence[int], cc: Sequence[int], w: Sequence[int], s: int
) -> list[int]:
    """Check formal divisibility and the exact integral determinant factor."""
    require('common declared degree', len(c) == len(cc))
    d = len(c) - 1
    b, a = ba(c, w)
    bb, aa = ba(cc, w)
    left, right = mul(b, aa), mul(bb, a)
    diff = [x - y for x, y in zip(left, right)]
    require('Wronskian residual order', not any(diff[: d + s]))
    quotient = diff[d + s :]
    while quotient and quotient[-1] == 0:
        quotient.pop()
    n, t = ns(c, w)
    nn, tt = ns(cc, w)
    require('Wronskian degree', len(quotient) <= max(d - s, 0))
    require(
        'Wronskian pencil determinant',
        n * tt - nn * t == Q ** (d + s) * F(P) ** (d - s - 1) * value(quotient, SIGMA),
    )
    return quotient


def expansion(b: Sequence[int], a: Sequence[int], length: int) -> list[F]:
    """Formal rational expansion; remove shared initial zero coefficients."""
    b, a = list(b), list(a)
    while b[0] == 0:
        require('removable initial zero in numerator', not a or a[0] == 0)
        b, a = b[1:], a[1:]
    out = []
    for j in range(length):
        numerator = (a[j] if j < len(a) else 0) - sum(
            b[i] * out[j - i] for i in range(1, min(j + 1, len(b)))
        )
        out.append(F(numerator, b[0]))
    return out


def check_core(data: dict) -> None:
    """Check equal virtual sources, false coherence and unpaid division."""
    row = data['core']
    w, c = bits(row['word']), row['P']
    ys = orbit(row['source'], w)
    h = [0] * len(c)
    h[4], h[5] = -P, Q
    cc = [a + b for a, b in zip(c, h)]
    for i, a in enumerate((c, cc)):
        n, t, y, bill = form(a, w, ys, 5)
        require(
            'positive virtual zero and fully paid bill',
            (n, t, y) == (115, -ys[0], 0) and bill < 1,
        )
        b, numerator = ba(a, w)
        require(
            'coprime formal pair', fmpz_poly(b).gcd(fmpz_poly(numerator)).degree() == 0
        )
        digits = expansion(b, numerator, 19)
        require(
            'first nonbinary completion at eighteen',
            digits[:18] == w
            and digits[18] == F(row['next_coefficients'][i])
            and digits[18] > 1,
        )
    ww = wronskian(c, cc, w, 5)
    require(
        'nonzero Wronskian with simple rational root',
        ww == mul([-Q, P], row['W_quotient']) and value(row['W_quotient'], SIGMA) != 0,
    )
    root = form(h, w, ys, 5)
    quotient, fit, count = strip(h, w, 5)
    divided = form(quotient, w, ys, fit)
    require(
        'base division loses actual price',
        count == 1 and fit == 6 and root[3] < 1 < divided[3] and divided[2] == ys[4],
    )
    require('coefficient-envelope premise absent', envelope(ys[0] + 1, 5, 5, P) > 1)
    require(
        'literal cylinder exits after eighteen digits',
        ys[18] % Q == 57 and (-P * ys[18] * pow(R, -1, Q)) % Q == 71,
    )
    for item in data['diagonal']:
        n, t, y, bill = form(item['P'], w, ys, item['s'])
        require('unchanged-source diagonal zero', n != 0 and y == 0 and bill < 1)
        b, a = ba(item['P'], w)
        digits = expansion(b, a, 19)
        require(
            'diagonal rational cores first leave binary alphabet',
            digits[:18] == w and digits[18] not in (0, 1),
        )
    # Slopes select X^4 exactly, but the integer source still costs its full height.
    qform = [0] * len(c)
    qform[4] = 1
    plus = [a + b for a, b in zip(c, qform)]
    n1, s1 = ns(plus, w)
    n2, s2 = ns(c, w)
    require(
        'interior slope repair',
        n1 > 0 and n2 > 0 and s1 < 0 and s2 < 0 and F(s1, s2) <= 1 < F(n1, n2),
    )
    require('slope repair retains unpaid source', form(qform, w, ys, 5)[3] > 1)
    for t in (0, Q, Q * 10**6, Q * 10**30):
        lift = [a + t * b for a, b in zip(qform, h)]
        require(
            'primitive unbounded fixed-image lifts',
            math.gcd(*lift) == 1 and ns(lift, w) == ns(qform, w),
        )
    for row in data['periodic']:
        block = bits(row['block'])
        w = (block * 200)[: row['d'] + row['s']]
        require('periodic core fit', fits(row['P'], w, row['s']))
        b, a = ba(row['P'], w)
        require(
            'genuine periodic completion', expansion(b, a, 128) == (block * 128)[:128]
        )


def check_short(data: dict) -> None:
    """Complete small-word test and exact nonroot and division controls."""
    from util.sign_selection import kernel

    count = 0
    for s in range(1, 5):
        h, d = 2 * s + 1, 2 * s
        require('pigeonhole inequality', (h + 1) ** (d + 1) > (h * h + 1) ** s)
        for w in itertools.product((0, 1), repeat=3 * s):
            basis = kernel(w, s, d).lll()
            rows = [
                [int(basis[i, j]) for j in range(basis.ncols())]
                for i in range(basis.nrows())
            ]
            c = min(rows, key=lambda a: (max(map(abs, a)), mass(a)))
            require('finite explicit short vector', max(map(abs, c)) <= h)
            c, fit, _ = strip(c, w, s)
            ys = orbit(realizer(w), w)
            n, _, y, _ = form(c, w, ys, fit)
            require(
                'finite nonroot and unchanged-source control',
                n != 0 and y != 0 and envelope(ys[0] + 1, d, s, h) >= 1,
            )
            count += 1
    require('complete small-word coverage', count == 4680)
    for row in data['cases']:
        w = bits(row['word'])
        ys = orbit(row['source'], w)
        s, d = row['s'], row['d']
        n, t, y, bill = form(row['sign_P'], w, ys, s)
        require(
            'primitive sign cone and full unpaid price',
            n > 0 and t >= 0 and y > 0 and bill > 1 and math.gcd(*row['sign_P']) == 1,
        )
        n, t, _, _ = form(row['boundary_P'], w, ys, s)
        require(
            'qualitative boundary construction up to orientation', n != 0 and t == 0
        )
        n, _, _, _ = form(row['short_P'], w, ys, row['short_fit'])
        require(
            'retained short nonroot',
            n != 0 and max(map(abs, row['short_P'])) <= 2 * s + 1,
        )
        require(
            'retained full source envelope unpaid',
            envelope(ys[0] + 1, d, s, 2 * s + 1) > 1,
        )
    row = data['wrong_sign']
    w, c = bits(row['word']), row['P']
    ys = orbit(row['source'], w)
    n, t, y, _ = form(c, w, ys, 2)
    require(
        'short nonroot need not lie in sign cone',
        (n, t, y) == (-95377903, 712171, -134417661657088),
    )
    require(
        'wider coset sign and modular repairs',
        -106 * n - R * t > 0 and sum(c) % 5 != 0 and sum(c) % 23 != 0,
    )
    row = data['double_strip']
    w, c = bits(row['word']), row['P']
    cc, fit, k = strip(c, w, row['fit_before'])
    require('double root stripping', cc == [1] and fit == 10 and k == 2)
    require(
        'double stripping retains price',
        form(cc, w, orbit(row['source'], w), fit)[3] > 1,
    )
    row = data['linear_root']
    s = row['s']
    w = [0] * (3 * s)
    cc, fit, k = strip(row['P'], w, s)
    ys = orbit(row['source'], w)
    require(
        'root inside linear height box',
        max(map(abs, row['P'])) == 2 * s + 1 and cc == [1] and fit == s + 1 and k == 1,
    )
    before = envelope(ys[0] + 1, 2 * s, s, 2 * s + 1)
    after = envelope(ys[0] + 1, 2 * s - 1, s + 1, F(2 * s + 1, R))
    require('paid-envelope division factor', after * R * P <= before and before > 1)
    ys = orbit(173654016, [0, 0, 1])
    require('GE root zero fixture', form([-P, Q], [0, 0, 1], ys, 1)[2] == 0)
    require(
        'GE root fixture divided form nonzero and unpaid',
        form([1], [0, 0, 1], ys, 2)[3] > 1,
    )
    for digit, source, c in ((0, 0, [1]), (1, -1, [-1, 1])):
        w = [digit] * 12
        n, t = ns(c, w)
        require(
            'constant rational and integer zero controls',
            fits(c, w, 4) and n != 0 and n * source + R * t == 0,
        )
    require(
        'special price inequality and two replacements',
        P**2 < Q**3 and Q**3 < 3125**2 and 3**2 > 2**3,
    )
    for bound, s in ((107, 2), (2**128, 27), (2**1024, 201), (2**10000, 1945)):
        require(
            'envelope-only threshold bracket',
            envelope(bound, 2 * s, s, 2 * s + 1)
            < 1
            <= envelope(bound, 2 * s - 2, s - 1, 2 * s - 1),
        )
    row = data['large_source']
    ys = orbit(row['source'], bits(row['word']))
    require(
        'finite no-nonbase-zero-price obstruction',
        all(R * ys[0] > Q ** (3 * s) for s in range(16, 33)),
    )


def cofactor(w: Sequence[int], s: int) -> tuple[list[int], int]:
    """Exact signed cofactors and the difference determinant."""
    m = [[w[i + j] for i in range(s + 1)] for j in range(s)]
    c = [
        (-1) ** (s + i)
        * int(fmpz_mat([[a for k, a in enumerate(row) if k != i] for row in m]).det())
        for i in range(s + 1)
    ]
    det = int(
        fmpz_mat([[w[i + j + 1] - w[i + j] for i in range(s)] for j in range(s)]).det()
    )
    require(
        'difference determinant and cofactor sum',
        sum(c) == int(fmpz_mat([*m, [1] * (s + 1)]).det()) == (-1) ** s * det,
    )
    require('cofactor residual equations', fits(c, w, s))
    g = math.gcd(*c)
    return ([a // g for a in c] if g else c), det


def check_coset(data: dict) -> None:
    """Normal residue supply and an exact primitive lift lower bound."""
    row = data['coset']
    w = bits(row['word'])
    ys = orbit(row['source'], w)
    normals = []
    for s in range(1, 33):
        det = int(
            fmpz_mat(
                [[w[i + j + 1] - w[i + j] for i in range(s)] for j in range(s)]
            ).det()
        )
        if det % 5:
            normals.append(s)
    require(
        'complete retained difference-normal domain',
        normals == row['normal_indices_mod5_through32'],
    )
    for record in row['forms']:
        c, det = cofactor(w, record['s'])
        require(
            'primitive retained coset form',
            c == record['P'] and det % 5 != 0 and sum(c) % 5 != 0 and math.gcd(*c) == 1,
        )
        _, _, y, bill = form(c, w, ys, record['s'])
        require(
            'coset nonvanishing with full source price',
            y % 5 == ys[0] * sum(c) % 5 != 0 and bill > 1,
        )
    for record in data['controls']:
        minus = record['case'].startswith('minus')
        p, sign, coset = (P, -1, 9) if minus else (3125, 1, 880)
        states = orbit(record['source'], w, p, sign, coset)
        c = record['P']
        _, _, y, bill = form(c, w, states, len(c) - 1, p, sign)
        ell = record['modulus']
        require(
            'native modulus and full-source control',
            (p - Q) % ell == 0 and y % ell == coset * sum(c) % ell != 0 and bill > 1,
        )
    # Positive constant one for the sign-reversed recurrence remains a zero.
    n, t = ns([-1, 1], [1, 1])
    require('plus sign is essential', n > 0 and t > 0 and n - R * t == 0)
    row = data['lift']
    block, ww = bits(row['period_block']), bits(row['word'])
    require(
        'one changed final digit',
        ww[:-1] == (block * 3)[:-1] and ww[-1] == 0 and block[-1] == 1,
    )
    b = fmpz_mat([[block[(i + j) % 16] for i in range(16)] for j in range(16)])
    v = [
        -80,
        -36,
        283,
        118,
        -190,
        -366,
        41,
        140,
        250,
        -168,
        -113,
        52,
        173,
        162,
        -58,
        -157,
    ]
    require(
        'full modular rank and column sums',
        int(b.det()) == 1683
        and all(sum(int(b[j, i]) for j in range(16)) == 11 for i in range(16)),
    )
    require(
        'minimal denominator certificate',
        math.gcd(561, *v) == 1
        and list(b * fmpz_mat([[x] for x in v])) == [0] * 15 + [561],
    )
    c = row['P']
    states = orbit(row['source'], ww)
    _, _, y, bill = form(c, ww, states, 16)
    require(
        'primitive modular escape',
        math.gcd(*c) == 1
        and c[-1] == 561
        and sum(c) == 51
        and max(map(abs, c)) == 641
        and y % 5 != 0
        and bill > 1,
    )
    require(
        'coefficient aggregation identity',
        [c[i] + c[i + 16] + (c[32] if i == 0 else 0) for i in range(16)] == v,
    )
    period = [-1] + [0] * 15 + [1] + [0] * 16
    n, t, y, bill = form(period, ww, states, 16)
    require(
        'height-one sign repair of modular obstruction',
        n > 0 and t >= 0 and y > 0 and bill > 1 and sum(period) == 0,
    )
    require('lift obstruction is not difference-normal', cofactor(ww, 16)[1] == 0)


def check_bounds(data: dict) -> None:
    """Price and determinant shortcuts are checked off their coincidence loci."""
    for k in (8, 64, 1024, 65536):
        require(
            'width does not bound denominator by inverse square root',
            F(1, k * k) <= F(1, k + 1) < F(1, k) and (k + 1) ** 2 * F(k - 1, k * k) > k,
        )
        # Every positive fraction of denominator <=k is at least 1/k.
    row = data['core']
    w, c = bits(row['word']), row['P']
    cc = list(c)
    cc[4] += 1
    d, s = 13, 5
    xi = R * sum(e * SIGMA**j for j, e in enumerate(w)) / P
    pairs = [ns(a, w) for a in (c, cc)]
    for a, (n, t) in zip((c, cc), pairs):
        require(
            'wrong-sign triangle on fixed prefix',
            n > 0 and t < 0 and xi * n + R * abs(t) <= Q**d * SIGMA**s * mass(a),
        )
    delta = pairs[0][0] * pairs[1][1] - pairs[1][0] * pairs[0][1]
    require(
        'thin determinant bound on independent images',
        delta != 0
        and abs(delta)
        <= Q ** (2 * d) * SIGMA ** (2 * s) * mass(c) * mass(cc) / (R * xi),
    )
    for s in (256, 512, 1024):
        d = (6 * s + 4) // 5
        exponent = (s + (d + 1 - s) - 1) // (d + 1 - s)
        h = (2 * (d + 1)) ** exponent
        require(
            'thin-window pigeonhole bound', (h + 1) ** (d + 1) > ((d + 1) * h + 1) ** s
        )
        require(
            'thin-window collinearity threshold',
            ((d + 1) * h) ** 2 < F(R * R * P ** (2 * s), P * Q ** (d + s)),
        )
    n, t = ns([-1] * 20 + [1] * 20, [1] * 40)
    require(
        'exact coefficient constant cannot be rounded down',
        100000 * abs(t) > 1837 * P**39 and R * t == n and abs(t) < F(P, R**2) * P**39,
    )
    require(
        'periodicity alone does not imply short-window image rank one',
        wronskian([1, 0, 0], [0, 0, 1], [0, 1, 0], 1) != [],
    )


def run() -> int:
    """Execute every declared finite leg; leave no generated output files."""
    data = json.loads((HERE / 'assets' / 'source_pencil.json').read_text())
    require('source-pencil input schema', data['version'] == 1)
    check_core(data)
    check_short(data)
    check_coset(data)
    check_bounds(data)
    print('Checked source pencils, 4680 short words, core counterexamples,')
    print('licensed root division, modular escape and its primitive-lift obstruction.')
    return CHECK.finish()
