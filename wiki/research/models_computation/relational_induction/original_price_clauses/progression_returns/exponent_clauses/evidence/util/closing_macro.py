"""Exact finite checks; infinite scope is supplied by the owning proof."""

from .common import require


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def data(w):
    a, c, d = (1, 0, 1)
    for s in w:
        if s == 'O':
            a, c = (3 * a, 3 * c + d)
        d *= 2
    return (a, c, d)


def apply(x, w):
    for s in w:
        require((s == 'O') == bool(x & 1), "(s == 'O') == bool(x & 1)")
        x = T(x)
    return x


def run():
    U = 'EEOOEOEOOEOOOEOOOOEOEEOOOEOOEOOOOOOEEOOOOEEEOEOEOEEEOEEOOOEE'
    V = 'EEOOEEEEEEOOOOEOEOOEOOOOEOOEEEOEOEOEEEOEEOEOOOEEEOEEEEEEOOEO'
    a, c, d = data(U)
    b, e, f = data(V)
    require(
        apply(6, 'EOOEE') == apply(16, 'EEEEO') == 2,
        "apply(6, 'EOOEE') == apply(16, 'EEEEO') == 2",
    )
    require(
        data('OOOOEOOOEE') == (2187, 2363, 1024),
        "data('OOOOEOOOEE') == (2187, 2363, 1024)",
    )
    require(apply(1007, 'OOOOEOOOEE') == 2153, "apply(1007, 'OOOOEOOOEE') == 2153")
    require(
        -1129 * pow(729, -1, 1024) % 1024 == 1007,
        '-1129 * pow(729, -1, 1024) % 1024 == 1007',
    )
    require(len(U) == len(V) == 60, 'len(U) == len(V) == 60')
    require(
        (U.count('O'), V.count('O')) == (35, 27),
        "(U.count('O'), V.count('O')) == (35, 27)",
    )
    require(
        a == 6561 * b and a + c == b + e and (d == f == 1 << 60),
        'a == 6561 * b and a + c == b + e and (d == f == 1 << 60)',
    )
    require(
        apply(428, U) == apply(2801548, V) == 20,
        'apply(428, U) == apply(2801548, V) == 20',
    )
    for z in [0, 1, 2, 7, 12345]:
        v = 427 + (1 << 60) * z
        require(
            apply(1 + v, U) == apply(1 + 6561 * v, V) == (a * v + a + c) // d,
            'apply(1 + v, U) == apply(1 + 6561 * v, V) == (a * v + a + c) // d',
        )
    L = 60
    mod = 1 << L
    h0 = L - 1
    alpha = pow(3, 243 * (1 << h0), 1 << h0 + 2 + L) - 1 >> h0 + 2
    require(alpha & 1, 'alpha & 1')
    rows = []
    for k in [0, 1, 2, 10, 61]:
        h = 3940 + 2 * k
        r = 2479 + k
        t0 = 427 * pow(alpha * pow(3, r, mod), -1, mod) % mod
        require(t0 & 1, 't0 & 1')
        for z in [0, 1, 3]:
            t = t0 + mod * z
            Delta = 243 * (1 << h) * t
            N = 527 + Delta
            require(N % 486 == 41, 'N % 486 == 41')
            Wmod = pow(3, Delta, 1 << h + 2 + L) - 1 >> h + 2
            require(Wmod == alpha * t % mod, 'Wmod == alpha * t % mod')
            require(
                pow(3, r, mod) * Wmod % mod == 427, 'pow(3, r, mod) * Wmod % mod == 427'
            )
            require(N >= 2 * (h + 64), 'N >= 2 * (h + 64)')
            require(N >= 41, 'N >= 41')
            require(h + 2 + 60 == 4002 + 2 * k, 'h + 2 + 60 == 4002 + 2 * k')
        rows.append(
            {
                'k': k,
                'h': h,
                'r': r,
                'least_positive_t': str(t0),
                'post_top_join_clock': h + 62,
            }
        )
    U1 = 'OOOEEOOOOOOEEOOEEOEOOOOEEOEEOOOOOOOOEOEOEEEEEE'
    V1 = 'OOOEEOEOOOEEEEOOOEEOEEOEEEEEOEEOEOEOEEEOEOEEEO'
    a1, c1, d1 = data(U1)
    b1, e1, f1 = data(V1)
    require(len(U1) == len(V1) == 46, 'len(U1) == len(V1) == 46')
    require(
        (U1.count('O'), V1.count('O')) == (27, 19),
        "(U1.count('O'), V1.count('O')) == (27, 19)",
    )
    require(
        a1 == 6561 * b1 and a1 + c1 == b1 + e1 and (d1 == f1 == 1 << 46),
        'a1 == 6561 * b1 and a1 + c1 == b1 + e1 and (d1 == f1 == 1 << 46)',
    )
    require(
        apply(1591, U1) == apply(10431991, V1) == 173,
        'apply(1591, U1) == apply(10431991, V1) == 173',
    )
    for z in [0, 1, 2, 7, 12345]:
        v = 1590 + (1 << 46) * z
        require(
            apply(1 + v, U1) == apply(1 + 6561 * v, V1) == (a1 * v + a1 + c1) // d1,
            'apply(1 + v, U1) == apply(1 + 6561 * v, V1) == (a1 * v + a1 + c1) // d1',
        )
    rows1 = []
    mod1 = 1 << 45
    for k in [0, 1, 2, 10, 61]:
        h = 3941 + 2 * k
        r = 2479 + k
        t0 = 795 * pow(alpha * pow(3, r, mod1), -1, mod1) % mod1
        require(t0 & 1, 't0 & 1')
        for z in [0, 1, 3]:
            t = t0 + mod1 * z
            Delta = 243 * (1 << h) * t
            N = 527 + Delta
            require(
                N % 486 == 41 and N >= 2 * (h + 49),
                'N % 486 == 41 and N >= 2 * (h + 49)',
            )
            Wmod = pow(3, Delta, 1 << h + 2 + 45) - 1 >> h + 2
            require(Wmod == alpha * t % mod1, 'Wmod == alpha * t % mod1')
            require(
                pow(3, r, mod1) * Wmod % mod1 == 795,
                'pow(3, r, mod1) * Wmod % mod1 == 795',
            )
            require(
                2 * pow(3, r, 1 << 46) * Wmod % (1 << 46) == 1590,
                '2 * pow(3, r, 1 << 46) * Wmod % (1 << 46) == 1590',
            )
            require(h + 1 + 46 == 3988 + 2 * k, 'h + 1 + 46 == 3988 + 2 * k')
        rows1.append(
            {
                'k': k,
                'h': h,
                'r': r,
                'least_positive_t': str(t0),
                'post_top_join_clock': h + 47,
            }
        )
    for z in [0, 1, 2, 99]:
        x = 1 + 4 * z
        require((3 * x - 1) // 2 & 1, '(3 * x - 1) // 2 & 1')
        require((5 * x + 1) // 2 & 1, '(5 * x + 1) // 2 & 1')
    return {
        'source_word': U,
        'head_word': V,
        'guard_residue': 427,
        'guard_modulus': str(mod),
        'affine_source': [a, c, d],
        'affine_head': [b, e, f],
        'alpha': str(alpha),
        'lift_guards': rows,
        'epsilon_one': {
            'source_word': U1,
            'head_word': V1,
            'guard_residue': 1590,
            'guard_modulus': str(1 << 46),
            'affine_source': [a1, c1, d1],
            'affine_head': [b1, e1, f1],
            't_modulus': str(mod1),
            'lift_guards': rows1,
        },
        'controls': 'both OE second-letter guards fail at 1 mod 4',
    }
