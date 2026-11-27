"""Paid bridges, symbolic original units and full-depth counterfamilies."""
import json
from math import lcm
from .arithmetic import OUT, F, need, A, B, U, EI, EO, I, ZI, W19, Z19, Wz, V, GAMMA, WHOLE, PRE, make_source, data, full_trace, min_product
from .envelopes import step, v2, v3, p3
from .residual_resets import evolve
MU = F(2187,2048)
def affine(word, q=3, b=1):
    a, c = (1, 0)
    for i, bit in enumerate(word):
        if bit == '1':
            a *= q
            c = q * c + b * 2 ** i
    return (F(a, 2 ** len(word)), F(c, 2 ** len(word)))

def log_two(target, exponent):
    """Exact digit lifting in the cyclic group modulo 3**exponent."""
    need(exponent >= 1 and target % 3, 'returns: exponent >= 1 and target % 3')
    answer = 0 if target % 3 == 1 else 1
    final_modulus = 3 ** exponent
    modulus, order = (3, 2)
    current, generator = (2 ** answer, 4)
    for _ in range(1, exponent):
        modulus *= 3
        choices = [current % modulus, current * generator % modulus, current * (generator * generator % modulus) % modulus]
        good = [d for d in range(3) if choices[d] == target % modulus]
        need(len(good) == 1, 'returns: len(good) == 1')
        digit = good[0]
        answer += digit * order
        current = current * pow(generator, digit, final_modulus) % final_modulus
        generator = pow(generator, 3, final_modulus)
        order *= 3
    need(pow(2, answer, modulus) == target % modulus, 'returns: pow(2, answer, modulus) == target % modulus')
    return (answer, order)

def zero_bridge():
    j, c, w = (22, 9 * 3 ** 22 - 206, '')
    hits, rows = ([], [])
    while j > 0:
        rows.append(dict(length=len(w), J=j, C=str(c)))
        h = v2(c)
        if h >= j:
            hits.append(dict(length=len(w), J=j, C=c, h=h, odd=c // 2 ** h))
        j, c, e = evolve(j, c, 0)
        w += str(e)
    need(w == Wz, 'returns: w == Wz')
    need(len(w) == 47 and w.count('1') == 22 and (c == -7), "returns: len(w) == 47 and w.count('1') == 22 and (c == -7)")
    need(hits == [dict(length=45, J=2, C=-28, h=2, odd=-7), dict(length=46, J=1, C=-14, h=1, odd=-7)], 'returns: hits == [dict(length=45, J=2, C=-28, h=2, odd=-7), dict(length=46, J=1, C=-14, h=1, odd=-7)]')
    _, aa, cw = data(w)
    need(cw == 10 * 3 ** 22 - 206 + 6 * 2 ** 47, 'returns: cw == 10 * 3 ** 22 - 206 + 6 * 2 ** 47')
    need(3 ** 0 * (10 * 3 ** aa - cw - 2 ** 47) - 206 == 2 ** 47 * -7, 'returns: 3 ** 0 * (10 * 3 ** aa - cw - 2 ** 47) - 206 == 2 ** 47 * -7')
    pole, jj, extra = (-200, 0, '')
    while pole != -17:
        e = pole % 2
        extra += str(e)
        jj += 1 - e
        pole = step(pole)
    need(extra == V, 'returns: extra == V')
    need(len(extra) == 13 and extra.count('1') == 6 and (jj == 7), "returns: len(extra) == 13 and extra.count('1') == 6 and (jj == 7)")
    controls = {}
    for label, q, b in [('3x-1', 3, -1), ('5x+1', 5, 1)]:
        aa, bb = affine(w, q, b)
        linear = F(3 ** 22, 2 ** 47) - aa
        constant = F(10 * 3 ** 22 - 206, 2 ** 47) + 6 - bb
        need(linear or constant, 'returns: linear or constant')
        controls[label] = dict(linear=str(linear), constant=str(constant))
    return dict(W=w, Z='0' * 47, length=47, input_ones=22, multiplier=str(F(3 ** 22, 2 ** 47)), terminal_J=0, terminal_C=-7, terminal_pole=-200, terminal_zero_root=6, cone_hits=hits, states=rows, next_input=extra, next_output='1' * 13, next_J=7, next_pole=-17, controls=controls)

def original_bridge(bridge, extend=False):
    tail = W19 + bridge['W'] + (bridge['next_input'] if extend else '')
    c = -17 if extend else -200
    final_j = 7 if extend else 0
    raw = min_product(WHOLE + tail)
    padding, scale = (0, F(1))
    while scale * raw < 1:
        padding += 1
        scale *= MU
    whole = B + U * (65 + padding) + EI + U * 12 + I
    pre = B + U * (65 + padding) + EI + U * 12
    source_word = whole + tail
    need(min_product(source_word) >= 1, 'returns: min_product(source_word) >= 1')
    if padding:
        previous = B + U * (64 + padding) + EI + U * 12 + I + tail
        need(min_product(previous) < 1, 'returns: min_product(previous) < 1')
    n = make_source(source_word + str(c % 2))
    xs, xo, xd = full_trace(n)
    m = A(xs[36])
    ys, yo, yd = full_trace(m)
    expected_z = U * (65 + padding) + EO + U * 12 + ZI + Z19 + bridge['Z']
    if extend:
        expected_z += bridge['next_output']
    need(''.join((str(x % 2) for x in xs[:len(source_word)])) == source_word, "returns: ''.join((str(x % 2) for x in xs[:len(source_word)])) == source_word")
    need(''.join((str(y % 2) for y in ys[:len(expected_z)])) == expected_z, "returns: ''.join((str(y % 2) for y in ys[:len(expected_z)])) == expected_z")
    t, s = (len(source_word), len(expected_z))
    need(t - s == 36, 'returns: t - s == 36')
    need(ys[s] + 1 == p3(final_j) / 206 * (xs[t] - c), 'returns: ys[s] + 1 == p3(final_j) / 206 * (xs[t] - c)')
    need(0 < m < n and n % 103 == 6, 'returns: 0 < m < n and n % 103 == 6')
    kx = F((xs[len(pre)] + 1) * 2 ** len(pre), 3 ** xo[len(pre)])
    ky = F((ys[s] + 1) * 2 ** s, 3 ** yo[s])
    need(ky < kx / 10, 'returns: ky < kx / 10')
    entrance_t = len(whole) + len(W19)
    entrance_s = entrance_t - 36
    need(ys[entrance_s] + 1 == F(3 ** 22, 206) * (xs[entrance_t] + 10), 'returns: ys[entrance_s] + 1 == F(3 ** 22, 206) * (xs[entrance_t] + 10)')
    need(v2(ys[entrance_s]) >= 47, 'returns: v2(ys[entrance_s]) >= 47')
    ll, oo, cc = data(source_word[:entrance_t])
    original_q = cc + 10 * 2 ** ll
    need(3 ** oo * n + original_q == 2 ** ll * (xs[ll] + 10), 'returns: 3 ** oo * n + original_q == 2 ** ll * (xs[ll] + 10)')
    need(206 * 2 ** ll * (ys[entrance_s] + 1) == 3 ** 22 * (3 ** oo * n + original_q), 'returns: 206 * 2 ** ll * (ys[entrance_s] + 1) == 3 ** 22 * (3 ** oo * n + original_q)')
    return dict(extend_to_minus17=extend, padding=padding, unpadded_min=str(raw), paid_min=str(min_product(source_word)), n=str(n), m=str(m), input_word=source_word, output_word=expected_z, input_time=t, output_time=s, entrance_input_time=entrance_t, entrance_output_time=entrance_s, entrance_output_v2=v2(ys[entrance_s]), full_D_at_G=xd[len(pre)], full_D_reset_input=xd[t], full_D_reset_output=yd[s], full_D_bridge_start=yd[entrance_s], terminal_J=final_j, terminal_pole=c, original_Q=str(original_q), original_ones=oo, original_price_ratio=str(ky / kx), source_bits=n.bit_length(), input_steps=len(xs) - 1, output_steps=len(ys) - 1, scope='one fixed ordinary convergent pair; parameters choose a different pair')

def unchanged_control():
    n = make_source(WHOLE + W19 + '0111')
    xs, _, _ = full_trace(n)
    m = A(xs[36])
    ys, _, _ = full_trace(m)
    y = ys[len(WHOLE) + len(W19) - 36]
    need(y % 2, 'returns: y % 2')
    return dict(output_even_valuation=v2(y), current_output_depth=v2(y + 1), zero_bridge_guard_holds=False, scope='the earlier mandatory fixture is unchanged')

def symbolic_output_completion(row):
    """Output power-of-two completion preserving every preceding original bit.

    Formula coefficients and the huge exponent are exact finite integers.
    The ordinary n and m they define are deliberately not materialized.
    """
    t, s = (row['entrance_input_time'], row['entrance_output_time'])
    w, z = (row['input_word'][:t], row['output_word'][:s])
    _, _, cb = data(B)
    d = 9 * cb - 3349 * 2 ** 36
    _, ob, cz = data(z)
    h = 206 * 2 ** 36 * cz + d * 3 ** ob
    modulus = 3 ** (ob + 25)
    target = h * pow(206 * 2 ** t, -1, modulus) % modulus
    need(target % 3, 'returns: target % 3')
    exponent, order = log_two(target, ob + 25)
    lower = abs(h).bit_length() + t + 200
    if exponent < lower:
        exponent += (lower - exponent + order - 1) // order * order
    need(exponent >= lower and pow(2, exponent, modulus) == target, 'returns: exponent >= lower and pow(2, exponent, modulus) == target')
    need(pow(2, exponent, 3 ** 22) == 3 ** 22 - 1, 'returns: pow(2, exponent, 3 ** 22) == 3 ** 22 - 1')
    bits = len(row['input_word']) + 1
    binary_mod = 2 ** bits
    new_residue = -h * pow(modulus, -1, binary_mod) % binary_mod
    old_residue = int(row['n']) % binary_mod
    need(new_residue == old_residue, 'returns: new_residue == old_residue')
    need(-h * pow(modulus, -1, 103) % 103 == 6, 'returns: -h * pow(modulus, -1, 103) % 103 == 6')
    need(pow(2, s + exponent, 3 ** ob) == cz % 3 ** ob, 'returns: pow(2, s + exponent, 3 ** ob) == cz % 3 ** ob')
    return dict(input_time=t, output_time=s, output_ones=ob, M=str(exponent), exponent_period=str(order), source_denominator_power=ob + 25, H=str(h), output_carry=str(cz), source_formula='(206*2**(t+M)-H)/3**(B+25)', companion_formula='(2**(s+M)-C_Z)/3**B', output_at_entrance='2**M', full_output_D=0, binary_guard_bits=bits, original_guard=6, paid_finite_input_min=row['paid_min'], scope='new ordinary original pair, not the unchanged fixture or a divergent supplier')

def replenishment():
    """Full-input-depth completion of arbitrary original common U padding."""
    rows = []
    for r in (1, 2, 4, 8, 16, 32, 64):
        word = B + U * r + '11111'
        length, odd, carry = data(word)
        residue103 = (pow(3, odd, 103) * 6 + carry) * pow(2, -length, 103) % 103
        residue9 = carry * pow(2, -length, 9) % 9
        terminal = 341
        need(terminal % 103 == residue103 and terminal % 9 == residue9, 'returns: terminal % 103 == residue103 and terminal % 9 == residue9')
        _, _, dd = full_trace(terminal)
        need(dd[0] <= 27 and terminal % 3, 'returns: dd[0] <= 27 and terminal % 3')
        modulus = 3 ** odd
        target = carry * pow(terminal * 2 ** length, -1, modulus) % modulus
        exponent, order = log_two(target, odd)
        need(exponent % 6 == 0, 'returns: exponent % 6 == 0')
        exponent += next((h * order for h in range(51) if (exponent + h * order) % 51 == 0))
        exponent += lcm(order, 51)
        need(exponent > 3 * length + 30 and exponent % 51 == 0, 'returns: exponent > 3 * length + 30 and exponent % 51 == 0')
        need((terminal * pow(2, length + exponent, modulus) - carry) % modulus == 0, 'returns: (terminal * pow(2, length + exponent, modulus) - carry) % modulus == 0')
        need((terminal * pow(2, length + exponent, 103) - carry) * pow(3, -odd, 103) % 103 == 6, 'returns: (terminal * pow(2, length + exponent, 103) - carry) * pow(3, -odd, 103) % 103 == 6')
        need(min_product(word) >= 1, 'returns: min_product(word) >= 1')
        tail = U * r + '11111'
        depths = [0] * (len(tail) + 1)
        run = 0
        for i in range(len(tail) - 1, -1, -1):
            run = run + 1 if tail[i] == '1' else 0
            depths[i] = max(3 * run, depths[i + 1] - 2)
        need(depths[0] == 12 and depths[11 * r] == 15, 'returns: depths[0] == 12 and depths[11 * r] == 15')
        pu, qu = affine(U)
        need(qu == 17 * (pu - 1), 'returns: qu == 17 * (pu - 1)')
        slope, pole = (F(9, 206), F(3143, 9))
        need(-17 + slope * (F(-17) + 17) == -17, 'returns: -17 + slope * (F(-17) + 17) == -17')
        rows.append(dict(r=r, word=word, terminal=terminal, terminal_D=dd[0], M=str(exponent), length=length, ones=odd, carry=str(carry), source_formula='(a*2**(L+M)-C)/3**O', original_source_guard=6, full_D_at_start=12, full_D_at_end=15, J=2, pole=str(pole), multiplier=str(MU ** r), prefix_min=str(min_product(word))))
    return rows

def paid_head_obstruction():
    """Full ternary divisibility versus payment, with no bounded-u assumption.

    A=U**r is followed by the fixed old entrance and the expanding W19.
    If the following output has 47+h zeros, its input shadow after 47 is
    the positive orbit of 6. The all-parameter proof is on the L4637 card.
    This routine checks the exact constants and finite boundary arithmetic.
    """
    tail_output = EO + U * 12 + ZI + Z19
    length, odd, carry = data(tail_output)
    hh = carry - 17 * 3 ** odd
    need((length, odd) == (317, 220) and hh > 0, 'returns: (length, odd) == (317, 220) and hh > 0')
    tail_input = EI + U * 12 + I + W19
    need((len(B + tail_input), (B + tail_input).count('1')) == (353, 223), "returns: (len(B + tail_input), (B + tail_input).count('1')) == (353, 223)")
    rows = []
    value, a = (6, 0)
    for h in range(1025):
        need(a <= F(h, 2) + 1, 'returns: a <= F(h, 2) + 1')
        if h >= 6:
            need(a == 2 + (h - 5) // 2, 'returns: a == 2 + (h - 5) // 2')
        ceil_u_bits = (2 * (47 + h) + 2) // 3
        rhs_bits = 364 + h + ceil_u_bits
        rmax = 0
        while 3 ** (222 + 7 * (rmax + 1)) < 2 ** rhs_bits:
            rmax += 1
        need(3 ** (245 + 7 * rmax + a) < 2 ** (400 + 11 * rmax + h), 'returns: 3 ** (245 + 7 * rmax + a) < 2 ** (400 + 11 * rmax + h)')
        if h in (0, 1, 2, 3, 6, 16, 47, 64, 128, 256, 512, 1024):
            rows.append(dict(h=h, input_ones_after_reset=a, root=value, relaxed_largest_padding=rmax, source_multiplier_less_than_one=True))
        a += value % 2
        value = step(value)
    need(3 ** 7 > 2 ** 11 and 3 ** 5 < 2 ** 8 and (3 ** 2 > 2 ** 3), 'returns: 3 ** 7 > 2 ** 11 and 3 ** 5 < 2 ** 8 and (3 ** 2 > 2 ** 3)')
    constant_upper = F(187, 168) - F(32, 5)
    coefficient_upper = F(5, 168) - F(1, 5)
    need(constant_upper < 0 and coefficient_upper < 0, 'returns: constant_upper < 0 and coefficient_upper < 0')
    return dict(output_tail=tail_output, H=str(hh), H_positive=True, ternary_exponent='222+7*r', positive_dividend='2**(364+h)*u-H', endpoint_multiplier='3**(245+7*r+a_h)/2**(400+11*r+h)', cofactor_bound='(u+1)**3 <= 2**(2*(47+h))', log_constant_upper=str(constant_upper), log_h_coefficient_upper=str(coefficient_upper), finite_checks=rows, standing='proved for this complete original padded language, not for arbitrary phases')

def reset_cofactor_counterfamily(bridge):
    """A small residual and cleared J do not bound the actual cofactor depth."""
    rows = []
    padding = 96
    pre = B + U * (65 + padding) + EI + U * 12
    initial = pre + I + W19 + bridge['W'] + bridge['next_input']
    zpre = U * (65 + padding) + EO + U * 12 + ZI + Z19
    _, bz, cz = data(zpre)
    _, _, cb = data(B)
    d = 9 * cb - 3349 * 2 ** 36
    for q in (0, 1, 2, 4, 8, 16, 32, 64):
        word = initial + U * q + '11111'
        length, odd, carry = data(word)
        need(min_product(word) >= 1, 'returns: min_product(word) >= 1')
        terminal = 341
        need((pow(3, odd, 103) * 6 + carry) * pow(2, -length, 103) % 103 == 341 % 103, 'returns: (pow(3, odd, 103) * 6 + carry) * pow(2, -length, 103) % 103 == 341 % 103')
        need(carry * pow(2, -length, 9) % 9 == 341 % 9, 'returns: carry * pow(2, -length, 9) % 9 == 341 % 9')
        modulus = 3 ** odd
        target = carry * pow(terminal * 2 ** length, -1, modulus) % modulus
        exponent, order = log_two(target, odd)
        need(exponent % 6 == 0, 'returns: exponent % 6 == 0')
        exponent += next((h * order for h in range(51) if (exponent + h * order) % 51 == 0))
        exponent += lcm(order, 51)
        need(exponent > 3 * length + 30, 'returns: exponent > 3 * length + 30')
        need((terminal * pow(2, length + exponent, modulus) - carry) % modulus == 0, 'returns: (terminal * pow(2, length + exponent, modulus) - carry) % modulus == 0')
        need((terminal * pow(2, length + exponent, 103) - carry) * pow(3, -odd, 103) % 103 == 6, 'returns: (terminal * pow(2, length + exponent, 103) - carry) * pow(3, -odd, 103) % 103 == 6')
        tail = word[len(pre):]
        dep = [0] * (len(tail) + 1)
        run = 0
        for i in range(len(tail) - 1, -1, -1):
            run = run + 1 if tail[i] == '1' else 0
            dep[i] = max(3 * run, dep[i + 1] - 2)
        need(dep[0] == 3, 'returns: dep[0] == 3')
        need(dep[len(I) + len(W19) + 47] == 3, 'returns: dep[len(I) + len(W19) + 47] == 3')
        depth = 16 + 11 * q
        nmod = -carry * pow(3, -odd, 2 ** length) % 2 ** length
        numerator = 3 ** 25 * nmod + d
        need(numerator % 2 ** 37 == 0, 'returns: numerator % 2 ** 37 == 0')
        m_bits = length - 37
        mmod = numerator // 2 ** 37 * pow(103, -1, 2 ** m_bits) % 2 ** m_bits
        need(m_bits == len(zpre) + 47 + depth + 1, 'returns: m_bits == len(zpre) + 47 + depth + 1')
        y_numerator = 3 ** bz * mmod + cz
        need(y_numerator % 2 ** len(zpre) == 0, 'returns: y_numerator % 2 ** len(zpre) == 0')
        ymod = y_numerator // 2 ** len(zpre) % 2 ** (47 + depth + 1)
        need(ymod % 2 ** 47 == 0 and ymod // 2 ** 47 % 2, 'returns: ymod % 2 ** 47 == 0 and ymod // 2 ** 47 % 2')
        u_mod = ymod // 2 ** 47
        need(v2(u_mod + 1) == depth, 'returns: v2(u_mod + 1) == depth')
        rows.append(dict(q=q, input_word=word, terminal=terminal, M=str(exponent), original_guard=6, prefix_min='1', full_input_D_at_G=3, full_input_D_at_reset=3, reset_J=0, reset_C=-7, reset_pole=-200, exact_output_zero_length=47, exact_cofactor_odd_depth=depth, full_output_D_reset_lower=3 * depth, full_output_D_bridge_start_lower=max(0, 3 * depth - 94), scope='ordinary positive input completed to convergence; output depth lower bound only'))
    return rows
