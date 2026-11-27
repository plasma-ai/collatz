"""Complete endpoint classes for the guarded mechanical block family."""

from fractions import Fraction

from .native import native_path, require


def census(a, limit):
    m, k, modulus = 2, 2, a*a
    r = 2+a
    rho = r*pow(4, -1, modulus) % modulus or modulus
    threshold = max(Fraction(1, a-2), Fraction(r, a*a-4))
    states = [(rho, r, '11', threshold.numerator, threshold.denominator)]
    rows = []
    previous = 0
    lengths = []
    expected_count = 1
    for q in range(limit+1):
        if q:
            length = (a**q).bit_length()-1
            e = length-previous
            previous = length
            lengths.append(e)
            expected_count *= e
            new_modulus = modulus*a
            new_m = m+e
            inverse = pow(2, -new_m, new_modulus)
            following = []
            for yy, rr, word, tn, td in states:
                for j in range(e):
                    bits = '0'*j+'1'+'0'*(e-j-1)
                    rn, kn, sn = rr, k, m
                    nt, dt = tn, td
                    for bit in bits:
                        b = int(bit)
                        rn = 2*rn + b*a**kn
                        kn += b
                        sn += 1
                        denominator = a**kn-2**sn
                        require(denominator > 0, 'pure suffix guard', a, q, bits)
                        if rn*dt > nt*denominator:
                            nt, dt = rn, denominator
                    yn = rn*inverse % new_modulus or new_modulus
                    require(yn % modulus == yy % modulus, 'block lift')
                    following.append((yn, rn, word+bits, nt, dt))
            states = following
            m, k, modulus = new_m, k+1, new_modulus
        require(len(states) == expected_count, 'full product count')
        require(len({state[0] for state in states}) == len(states), 'distinct classes')
        require(len({state[1] for state in states}) == len(states), 'distinct corrections')
        yp, _, wp, _, _ = min(states, key=lambda state: state[0])
        minus_candidates = []
        for yy, _, word, tn, td in states:
            ym = (-yy) % modulus or modulus
            lower = tn//td+1
            if ym < lower:
                ym += modulus*((lower-ym+modulus-1)//modulus)
            minus_candidates.append((ym, word))
        ym, wm = min(minus_candidates)
        for sign, endpoint, inverse_word in ((1, yp, wp), (-1, ym, wm)):
            forward_word = tuple(map(int, reversed(inverse_word)))
            path = list(reversed(native_path(forward_word, endpoint, a, sign)))
            require(max(path[1:]) < endpoint, 'literal minimizing native path')
            offset = 2
            for e in lengths:
                x, z = path[offset], path[offset+e]
                bits = inverse_word[offset:offset+e]
                d = 2**(e-1-bits.index('1'))
                require(2**e*x-sign*d == a*z, 'block affine map')
                if sign == 1:
                    require(z == (2**e*x)//a and 2**e*x % a == d, 'floor guard')
                else:
                    require(z == (2**e*x+a-1)//a and (-2**e*x) % a == d,
                            'ceiling guard')
                offset += e
        if a == 3:
            require(expected_count == 2**(previous-q), 'binary mechanical count')
        rows.append({'q': q, 'm': m, 'variants': len(states),
                     'minimum_plus_endpoint': yp,
                     'minimum_minus_literal_endpoint': ym})
    return rows
