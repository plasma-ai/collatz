"""Test growing post-burst tails, with exact affine and actual-source guards.

This is a construction test, not a universal coverage or convergence claim.
The recursion is complete only for fixed length, formal source -1.
"""

from fractions import Fraction as F
import json


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def affine(w, a=3, b=1):
    p, c, d = 1, 0, 1
    for bit in w:
        if bit == '1':
            p, c = a * p, a * c + b * d
        d *= 2
    return p, c, d


def value(z, w, a=3, b=1):
    p, c, d = affine(w, a, b)
    return (p * F(z) + c) / d


def actual(n, w, a=3, b=1):
    p, c, d = affine(w, a, b)
    x = n
    for bit in w:
        require(x % 2 == int(bit), ('parity', n, w, x, bit))
        x = (a * x + b) // 2 if bit == '1' else x // 2
    require(d * x == p * n + c, 'full affine identity')
    return x


def canonical(w, a=3, b=1):
    n, p, c, d = 0, 1, 0, 1
    for bit in w:
        if ((p * n + c) // d) % 2 != int(bit):
            n += d
        if bit == '1':
            p, c = a * p, a * c + b * d
        d *= 2
    return n or d


def guarded_lifts():
    pairs = [('01000001', '01011100'), ('01000000000001', '01001101001100')]
    rows = []
    tests = 0
    for u, v in pairs:
        delta = v.count('1') - u.count('1')
        require(len(u) == len(v) and value(-1, u) == value(-1, v), 'overlap')
        k = len(u) - 3
        threshold = 10 if k == 5 else 20
        require(3**threshold < 2 ** (threshold + k + 1), 'prior D is contracting')
        require(
            3 ** (threshold + 1) >= 2 ** (threshold + k + 2), 'noncontraction threshold'
        )
        witnesses = []
        for D in (10, 20, 31, 63):
            W = '1' * D + u
            n0 = canonical(W)
            t, O = len(W), W.count('1')
            q0 = (n0 + 1) // 2**D
            for e in range(-4, 7):
                c = delta + e
                gain = F(2) ** c / F(3) ** e
                if c > D or gain <= 1:
                    continue
                V = '1' * (D - c) + v
                p, C, den = affine(V)
                guard = 3 ** max(-e, 0)
                j0 = (-q0 * pow(2 ** len(u), -1, guard)) % guard if guard > 1 else 0
                for lift in (0, 1, 2):
                    j = j0 + guard * lift
                    n = n0 + 2**t * j
                    m = F(n + 1) / gain - 1
                    require(m.denominator == 1 and 0 < m < n, 'exact source guard')
                    m = int(m)
                    x = actual(n, W)
                    require(actual(m, V) == x, 'whole actual head')
                    require(den * x - C == p * m, 'full incoming conductor')
                    require(len(V) == t - c and V.count('1') == O - e, 'unequal counts')
                    require(F(p, den) / F(3**O, 2**t) == gain, 'gain formula')
                    require(m % 3 != 0 or (e <= 0), 'positive e supplies unit donor')
                    tests += 1
                    if D == 10 and lift == 0 and e in (-3, -1, 0, 1, 3):
                        witnesses.append(
                            {
                                'D': D,
                                'e': e,
                                'n': n,
                                'm': m,
                                'unit': bool(m % 3),
                                't': t,
                                'M': len(V),
                                'O': O,
                                'P': V.count('1'),
                                'gain': str(gain),
                                'E_t': str(F(2 ** (len(u) - 1) - 1, 3) * F(2, 3) ** D),
                            }
                        )
        rows.append(
            {
                'u': u,
                'v': v,
                'delta': delta,
                'anchor': str(value(-1, u)),
                'noncontraction_D_threshold': threshold,
                'u_affine': affine(u),
                'v_affine': affine(v),
                'five_anchor_u': str(value(F(-1, 3), u, 5)),
                'five_anchor_v': str(value(F(-1, 3), v, 5)),
                'witnesses': witnesses,
            }
        )
        require(value(F(-1, 3), u, 5) != value(F(-1, 3), v, 5), 'five-map separation')

    # The first-exit proposal fails already on this exact 9-symbol tail.
    # Use a second, exhaustive implementation as well as the recurrence.
    u = '010000001'
    q = value(-1, u)
    words = [format(i, '09b') for i in range(2**9) if value(-1, format(i, '09b')) == q]
    require(max(w.count('1') for w in words) == 2, 'no positive count gain at k=6')
    n = 2**63 - 1
    require(actual(n, '1' * 63 + u) > n, 'canonical k=6 actual screen')
    # At this same fixed original, a later actual tail does repair the reset.
    u_late = (
        '0100000010011101000010000100111110100010101100100111110101001101101101100100'
    )
    v_late = (
        '0101110111101101110010010100000001110100100100011110110000011001011011010001'
    )
    W, V = '1' * 63 + u_late, '1' * 58 + v_late
    m = 27 * 2**58 - 1
    x = actual(n, W)
    p, carry, den = affine(V)
    require(len(u_late) == len(v_late) == 76, 'delayed equal-length tails')
    require(value(-1, u_late) == value(-1, v_late), 'delayed anchor overlap')
    require(
        actual(m, V) == x and den * x - carry == p * m,
        'delayed full incoming conductor',
    )
    require(
        (len(W), W.count('1'), len(V), V.count('1')) == (139, 98, 134, 95),
        'delayed actual counts and lengths',
    )
    require(
        0 < m < n and m % 3 and F(p, den) / F(3**98, 2**139) == F(32, 27),
        'delayed smaller unit source and gain',
    )
    clock = F(1)
    for bit in W:
        clock *= F(3, 2) if bit == '1' else F(1, 2)
        require(clock >= 1, 'every original delayed prefix is noncontracting')
    return {
        'lift_tests': tests,
        'pairs': rows,
        'first_exit_failure': {
            'k': 6,
            'D': 63,
            'equal_anchor_words': words,
            'maximum_odd_count': 2,
            'original_odd_count': 2,
        },
        'delayed_repair': {
            'n': n,
            'm': m,
            'endpoint': x,
            't': 139,
            'M': 134,
            'O': 98,
            'P': 95,
            'gain': '32/27',
            'original_tail': u_late,
            'donor_tail': v_late,
        },
    }


if __name__ == '__main__':
    print(json.dumps(guarded_lifts(), indent=2))
