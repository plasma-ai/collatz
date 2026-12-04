"""Exact cylinder, carry and scalar checks; finite scope only.

Floating values are diagnostic; every checked comparison uses integers.
"""

import math
from util.source_cells import H, Word, step
from util.integer_profiles import profile, direct_profile
from util.critical_supports import CORE, iroot
from util.anchored_forward import search
from util.anchor_floor import tree_alive, gain_cap
from util.deep_sources import require


def reverse_path(z, depth, g=4, mult=3, add=1, floor=33):
    stack = [(z, 0, 0, [])]
    while stack:
        x, j, B, aa = stack.pop()
        if j == depth:
            return aa
        for a in range(1, (19 * (j + 1) - 1) // 10 - B + 1):
            y, r = divmod((x << a) - add, mult)
            B2 = B + a
            if r or y < floor or (not y % 2):
                continue
            c2 = 19 * (j + 1) - 10 * B2
            if B2 >= 11 and c2 < g:
                continue
            stack.append((y, j + 1, B2, aa + [a]))
    return None


def crt(a, m, b, n):
    return (a + m * ((b - a) * pow(m, -1, n) % n)) % (m * n)


def nonzero_digits(n, base):
    count = length = 0
    while n:
        n, r = divmod(n, base)
        count += r != 0
        length += 1
    return [count, length]


def run_checks():
    out = {}
    require(100**2000 < 2**3199 * 33**2000, '100 ** 2000 < 2 ** 3199 * 33 ** 2000')
    require(
        100**100000 > 2**159946 * 33**100000,
        '100 ** 100000 > 2 ** 159946 * 33 ** 100000',
    )
    L = math.log2(100 / 33)
    out['constants'] = dict(
        log=float(L),
        exact_coefficient='1500/331',
        numerical_sharp_coefficient=48 / (16 * L - 15),
        printed_4532_is_above_sharp=4.532 > 48 / (16 * L - 15),
        corridor_slope='227323/135000',
        corridor_intercept='11/15',
    )
    require(227323 * 10000 < 16839 * 135000, '227323 * 10000 < 16839 * 135000')
    require(11 * 1000 < 734 * 15, '11 * 1000 < 734 * 15')
    require(CORE**225 > 2**4849, 'CORE ** 225 > 2 ** 4849')
    require(CORE**1125 > 2**24249, 'CORE ** 1125 > 2 ** 24249')
    require(CORE**2250 < 2**48499, 'CORE ** 2250 < 2 ** 48499')
    out['free_count'] = []
    for k, word in [(8, [1]), (8, [1, 2]), (8, [2, 1, 2]), (8, [1] * 8)]:
        w = Word(word)
        r, mod = w.residue()
        actual = sum((n % mod == r for n in range(2**k + 1, 2 ** (k + 1), 2)))
        if w.A[-1] < k:
            require(
                actual == 2 ** (k - w.A[-1] - 1), 'actual == 2 ** (k - w.A[-1] - 1)'
            )
        out['free_count'].append(dict(k=k, word=word, A=w.A[-1], actual=actual))
    counts = dict(total=0, no_tree=0, cap=0, needs_search=0)
    for z in range(4194305, 4254304, 6):
        counts['total'] += 1
        if not tree_alive(z, 4):
            counts['no_tree'] += 1
            continue
        G = gain_cap(z)
        lam = profile(z, H(z, 16))
        require(
            lam == direct_profile(z, H(z, 16)), 'lam == direct_profile(z, H(z, 16))'
        )
        M = iroot(((1 << 8 * (lam + G)) - 1) // z**15, 225)
        counts['cap' if M < CORE else 'needs_search'] += 1
    require(counts['needs_search'] == 0, "counts['needs_search'] == 0")
    out['slice'] = counts
    out['certificate'] = search(139692863, 4, limit=100000)
    require(
        out['certificate']['complete']
        and (not out['certificate']['exact_anchor_hits']),
        "out['certificate']['complete'] and (not out['certificate']['exact_anchor_hits'])",
    )
    z = 380975615
    aa = reverse_path(z, 40)
    require(aa is not None, 'aa is not None')
    x = z
    for a in aa:
        x, rem = divmod((x << a) - 1, 3)
        require(rem == 0 and x >= 33 and x % 2, 'rem == 0 and x >= 33 and x % 2')
    forward = list(reversed(aa))
    w_in = Word(forward)
    require(
        w_in.P[-1] * x + w_in.C[-1] == z << w_in.A[-1],
        'w_in.P[-1] * x + w_in.C[-1] == z << w_in.A[-1]',
    )
    ternary_mod = 3**40
    ternary_r = w_in.C[-1] * pow(2, -w_in.A[-1], ternary_mod) % ternary_mod
    require(z % ternary_mod == ternary_r, 'z % ternary_mod == ternary_r')
    y, A, wa, maximum, record_A = (z, 0, [], 0, 0)
    while True:
        yy, a = step(y)
        if A + a > H(z, 16):
            break
        wa.append(a)
        A += a
        y = yy
        score = 19 * len(wa) - 10 * A
        if score > maximum:
            maximum, record_A = (score, A)
    w_out = Word(wa)
    binary_r, binary_mod = w_out.residue()
    combined = crt(binary_r, binary_mod, ternary_r, ternary_mod)
    require(combined == z, 'combined == z')
    k = z.bit_length() - 1
    mod = binary_mod * ternary_mod
    require(mod > 2 ** (k + 1), 'mod > 2 ** (k + 1)')
    require(2**k <= combined < 2 ** (k + 1), '2 ** k <= combined < 2 ** (k + 1)')
    out['joint_cylinder'] = dict(
        z=z,
        reverse_depth=40,
        reverse_word=aa,
        reverse_source=str(x),
        reverse_A=w_in.A[-1],
        lambda_z=maximum,
        forward_length=len(wa),
        forward_A=A,
        record_A=record_A,
        binary_mod_power=A + 1,
        ternary_mod_power=40,
        annulus=k,
        combined_least_residue=combined,
        actual_occupancy=1,
        density_numerator=str(2**k),
        density_denominator=str(mod),
    )
    out['digits'] = []
    for m, length in [(16408062403, 320), (10383226991, 318), (x, 40)]:
        y, aa = (m, [])
        for _ in range(length):
            y, a = step(y)
            aa.append(a)
        W = Word(aa)
        C = W.C[-1]
        value = y << W.A[-1]
        require(value == 3**length * m + C, 'value == 3 ** length * m + C')
        out['digits'].append(
            dict(
                m=str(m),
                length=length,
                A=W.A[-1],
                carry_base3=nonzero_digits(C, 3),
                endpoint_base3=nonzero_digits(value, 3),
                low_ternary_digits=nonzero_digits(value % 3**length, 3),
            )
        )
    out['flat_shell'] = []
    for q in [2, 3, 10, 20, 31, 50, 100, 200]:
        z = 3 * (1 << q) - 1
        require(
            (2 * z - 1) // 3 % 3 == (pow(2, q + 1, 3) - 1) % 3,
            '(2 * z - 1) // 3 % 3 == (pow(2, q + 1, 3) - 1) % 3',
        )
        lam = profile(z, H(z, 16))
        if q == 31:
            require(
                lam == 270 == direct_profile(z, H(z, 16)),
                'lam == 270 == direct_profile(z, H(z, 16))',
            )
            require(z**211 > 2 ** (25 * lam), 'z ** 211 > 2 ** (25 * lam)')
        max_test = next((d - 1 for d in range(1, 41) if reverse_path(z, d) is None), 40)
        out['flat_shell'].append(dict(q=q, lam=lam, depth=max_test))
    return out
