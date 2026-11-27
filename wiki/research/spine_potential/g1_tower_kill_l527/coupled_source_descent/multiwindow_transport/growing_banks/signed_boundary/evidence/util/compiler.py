"""Positive-reference transport and complete finite-prefix source constructions."""

from fractions import Fraction as F
import json

from util.boundary import check, realizer, row, shadow, step, trace


def depth(n):
    y = n + 1
    return (y & -y).bit_length() - 1


def sharp_shadow():
    rows = shadow(3, 18)
    count = 0
    equalities = []
    for k, e, i, word in rows:
        m = k + 1
        if i < 2:
            continue
        check(e >= 5 and m * 32 <= 15 * 2**e, 'sharp two-odd signed bound')
        check(2 ** (e - 1) - m >= 2 ** (e - 5), 'positive unshifted gap reference')
        count += 1
        if m * 32 == 15 * 2**e:
            equalities.append((m, e, i))
    for d in (1, 2, 3, 8, 32):
        for m in (1, 3, 5, 7, 11, 109):
            y = F(3**d * m - 1, 2)
            if y.denominator != 1:
                continue
            y = int(y)
            check(y % 3 == 1, 'one-even gap ternary residue')
            check((32 * (y + 1) - 15) % 3 == 1, 'M15 fails next odd')
            z = 64 * (y + 1) - 30
            check(z % 3 == 2, 'M30 clears next odd')
            check(
                (2 * z - 1) // 3 == 64 * 3 ** (d - 1) * m + 1, 'positive reference one'
            )
    print(
        json.dumps(
            dict(
                mode='sharp_shadow',
                even_cap=18,
                checked=count,
                equality_cases=equalities,
                exact_upper_ratio='15/32',
            )
        )
    )


def crt_pair(a, modulus, b, other):
    return a + modulus * ((b - a) * pow(modulus, -1, other) % other)


def two_window_family():
    for d, e in ((1, 2), (2, 3), (3, 2), (4, 5), (8, 9), (16, 17), (32, 33)):
        k = 2 * d + 8
        b = 2 ** (2 * d + 4)
        q3, q2 = 3**k, 2 ** (e + 2)
        r3 = -2 * pow(b, -1, q3) % q3
        r2 = (2 ** (e + 1) - 1) * pow(3**d, -1, q2) % q2
        m0 = crt_pair(r3, q3, r2, q2)
        for r in (0, 1, 7):
            m = m0 + q3 * q2 * r
            n = 2**d * m - 1
            u = 2**k * ((b * m + 2) // 3**k) - 1
            w = '1' * d + '011'
            v = '1' * k + '10' * (d - 1) + '1' + '01010000'
            nx, nw = trace(n, len(w))
            ux, uv = trace(u, len(v))
            check(nw == w and uv == v and nx[-1] == ux[-1], 'two-window literal family')
            check(depth(n) == d and depth(nx[d + 1]) == e, 'both exact depths')
            check(0 < u < n, 'strict original descent')
            check(all(x not in ux[:-1] for x in nx[:-1]), 'first original contact')
            sn, cn = row(w)
            sv, cv = row(v)
            price = F(2) ** (len(v) - len(w)) * F(3) ** (sn - sv)
            check(price == F(8, 9) ** (d + 4), 'full original price')
            check(
                3**sv * (u + 1) + cv == 2 ** (len(v) - len(w)) * (3**sn * (n + 1) + cn),
                'whole source equation',
            )
        print(
            json.dumps(
                dict(
                    mode='two_window_family',
                    first_depth=d,
                    second_depth=e,
                    k=k,
                    core=m0,
                    original=2**d * m0 - 1,
                    donor=2**k * ((b * m0 + 2) // 3**k) - 1,
                    full_price=str(F(8, 9) ** (d + 4)),
                    original_word=w,
                    donor_word=v,
                    progression_tests=[0, 1, 7],
                )
            )
        )


def compiler(prefix, mixed=False, extension='110'):
    """A finite-prefix construction. It deliberately chooses a NEW source.

    End the supplied prefix at the even immediately before the chosen
    two-odd contact. Both source residue classes remain explicit.
    """
    s, c = row(prefix)
    t = len(prefix)
    a = max(0, t - 6)
    ell = 6 + a - t
    p = 2**ell * c - 30 * 2**a
    check(p > 0 and p % 3 != 0, 'positive unit reference interface')
    rev = '0' * a
    pads = []
    for _ in range(s):
        pad = next(
            j
            for j in range(6)
            if (2 ** (j + 1) * p - 1) % 3 == 0
            and ((2 ** (j + 1) * p - 1) // 3) % 3 != 0
        )
        p = (2 ** (pad + 1) * p - 1) // 3
        ell += pad + 1
        rev += '0' * pad + '1'
        pads.append(pad)
        check(p > 0 and p % 3 != 0, 'nonzero full conductor transport')
    k = 2 * ell + 2
    loops = 6 * ell + 6 if mixed else 0
    q3 = 9**loops if mixed else 3**k
    factor = 8**loops if mixed else 2**k
    shift = 5 if mixed else 1
    r3 = -(p + shift) * pow(2**ell, -1, q3) % q3
    check(extension.startswith('11'), 'a chosen depth at least two')
    full = prefix + extension
    q2 = 2 ** len(full)
    r2 = (realizer(full) + 1) % q2
    y = crt_pair(r3, q3, r2, q2)
    # Either pure odds or the inverse of repeated 110; retain the whole price.
    delta = q3 - factor * 2**ell
    check(delta > 0, 'strict asymptotic coefficient')
    threshold = (factor * (p + shift) - (shift - 1) * q3) // delta + 1
    modulus = q3 * q2
    if y < max(2, threshold):
        y += ((max(2, threshold) - y + modulus - 1) // modulus) * modulus
    n = y - 1
    u = factor * ((2**ell * y + p + shift) // q3) - shift
    w = prefix + '11'
    head = '110' * loops if mixed else '1' * k
    v = head + rev[::-1] + '01010000'
    nx, nw = trace(n, len(w))
    ux, uv = trace(u, len(v))
    check(nw == w and uv == v and nx[-1] == ux[-1], 'full compiled word guards')
    check(
        trace(n, len(full))[1] == full,
        'entire chosen schedule, including its final window',
    )
    check(u > 0 and u < n, 'compiled original contraction')
    check(all(x not in ux[:-1] for x in nx[:-1]), 'compiled first contact')
    sw, cw = row(w)
    sv, cv = row(v)
    lam = F(2) ** (len(v) - len(w)) * F(3) ** (sw - sv)
    check(lam == F(2**ell * factor, q3), 'compiled complete price')
    check(
        F(3**sv * (u + 1) + cv) == F(2) ** (len(v) - len(w)) * (3**sw * y + cw),
        'compiled whole source equation',
    )
    return dict(
        prefix_length=t,
        prefix_odds=s,
        source=n,
        donor=u,
        source_bits=n.bit_length(),
        donor_bits=u.bit_length(),
        ell=ell,
        k=k,
        reference=p,
        pads=pads,
        source_guard_residue=r3,
        source_guard_modulus=q3,
        price=str(lam),
        original_word=w,
        donor_word=v,
        mixed=mixed,
        loops=loops,
        full_schedule_word=full,
        chosen_depth=extension.index('0'),
    )


def compiler_test():
    for kind in ('ramp', 'burst'):
        for j in (1, 2, 3, 4, 8, 16):
            prefix = ''.join(
                '1' * (r + 3) + ('0' if kind == 'ramp' else '010') for r in range(j)
            )
            rec = compiler(
                prefix, extension='1' * (j + 3) + ('0' if kind == 'ramp' else '010')
            )
            # Repetition of the single-reference cycle fails at the carry
            # from the earlier window, which the full compiler retains.
            if kind == 'ramp' and j >= 2:
                old_d, d = j + 1, j + 2
                constant = 2 ** (d + 2) + 1
                val = 0
                while constant % 3 == 0:
                    val += 1
                    constant //= 3
                check(val < old_d, 'naive cycle splice cannot clear previous conductor')
                rec['naive_previous_ternary_valuation'] = val
                rec['previous_depth'] = old_d
            rec.update(mode='full_prefix_compiler', kind=kind, complete_windows=j)
            print(json.dumps(rec))
    for n in (159, 871):
        d = depth(n)
        nx, prefix = trace(n, d + 1)
        check(depth(nx[-1]) >= 2, 'control second window')
        rec = compiler(prefix)
        y, mod = n + 1, rec['source_guard_modulus']
        check(
            y % mod != rec['source_guard_residue'],
            'compiler does not change an actual control',
        )
        print(
            json.dumps(
                dict(
                    mode='fixed_source_guard',
                    n=n,
                    ell=rec['ell'],
                    k=rec['k'],
                    actual_guard_fails=True,
                    initial_odd_cap=n.bit_length() - 1,
                )
            )
        )


def mixed_test():
    for kind, j in (('ramp', 1), ('ramp', 2), ('burst', 2)):
        prefix = ''.join(
            '1' * (r + 3) + ('0' if kind == 'ramp' else '010') for r in range(j)
        )
        rec = compiler(
            prefix,
            mixed=True,
            extension='1' * (j + 3) + ('0' if kind == 'ramp' else '010'),
        )
        u, n, loops = rec['donor'], rec['source'], rec['loops']
        check(depth(u) == 2, 'bounded initial depth of mixed replacement')
        check((u + 5) % 8**loops == 0, 'replacement shifted source conductor')
        check(8**loops <= n + 4, 'necessary original-source bound')
        rec.update(
            mode='periodic_mixed_repair',
            kind=kind,
            complete_windows=j,
            donor_depth=depth(u),
            necessary_source_floor=8**loops - 5,
        )
        print(json.dumps(rec))


def native_controls():
    for a, c, n in ((3, 1, 3), (3, -1, 5), (5, 1, 9)):
        xs, word = trace(n, 3, a, c)
        check(word == '110', 'native literal block')
        check(F(a * a * n + (a + 2) * c, 8) == xs[-1], 'unshifted native affine row')
        z, end_z = (a - 2) * n + c, (a - 2) * xs[-1] + c
        check(F(a * a * z + 4 * c, 8) == end_z, 'native shifted affine row')
        fixed = F(-(a + 2) * c, a * a - 8)
        print(
            json.dumps(
                dict(
                    mode='native_periodic_control',
                    a=a,
                    c=c,
                    values=xs,
                    native_fixed=str(F(-4 * c, a * a - 8)),
                    unshifted_fixed=str(fixed),
                )
            )
        )
    for r in (1, 4, 12):
        xs, word = trace(5, 3 * r, 3, -1)
        check(xs[-1] == 5 and word == '110' * r, 'signed positive periodic zero')
        check(5 - 5 == 0 and F(8, 9) ** r * (5 - 5) == 0, 'zero quotient must survive')
        xs, word = trace(13, 7 * r, 5, 1)
        check(xs[-1] == 13 and word == '1110000' * r, 'quinary positive periodic zero')
        check((3 * 13 + 1) - 40 == 0, 'quinary native zero deviation')
    check(F(9 * (7 - 7), 4096) == 0, 'seed-seven admissible zero unchanged')
    print(
        json.dumps(
            dict(
                mode='native_zero_controls',
                signed=True,
                quinary=True,
                seed_seven_zero=True,
            )
        )
    )
