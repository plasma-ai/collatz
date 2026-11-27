"""Exact affine charge and local congruence reconstruction for paid sums."""
import json
import math
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source, core
HERE = OUTPUT

def v(n, p):
    require(n, 'n')
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out

def affine(bits, t):
    a, b = (F(1), F(0))
    if t >= 0:
        for j in range(t):
            if bits[j % len(bits)]:
                a, b = (3 * a / 2, (3 * b + 1) / 2)
            else:
                a, b = (a / 2, b / 2)
    else:
        for j in range(-1, t - 1, -1):
            mu = 3 if bits[j % len(bits)] else 1
            a, b = (2 * a / mu, (2 * b - (mu == 3)) / mu)
    return (a, b)

def charge(word, coeff):
    n, bits, d = source(word)
    p = len(bits)
    m = F(n[0], d)
    signed = [(i if i < p // 2 else i - p, u) for i, u in coeff]
    pairs = [(u, affine(bits, t)) for t, u in signed]
    aa = sum((u * a for u, (a, b) in pairs))
    bb = sum((u * b for u, (a, b) in pairs))
    exact = sum((F(u * n[i], d) for i, u in coeff))
    require(exact == aa * m + bb and exact > 0, 'exact == aa * m + bb and exact > 0')
    rr, vp = core(exact.numerator)
    require(exact.denominator % 2 and exact.denominator % 3, 'exact.denominator % 2 and exact.denominator % 3')
    modulus = 2 ** vp[0] * 3 ** vp[1]
    Q = math.lcm(aa.denominator, bb.denominator)
    A, B = (int(Q * aa), int(Q * bb))
    exp2 = v(Q, 2) if Q % 2 == 0 else 0
    exp3 = v(Q, 3) if Q % 3 == 0 else 0
    require(Q == 2 ** exp2 * 3 ** exp3, 'Q == 2 ** exp2 * 3 ** exp3')
    h = exp2 + vp[0]
    z = exp3 + vp[1]
    a2, b2 = affine(bits, h)
    mult = int(a2 * 2 ** h)
    offset = int(b2 * 2 ** h)
    residue2 = -offset * pow(mult, -1, 2 ** h) % 2 ** h if h else 0
    require((m.numerator - residue2 * m.denominator) % 2 ** h == 0, '(m.numerator - residue2 * m.denominator) % 2 ** h == 0')
    t = -1
    odds = 0
    while odds < z:
        odds += bits[t % p]
        t -= 1
    start = t + 1
    ar, br = affine(bits, start)
    L = math.lcm(ar.denominator, br.denominator)
    CA, CB = (int(ar * L), int(br * L))
    require(L == 3 ** z, 'L == 3 ** z')
    residue3 = -CB * pow(CA, -1, L) % L if z else 0
    require((m.numerator - residue3 * m.denominator) % L == 0, '(m.numerator - residue3 * m.denominator) % L == 0')
    require((A * residue2 + B) % 2 ** h == 0, '(A * residue2 + B) % 2 ** h == 0')
    require((A * residue3 + B) % 3 ** z == 0, '(A * residue3 + B) % 3 ** z == 0')
    intervals = sorted([(-F(modulus) - bb) / aa, (F(modulus) - bb) / aa]) if aa else None
    root = -bb / aa if aa else None
    require(aa > 0 and 33 * aa + bb > 0, 'aa > 0 and 33 * aa + bb > 0')
    ceiling = (F(modulus) - bb) / aa
    integer_ceiling = ceiling.numerator // ceiling.denominator
    require(integer_ceiling * aa + bb < modulus < (integer_ceiling + 1) * aa + bb, 'integer_ceiling * aa + bb < modulus < (integer_ceiling + 1) * aa + bb')
    conductor = d // math.gcd(d, n[0])
    cleared = conductor * exact
    require(cleared.denominator == 1, 'cleared.denominator == 1')
    cleared_core, _ = core(cleared.numerator)
    require(cleared_core == conductor * exact / modulus and cleared_core >= 1, 'cleared_core == conductor * exact / modulus and cleared_core >= 1')
    return {'signed_support': signed, 'alpha_float': float(aa), 'beta_float': float(bb), 'coefficient_denominator_exponents': [exp2, exp3], 'raw_vp': vp, 'modulus': str(modulus), 'real_value': float(exact), 'norm': float(exact / modulus), 'norm_interval_1e6': [int(exact / modulus * 10 ** 6), int(exact / modulus * 10 ** 6) + 1], 'min_interval': None if intervals is None else [float(x) for x in intervals], 'zero_root': None if root is None else float(root), 'zero_root_is_integer': False if root is None else root.denominator == 1, 'root_denominator_bits': None if root is None else root.denominator.bit_length(), 'integer_exclusion_ceiling': integer_ceiling, 'positive_above_33': True, 'literal_clearing_norm_floor': True, 'row_residue_window': [start, h], 'precision': [h, z], 'minimum': float(m), 'log2_L2921_minimum_bound': 18433 - math.log2(3) + 17 / 3 * math.log2(sum(bits))}

def main():
    words = {str(r['trial']): r['word'] for r in json.loads((HERE / 'pairs.json').read_text())}
    repair = json.loads((HERE / 'balanced_sums.json').read_text())
    out = {}
    for trial, word in words.items():
        record = repair['large ' + trial][-1]
        r = charge(word, record['coeff'])
        print('large', trial, r, flush=True)
        out[trial] = r
    (HERE / 'affine_contexts.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
