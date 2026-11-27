"""Fixed-circuit compression, residue families, and a cancelled-gcd repair."""

from __future__ import annotations

import json
import math

from checking import OUTPUT, require
from search import WordCuts
from sign_cut import allcuts, controls, cut, data, jacobi


def geometric_mod(u, v, n, modulus):
    """(u**n,v**n,sum u**i*v**(n-1-i)) mod modulus, O(log n)."""
    if n == 0:
        return 1 % modulus, 1 % modulus, 0
    x, y, t = geometric_mod(u, v, n // 2, modulus)
    x2, y2, t2 = x * x % modulus, y * y % modulus, t * (x + y) % modulus
    if n % 2 == 0:
        return x2, y2, t2
    return x2 * u % modulus, y2 * v % modulus, (v * t2 + x2) % modulus


def compressed_cut(cprime, c, n):
    """Necessary cut data for Delta>0; returns small-modulus evaluation."""
    kp, ap, rp, dp = data(cprime)
    k, a, r, d = data(c)
    u, v, up, vp = 1 << a, 3**k, 1 << ap, 3**kp
    # gcd(r*T_n, Delta) divides |r*D'|, without factorization.
    modulus = abs(r * dp)
    xn, yn, tn = geometric_mod(u, v, n, modulus)
    gv = math.gcd(r * tn, (up * xn - vp * yn) % modulus, modulus)
    gu = math.gcd(rp, (up * pow(u, n, rp) - vp * pow(v, n, rp)) % rp)
    if gu != 1 or gv != 1:
        return {'gcd': [gu, gv], 'pass': gu == gv}
    f = r * rp
    delta_mod_f = (up * pow(u, n, f) - vp * pow(v, n, f)) % f
    delta_mod4 = (-pow(3, kp + n * k, 4)) % 4
    reciprocity = (-1) ** (((f - 1) // 2) * ((delta_mod4 - 1) // 2))
    jt = jacobi(geometric_mod(u, v, n, abs(dp))[2], abs(dp))
    lhs = reciprocity * jacobi(delta_mod_f, f) * jt
    delta8 = (-pow(3, kp + n * k, 8)) % 8
    delta12 = (pow(2, ap + n * a, 12) - pow(3, kp + n * k, 12)) % 12
    j3 = 1 if delta12 in (1, 11) else -1
    rhs = jacobi(-1, delta8) * jacobi(2, delta8) ** (ap % 2) * j3 ** (n * k % 2)
    return {'gcd': [gu, gv], 'lhs': lhs, 'rhs': rhs, 'pass': lhs == rhs}


def deflated_cut(w, i, ell, b=3, c=1):
    """Cancel equal segment gcds. Native forcing uses N=|Delta|/gcd(c,Delta)."""
    z = w[i:] + w[:i]
    u, v = z[:ell], z[ell:]
    ku, au, ru, du = data(u, b)
    kv, av, rv, dv = data(v, b)
    delta = (1 << (au + av)) - b ** (ku + kv)
    n = abs(delta) // math.gcd(c, delta)
    levels = []
    while n > 1:
        gu, gv = math.gcd(ru, n), math.gcd(rv, n)
        if gu != gv:
            levels.append({'modulus': n, 'gcd': [gu, gv], 'pass': False})
            return {'cut': [i, ell], 'pass': False, 'levels': levels}
        if gu == 1:
            lhs, rhs = jacobi(ru * rv, n), jacobi(-(b**kv) * 2**au, n)
            levels.append(
                {
                    'modulus': n,
                    'gcd': [1, 1],
                    'lhs': lhs,
                    'rhs': rhs,
                    'pass': lhs == rhs,
                }
            )
            return {'cut': [i, ell], 'pass': lhs == rhs, 'levels': levels}
        levels.append({'modulus': n, 'gcd': [gu, gv], 'cancel': gu})
        ru //= gu
        rv //= gv
        n //= gu
    return {'cut': [i, ell], 'pass': True, 'levels': levels}


def deflated_all(w, b=3, c=1):
    return [
        deflated_cut(w, i, j - i, b, c)
        for i in range(len(w))
        for j in range(i + 1, len(w))
    ]


def run():
    cp, c = (1, 1, 1, 2), (1, 1, 4)
    family = []
    for n in range(1, 258):
        w = cp + c * n
        direct = cut(w, 0, len(cp))
        if n == 1:
            require(
                all(r['pass'] for r in allcuts(w)),
                "all((r['pass'] for r in allcuts(w)))",
            )
            require(data(w)[3] == -139, 'data(w)[3] == -139')
        else:
            compressed = compressed_cut(cp, c, n)
            require(
                {k: v for k, v in direct.items() if k != 'cut'} == compressed,
                "{k: v for k, v in direct.items() if k != 'cut'} == compressed",
            )
            require(direct['pass'] == (n % 12 == 5), (n, direct))
            if n % 2 == 0:
                require(
                    direct['gcd'][0] % 7 != 0 and direct['gcd'][1] % 7 == 0,
                    "direct['gcd'][0] % 7 != 0 and direct['gcd'][1] % 7 == 0",
                )
            elif n % 4 == 3:
                require(
                    direct['gcd'][0] % 5 == 0 and direct['gcd'][1] % 5 != 0,
                    "direct['gcd'][0] % 5 == 0 and direct['gcd'][1] % 5 != 0",
                )
            else:
                require(direct['gcd'] == [1, 1], "direct['gcd'] == [1, 1]")
                require(
                    direct['lhs'] == (-1 if n % 12 in (1, 9) else 1),
                    "direct['lhs'] == (-1 if n % 12 in (1, 9) else 1)",
                )
                require(direct['rhs'] == 1, "direct['rhs'] == 1")
        row = {'n': n, 'K': len(w), 'A': sum(w), 'specified_cut': direct}
        if n >= 2 and n % 12 == 5:
            row['shift_prefix_by_C'] = cut(w, 0, len(cp) + len(c))
            row['deflated_same_cut'] = deflated_cut(w, 0, len(cp))
            row['any_cut_first_failure'] = WordCuts(w).first_failure()
        family.append(row)
    corner_family = []
    for n in range(2, 258):
        corner_word = cp + (1, 3) * n
        direct = cut(corner_word, 0, len(cp))
        compressed = compressed_cut(cp, (1, 3), n)
        require(
            {k: v for k, v in direct.items() if k != 'cut'} == compressed,
            "{k: v for k, v in direct.items() if k != 'cut'} == compressed",
        )
        require(
            direct['pass'] == (n % 3 == 2 and n % 7 != 0),
            "direct['pass'] == (n % 3 == 2 and n % 7 != 0)",
        )
        if n % 7 == 0:
            require(
                direct['gcd'][0] == 1 and direct['gcd'][1] % 7 == 0,
                "direct['gcd'][0] == 1 and direct['gcd'][1] % 7 == 0",
            )
        else:
            require(direct['gcd'] == [1, 1], "direct['gcd'] == [1, 1]")
            require(direct['rhs'] == -1, "direct['rhs'] == -1")
            require(
                direct['lhs'] == (-1 if n % 3 == 2 else 1),
                "direct['lhs'] == (-1 if n % 3 == 2 else 1)",
            )
        corner_family.append(
            {'n': n, 'K': len(corner_word), 'A': sum(corner_word), 'cut': direct}
        )
    # Broad formula checks: arbitrary positive exponent blocks with total >= 2.
    pairs = [
        ((3,), (2,)),
        ((1, 2), (1, 3)),
        ((1, 1, 1, 2), (1, 3)),
        ((1, 1, 1, 2), (1, 1, 4)),
        ((1, 1), (1, 3)),
        ((2, 3), (1, 1, 2, 4)),
        ((3, 1, 2), (2, 1, 4)),
    ]
    count = 0
    for cp0, c0 in pairs:
        for n in range(1, 65):
            w = cp0 + c0 * n
            if data(w)[3] > 0:
                direct = cut(w, 0, len(cp0))
                require(
                    {k: v for k, v in direct.items() if k != 'cut'}
                    == compressed_cut(cp0, c0, n),
                    "{k: v for k, v in direct.items() if k != 'cut'} == compressed_cut(cp0, c0, n)",
                )
                count += 1
    native_controls = []
    for row in controls()['cycles']:
        repaired = deflated_all(tuple(row['word']), row['b'], row['c'])
        require(all(r['pass'] for r in repaired), row['name'])
        native_controls.append({'name': row['name'], 'chords': len(repaired)})
    saturation = (1, 1, 2, 4, 3)
    original = allcuts(saturation)
    require(all(r['pass'] for r in original), "all((r['pass'] for r in original))")
    cancelled = deflated_cut(saturation, 0, 3)
    require(not cancelled['pass'], "not cancelled['pass']")
    small_survivors = json.loads((OUTPUT / 'one.json').read_text())['passing_examples']
    repairs = []
    for row in small_survivors:
        if row['category'] != 'plus':
            continue
        w = tuple(row['word'])
        repaired = deflated_all(w)
        failures = [x for x in repaired if not x['pass']]
        repairs.append(
            {
                **row,
                'deflated_pass': not failures,
                'first_failure': failures[0] if failures else None,
            }
        )
    return {
        'family': family,
        'corner_family': corner_family,
        'general_formula_checks': count,
        'native_deflated_controls': native_controls,
        'saturation_ordinary_repair': cancelled,
        'L717_survivor_repairs': repairs,
    }
