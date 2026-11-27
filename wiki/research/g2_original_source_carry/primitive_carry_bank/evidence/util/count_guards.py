"""Exact checks for the attack on count-domination and source acquisition.

Formal tapes are explicitly distinguished from positive ordinary orbits.
Finite positive lifts never witness an infinite positive path.
"""
from .core import require
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random

def dep(w):
    ans = 0
    for t, b in enumerate(w):
        ans = 3 * ans if b == '1' else ans + 2 ** t
    return ans

def step(z):
    return 3 * z / 2 if z.numerator % 2 == 0 else (z + 1) / 2

def literal(z, w):
    for b in w:
        require((z % 2 == 0) == (b == '1'), "(z % 2 == 0) == (b == '1')")
        z = 3 * z // 2 if b == '1' else (z + 1) // 2
    return z

def J(z):
    d = (z & -z).bit_length() - 1
    return z ** 9 // 2 ** (8 * d)

def parity(z, L):
    out = ''
    for _ in range(L):
        b = '1' if z.numerator % 2 == 0 else '0'
        out += b
        z = step(z)
    return (out, z)

def shadow(z, cap=600):
    seen = {}
    states = []
    w = ''
    while z not in seen and len(w) < cap:
        seen[z] = len(w)
        states.append(z)
        b = '1' if z.numerator % 2 == 0 else '0'
        w += b
        z = step(z)
    if z not in seen:
        return None
    k = seen[z]
    return (w[:k], w[k:], states[k:])

def residue_failure():
    w = '110' * 8
    mod = 2 ** len(w)
    n = -dep(w) * pow(3 ** w.count('1'), -1, mod) % mod
    if n < 16384:
        n += mod
    residue = n % 4096
    a, b = (residue, residue + 4096)
    require(a > 1 and J(a) < J(n) and (J(b) < J(n)), 'a > 1 and J(a) < J(n) and (J(b) < J(n))')
    prefix = w[:12]
    x = literal(n, prefix)
    y0, y1 = (literal(a, prefix), literal(b, prefix))
    E0, E1 = (4096 * (x - y0), 4096 * (x - y1))
    require(E0 % 4096 == E1 % 4096 == 0 and y0 % 2 != y1 % 2, 'E0 % 4096 == E1 % 4096 == 0 and y0 % 2 != y1 % 2')
    print('RAW_RESIDUE_COLLISION', dict(input_z=n, sources_z=[a, b], input_clock=12, odd_count=prefix.count('1'), input_z_at_cut=x, source_z_at_cut=[y0, y1], E_mod_4096=[E0 % 4096, E1 % 4096], source_next_bits=[int(y0 % 2 == 0), int(y1 % 2 == 0)]))
    k = 12
    x0 = 20001
    c0 = 2
    c1 = c0 + 2 ** k
    require(x0 % 2 and (x0 - c0) % 2 and (x0 - c1) % 2, 'x0 % 2 and (x0 - c0) % 2 and (x0 - c1) % 2')
    require(c0 % 2 ** k == c1 % 2 ** k, 'c0 % 2 ** k == c1 % 2 ** k')
    require(c0 // 2 % 2 ** k != c1 // 2 % 2 ** k, 'c0 // 2 % 2 ** k != c1 // 2 % 2 ** k')
    print('NORMALIZED_CARRY_COLLISION', dict(k=k, carries=[c0, c1], next=[c0 // 2, c1 // 2]))

def envelope(word):
    depth = [0] * (len(word) + 1)
    D = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depth[t] = depth[t + 1] + 1 if word[t] == '1' else 0
        D[t] = max(3 * depth[t], D[t + 1] - 2)
    return (depth, D)

def formal_spikes():
    M = 12
    x = ''
    y = ''
    cuts = []
    starts = []
    sizes = []
    for _ in range(22):
        starts.append(len(x))
        sizes.append(M)
        x += ('1' * M + '0') * 11 + '1' * M + '0' * (2 * M - 11)
        y += '1' * (12 * M) + '0' * (2 * M)
        cuts.append(starts[-1] + 12 * M + 11)
        M = 4 * M // 3
    require(len(x) == len(y), 'len(x) == len(y)')
    delta = 0
    delta_max = 0
    for i, o in zip(x, y):
        delta += int(o) - int(i)
        require(0 <= delta <= 11, '0 <= delta <= 11')
        delta_max = max(delta_max, delta)
    dx, Dx = envelope(x)
    dy, Dy = envelope(y)
    for j, t in enumerate(cuts[:-1]):
        require(Dx[t] <= 22, 'Dx[t] <= 22')
        require(Dy[t] >= 36 * sizes[j + 1] - 4 * sizes[j] + 22, 'Dy[t] >= 36 * sizes[j + 1] - 4 * sizes[j] + 22')
    print('FORMAL_DISCREPANCY', dict(blocks=len(sizes), letters=len(x), max_mu=delta_max, input_full_D_at_cuts=[Dx[t] for t in cuts[:8]], output_full_D_at_same_cuts=[Dy[t] for t in cuts[:8]], ordinary_infinite_realization=False))
    rng = random.Random(4932)
    trials = 0
    for _ in range(200):
        zeros = sorted(rng.sample(range(10, 290), 40))
        pert = []
        for i, q in enumerate(zeros):
            low = max(0, q - 4, pert[-1] + 1 if pert else 0)
            high = min(q + 4, zeros[i + 1] - 1 if i + 1 < len(zeros) else 299)
            if low > high:
                break
            pert.append(rng.randint(low, high))
        if len(pert) != len(zeros):
            continue
        n = 320
        u = ['1'] * n
        v = ['1'] * n
        for q in zeros:
            u[q] = '0'
        for q in pert:
            v[q] = '0'
        for q in range(300, n):
            u[q] = v[q] = '0'
        du, Eu = envelope(''.join(u))
        dv, Ev = envelope(''.join(v))
        for t in range(n - 4):
            require(dv[t] <= du[t + 4] + 8, 'dv[t] <= du[t + 4] + 8')
            require(Ev[t] <= Eu[t + 4] + 24, 'Ev[t] <= Eu[t + 4] + 24')
        trials += 1
    print('ZERO_DISPLACEMENT_LEMMA', dict(trials=trials, displacement=4, full_D_additive_bound=24))

def acquisition_and_shadows():
    H = (F(13, 18), F(-10, 9))
    u = '1101110' * 4
    mod = 2 ** len(u)
    r = -dep(u) * pow(3 ** u.count('1'), -1, mod) % mod
    vals = [(r + j * mod, H[0] * (r + j * mod) + H[1]) for j in range(9)]
    good = [j for j, (_, h) in enumerate(vals) if h.denominator == 1]
    require(len(good) == 1, 'len(good) == 1')
    print('ORIGINAL_GUARD', dict(graph=list(map(str, H)), guard='z = 14 mod 18', same_binary_prefix=u, integral_lifts_among_9=good, bad_source_z=str(vals[(good[0] + 1) % 9][1])))
    hits = []
    for k in range(1, 8):
        for bits in product(range(2), repeat=k):
            w = ''.join((('110', '101')[i] for i in bits))
            z = -F(dep(w), 3 ** w.count('1') - 2 ** len(w))
            sh = shadow(z / 2)
            if sh is None:
                continue
            pre, per, cycle = sh
            if 3 * per.count('1') < 2 * len(per):
                hits.append(dict(code=''.join(map(str, bits)), input_pole_z=str(z), half_source_pole_z=str(z / 2), source_prefix=pre, source_period=per, cycle_z=list(map(str, cycle))))
                if len(hits) >= 3:
                    break
        if len(hits) >= 3:
            break
    print('HALF_SOURCE_LOW_COUNT_SHADOWS', hits)
    require(hits, 'hits')

def controls():

    def T(n, a, c):
        return (a * n + c) // 2 if n % 2 else n // 2
    for a, c, origins in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for origin in origins:
            n = origin
            seen = {}
            vals = []
            w = ''
            while n not in seen:
                seen[n] = len(vals)
                vals.append(n)
                w += str(n % 2)
                n = T(n, a, c)
                require(len(vals) < 100, 'len(vals) < 100')
            j = seen[n]
            period = w[j:]
            gain = F(a ** period.count('1'), 2 ** len(period))
            require(T(vals[-1], a, c) == vals[j], 'T(vals[-1], a, c) == vals[j]')
            print('NATIVE_CONTROL', dict(a=a, c=c, origin=origin, period=period, gain=str(gain), cycle=vals[j:]))

def positive_shadow_lifts():

    def complete_D(z):
        limit = 15 * z.bit_length() + 1
        ans = 0
        for t in range(limit):
            ans = max(ans, 3 * ((z & -z).bit_length() - 1) - 2 * t)
            z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
        return ans
    for k in (1, 2, 4, 8, 16, 32, 64):
        head = '110101' * k + '1'
        w = head + '0' * (4 * len(head))
        mod = 2 ** len(w)
        z = -dep(w) * pow(3 ** w.count('1'), -1, mod) % mod
        while z < 2 or (z - 1) % 3:
            z += mod
        require(z % 8 == 4 and J(z // 2) * 2 == J(z), 'z % 8 == 4 and J(z // 2) * 2 == J(z)')
        literal(z, head)
        out, end = parity(F(z // 2), 6 * k)
        sh, _ = parity(-F(42, 17), 6 * k)
        require(out == sh and end > 0, 'out == sh and end > 0')
        D = complete_D(z)
        require(D == 6, 'D == 6')
        mu = out.count('1') - 4 * k
        print('POSITIVE_HALF_SHADOW', dict(repetitions=k, original_z_bits=z.bit_length(), original_full_D=D, original_J_ratio='1/2', input_clock=6 * k, source_clock=6 * k, odd_defect=mu, one_fixed_original_per_row=True))

def zero_return_identity():
    for n, m in ((27, 13), (31, 15), (91, 45), (181, 90)):

        def returns(x):
            z = x + 1
            t = 0
            ans = []
            while len(ans) < 80:
                bit = z % 2 == 0
                z = 3 * z // 2 if bit else (z + 1) // 2
                t += 1
                if not bit:
                    ans.append((t, z))
                require(t < 10000, 't < 10000')
            return ans
        xs, ys = (returns(n), returns(m))
        a0 = F(m + 1, n + 1)
        for j in range(len(xs) - 1):
            tx, X = xs[j]
            ty, Y = ys[j]
            nx, NX = xs[j + 1]
            ny, NY = ys[j + 1]
            e = ty - tx
            en = ny - nx
            d = nx - tx - 1
            dd = ny - ty - 1
            a = a0 * F(3, 2) ** e
            b = Y - a * X
            an = a * F(3, 2) ** (en - e)
            bn = F(3 ** dd, 2 ** (dd + 1)) * b + (1 - an) / 2
            require(dd - d == en - e, 'dd - d == en - e')
            require(NY == an * NX + bn, 'NY == an * NX + bn')
            require(an == a0 * F(3, 2) ** en, 'an == a0 * F(3, 2) ** en')
        print('ZERO_RETURN_COCYCLE', dict(input=n, source=m, returns=len(xs), paid=J(m + 1) < J(n + 1)))
    for v in (1, 2, 3):
        w = '1' * (v + 1) + '0'
        z = -F(dep(w), 3 ** (v + 1) - 2 ** (v + 2))
        require(z < 0 and parity(z, len(w))[0] == w, 'z < 0 and parity(z, len(w))[0] == w')
        print('INSERTION_ACQUISITION_CONTROL', dict(input_native=1, extra_odds_per_zero=v, resulting_source_z=str(z), source_positive=False, exact_full_D_charge_bound=3 * v))
    nw, _ = parity(F(241), 80)
    mw, _ = parity(F(16), 80)
    require(nw[:8] == '00001111' and mw[:8] == '11110000', "nw[:8] == '00001111' and mw[:8] == '11110000'")
    require(all((mw[:t].count('1') >= nw[:t].count('1') for t in range(81))), "all((mw[:t].count('1') >= nw[:t].count('1') for t in range(81)))")
    require(J(16) < J(241), 'J(16) < J(241)')
    require(nw[4:9] == '11110' and mw[4:9] == '00001', "nw[4:9] == '11110' and mw[4:9] == '00001'")
    print('LOCAL_COUNT_PRICE_COUNTEREXAMPLE', dict(input=240, source=15, global_mu_lower_bound=0, input_unit_gap_window=nw[4:9], source_same_window=mw[4:9], source_initial_credit=4))

def new_block_acquisition():
    us = ('11110111000', '11110110100')
    vs = ('11101110001', '11011101010')
    a, b = (F(1, 32), -F(47, 2))
    P, Q = (2187, 2048)
    residues = []
    for u, v in zip(us, vs):
        require(a * dep(u) + (Q - P) * b == dep(v), 'a * dep(u) + (Q - P) * b == dep(v)')
        r = -dep(u) * pow(P, -1, Q) % Q
        residues.append(r)
        require(r % 32 == 16, 'r % 32 == 16')
    print('BLOCK_2187_ACQUISITION', dict(slope=str(a), offset=str(b), input_residues_z=residues, outputs=vs, positive_threshold_z=752))
    for r in residues:
        if r > 752:
            continue
        z = r
        steps = 0
        while z != 2 and steps < 10000:
            z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
            steps += 1
        require(z == 2, 'z == 2')
        print('BLOCK_2187_SMALL_EXCEPTION_CONVERGES', dict(original_native=r - 1, steps_to_one=steps))
    rng = random.Random(2187)
    for first in (0, 1):
        for trial in range(50):
            code = [first] + [rng.randrange(2) for _ in range(16)]
            guarded = ''.join((us[i] for i in code))
            u = ''.join((us[i] for i in code[:-1]))
            v = ''.join((vs[i] for i in code[:-1]))
            mod = 2 ** len(guarded)
            z = -dep(guarded) * pow(3 ** guarded.count('1'), -1, mod) % mod
            while z <= 752 or (z - 1) % 3:
                z += mod
            y = a * z + b
            require(y.denominator == 1 and y > 1, 'y.denominator == 1 and y > 1')
            y = int(y)
            require(J(y) * 2 ** 29 < J(z), 'J(y) * 2 ** 29 < J(z)')
            require(literal(y, v) == a * literal(z, u) + b, 'literal(y, v) == a * literal(z, u) + b')
    print('BLOCK_2187_EXACT_POSITIVE_TESTS', dict(originals=100, blocks=16, price_ratio_upper_bound='2^-29', full_output_depth_bound=4, infinite_supplier_only_if_original_has_whole_input_language=True))

    def native_carry(word, mult):
        e = 0
        for j, bit in enumerate(word):
            if bit == '1':
                e = mult * e + 2 ** j
        return e
    for mult, c in ((3, 1), (3, -1), (5, 1)):
        residuals = [c * native_carry(u, mult) - 783 * (2048 - mult ** 7) - 32 * c * native_carry(v, mult) for u, v in zip(us, vs)]
        require((residuals == [0, 0]) == ((mult, c) == (3, 1)), '(residuals == [0, 0]) == ((mult, c) == (3, 1))')
        print('BLOCK_2187_NATIVE_IDENTITY_CONTROL', dict(multiplier=mult, constant=c, residuals_after_clearing_32=residuals))

def main():
    residue_failure()
    formal_spikes()
    acquisition_and_shadows()
    controls()
    positive_shadow_lifts()
    zero_return_identity()
    new_block_acquisition()
    print('ALL EXACT CHECKS PASS; no infinite positive supplier is asserted.')
