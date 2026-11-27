"""Check the calibrated cofactor witnesses from unchanged exact positive originals."""
from fractions import Fraction as Q
from pathlib import Path
import json
import math

def trace(m, H):
    x, P, Qden, ones = (m, 1, 1, 0)
    word = []
    rows = [(0, x, P, Qden, ones)]
    for u in range(1, H + 1):
        bit = x & 1
        word.append(str(bit))
        x = (3 * x + 1) // 2 if bit else x // 2
        P *= 3 if bit else 1
        Qden *= 2
        ones += bit
        rows.append((u, x, P, Qden, ones))
    return (rows, ''.join(word))

def source_core(m):
    n = m + 1
    a = b = 0
    while not n % 2:
        n //= 2
        a += 1
    while not n % 3:
        n //= 3
        b += 1
    return (a, b, n)

def ratio40(m, u, P, Qden):
    a, b, d = source_core(m)
    return Q(P * 2 ** a, Qden * 3 ** a) ** 40 / ((b + 1) * (d + 1) * (u + 1)) ** 41

def rational_root_bracket(power, denominator=10 ** 6):
    target = power.numerator * denominator ** 40
    lower, upper = (0, denominator)
    while upper ** 40 * power.denominator <= target:
        upper *= 2
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle ** 40 * power.denominator <= target:
            lower = middle
        else:
            upper = middle
    if not Q(lower, denominator) ** 40 < power < Q(upper, denominator) ** 40:
        raise AssertionError('Failed exact check: Q(lower, denominator) ** 40 < power < Q(upper, denominator) ** 40')
    return [str(Q(lower, denominator)), str(Q(upper, denominator))]

def cofactor_witnesses():
    out = []
    for a, d, u in [(3988, 407, 4084), (3989, 407, 4084), (1498, 671, 1620), (1484, 1519, 1652)]:
        m = 2 ** a * d - 1
        if not (math.gcd(d, 6) == 1 and source_core(m) == (a, 0, d) and (u % 4 == 0)):
            raise AssertionError('Failed exact check: math.gcd(d, 6) == 1 and source_core(m) == (a, 0, d) and (u % 4 == 0)')
        rows, word = trace(m, u)
        if not all((P >= Qden for _, _, P, Qden, _ in rows)):
            raise AssertionError('Failed exact check: all((P >= Qden for _, _, P, Qden, _ in rows))')
        if not word[:a] == '1' * a:
            raise AssertionError("Failed exact check: word[:a] == '1' * a")
        if not rows[a][1] == 3 ** a * d - 1:
            raise AssertionError('Failed exact check: rows[a][1] == 3 ** a * d - 1')
        _, x, P, Qden, ones = rows[-1]
        value = ratio40(m, u, P, Qden)
        if not value > 1:
            raise AssertionError('Failed exact check: value > 1')
        if not P * 2 ** 600 < Qden * (m + 1):
            raise AssertionError('Failed exact check: P * 2 ** 600 < Qden * (m + 1)')
        if not P < Qden * (m + 1) * (u + 1):
            raise AssertionError('Failed exact check: P < Qden * (m + 1) * (u + 1)')
        if not P ** 40 < Qden ** 40 * (m + 1) ** 40 * (u + 1) ** 41:
            raise AssertionError('Failed exact check: P ** 40 < Qden ** 40 * (m + 1) ** 40 * (u + 1) ** 41')
        out.append({'a': a, 'b': 0, 'd': d, 'u': u, 'odd_inputs': ones, 'source_bits': m.bit_length(), 'endpoint_bits': x.bit_length(), 'maximum_state_bits': max((y.bit_length() for _, y, _, _, _ in rows)), 'post_run_word': word[a:], 'ratio_bracket': rational_root_bracket(value), 'endpoint_hex': hex(x), 'all_live': True, 'linear_source_margin_bits_at_least': 600})
        if a == 3988:
            if not ones == 4065:
                raise AssertionError('Failed exact check: ones == 4065')
            if not value == Q(3 ** 3080, 2 ** 3840 * (408 * 4085) ** 41):
                raise AssertionError('Failed exact check: value == Q(3 ** 3080, 2 ** 3840 * (408 * 4085) ** 41)')
            if not Q(28977, 1000) ** 40 < value < Q(14489, 500) ** 40:
                raise AssertionError('Failed exact check: Q(28977, 1000) ** 40 < value < Q(14489, 500) ** 40')
            if not Q(2897, 100) ** 40 < value < Q(1449, 50) ** 40:
                raise AssertionError('Failed exact check: Q(2897, 100) ** 40 < value < Q(1449, 50) ** 40')
    return out

def old_original_controls():
    root = Path(__file__).resolve().parents[7]
    data = json.loads((root / 'wiki/research/spine_potential/paid_excursion/evidence/assets/inputs.json').read_text())
    rows = []
    for item in data['finite_optima']:
        m, H = (item['m'], item['H'])
        history, word = trace(m, H)
        opt = Q(1)
        peak = 0
        count = 0
        for u, x, P, Qden, ones in history:
            if P < Qden:
                break
            if u % 4:
                continue
            if not ratio40(m, u, P, Qden) <= 1:
                raise AssertionError('Failed exact check: ratio40(m, u, P, Qden) <= 1')
            count += 1
            v = Q(P, Qden * (u + 1))
            if v > opt:
                opt, peak = (v, u)
        if not (str(opt) == item['optimum'] and peak == item['peak_u']):
            raise AssertionError("Failed exact check: str(opt) == item['optimum'] and peak == item['peak_u']")
        rows.append({'m': str(m), 'H': H, 'aligned_live_checks': count, 'exact_old_optimum': str(opt), 'peak_u': peak})
    prior = []
    for m in data['excursion_sources']:
        history, _ = trace(m, 2000)
        count = 0
        for u, x, P, Qden, ones in history:
            if P < Qden:
                break
            if not u % 4:
                if not ratio40(m, u, P, Qden) <= 1:
                    raise AssertionError('Failed exact check: ratio40(m, u, P, Qden) <= 1')
                count += 1
        prior.append({'m': str(m), 'aligned_live_checks': count})
    N, post = (18309, 47)
    original = 2 ** N - 1
    tail, word = trace(3 ** N - 1, post)
    if not (tail[-1][-1] == 39 and (N + post) % 4 == 0):
        raise AssertionError('Failed exact check: tail[-1][-1] == 39 and (N + post) % 4 == 0')
    if not all((3 ** N * P >= 2 ** N * Qden for _, _, P, Qden, _ in tail)):
        raise AssertionError('Failed exact check: all((3 ** N * P >= 2 ** N * Qden for _, _, P, Qden, _ in tail))')
    P, Qden = (3 ** N * tail[-1][2], 2 ** N * tail[-1][3])
    value = ratio40(original, N + post, P, Qden)
    if not value < 1:
        raise AssertionError('Failed exact check: value < 1')
    smooth = {'source_exponent': N, 'post_run_time': post, 'post_run_odds': 39, 'aligned_endpoint': N + post, 'post_run_word': word, 'ratio_bracket': rational_root_bracket(value)}
    return {'eleven_optima': rows, 'eight_prior_excursion_sources': prior, 'retained_smooth_original': smooth}
