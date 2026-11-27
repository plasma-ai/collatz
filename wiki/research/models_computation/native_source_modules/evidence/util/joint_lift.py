"""Exact mixed contacts, invariant basis, full native span and complete prices.

Finite domains only. Exact head certificates are inputs, never cached results.
No numerical optimizer or source outside this checkout is used in the replay.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from flint import fmpq_poly

from .block_lift import (
    ALPHABETS,
    Poly,
    coefficient,
    contacts,
    correction,
    norm,
    original,
    rat,
    substitute,
)
from .checks import require
from .exact_offset import native_data
from .first_odd import certificate, system

BASE = Path(__file__).resolve().parents[1]
FIXED_WORD = list(map(int, '111100000010110001'))
FIXED_SOURCE = 36 * 389961010600340513669297705657816 - 5


def ck(condition: bool, message: str) -> None:
    """Keep every mathematical predicate active under optimized Python."""
    require(message, condition)


def exact_div(a: fmpq_poly, b: fmpq_poly) -> fmpq_poly:
    """Divide complete polynomials and reject a nonzero remainder."""
    q, r = divmod(a, b)
    ck(r == 0, 'complete exact polynomial division')
    return q


def mixed(
    word: list[int], alphabet: tuple, pairs: list[tuple[fmpq_poly, fmpq_poly]]
) -> dict:
    """Construct both complete quotient rows and their invariant kernels."""
    k = len(word)
    (a0, p0), (a1, p1) = pairs
    kap = (a0 * p1 - a1 * p0)[k]
    ck(
        a0 * p1 - a1 * p0 == Poly([0] * k + [kap]) and kap != 0,
        'full normal determinant',
    )
    _, w0, w1, _, _, _ = alphabet
    ell, p = len(w0), 3 ** w0.count('1')
    z = substitute(Poly([0, 1]), ell, p)
    Q = 1 - z
    u = correction(list(map(int, w0)))
    v = correction(list(map(int, w1))) - u

    def sub(t: fmpq_poly) -> fmpq_poly:
        return substitute(t, ell, p)

    def res(a: fmpq_poly, pp: fmpq_poly) -> fmpq_poly:
        return (u * a(1) + Q * (u * (k * a(1) - a.derivative()(1)) + v * pp(1))) / kap

    r0, r1 = res(a1, p1), -res(a0, p0)
    b0, b1 = Q * sub(a0), Q * sub(a1)
    c0, c1 = u * sub(a0) + Q * v * sub(p0), u * sub(a1) + Q * v * sub(p1)
    fn, gn = r0 * b0 + r1 * b1, r0 * c0 + r1 * c1
    head, low = exact_div(fn, Q**2), exact_div(gn, Q**2)
    # The invariant wedge kernels are macro polynomials, before substitution.
    Z = Poly([0, 1])
    q = 1 - Z
    h = (a1(1) * a0 - a0(1) * a1) / kap
    hd = (a1.derivative()(1) * a0 - a0.derivative()(1) * a1) / kap
    j = (p1(1) * a0 - p0(1) * a1) / kap
    cross = (a1(1) * p0 - a0(1) * p1) / kap
    ld = (a1.derivative()(1) * p0 - a0.derivative()(1) * p1) / kap
    mm = (p1(1) * p0 - p0(1) * p1) / kap
    t = exact_div(h, q) + k * h - hd
    aa = exact_div(t, q)
    bb = exact_div(j + cross, q) + k * cross - ld
    ck(head == u * sub(t) + v * sub(j), 'joint divided-difference head')
    ck(
        low == u * u * sub(aa) + u * v * sub(bb) + v * v * sub(mm),
        'joint divided-difference low',
    )
    # A second quotient row from the other column of the complete adjugate.
    alt = (-sub(h), -u * sub(exact_div(h, q)) - v * sub(cross))
    s0, s1 = -Q * a1(1) / kap, Q * a0(1) / kap
    ck(
        alt == (exact_div(s0 * b0 + s1 * b1, Q**2), exact_div(s0 * c0 + s1 * c1, Q**2)),
        'second complete quotient row',
    )
    return {
        'head': head,
        'low': low,
        'alt': alt,
        'bases': [(b0, c0), (b1, c1)],
        'multipliers': (r0, r1),
        'Q': Q,
        'u': u,
        'v': v,
        'kappa': kap,
        'wedges': (h, hd, j, cross, ld, mm, t, aa, bb),
        'numerators': (fn, gn),
    }


def data(n: int, word: list[int], alphabet: tuple) -> tuple:
    """Rebuild every literal prefix from its one ordinary original."""
    _, w0, w1, _, _, _ = alphabet
    bits = [int(b) for e in word for b in (w1 if e else w0)]
    x = n
    states = [x]
    odd = 0
    tt = [F(n)]
    for i, e in enumerate(bits):
        ck(x % 2 == e, 'every native parity at the unchanged original')
        odd += e
        x = (3 * x + 1) // 2 if e else x // 2
        states.append(x)
        tt.append(F(2 ** (i + 1) * x, 3**odd))
    return bits, states, tt, correction(bits)


def price(
    n: int,
    word: list[int],
    alphabet: tuple,
    pair: tuple[fmpq_poly, fmpq_poly],
    dat: tuple,
) -> dict:
    """Pay every coefficient, the full original content and the endpoint."""
    bits, states, tt, es = dat
    a, b = pair
    M = len(bits)
    D = max(a.degree(), b.degree())
    ck(all((a * es - b)[i] == 0 for i in range(M)), 'complete native contact')
    image = (rat(a(2)), rat(b(2)))
    Z = n * image[0] + image[1]
    W = n * norm(a, 2) + norm(b, 2)
    clear = math.lcm(*(rat(c).denominator for c in a.coeffs() + b.coeffs()))
    raw = [int(clear * c) for c in image]
    g = math.gcd(*raw)
    ck(g > 0, 'whole pair clearing and nonzero full content')
    aa, bb = [r // g for r in raw]
    value = n * aa + bb
    ck((n * raw[0] + raw[1]) % 2**M == 0, 'binary precision before entire refund')
    width = M - D - 1
    guarded = width > 0 and all(any(bits[s : s + width]) for s in range(1, D + 2))
    X = max((x // (x & -x) for x in states[1 : min(D + 2, len(states))]), default=0)
    rec = {
        'M': M,
        'D': D,
        'N': str(n),
        'guarded': guarded,
        'clearing': str(clear),
        'gcd': str(g),
        'odd_clearing': bool(clear % 2),
        'pair': [str(aa), str(bb)],
        'value': str(value),
        'W': str(W),
        'Z': str(Z),
        'coefficients': [[str(c) for c in poly.coeffs()] for poly in pair],
        'head_ratio': None if not image[0] else str(norm(a, 2) / abs(image[0])),
    }
    if value:
        K = (abs(value) & -abs(value)).bit_length() - 1
        actual = W / abs(Z)
        rec.update(
            K=K,
            odd=str(abs(value) // 2**K),
            real_price=str(actual),
            divisor_price=str(F(clear, g) * W / 2**K),
            scaled_excess=str((actual - 1) * X),
        )
        ck(actual >= 1, 'whole source bill pays the value')
        if guarded:
            alpha = min(
                tt[s] / (3 * (states[s] // (states[s] & -states[s])))
                for s in range(1, D + 2)
            )
            lower = 2 * n * alpha / (tt[-1] * (tt[-1] - n))
            ck(actual - 1 >= lower, 'complete first-odd lower at actual source')
            rec.update(first_odd_lower=str(lower), X_D=str(X))
    return rec


def span(
    word: list[int],
    alphabet: tuple,
    pairs: list[tuple[fmpq_poly, fmpq_poly]],
    pair: tuple[fmpq_poly, fmpq_poly],
    n: int,
) -> dict:
    """Recover a full native contact with a fixed polynomial divisor."""
    obj = mixed(word, alphabet, pairs)
    (b0, c0), (b1, c1) = obj['bases']
    h, cross = pair
    ell = len(alphabet[1])
    p = 3 ** alphabet[1].count('1')
    k = len(word)
    d = k // 2
    z = substitute(Poly([0, 1]), ell, p)
    Q = obj['Q']
    v = obj['v']
    kap = obj['kappa']
    # Here all X^M factors, and only those factors, are divided out.
    r0 = exact_div(c1 * h - b1 * cross, kap * z**k)
    r1 = exact_div(b0 * cross - c0 * h, kap * z**k)
    den = Q**2 * v
    ck(
        r0 * b0 + r1 * b1 == den * h and r0 * c0 + r1 * c1 == den * cross,
        'complete native pair recovered',
    )
    (a0, pp0), (a1, pp1) = pairs
    a0, a1, pp0, pp1 = (substitute(t, ell, p) for t in (a0, a1, pp0, pp1))
    digits = substitute(Poly(word), ell, p)
    eps0, eps1 = a0 * digits - pp0, a1 * digits - pp1
    native = correction(
        [int(b) for e in word for b in (alphabet[2] if e else alphabet[1])]
    )
    ck(r0 * a0 + r1 * a1 == Q * v * h, 'whole head divisibility pays the origin factor')
    remainder = exact_div(r0 * eps0 + r1 * eps1 - obj['u'] * z**k * h, Q)
    ck(
        remainder == h * native - cross
        and all(remainder[i] == 0 for i in range(ell * k)),
        'finite-background cancellation retains full native precision after origin division',
    )
    D = max(h.degree(), cross.degree())
    s = alphabet[-1]
    bound = D - ell * d + ell + s + 1
    ck(
        max(r0.degree(), r1.degree()) <= bound,
        'sharp displayed multiplier degree budget',
    )
    # Divide X^s and X-1 backwards at weight 2, then Q twice forwards.
    W = n * norm(h, 2) + norm(cross, 2)
    joint = n * norm(r0 * b0 + r1 * b1, 2) + norm(r0 * c0 + r1 * c1, 2)
    sep = sum(
        norm(r, 2) * (n * norm(b, 2) + norm(c, 2))
        for r, (b, c) in zip((r0, r1), obj['bases'])
    )
    constant = F(p, alphabet[4]) / (1 - F(2**ell, p)) ** 2
    ck(
        W <= constant * joint <= constant * sep,
        'uniform fixed-divisor full coefficient bound',
    )
    # Positive evaluation of the fixed denominator gives exactly the same
    # primitive affine pair after the complete gcd refund.
    value = n * rat(h(2)) + rat(cross(2))
    nv = n * rat((den * h)(2)) + rat((den * cross)(2))
    ck(
        nv == rat(den(2)) * value and rat(den(2)) > 0,
        'complete original pair positive scalar',
    )
    return {
        'D': D,
        'M': ell * k,
        'multiplier_degrees': [r0.degree(), r1.degree()],
        'degree_bound': bound,
        'denominator_degree': den.degree(),
        'constant': str(constant),
        'joint_loss': str(constant * joint / W),
        'separate_loss': str(constant * sep / W),
        'multipliers': [[str(x) for x in r.coeffs()] for r in (r0, r1)],
        'determinant_parameter': str(kap),
    }


def run() -> dict:
    """Replay invariant identities, precise root controls and three full heads."""
    fixed = []
    for k in (2, 6, 14, 18):
        word = FIXED_WORD[:k]
        pairs = contacts(word)
        al = ALPHABETS[1]
        obj = mixed(word, al, pairs)
        pair = obj['head'], obj['low']
        dat = data(FIXED_SOURCE, word, al)
        row = price(FIXED_SOURCE, word, al, pair, dat)
        ck(row['odd_clearing'], 'canonical mixed pair has odd clearing')
        for a, b, c, d in ((1, 11, 0, 1), (0, 1, 1, 0), (2, 3, 1, 2), (3, 1, 1, 1)):
            changed = [
                tuple(a * x + b * y for x, y in zip(pairs[0], pairs[1])),
                tuple(c * x + d * y for x, y in zip(pairs[0], pairs[1])),
            ]
            other = mixed(word, al, changed)
            ck(
                (other['head'], other['low']) == pair,
                'constant basis change preserves the entire pair',
            )
        for power in (3, 4, 7):
            q = obj['Q']
            r0, r1 = obj['multipliers']
            (b0, c0), (b1, c1) = obj['bases']
            ck(
                exact_div(q ** (power - 2) * (r0 * b0 + r1 * b1), q**power) == pair[0]
                and exact_div(q ** (power - 2) * (r0 * c0 + r1 * c1), q**power)
                == pair[1],
                'higher canonical pole order is the same contact',
            )
        # Exact root brackets, including the narrow double sign change at k=6.
        x = F(21, 10) if k == 6 else F(2)
        ck(
            x**7 < 243 and obj['head'](coefficient(x)) < 0,
            'negative head below the pole',
        )
        ck(
            divmod(obj['head'] - obj['v'], obj['Q'])[1] == 0,
            'strictly positive head value at the algebraic pole',
        )
        if k in (14, 18):
            power = 4 if k == 14 else 8
            candidates = []
            for const in (1, 2, 4, 8):
                mul = Poly([const, 1]) ** power
                smoothed = price(
                    FIXED_SOURCE, word, al, (mul * pair[0], mul * pair[1]), dat
                )
                ck(
                    smoothed['pair'] == row['pair'],
                    'full multiplier content restores the same original pair',
                )
                candidates.append(smoothed)
            row['smooth'] = min(candidates, key=lambda r: F(r['real_price']))
            lo, hi = (
                (F(2107, 1000), F(2108, 1000))
                if k == 14
                else (F(1805, 1000), F(1806, 1000))
            )
            ck(
                lo < F(row['smooth']['real_price']) < hi,
                'exact displayed paid smoothing interval',
            )
        fixed.append(row)
    ck([r['M'] for r in fixed] == [14, 42, 98, 126], 'four unchanged-original cuts')
    ck(
        F(2087, 1000) < F(fixed[-1]['real_price']) < F(2088, 1000),
        'exact canonical longest real price',
    )

    census = []
    for al in ALPHABETS:
        label, w0, _, _, _, _ = al
        ell = len(w0)
        p = 3 ** w0.count('1')
        # Bisection uses integers only and produces a checked pole lower bracket.
        scale = 10**6
        left = 2 * scale
        right = 3 * scale
        while right - left > 1:
            mid = (left + right) // 2
            if mid**ell < p * scale**ell:
                left = mid
            else:
                right = mid
        pole = F(left, scale)
        ck(
            pole > 2 and pole**ell < p < (pole + F(1, scale)) ** ell,
            'exact algebraic pole enclosure',
        )
        points = [F(2) + (pole - 2) * F(t, 32) for t in range(33)]
        normal = hits = 0
        for k in range(2, 13 if label == '243/128' else 7, 2):
            for tup in product((0, 1), repeat=k):
                word = list(tup)
                pairs = contacts(word)
                if len(pairs) != 2:
                    continue
                (a0, p0), (a1, p1) = pairs
                kap = (a0 * p1 - a1 * p0)[k]
                if not kap or int(kap) % 2 == 0:
                    continue
                normal += 1
                obj = mixed(word, al, pairs)
                hits += any(obj['head'](coefficient(x)) < 0 for x in points)
        expected = {'9/8': (42, 39), '243/128': (2730, 2588), '2187/2048': (42, 42)}[
            label
        ]
        ck((normal, hits) == expected, 'complete finite sign-witness domain')
        census.append(
            {
                'alphabet': label,
                'normal': normal,
                'root_witnesses': hits,
                'unresolved': normal - hits,
            }
        )

    # A guarded native counterexample to a universal positive-root claim.
    import sympy as sp

    word = list(map(int, '00110100'))
    al = ALPHABETS[1]
    obj = mixed(word, al, contacts(word))
    x = sp.Symbol('x')
    poly = sp.Poly.from_list(
        [sp.Rational(str(c)) for c in reversed(obj['head'].coeffs())], x
    )
    ck(poly.count_roots(2, sp.oo) == 0, 'exact Sturm count: no root at or above two')
    n, _ = original(word, 243, 128, 251, 36)
    control = price(n, word, al, (obj['head'], obj['low']), data(n, word, al))
    ck(
        n == 1817949511930969255
        and control['guarded']
        and control['M'] == 56
        and control['D'] == 36
        and F(control['real_price']) > 4,
        'guarded finite root-free control still pays its full price',
    )

    assets = json.loads((BASE / 'assets/joint_contacts.json').read_text())
    ck(
        [(int(r['source']), r['M'], r['D']) for r in assets]
        == [(FIXED_SOURCE, 98, 57), (FIXED_SOURCE, 126, 71), (FIXED_SOURCE, 126, 79)],
        'exact three-certificate domain',
    )
    full = []
    for row in assets:
        n, M, D = int(row['source']), row['M'], row['D']
        word = FIXED_WORD[: M // 7]
        native = native_data(n, 3, 1, M)
        L, H = system(native, D)
        L = L[: D + 1]
        H[-1] = [F(1)] * (D + 1)
        point = list(map(F, row['weighted_head']))
        q, _ = certificate(
            L, H, point, list(map(F, row['dual'])), list(map(F, row['multipliers']))
        )
        dat = data(n, word, al)
        head = Poly([a / F(2**i) for i, a in enumerate(point)])
        low = Poly((head * dat[-1]).coeffs()[: D + 1])
        rec = span(word, al, contacts(word), (head, low), n)
        rec['price'] = price(n, word, al, (head, low), dat)
        rec['allowed_degree'] = D
        rec['q'] = str(q)
        ck(
            abs(F(rec['price']['real_price']) - q) < F(1, 10**32),
            'full coefficient price remains explicitly close to the certified head price',
        )
        expected = {
            (98, 57): (F(1359, 1000), F(1360, 1000)),
            (126, 71): (F(1025, 1000), F(1026, 1000)),
            (126, 79): (F(1018, 1000), F(1019, 1000)),
        }[(M, D)]
        ck(
            expected[0] < q < expected[1],
            'exact displayed native head minimum interval',
        )
        ck(
            F(rec['price']['scaled_excess']) > 10**35,
            'finite native price does not approach the source scale',
        )
        full.append(rec)
    ck(
        [r['multiplier_degrees'] for r in full] == [[17, 13], [18, 18], [26, 26]],
        'complete fixed-divisor multiplier degrees',
    )
    print(
        'Joint lift: invariant pair, 2814 normal words, root controls and three exact head minima.',
        flush=True,
    )
    return {
        'fixed': fixed,
        'census': census,
        'root_free_control': control,
        'full_contacts': full,
    }
