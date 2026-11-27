"""Both-prime positive forms and primitive content at one unchanged source.

Full 3^K content is available if a second congruence is imposed on the
tail form. The pullback is exactly the original positive-form lattice,
with a stronger real slope restriction; it is not free extra accuracy.
"""

from __future__ import annotations

from math import gcd

from codes.util.positive import positive_pair
from codes.util.windows import run_path

from .common import require

C = 16679


def vp(n, p):
    if not n:
        return None
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def seed_H(code, bits):
    mod = 2**bits
    h = 1
    for k in reversed(code):
        h = (1 + 2 ** (k + 11) * pow(3**k, -1, mod) * h) % mod
    return h


def run_suite():
    code = [19, 20, 21, 19, 22, 20, 19, 20, 23, 19, 21, 20, 19, 20, 21, 19, 20, 22]
    z0, R, zs = run_path(code, full_words=True)
    rows = []
    K = M = D = 0
    V = 180
    for t in range(12):
        two, three = (2**V, 3**K)
        h = seed_H(code[t:], V)
        c = -D * pow(2**M, -1, three) % three if three > 1 else 0
        r = h + two * ((c - h) * pow(two, -1, three) % three) if three > 1 else h
        A, B = positive_pair(r, two * three)
        require(
            A > 0 and B >= 0 and ((A * h - B) % two == 0),
            'ternary_content: A > 0 and B >= 0 and ((A * h - B) % two == 0)',
        )
        require(
            (D * A + 2**M * B) % three == 0,
            'ternary_content: (D * A + 2 ** M * B) % three == 0',
        )
        Araw, Braw = (three * A, D * A + 2**M * B)
        content = gcd(Araw, Braw)
        require(content % three == 0, 'ternary_content: content % three == 0')
        aa, bb = (Araw // content, Braw // content)
        lost = vp(content, 2)
        total = V + M - lost
        h0 = seed_H(code, total)
        require(
            (aa * h0 - bb) % 2**total == 0,
            'ternary_content: (aa * h0 - bb) % 2 ** total == 0',
        )
        require(aa > 0 and bb >= 0, 'ternary_content: aa > 0 and bb >= 0')
        b0 = Braw // three
        require(
            three * b0 - D * A == 2**M * B,
            'ternary_content: three * b0 - D * A == 2 ** M * B',
        )
        require(
            2048 * z0 * A + C * (b0 - A) > 0,
            'ternary_content: 2048 * z0 * A + C * (b0 - A) > 0',
        )
        require(
            (2048 * z0 * A + C * (b0 - A)) % 2 ** (V + M) == 0,
            'ternary_content: (2048 * z0 * A + C * (b0 - A)) % 2 ** (V + M) == 0',
        )
        row = {
            't': t,
            'K_t': K,
            'M_t': M,
            'V': V,
            'tail_height': (A + B).bit_length(),
            'raw_pulled_margin': V + M - (Araw + Braw).bit_length(),
            'primitive_pulled_margin': total - (aa + bb).bit_length(),
            'common_v3': vp(content, 3),
            'common_v2': lost,
        }
        Vcontrol = 2000
        mod = 2**Vcontrol
        hc = (1 - 2048 * zs[t] * pow(C, -1, mod)) % mod
        rc = hc + mod * ((c - hc) * pow(mod, -1, three) % three) if three > 1 else hc
        ac, bc = positive_pair(rc, mod * three)
        ac0, bc0 = (three * ac, D * ac + 2**M * bc)
        gc = gcd(ac0, bc0)
        ac0, bc0 = (ac0 // gc, bc0 // gc)
        V0 = Vcontrol + M - vp(gc, 2)
        J = (C - 2048 * z0) * ac0 - C * bc0
        require(J < 0 and J % 2**V0 == 0, 'ternary_content: J < 0 and J % 2 ** V0 == 0')
        require(abs(J) >= 2**V0, 'ternary_content: abs(J) >= 2 ** V0')
        require(
            2048 * (z0 + 100) * (ac0 + bc0) > 2**V0,
            'ternary_content: 2 ** V0 < 2048 * (z0 + 100) * (ac0 + bc0)',
        )
        row['fixed_negative_control_margin'] = V0 - (ac0 + bc0).bit_length()
        rows.append(row)
        if t < 11:
            D = (D + 2**M) * 3 ** code[t]
            K += code[t]
            M += code[t] + 11
    return {
        'code': code,
        'Z0': str(z0),
        'R': str(R),
        'source_bits': z0.bit_length(),
        'rows': rows,
    }
