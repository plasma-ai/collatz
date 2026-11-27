"""Exact certificates and ordinary finite witnesses for pole excursions.

Run from the repository root with uv run --no-sync python -O <this path>.
Integer/Fraction arithmetic only; no external inputs. The full default run
checks all 1024 cover residues, all 2231 core states, seven closed families,
six sharp gap optimizers, and one padded ordinary pair. Finite witnesses do
not certify an infinite ordinary realization, occurrence, or L528.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
P = (F(17, 32), F(-15, 32))
B2 = (F(17, 32), F(-75, 32))
B3 = (F(17, 32), F(-55, 32))
ESCAPES = {0: ('0000011001', '1100010000'), -4: ('00101101', '10101100')}
PAD_U = '1' * 12 + '111110100000000011'
PAD_Z = '1' * 12 + '000111111100010000'
EDGES = (
    (P, P, '111110100000000011', '000111111100010000'),
    (P, P, '111110000000000011', '010000111101010000'),
    (B2, P, '11011101100', '01111010101'),
    (B3, P, '11101101100', '11101010101'),
    (P, B2, '1111101000000001110111', '0001111111110011000100'),
    (P, B3, '11111000000000011111110', '01000011111100101011001'),
    (B2, B2, '110', '110'),
    (B2, B3, '110', '011'),
    (B3, B2, '1110', '1110'),
    (B3, B3, '1110', '1011'),
    (P, P, '1', '1'),
)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def step(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2


def word(x, length):
    bits = []
    for _ in range(length):
        bits.append(str(x & 1))
        x = step(x)
    return ''.join(bits)


def data(bits):
    need(set(bits) <= {'0', '1'}, 'binary word domain')
    carry = 0
    for i, bit in enumerate(bits):
        if bit == '1':
            carry = 3 * carry + (1 << i)
    return len(bits), bits.count('1'), carry


def residue(bits):
    length, count, carry = data(bits)
    return -carry * pow(3**count, -1, 1 << length) % (1 << length)


def transition(state, e, f, q=3, c=1):
    a, b = state
    an = a * F(q) ** (f - e)
    return an, (F(q)**f * b + c * f - c * an * e) / 2


def carry_path(state, u, z):
    need(len(u) == len(z), 'equal path lengths')
    d, b = state
    for ee, ff in zip(u, z):
        e, f = int(ee), int(ff)
        need(e == b % 2, 'carry input parity')
        k = max(-d, 0)
        dn = d + f - e
        kn = max(-dn, 0)
        exponent = f + kn - k
        need(exponent >= 0, 'integral ternary coefficient')
        numerator = 3**exponent * b + 32 * f * 3**kn - 17 * e * 3**max(dn, 0)
        need(numerator % 2 == 0, 'carry step division')
        d, b = dn, numerator // 2
    return d, b


def depth(x):
    need(x > 0, 'ordinary positive value')
    z = x + 1
    return (z & -z).bit_length() - 1


def envelope(bits):
    run = maximum = 0
    for i in range(len(bits) - 1, -1, -1):
        run = run + 1 if bits[i] == '1' else 0
        maximum = max(maximum, 3 * run - 2 * i)
    return maximum


def minimum_multiplier(bits):
    multiplier = minimum = F(1)
    for bit in bits:
        multiplier *= F(3 if bit == '1' else 1, 2)
        minimum = min(minimum, multiplier)
    return minimum


def literal_pair(n, m, u, z, *, paid=False):
    need(n > 0 and m > 0 and len(u) == len(z), 'ordinary paired domain')
    x, y = n, m
    for e, f in zip(u, z):
        need(x % 2 == int(e) and y % 2 == int(f), 'literal parity pair')
        x, y = step(x), step(y)
        if paid:
            need(x >= n, 'original source prefix payment')
    return x, y


def guarded_fixture(phi, psi, u, z):
    target = int(-32 * psi[1]) * pow(17, -1, 32) % 32
    full = u + word(target, 5)
    n = residue(full) + (1 << len(full)) * 37
    m = phi[0] * n + phi[1]
    need(m.denominator == 1 and 0 < m < n, 'guarded ordinary source')
    x, y = literal_pair(n, int(m), u, z)
    need(y == psi[0] * x + psi[1], 'guarded ordinary endpoint')


def check_edges():
    states = set()
    for index, (phi, psi, u, z) in enumerate(EDGES):
        length, ox, cx = data(u)
        _, oy, cy = data(z)
        need(psi[0] == phi[0] * F(3)**(oy - ox), 'edge slope equation')
        need((1 << length) * psi[1] == 3**oy * phi[1] + cy - psi[0] * cx,
             'edge carry equation')
        state = phi
        states.add(state)
        for e, f in zip(u, z):
            state = transition(state, int(e), int(f))
            states.add(state)
        need(state == psi, 'edge full coefficient path')
        guarded_fixture(phi, psi, u, z)
        if index < 6:
            for q, c in ((3, -1), (5, 1)):
                state = phi
                for e, f in zip(u, z):
                    state = transition(state, int(e), int(f), q, c)
                need(state != psi, 'fixed-map cousin edge failure')
    slopes = [a for a, _ in states]
    gaps = [abs(b + 1 - a) for a, b in states if b + 1 - a]
    need(len(states) == 61, '61 coefficient states')
    need((min(slopes), max(slopes)) == (F(17, 2592), F(1377, 32)), 'slope bounds')
    need((min(gaps), max(gaps)) == (F(17, 96), F(351, 8)), 'nonzero gap bounds')
    need(max(slopes) == 3**8 * min(slopes), 'eight input zeros bound')
    need(F(3, 2)**14 * min(gaps) > max(gaps), 'fourteen nonzero common steps bound')
    print('Guarded returns: eleven edges and 61 states checked.')


def check_certificates():
    need(5**40 < 2**55 * 3**24, 'binomial compression')
    need(3**24 < 2**39, 'endpoint compression')
    need(2 * 63**40 > 64**40, 'reciprocal shell sum')
    need(8 * 27**13 < 32**13, 'ordinary finite depth cutoff')
    need(F(285, 17) / (1536**40 + 1) < F(1, 6), 'endpoint charge threshold')
    print('Integer certificates for reciprocal rigidity and ordinary cutoff checked.')


def slope_separation(slopes):
    sigma = F(1)
    for a in slopes:
        for b in slopes:
            need(a * 3**20 > 3*b and a * F(1, 3**20) < b/3, 'power bracket')
            for k in range(-20, 21):
                c = a * F(3)**k
                if b != c:
                    sigma = min(sigma, abs(b - c) / max(b, c))
    return sigma


def check_reset_charges():
    rows = json.loads((HERE / 'assets/isolated_resets.json').read_text())
    need(len(rows) == 11, 'isolated reset fixture coverage')
    slopes = {F(17, 32)} | {F(w['target_pole_slope']) for w in rows}
    sigma = slope_separation(slopes)
    need(sigma == F(1, 18), 'fixture bank separation')
    need(slope_separation({F(17, 32)}) == F(2, 3), 'three-state bank separation')
    phases = {'P': P, 'B2': B2, 'B3': B3}
    for row in rows:
        x, y = row['n'], row['m']
        a, b = phases[row['phase']]
        ap = F(row['target_pole_slope'])
        bp = ap - 1
        need(y == a*x+b, 'reset initial relation')
        u0, v0 = 4*x+1, 4*y+1
        product, contrast, delta = F(1), F(0), 0
        for ee, ff in zip(row['input_word'], row['output_word']):
            e, f = int(ee), int(ff)
            need(x % 2 == e and y % 2 == f, 'reset literal history')
            u, v = 4*x+1, 4*y+1
            factor = F((v+1)*u, (u+1)*v)
            product *= factor
            contrast += abs(F(1, u) - F(1, v))
            need((factor >= 1) == (y <= x), 'signed bank increment')
            xn, yn = step(x), step(y)
            need(4*xn+1 == F(3**e, 2)*(u+1), 'input positive bank identity')
            need(4*yn+1 == F(3**f, 2)*(v+1), 'output positive bank identity')
            x, y, delta = xn, yn, delta+f-e
        need(y == ap*x+bp, 'reset final relation')
        u, v = 4*x+1, 4*y+1
        need(F(v, u) == F(3)**delta * F(v0, u0) * product, 'complete bank product')
        c, cp = 4*b+1-a, 4*bp+1-ap
        charge = abs(c)/min(a*u0, v0) + abs(cp)/min(ap*u, v) + contrast
        gap = abs(ap - a*F(3)**delta)/max(ap, a*F(3)**delta)
        need(0 < sigma <= gap <= charge, 'nonidentity reset rational charge')
    print('Eleven ordinary isolated reset charges checked.')


def check_cover():
    rows = json.loads((HERE / 'assets/carry_cover.json').read_text())
    need([w['residue'] for w in rows] == list(range(1024)), 'complete unique residue cover')
    cover = {}
    for row in rows:
        b, u, z = row['residue'], row['input'], row['output']
        length, ox, cx = data(u)
        lz, oz, cz = data(z)
        c = 32*cz - 17*cx
        need(length == lz == 10 and ox == oz <= 6, 'balanced contracting cover word')
        need(row['O'] == ox and row['C'] == c, 'cover coefficients recomputed')
        numerator = 3**ox * b + c
        need(numerator % 1024 == 0, 'cover endpoint integral')
        bn = numerator // 1024
        for lift in (0, -3, 7):
            need(carry_path((0, b+1024*lift), u, z) == (0, bn+3**ox*lift),
                 'cover coefficient lift')
        guarded_fixture((F(17, 32), F(b, 32)), (F(17, 32), F(bn, 32)), u, z)
        cover[b] = row
    need(max(abs(w['C']) for w in rows) == 328631, 'cover intercept bound')
    need(729*1115+328631 < 1024*1115, 'strict contraction outside core')
    maximum = 0
    for initial in range(-1115, 1116):
        b, seen, count = initial, set(), 0
        while b not in ESCAPES:
            need(b not in seen, 'core has no nonescaping cycle')
            seen.add(b)
            b, _ = policy(b, cover)
            need(abs(b) <= 1115, 'invariant integer core')
            count += 1
        maximum = max(maximum, count)
    need(maximum == 11, 'full core hitting bound')
    for b, (u, z) in ESCAPES.items():
        need(carry_path((0, b), u, z) == (0, -15), 'core escape identity')
        guarded_fixture((F(17, 32), F(b, 32)), P, u, z)
    print('Carry return: all 1024 residues, 2231 core states and two escapes checked.')
    return cover


def policy(b, cover):
    row = cover[b % 1024]
    numerator = 3**row['O'] * b + row['C']
    need(numerator % 1024 == 0, 'policy division')
    return numerator // 1024, row


def closed_loop(r, cover):
    need(r >= 2, 'closed-family parameter')
    d, b = 2*r-1, 65*3**(2*r-1)-32
    u, z = '1'+'111100'*r, '0'+'1'*(6*r)
    need(carry_path((0, -15), u, z) == (d, b), 'rational-center prefix formula')
    tail = []
    while d:
        need(b % 3 != 0, 'nonzero ternary unit in normalization')
        e = b % 2
        d, b = carry_path((d, b), str(e), '0')
        tail.append(str(e))
    need(sum(map(int, tail)) == 2*r-1, 'normalization odd count')
    u += ''.join(tail)
    z += '0'*len(tail)
    while b not in ESCAPES:
        old = b
        b, row = policy(b, cover)
        need(abs(old) <= 1115 or abs(b) < abs(old), 'outside-core strict descent')
        u += row['input']
        z += row['output']
    eu, ez = ESCAPES[b]
    u, z = u+eu, z+ez
    need(carry_path((0, -15), u, z) == (0, -15), 'complete closed return')
    length, ox, cx = data(u)
    _, oz, cz = data(z)
    need(ox == oz and 32*cz-17*cx == 15*(3**ox-2**length), 'independent whole-word identity')
    need(envelope(u+'111110') == 15, 'finite guarded input envelope')
    need(z.endswith('0') and envelope(z) == 18*r-2, 'exact complete output envelope')
    ramp, paid = 0, minimum_multiplier(u)
    while paid < 1:
        ramp, paid = ramp+1, paid*F(3, 2)
    cone = max(ramp, (18*r-17+4)//5)
    need(envelope('1'*cone+z) <= 3*(cone+5), 'complete macro envelope payment')
    return {'r': r, 'input': u, 'output': z, 'ramp': ramp, 'cone': cone}


def paired_envelopes(n, m, end):
    """Exact envelopes on [0,end], using the ordinary growth cutoff."""
    bits = max((n+1).bit_length(), (m+1).bit_length())
    horizon = end + 13*(bits+end)
    x, y, dx, dy, values = n, m, [], [], []
    for t in range(horizon+1):
        dx.append(depth(x))
        dy.append(depth(y))
        if t <= end:
            values.append((x, y))
        x, y = step(x), step(y)
    ex, ey, answer = 0, 0, [None]*(end+1)
    for t in range(horizon, -1, -1):
        ex, ey = max(3*dx[t], ex-2), max(3*dy[t], ey-2)
        if t <= end:
            answer[t] = (ex, ey, dx[t], dy[t])
    return answer, values


def check_ordinary_families(cover):
    rows = json.loads((HERE / 'assets/ordinary_pairs.json').read_text())
    need([w['r'] for w in rows] == [2, 6, 13, 54, 100, 270, 430], 'ordinary parameter coverage')
    expected_counts = [62, 43, 84, 283, 554, 1429, 2217]
    loops, fixtures = {}, {}
    for row, count in zip(rows, expected_counts):
        r = row['r']
        loop = closed_loop(r, cover)
        loops[r] = loop
        ramp = loop['ramp']
        u, z = '1'*ramp+loop['input'], '1'*ramp+loop['output']
        n, m = int(row['source']), int(row['companion'])
        seed = u+'111110'
        need(n == residue(seed)+(1 << len(seed))*37, 'ordinary witness exact seed')
        need(32*m == 17*n-15 and 0 < m < n, 'same original smaller companion')
        need(row['anchor_time'] == ramp and row['return_length'] == len(loop['input']),
             'ordinary witness anchor and return')
        x, y = literal_pair(n, m, u, z, paid=True)
        need(32*(y+1) == 17*(x+1), 'actual closed pole endpoint')
        profiles, values = paired_envelopes(n, m, len(u))
        need(profiles[ramp][0] == 15 and profiles[ramp][2] == 5, 'global shallow input pd')
        need(profiles[ramp+1][3] == 6*r, 'exact bad output depth')
        candidates = [(ey, t, dx) for t, (ex, ey, dx, _) in enumerate(profiles)
                      if ramp <= t and dx <= 5 and ex == 3*dx]
        best = min(candidates)
        need(len(candidates) == count, 'finite selective anchor census')
        need(best == (0, ramp+6*r+1, 4), 'successful shifted anchor first test')
        fixtures[r] = (loop, values[ramp])
        print(f'Ordinary r={r}: input envelope 15; output depth {6*r}; selected envelope 0.')
    return loops, fixtures


def check_gap_ratios(fixtures):
    for r in (2, 6, 54, 100, 270, 430):
        _, (n, m) = fixtures[r]
        g, h = 17*n+49, r//2
        u, v = F(729, 64)**h, F(9)**h
        bound = u*v/(u+v+1)
        optimum = -v*(v+1)/(u*(u+1))
        ratios = [F(-1), -v/u, -v*v/(u*u), F(0), F(1), optimum]
        slopes = [F(17, 32)] + [F(17*g)/(32*g+1024*s) for s in ratios]
        times = [1, 6*h+1, 12*h+1]
        x, y, delta, actual = n, m, 0, {}
        for t in range(times[-1]+1):
            if t in times:
                actual[t] = x, y, delta
            e, f = x % 2, y % 2
            x, y, delta = step(x), step(y), delta+f-e
        for c in slopes:
            need(c > 0, 'positive tested reset slope')
            a, b = g*(F(1, 64)-c/34), 16*c/17
            gaps = [a+b, a*u+b*v, a*u*u+b*v*v]
            for t, gap in zip(times, gaps):
                x, y, delta = actual[t]
                need(gap == y+1-c*F(3)**delta*(x+1), 'actual reset gap formula')
            nonzero = [abs(value) for value in gaps if value]
            need(len(nonzero) >= 2, 'at most one zero gap')
            ratio = max(nonzero)/min(nonzero)
            need(ratio >= bound >= v/3, 'all reset slopes lower bound')
            if c == slopes[-1]:
                need(ratio == bound, 'sharp positive-slope optimizer')
    print('Six sharp three-state optimizers, including every isolated-zero case, checked.')


def check_padded_pair(loops):
    chunks, anchors, at = [], [], 0
    need(len(PAD_U) == len(PAD_Z) == 30 and envelope(PAD_Z) == 36, 'fixed padding macro')
    for r in (2, 6, 13, 54):
        loop = loops[r]
        u, z = '1'*loop['cone']+loop['input'], '1'*loop['cone']+loop['output']
        count = (len(u)+18)//15
        need(30*count >= 2*len(u)+8, 'input depth padding budget')
        anchors.append(at)
        chunks.extend([(PAD_U, PAD_Z)]*count)
        chunks.append((u, z))
        at += 30*count+len(u)
    for u, z in chunks:
        initial_depth = len(u)-len(u.lstrip('1'))
        need(z.endswith('0') and envelope(z) <= 3*initial_depth, 'complete output cut budget')
        need(minimum_multiplier(u) >= 1, 'each macro pays its source prefix')
    u, z = ''.join(w[0] for w in chunks), ''.join(w[1] for w in chunks)
    seed = u+'111110'
    n = residue(seed)+(1 << len(seed))*37
    m = (17*n-15)//32
    need(32*m == 17*n-15 and 0 < m < n, 'padded original integer pair')
    x, y = literal_pair(n, m, u, z, paid=True)
    need(32*(y+1) == 17*(x+1), 'padded actual pole return')
    profiles, _ = paired_envelopes(n, m, max(anchors))
    need(n.bit_length() == 3775 and len(u) == 3763, 'padded witness dimensions')
    need(anchors == [0, 484, 828, 1485], 'padded witness cuts')
    for t in anchors:
        ex, ey, dx, _ = profiles[t]
        need((ex, ey, dx) == (51, 36, 17), 'global pd and output envelope at selected cut')
    print('One 3775-bit original pair: 3763 paid literal steps and four global pd cuts checked.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check_certificates()
    check_edges()
    check_reset_charges()
    cover = check_cover()
    loops, fixtures = check_ordinary_families(cover)
    check_gap_ratios(fixtures)
    check_padded_pair(loops)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
