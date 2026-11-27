"""Exact finite post-bit complexity witness and two-arc arithmetic.

The enormous ordinary source is specified by its exact exponent. Modular
arithmetic checks its finite word; neither its complete future nor any
infinite-source complexity bound is asserted. Logarithms are diagnostics.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import log

from .arithmetic import require


def debruijn(k):
    a = [0] * (2 * k)
    out = []

    def visit(t, p):
        if t > k:
            if k % p == 0:
                out.extend(a[1 : p + 1])
            return
        a[t] = a[t - p]
        visit(t + 1, p)
        for j in range(a[t - p] + 1, 2):
            a[t] = j
            visit(t + 1, t)

    visit(1, 1)
    return out


def branch(w, q=3, c=1):
    a, b = (1, 0)
    for t, e in enumerate(map(int, w)):
        a *= q**e
        b = q**e * b + c * e * 2**t
    mod = 1 << len(w)
    return (a, b, mod, -b * pow(a, -1, mod) % mod)


def lift_nine(target, bits):
    require(target % 8 == 1, 'target % 8 == 1')
    exponent = 0
    for k in range(3, bits):
        modulus = 1 << k + 1
        if pow(9, exponent, modulus) != target % modulus:
            exponent += 1 << k - 3
        require(
            pow(9, exponent, modulus) == target % modulus,
            'pow(9, exponent, modulus) == target % modulus',
        )
    return exponent


def complexity(w, k):
    return len({tuple(w[i : i + k]) for i in range(len(w) - k + 1)})


def arcs_check():
    p, q = (243, 128)
    lo, hi = (F(251, 115), F(287, 115))
    cs, rs = ((287, 251), (91, 39))
    arcs = [
        ((r + (c + q * lo) / p) / q, (r + (c + q * hi) / p) / q) for r, c in zip(rs, cs)
    ]
    require(
        arcs == [(F(2264, 3105), F(84, 115)), (F(37, 115), F(1003, 3105))],
        'arcs == [(F(2264, 3105), F(84, 115)), (F(37, 115), F(1003, 3105))]',
    )
    require(
        arcs[0][1] - arcs[0][0] == F(4, 3105), 'arcs[0][1] - arcs[0][0] == F(4, 3105)'
    )
    require(
        arcs[0][0] - arcs[1][0] == F(11, 27), 'arcs[0][0] - arcs[1][0] == F(11, 27)'
    )
    lower, upper = (p * lo - q * hi, p * hi - q * lo)
    for c in cs:
        require(
            [a for a in range(500) if lower <= a <= upper and (a - c) % q == 0] == [c],
            '[a for a in range(500) if lower <= a <= upper and (a - c) % q == 0] == [c]',
        )
    digits = []
    for c, r in zip(cs, rs):
        for rn in rs:
            d = (p * r + c) // q - rn
            require(p * r + c - q * rn == q * d, 'p * r + c - q * rn == q * d')
            digits.append(d)
    return {
        'arcs': [[str(v) for v in row] for row in arcs],
        'digits': digits,
        'integer_reconstruction_interval': [str(lower), str(upper)],
    }


def run():
    db = debruijn(6)
    require(len(db) == 64, 'len(db) == 64')
    i = db.index(1)
    db = db[i:] + db[:i]
    labs = db + db[:5]
    blocks = ('1101110', '1110110')
    w = ''.join(blocks[b] for b in labs)
    a, c, mod, r = branch(w)
    require(a == 243 ** len(labs), 'a == 243 ** len(labs)')
    bits = 7 * len(labs) - 3
    U = (r + 1) // 8
    require(r + 1 == 8 * U, '8 * U == r + 1')
    target = U * pow(61, -1, 1 << bits) % (1 << bits)
    h = 2 * lift_nine(target, bits)
    Xres = (8 * 61 * pow(3, h, mod) - 1) % mod
    require(Xres == r, 'Xres == r')
    require((a * Xres + c) % mod == 0, '(a * Xres + c) % mod == 0')
    require(h > 0, 'h > 0')
    post = labs[2:]
    require(complexity(labs, 6) == 64, 'complexity(labs, 6) == 64')
    require(complexity(post, 6) == 62, 'complexity(post, 6) == 62')
    require(F(757, 100) * 6 < 62, '62 > F(757, 100) * 6')
    controls = {}
    for q, sign in ((3, 1), (3, -1), (5, 1)):
        controls[f'{q},{sign}'] = [list(branch(b, q, sign)) for b in blocks]
    require(
        [row[1] for row in controls['3,1']] == [287, 251],
        "[row[1] for row in controls['3,1']] == [287, 251]",
    )
    require(
        [row[1] for row in controls['3,-1']] == [-287, -251],
        "[row[1] for row in controls['3,-1']] == [-287, -251]",
    )
    require(
        [row[1] for row in controls['5,1']] == [1187, 1087],
        "[row[1] for row in controls['5,1']] == [1187, 1087]",
    )
    p, q = (243, 128)
    forward_slope = log(q) / log(F(p, q))
    centered_slope = (log(p * q) / log(F(p, q)) - 1) / 2
    out = {
        'labels': ''.join(map(str, labs)),
        'blocks': len(labs),
        'h': h,
        'h_bits': h.bit_length(),
        'fixed_n': '61*2**(h+3)-1',
        'fixed_m': '61*2**(h+2)-1',
        'original_price': [61, h + 3],
        'prefix_price': [61, h + 2],
        'entry_residue': r,
        'modulus_exponent': len(w),
        'post_bit_labels': ''.join(map(str, post)),
        'P6_full': complexity(labs, 6),
        'P6_post_bit': complexity(post, 6),
        'post_bit_source_clock': 'h+14',
        'input_bit_length': 'h+9',
        'controls': controls,
        'arcs': arcs_check(),
        'one_sided_slope_diagnostic': forward_slope,
        'corrected_two_sided_slope_diagnostic': centered_slope,
        'scope': 'Finite word only; no bound on asymptotic complexity, complete output future, or global minimum status.',
    }
    return out
