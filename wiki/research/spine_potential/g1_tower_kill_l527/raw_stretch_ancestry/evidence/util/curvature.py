"""Exact additive rectangles, complete finite realizer and native cycles."""

from util.checks import require


def support(i):
    return i * (i + 9) // 2


def record(h):
    ia, ib, ic = ((7 * h - 9) // 2, (13 * h - 9) // 2, (17 * h - 9) // 2)
    a, b, c = map(support, (ia, ib, ic))
    require(a + c == 2 * b, 'exact additive support rectangle')
    n = (41 * h * h - 1) // 2
    m = 4 * n // 5
    j = b - a
    require(
        0 <= j <= n and n < b < c <= n + m, 'rectangle inside the actual kernel matrix'
    )
    even = [0]
    for i in range(ic + 1):
        r = 1 if i < ib else (i + 5) // 2
        require(2 * r < 3 * (i + 5), 'full raw stretch mass condition')
        even.append(even[-1] + r)
    curvature = even[ia] + even[ic] - 2 * even[ib]
    require(curvature > 0, 'positive quadratic valuation curvature')
    return {
        'h': h,
        'degree': n,
        'constraints': m,
        'indices': [ia, ib, ic],
        'support': [a, b, c],
        'matrix_rows': [b, c],
        'matrix_columns': [0, j],
        'even_counts': [even[ia], even[ib], even[ic]],
        'valuation_curvature': curvature,
        'minimum_maximum_row_width': (curvature + 1) // 2,
    }


def actual(h=9):
    ib, last = ((13 * h - 9) // 2, (17 * h - 9) // 2)
    evens = [0]
    lengths = []
    for i in range(last + 1):
        r = 1 if i < ib else (i + 5) // 2
        lengths.append(r)
        evens.append(evens[-1] + r)
    bits = support(last) + evens[last] + 1
    modulus = 1 << bits
    total = (
        sum(
            (
                (1 << evens[i] + support(i))
                * ((1 << lengths[i]) - 1)
                * pow(3, -support(i), modulus)
                for i in range(last + 1)
            )
        )
        % modulus
    )
    bank = -total * pow(81, -1, modulus) % modulus
    require(bank > 0 and bank % 2 == 1, 'one positive odd source')
    x = 16 * bank - 1
    for i in range(last):
        require(x + 1 & -(x + 1) == 1 << i + 4, 'exact selected depth')
        for _ in range(i + 4):
            require(x % 2 == 1, 'literal deep odd letter')
            x = (3 * x + 1) // 2
        for _ in range(lengths[i]):
            require(x % 2 == 0, 'literal entire even stretch')
            x //= 2
    require(x + 1 & -(x + 1) == 1 << last + 4, 'last exact selected depth')
    return {
        'h': h,
        'raw_resets': last,
        'source_bank': bank,
        'source_bits': bank.bit_length(),
        'residue_precision': bits,
        'final_anchor': x,
        'full_even_lengths': lengths[:last],
    }


def cycle_controls():
    rows = []
    for d, sign in ((1, 1), (2, -1)):
        n = 24
        rr = [(-1) ** i * (i + 1) for i in range(n - d + 1)]
        qq = [0] * (n + 1)
        for i, x in enumerate(rr):
            qq[i] += x
            qq[i + d] -= 2 * x
        pp = rr + [0] * d
        a = sum((x * 2**i * 3 ** (n - i) for i, x in enumerate(pp)))
        b = 3**d * sum((x * 2**i * 3 ** (n - i) for i, x in enumerate(qq)))
        require(a + sign * b == 0, 'native signed integer root survives')
        require(pp[-1] == 0, 'no false leading-coefficient ternary escape')
        rows.append(
            {
                'depth': d,
                'source_bank': 1,
                'linear_form_sign': sign,
                'integer_root': 1,
                'leading_numerator_coefficient': 0,
            }
        )
    return rows
