"""Complement cancellation on actual parity words with deep interior runs."""

from util.obligations import require
import itertools
import math


def word(ds):
    return tuple((bit for d in ds for bit in (1,) * d + (0,)))


def aff(w, a=3):
    L = O = E = 0
    for b in w:
        E = a**b * E + (1 - b) * 2**L
        O += b
        L += 1
    return (L, O, E)


def check(w0, w1, bits, a=3, c=1):
    L, O, e0 = aff(w0, a)
    ll, oo, e1 = aff(w1, a)
    require((ll, oo) == (L, O), '(ll, oo) == (L, O)')
    P, Q = (a**O, 2**L)
    k = len(bits)
    U, V = (P**k, Q**k)
    R = sum((P ** (k - 1 - j) * Q**j for j in range(k)))
    first = tuple((y for b in bits for y in (w0, w1)[b]))
    second = tuple((y for b in bits for y in (w0, w1)[1 - b]))
    _, _, E = aff(first, a)
    full = first + second
    _, _, EF = aff(full, a)
    A = (P - Q) * (U + V)
    B = c * ((P - Q) * E + V * (e0 + e1))
    require(
        (U * U - V * V, c * EF) == (R * A, R * B),
        '(U * U - V * V, c * EF) == (R * A, R * B)',
    )
    require(R % 2 and A % 2, 'R % 2 and A % 2')
    H = abs(A) + abs(B)
    require(
        H <= 2 * (abs(P - Q) + max(e0, e1)) * max(P, Q) ** k,
        'H <= 2 * (abs(P - Q) + max(e0, e1)) * max(P, Q) ** k',
    )
    if a == 3:
        require(H <= 4 * 3 ** (L * (k + 1)), 'H <= 4 * 3 ** (L * (k + 1))')
    M = 2 * k * L
    endpoint_depth = 0
    for bit in full:
        if not bit:
            break
        endpoint_depth += 1
    augmented = full + (1,) * endpoint_depth + (0,)
    augL, augO, augE = aff(augmented, a)
    mod = 2**augL
    zr = -c * augE * pow(a**augO, -1, mod) % mod
    x = (zr - c) * pow(a - 2, -1, mod) % mod
    if x == 0:
        x += mod
    z0 = (a - 2) * x + c
    for b in full:
        require(x % 2 == b, 'x % 2 == b')
        x = (a * x + c) // 2 if b else x // 2
        require(x > 0, 'x > 0')
    zend = (a - 2) * x + c
    require(
        (zend & -zend).bit_length() - 1 == endpoint_depth,
        '(zend & -zend).bit_length() - 1 == endpoint_depth',
    )
    require(
        (z0 & -z0).bit_length() - 1 == endpoint_depth,
        '(z0 & -z0).bit_length() - 1 == endpoint_depth',
    )
    require(
        2**M * ((a - 2) * x + c) == a ** (2 * k * O) * z0 + c * EF,
        '2 ** M * ((a - 2) * x + c) == a ** (2 * k * O) * z0 + c * EF',
    )
    require((A * z0 + B) % 2**M == 0, '(A * z0 + B) % 2 ** M == 0')
    return {
        'depth': None,
        'L': L,
        'O': O,
        'half_macros': k,
        'height_bits': H.bit_length(),
        'precision': M,
        'seed_bits': z0.bit_length(),
        'form_zero': A * z0 + B == 0,
    }


def run():
    """Run the declared deterministic finite checks."""
    cases = 0
    rows = []
    for D in (4, 8, 16, 32):
        r = (D + 1) // 2
        ds0 = (3,) + (2,) * r + (D, 2)
        ds1 = (3,) + (2,) * r + (2, D)
        for ds in (ds0, ds1):
            t = 0
            for d in ds:
                require(3 * d - 2 * t <= 9, '3 * d - 2 * t <= 9')
                t += d + 1
        w0, w1 = (word(ds0), word(ds1))
        for k in range(1, 6):
            for bits in itertools.product((0, 1), repeat=k):
                row = check(w0, w1, bits)
                cases += 1
                if k == 5 and (not any(bits)):
                    row['depth'] = D
                    rows.append(row)
    controls = []
    for a, c in ((3, -1), (5, 1)):
        for bits in ((0,), (1,), (0, 1), (0, 1, 1, 0)):
            controls.append(check(word((2, 3)), word((3, 2)), bits, a, c))
    general_cases = contracting_cases = 0
    for L in range(2, 6):
        ws = list(itertools.product((0, 1), repeat=L))
        for i, w0 in enumerate(ws):
            for w1 in ws[i + 1 :]:
                if sum(w0) != sum(w1):
                    continue
                for bits in itertools.product((0, 1), repeat=2):
                    check(w0, w1, bits)
                    general_cases += 1
                    if 3 ** sum(w0) < 2**L:
                        contracting_cases += 1
    cycle_zeros = []
    for w, a, c in (((1, 0), 3, 1), ((1, 1, 0), 3, -1), ((1, 1, 0, 0, 0), 5, 1)):
        row = check(w, w, (0, 1), a, c)
        require(row['form_zero'], "row['form_zero']")
        cycle_zeros.append(row)
    return {
        'deep_word_cases': cases,
        'examples': rows,
        'control_identity_cases': len(controls),
        'general_word_cases': general_cases,
        'contracting_word_cases': contracting_cases,
        'genuine_cycle_zero_forms': cycle_zeros,
    }
