"""Same-original repair of the newly acquired G state's first deep return."""
from .core import require
from fractions import Fraction as F
from .guarded_transport import G, M, U
from .tiles import I, J_z, full_D, iterate_z, lift
from .affine import dep, verify_transition

def native_word(w, z, p, sign):
    for bit in w:
        z = (p * z + sign + 2 - p) / 2 if bit == '1' else (z + 1) / 2
    return z

def main():
    c = F(32, 33 * 3 ** 15)
    for d in (7, 8, 12, 16, 32, 64):
        r = 2 * d
        prefix = U + '1110' + I * r
        word = prefix + '1' * d + '0' + I * 8
        z = lift(word)
        original_y = M[0] * z + M[1]
        require(original_y.denominator == 1 and J_z(int(original_y)) < J_z(z), 'deep_transport: original_y.denominator == 1 and J_z(int(original_y)) < J_z(z)')
        x = iterate_z(z, prefix)
        y = iterate_z(int(original_y), '1111' + I * r)
        require(y == G[0] * x + G[1], 'deep_transport: y == G[0] * x + G[1]')
        u = x // 2 ** d
        require(x == 2 ** d * u and u % 2 == 1 and ((x + 4) % 9 ** (r + 1) == 0), 'deep_transport: x == 2 ** d * u and u % 2 == 1 and ((x + 4) % 9 ** (r + 1) == 0)')
        out = '00101' + '0' * (d - 7)
        xx = iterate_z(x, '1' * d + '0')
        yy = iterate_z(y, out)
        aa = F(34, 3 ** d)
        bb = 1 - F(17, 3 ** d)
        verify_transition(*G, aa, bb, '1' * d + '0', out)
        require(yy == 1 + 17 * u == aa * xx + bb, 'deep_transport: yy == 1 + 17 * u == aa * xx + bb')
        cost = F(dep(out), 9 * y)
        require(cost <= F(17, 175 * u), 'deep_transport: cost <= F(17, 175 * u)')
        require(full_D(z) == 6, 'deep_transport: full_D(z) == 6')
        require(d <= 2 * r + 17, 'deep_transport: d <= 2 * r + 17')
        require(u >= c * F(3, 2) ** d, 'deep_transport: u >= c * F(3, 2) ** d')
        require(F(yy ** 4, xx) >= 17 ** 4 * c ** 3, 'deep_transport: F(yy ** 4, xx) >= 17 ** 4 * c ** 3')
        require(aa * -4 + bb == 1 - F(153, 3 ** d) > 0, 'deep_transport: aa * -4 + bb == 1 - F(153, 3 ** d) > 0')
        val = yy - 1
        hit = None
        for t in range(20000):
            if val == 1:
                hit = t
                break
            val = (3 * val + 1) // 2 if val % 2 else val // 2
        print('DEEP', d, 'original_bits', z.bit_length(), 'input_full_D', 6, 'source_exit_full_D', full_D(yy), 'source_to_one', hit, 'u_bits', u.bit_length(), 'exit_slope', str(aa), 'pole_image', str(aa * -4 + bb), flush=True)
    print('The exact deep source word, original-pd cost bound, and positive-pole obstruction pass.')
    for k in (4, 6, 8, 10, 12):
        modulus = 2 ** (k + 1)
        d = next((d for d in range(7, 2 ** k + 7) if (pow(3, d, modulus) - 153) % modulus == 2 ** k))
        r = 2 * d
        ell = k + 8
        prefix = U + '1110' + I * r
        head = prefix + '1' * d + '0' + I * ell
        z = lift(head + '0' * (2 * len(head)))
        original_y = int(M[0] * z + M[1])
        x = iterate_z(z, prefix)
        u = x // 2 ** d
        xx = iterate_z(x, '1' * d + '0')
        yy = iterate_z(original_y, '1111' + I * r + '00101' + '0' * (d - 7))
        require(yy == 17 * u + 1, 'deep_transport: yy == 17 * u + 1')
        require(yy & -yy == 2 ** k, 'deep_transport: yy & -yy == 2 ** k')
        require(full_D(z) == 6 and full_D(xx) == 6, 'deep_transport: full_D(z) == 6 and full_D(xx) == 6')
        dy = full_D(yy)
        require(dy >= 3 * k, 'deep_transport: dy >= 3 * k')
        print('DEPTH_SPIKE', 'k', k, 'd', d, 'r', r, 'bits', z.bit_length(), 'input_D_original_and_exit', 6, 'output_current_depth', k, 'output_full_D', dy, flush=True)
    for p, s in ((3, 1), (3, -1), (5, 1)):
        vals = []
        for z in map(F, (0, 1)):
            lhs = G[0] * native_word(U + '1110', z, p, s) + G[1]
            rhs = native_word('1111', M[0] * z + M[1], p, s)
            vals.append(lhs - rhs)
        require((vals == [0, 0]) == (p == 3 and s == 1), 'deep_transport: (vals == [0, 0]) == (p == 3 and s == 1)')
        print('NEW_ACQUISITION_NATIVE_RESIDUAL', p, s, 'constant', str(vals[0]), 'linear', str(vals[1] - vals[0]))
    a = F(73, 81)
    b = F(-32, 81)
    vals = []
    for z in map(F, (0, 1)):
        vals.append(a * native_word(I, z, 5, 1) + b - native_word(I, a * z + b, 5, 1))
    require(vals == [F(26, 27), F(26, 27)], 'deep_transport: vals == [F(26, 27), F(26, 27)]')
    print('CORRECT_NATIVE_FIVE_I_COMMUTATOR_Z_EQUALS_X_PLUS_ONE', str(vals[0]))
    for p, s, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for initial in starts:
            x = initial
            seen = set()
            while x not in seen:
                seen.add(x)
                x = (p * x + s) // 2 if x % 2 else x // 2
            require(x == initial, 'deep_transport: x == initial')
            print('NATIVE_CYCLE', p, s, initial, len(seen))
    print('ALL DEEP AND NATIVE CONTROL CHECKS PASS. No all-H2 supplier is asserted.')
if __name__ == '__main__':
    main()
