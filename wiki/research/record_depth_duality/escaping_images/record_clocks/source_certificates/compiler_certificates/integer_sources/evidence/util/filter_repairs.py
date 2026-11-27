"""Exact signed filters, factor removal, source-root counterexample and delay family.

The retained rays are inputs, verified directly without lattice discovery.
Different finite words have separate positive realizers; none is an eternal source.
"""

from fractions import Fraction as Q

from .filter_checks import R, cylinder, native, need
from .paid_filters import tail_norm
from .positive_rays import fixtures, make_words


def eval_r(c):
    return sum(x * R**j for j, x in enumerate(c))


def check_kernel(bits, c, m):
    d = len(c) - 1
    need(len(bits) >= m + d + 1, 'full two-window endpoint budget')
    need(all(sum(c[j] * (bits[i + j + 1] - bits[i + j]) for j in range(d + 1)) == 0
             for i in range(m)), 'exact adjacent-output repetition')


def strip_native_factor(bits, c, m):
    c = list(c)
    stripped = 0
    while eval_r(c) == 0:
        d = len(c) - 1
        H = max(map(abs, c))
        b = [Q(-c[0], 9)]
        for j in range(1, d):
            b.append((8 * b[-1] - c[j]) / 9)
        need(c[-1] == 8 * b[-1] and all(x.denominator == 1 for x in b),
             'primitive integer polynomial division')
        b = list(map(int, b))
        need(max(map(abs, b)) <= H, 'division does not raise coefficient height')
        t = [sum(b[j] * (bits[i + j + 1] - bits[i + j]) for j in range(d)) for i in range(m + 1)]
        need(all(8 * t[i + 1] == 9 * t[i] for i in range(m)), 'removed factor geometric relation')
        need(d * H < 8**m and abs(t[0]) <= d * H, 'integer zero forcing size bound')
        need(t[0] % 8**m == 0 and all(x == 0 for x in t), 'new longer repeated output')
        c, m = b, m + 1
        check_kernel(bits, c, m)
        stripped += 1
    return c, m, stripped


def signed_samples():
    out = []
    words = make_words()
    rows = fixtures()['signed_rays']
    need(len(rows) == 16 and {(row['name'], row['m']) for row in rows}
         == {(name, m) for name in words for m in (3,6,10,16)}, 'complete signed-ray grid')
    for fixture in rows:
        name, m = fixture['name'], fixture['m']
        bits, c = words[name], fixture['initial_c']
        d, H = 2*m, 4*m+2
        need(len(c) <= d+1 and any(c) and max(map(abs,c)) <= H,
             'retained signed ray meets collision height and degree')
        check_kernel(bits, c, m)
        c, mm, strips = strip_native_factor(bits, c, m)
        cp, U = eval_r(c), tail_norm(c)
        need(cp != 0 and U <= (d+1)*H, 'nonannihilating complete price')
        floor = (8**mm - 2*U)/(abs(cp)/8)-1
        uniform = (8**m - 2*(2*m+1)*H)/(H*(R**(2*m+1)-1))-1
        need(floor >= uniform, 'symbolic uniform lower bound')
        out.append(dict(name=name,m=m,c=c,final_m=mm,strips=strips))
    c, m, n = strip_native_factor([0, 1] * 5, [-9, -1, 8], 2)
    need(c == [1, 1] and m == 3 and n == 1, 'nonconstant factor-removal fixture')
    return out


def zero_root():
    g, c = 56, [1, -2, 1]
    vals, bits = native(g)
    need(vals == [56, 63, 71, 80, 90] and bits == [0, 1, 1, 0], 'full fixed-source zero-root witness')
    As = [sum(c[j] * vals[i + j] for j in range(3)) for i in range(3)]
    s = [sum(c[j] * bits[i + j] for j in range(3)) for i in range(2)]
    need(As == [1, 1, 1] and s == [-1, -1], 'positive constant output has inadmissible forcing')
    cp, U = eval_r(c), tail_norm(c)
    L = cp / 8
    b = [Q(0)]
    for e in bits:
        b.append((9 * b[-1] + e) / 8)
    E = sum(c[j] * (b[j + 1] - b[j]) for j in range(3))
    root, floor = -E / L, (8 - 2 * U) / abs(L) - 1
    need(cp == Q(1, 64) and U == Q(20, 81), 'exact small filter evaluation and norm')
    need(root == 56 and floor == Q(311215, 81) and floor > g, 'high paid floor defeated only by exact root')
    return dict(g=g, states=vals, bits=bits, c=c, filtered_states=As, filtered_digits=s,
                evaluation=str(cp), norm=str(U), scale=str(L), offset=str(E),
                exceptional_source=str(root), floor=str(floor))


def delayed_word(a):
    need(a >= 3 and a % 2 == 1, 'odd family parameter')
    b, t = a + 2, (a - 1) // 2
    m, D = a + b - 1, t * b
    length = D + m + 1
    bits = [int(j % 2 == 0) for j in range(a)]
    pulse = {(ell + 1) * b - 1 for ell in range(t)}
    for n in range(length - a):
        value = bits[n] + int(n in pulse)
        need(value in (0, 1), 'each zero residue flips once')
        bits.append(value)
    need('00' not in ''.join(map(str, bits)), 'entire delay word even avoids 00')
    S = [sum(bits[n:n + a]) for n in range(length - a + 1)]
    need(all(x == (a + 1) // 2 + min(t, n // b) for n, x in enumerate(S)), 'exact staircase block counts')
    weights = [sum(u + v == j for u in range(a) for v in range(b)) for j in range(m)]
    gains = [S[n + b] - S[n] for n in range(D + 1)]
    need(gains == [1] * D + [0], 'triangular score gives an exact quadratic separator')
    # Independently check the original q-column definition at boundary and
    # periodic sample positions; the staircase identity checks every column.
    positions = sorted(set([0, D - 1, D] + list(range(0, D, b))))
    for n in positions:
        direct = sum(weights[i] * (bits[n + i + 1] - bits[n + i]) for i in range(m))
        need(direct == int(n < D), 'original Toeplitz column check')
    need(all(e == 1 for e in bits[D:]), 'x^D is the optimal positive filter')
    # One source realizes all these columns. It is not replaced during testing.
    g = cylinder(bits)
    state = g
    for e in bits:
        need((-state) % 8 == e, 'one original integer retains every native guard')
        state = (9 * state + e) // 8
    # Exact paid floor for the optimal positive filter of this length m.
    floor = Q(8**(m + 1)) / R**D - 1
    need(floor <= g, 'even the optimal cone floor retains the source')
    # An earlier scale detects the initial periodic prefix, without moving g.
    ell, lag = b - 1, a
    need(bits[:ell] == bits[lag:lag + ell], 'different-scale raw recurrence survives the dual obstruction')
    smaller_floor = Q(8**ell) / R**lag - 1
    need(smaller_floor < g, 'earlier recurrence fully paid at its original source')
    alternate_c = [1] * a
    check_kernel(bits, alternate_c, ell)
    alternate_floor = Q(8**(ell + 1)) / eval_r(alternate_c) - 1
    need(smaller_floor < alternate_floor <= g, 'different-scale positive filter repairs the same original word')
    return dict(a=a, b=b, t=t, m=m, D=D, word=''.join(map(str, bits)), weights=weights,
                source_bits=g.bit_length(), source_hex=hex(g), final_state_hex=hex(state),
                floor=str(floor), floor_positive=floor > 0,
                earlier_length=ell, earlier_lag=lag, earlier_floor=str(smaller_floor),
                alternate_c=alternate_c, alternate_positive_floor=str(alternate_floor))


def check():
    need(Q(4) / Q(3, 2)**6 < 1 < Q(64) / R**6, 'two-digit control retains the different paid growth rate')
    result = dict(zero_root=zero_root(), signed_samples=signed_samples(),
                  delay_family=[delayed_word(a) for a in (3, 5, 9, 17, 33, 65, 71)])
    need(result['delay_family'][-1]['floor_positive'] is False, 'quadratic cost passes the native critical price')
    need(result['delay_family'][-1]['source_bits'] == 8094,
         'last complete positive source of the delay family')
