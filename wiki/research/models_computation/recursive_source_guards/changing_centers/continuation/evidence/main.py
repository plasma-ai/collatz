"""Replay continuation counterexamples, relative banks, and binary block lifts.

Exact integers and fractions only; all inputs are beside this file. This checks
finite witnesses, not the universal relative-height or binary-block exclusion
conjectures. Run from the repository root with uv run --no-sync python followed
by this file's repository-relative path. No optional packages are needed.
"""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
A0, DA = 121033243190, 125524238436
N0, DN = 181549864782, 188286357654


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def data(name):
    return json.loads((HERE / 'assets' / (name + '.json')).read_text())


def native(a, c0, length):
    """Retain enough source bits for this whole fixed finite trajectory."""
    modulus = 1 << (length + 8)
    x, o, c = (pow(3, a, modulus) + c0) % modulus, 0, c0
    rows, word = [(o, c, x)], ''
    for t in range(length):
        p = x & 1
        word += 'O' if p else 'E'
        if p:
            x, o, c = (3*x+1)//2, o+1, 3*c+(1 << t)
        else:
            x //= 2
        rows.append((o, c, x))
    return rows, word


def affine(word, c0):
    o, c = 0, c0
    for t, letter in enumerate(word):
        if letter == 'O':
            o, c = o+1, 3*c+(1 << t)
    return o, c


def pair_step(e, c, p, a=3, epsilon=1):
    q = p ^ (c & 1)
    u, v = a**max(-e, 0), a**max(e, 0)
    uu, vv = u*a**p, v*a**q
    cc = a**(p+q)*c + epsilon*(u*a**p*q-v*a**q*p)
    need('relative division by two is integral', cc % 2 == 0)
    cc //= 2
    while uu % a == 0 and vv % a == 0:
        need('relative normalization is integral', cc % a == 0)
        uu, vv, cc = uu//a, vv//a, cc//a
    ee = e+q-p
    need('relative coefficient normalization',
         (uu, vv) == (a**max(-ee, 0), a**max(ee, 0)))
    return ee, cc, q


def price(j, offsets):
    a, n = A0+DA*j, N0+DN*j
    need('positive integral heads below unchanged rank',
         all(1 <= a+d < n-1 for d in offsets))


def traps():
    rows = data('branch_trap')
    need('both trap branches supplied', [r['source'][-1] for r in rows] == ['E', 'O'])
    word = 'OOOOEEEEEOEOEOOOOE'
    grammar = {0}
    for t in range(18):
        grammar = {k+(1 << t) for k in grammar} | {3*k for k in grammar}
    o, c = affine(word, -10)
    need('unmerged prefix at clock 18', c+(1 << 18) == 541823
         and c+(1 << 18) not in grammar)
    for r in rows:
        j, d = r['j_residue'], r['offset']
        need('trap word and guard', r['source'] == word+r['source'][-1]
             and r['j_modulus'] == 32768 and j % 16384 == 712)
        for shift in (0, 1, 3):
            a = A0+DA*(j+shift*32768)
            sr, sw = native(a, -10, 19)
            dr, dw = native(a+d, -1, 19)
            need('both native words and merger', sw == r['source'] and dw == r['donor']
                 and sr[-1][:2] == (d+dr[-1][0], dr[-1][1]))
        need('trap stored constants', sr[-1][1] == r['c'])
        price(j, [d])
    grammar = {-1}
    for t in range(16):
        grammar |= {3*c+(1 << t) for c in grammar}
    need('all-time positive odd hole cutoff', 33095 not in grammar
         and (33095+3).bit_length() == 16)
    need('post-exit hole identity', affine('OOOOEEEEOOEEEEOO', -10) == (8, 33095))
    lifts = data('hole_lifts')
    need('three specified hole lifts', [r['h'] for r in lifts] == [0, 16, 64])
    for r in lifts:
        a = A0+DA*r['j']
        sr, sw = native(a, -10, r['second_actual_exit']+1)
        need('fixed original hole exit', a == r['A'] and sw == r['source_prefix']
             and sw == 'OOOOEEEEOOEEEEOO'+'E'*(r['second_actual_exit']-16)+'O')
        need('hole lift floor crossing', next(t for t, (_, c, _) in enumerate(sr)
             if c+(1 << t) >= 0) == 13)
        price(r['j'], [-35, 128])
    print('both-child trap and post-exit hole lifts checked')


def absolute_cap():
    r = data('absolute_cap_counterexample')
    a, length = A0+DA*68, 1369
    need('cap input fixed', r['j'] == 68 and r['A'] == a and r['t'] == length)
    sr, sw = native(a, -10, length)
    need('cap exact word and constant', sw == r['source_word']
         and sr[-1][:2] == (690, r['c']))
    need('cap crossing and positive phase', next(t for t, (_, c, _) in enumerate(sr)
         if c > 0) == 25 and r['tau'] == 25)
    need('cap false with exact arithmetic', r['H'] == max(r['c'], 3**690)
         and r['cap'] == a**32 and r['H'] > r['cap'] and r['H'].bit_length() == 1377)
    need('first cap crossing', all(c <= 0 or max(c, 3**o) <= a**32
         for o, c, _ in sr[:-1]))
    # |d| <= t for every formal merger. Check every possible offset and time.
    for d in range(-length, length+1):
        dr, _ = native(a+d, -1, length)
        need('no formal merger for offset '+str(d), all((os, cs) != (d+od, cd)
             for (os, cs, _), (od, cd, _) in zip(sr, dr, strict=True)))
    price(68, [-length, length])
    print('absolute cap refuted; all 2739 possible offsets checked')


def relative_banks():
    rows = data('relative_bank')
    need('twelve fixed originals', len(rows) == 12 and len({r['j'] for r in rows}) == 12)
    for r in rows:
        j, length = r['j'], r['window']
        a = A0+DA*j
        _, word = native(a, -10, length)
        pairs = {d: (d, 10*3**d-1 if d >= 0 else 10-3**(-d))
                 for d in range(-128, 129)}
        first, peak, lastd, switches = None, 0, None, 0
        peakrow = None
        for t in range(length+1):
            best = min((max(3**abs(e), abs(c), 1), d, e, c)
                       for d, (e, c) in pairs.items())
            height, d, e, c = best
            switches += int(lastd is not None and lastd != d)
            lastd = d
            if height > peak:
                peak = height
                peakrow = dict(t=t, d=d, e=e, c=c, H=height)
            need('finite relative height cap', height <= a**32)
            if first is None:
                first = next(([t, d] for d, state in pairs.items() if state == (0, 0)), None)
            if t < length:
                pairs = {d: pair_step(e, c, int(word[t] == 'O'))[:2]
                         for d, (e, c) in pairs.items()}
        need('relative bank witness', first == r['merger'] and peak == r['peak_min_height']
             and peakrow == r['peak'] and switches == r['switches'] and r['D'] == 128)
        if j == 68:
            need('second donor at the same later payment', pairs[46] == (0, 0))
        price(j, [-128, 128])
    print('twelve native relative banks checked through their recorded payments')


def long_payment():
    r = data('long_payment')
    a, length, d = A0+DA*r['j'], 3489, 15
    sr, sw = native(a, -10, length)
    dr, dw = native(a+d, -1, length)
    need('long native payment', r['clock'] == length and r['offset'] == d
         and sw == r['source_word'] and dw == r['donor_word']
         and sr[-1][:2] == (1777, r['constant'])
         and dr[-1][:2] == (1762, r['constant']))
    need('long guard arithmetic', DA % 8 == 4 and r['guard_exponent'] == length-4)
    price(r['j'], [3, d])
    loop = data('paired_loop')
    need('same original in loop', loop['j'] == r['j'])
    companion, cw = native(a+3, -1, length)
    for t, carry in ((1192, 1), (1200, 1), (1203, 10)):
        os, cs, x = sr[t]
        od, cd, _ = companion[t]
        need('paired affine identity', os == od+7 and cs == 81*cd-carry*(1 << t)
             and cs > 0)
    need('actual paired loop and exit', sw[1192:1203] == 'EEEEEEOOEEO'
         and cw[1192:1203] == 'OEOEEEEEOEE')
    q = abs(247*sr[1192][2]-320)
    need('exact actual loop valuation', q != 0 and (q & -q).bit_length()-1 == 10)
    for r in loop['exits']:
        e, c, word = -4, 1, ''
        for b in r['source']:
            e, c, p = pair_step(e, c, int(b == 'O'))
            word += 'O' if p else 'E'
        need('each paired first-exit state', [e, c] == r['state'] and word == r['companion'])
    for x0, word in ((F(320, 247), 'EEEEEEOO'), (F(7, 247), 'OEOEEEEE')):
        x = x0
        for b in word:
            need('rational loop native parity', (x.numerator & 1) == int(b == 'O'))
            x = (3*x+1)/2 if b == 'O' else x/2
        need('rational loop closes', x == x0)
    print('long payment and its earlier paired return/exit checked')


def lattice_certificates():
    rows = data('height_certificates')
    need('75 distinct lattice inputs', len(rows) == 75 and len({r['A'] for r in rows}) == 75)
    for r in rows:
        a, b, u, v = r['A'], r['b'], r['u'], r['v']
        need('lattice input domain', 2**20 < a < 2**22 and a % 4 == 2 and b >= 200)
        sr, _ = native(a, -10, b)
        need('lattice first crossing', all(c+(1 << t) < 0
             for t, (_, c, _) in enumerate(sr[:-1])) and sr[-1][1]+(1 << b) >= 0)
        y = pow(3, a, 1 << b)
        norm = sum(z*z for z in u)
        dot = sum(x*z for x, z in zip(u, v, strict=True))
        need('exact reduced full lattice basis', abs(u[0]*v[1]-u[1]*v[0]) == 1 << b
             and norm <= sum(z*z for z in v) and 2*abs(dot) <= norm
             and all((p-q*y) % (1 << b) == 0 for p, q in (u, v)))
        p, q, height = r['P'], r['Q'], r['H_upper']
        need('primitive rational upper certificate', q > 0 and q % 2 == 1
             and gcd(p, q) == 1 and (p-q*y) % (1 << b) == 0
             and height == max(abs(p), q) and norm == r['shortest_norm2'])
        # Certified coarse ratios; no floating point rounding enters either bound.
        need('coarse certified height interval', norm**25 > 2**(24*b+25)
             and height**25 < 2**(13*b))
    print('75 exact lattice lower/upper certificates checked')


def h_lift(eps):
    mod = 128**len(eps)
    residue = -115*sum(e*128**i*pow(243**(i+1), -1, mod) for i, e in enumerate(eps)) % mod
    h = residue+mod*((106-residue)*pow(mod, -1, 115) % 115)
    need('positive CRT lift', 0 < h < 115*mod and h % 115 == 106)
    return h


def h_trace(h, length):
    x = (36*h-251)//115
    need('positive integral h chart', x > 0 and 115*x+251 == 36*h)
    eps = []
    for _ in range(length):
        residue = h % 128
        if residue not in (0, 127):
            break
        e = int(residue == 127)
        hh = (243*h+115*e)//128
        xx, word = x, ''
        for _ in range(7):
            p = xx & 1
            word += str(p)
            xx = (3*xx+1)//2 if p else xx//2
        need('native block conjugacy', word == ('1101110' if e else '1110110')
             and 128*xx == 243*x+251+36*e and 115*xx+251 == 36*hh
             and hh > h and xx > x)
        x, h = xx, hh
        eps.append(e)
    return h, eps


def binary_blocks():
    r = data('binary_blocks')
    residues = {'0': [], '1': []}
    for x in range(128):
        xx, word = x, ''
        for _ in range(7):
            p = xx & 1
            word += str(p)
            xx = (3*xx+1)//2 if p else xx//2
        if word in ('1110110', '1101110'):
            e = int(word == '1101110')
            residues[str(e)].append(x)
            need('block affine formula', 128*xx == 243*x+251+36*e)
    need('exact native block cylinders', residues == r['native_residues']
         and residues == {'0': [39], '1': [91]})
    for row in r['smallest_one_block']+r['fixed_witnesses']:
        h, eps = h_trace(row['h0'], row['count']+1)
        need('fixed positive block witness and exit', row['h0'] == h_lift(row['eps'])
             and h == row['exit_h'] and h % 128 == row['exit_residue']
             and eps == row['eps'])
    for row in r['finite_enumeration']:
        n = row['depth']
        need('finite enumeration domain', n in (4, 8, 12) and row['tested'] == 1 << n)
        smallest = None
        for mask in range(1 << n):
            eps = [(mask >> i) & 1 for i in range(n)]
            h = h_lift(eps)
            _, actual = h_trace(h, n)
            need('each finite word has its native lift', actual == eps)
            smallest = h if smallest is None else min(h, smallest)
        need('exact finite minimum', smallest == row['smallest']['h0'] and smallest >= 2**n)
    print('binary-block conjugacy, finite lifts and exhaustive depths 4, 8, 12 checked')


def controls():
    count = 0
    for a in range(3, 15):
        for d in range(1-a, 8):
            x, z = 3**a-10, 3**(a+d)-1
            e, c = d, 10*3**d-1 if d >= 0 else 10-3**(-d)
            for _ in range(100):
                p = x & 1
                ee, cc, q = pair_step(e, c, p)
                need('relative parity versus full integers', q == z & 1)
                x = (3*x+1)//2 if p else x//2
                z = (3*z+1)//2 if q else z//2
                e, c = ee, cc
                need('relative relation versus full integers',
                     3**max(-e, 0)*z == 3**max(e, 0)*x+c)
                count += 1
    need('direct full-integer coverage', count == 18600)
    for a, eps, start, period in ((3, -1, 5, 3), (5, 1, 13, 35)):
        x, z, e, c = start, 1, 0, 1-start
        for t in range(6*period+1):
            if t % period == 0:
                n = t//period
                expected = (n, 1-5*3**n) if a == 3 else (-n, 5**n-13)
                need('native control period formula', (e, c) == expected and x == start and z == 1)
            if t < 6*period:
                p = x & 1
                e, c, q = pair_step(e, c, p, a, eps)
                x = (a*x+eps)//2 if p else x//2
                z = (a*z+eps)//2 if q else z//2
    for m in (1, 4, 16):
        e, c, q = pair_step(-m, 2*3**m-1, 1)
        need('scalar F counterexample', q == 0 and
             F(2*3**max(-e, 0)-c, 3**max(e, 0)) == 3**(m+1)+2)
    sr, sw = native(A0, -10, 6)
    need('ordering source prefix', sw == 'OOOOEE')
    for d, expected, dwant in ((-8, (-9, 38455), 'EEEOOO'), (-7, (-10, -911), 'EOEEEE')):
        e, c = d, 10-3**(-d)
        for b in sw:
            e, c, _ = pair_step(e, c, int(b == 'O'))
        dr, dw = native(A0+d, -1, 6)
        need('actual exponent order counterexample', (e, c) == expected and dw == dwant
             and e == d+dr[-1][0]-sr[-1][0])
    need('rate constant exact inequality', 100**5 < 256*33**5)
    print('native controls, full-integer recurrence and failed scalar/order invariants checked')


def small_repairs():
    for a, crossing in ((6, 21), (10, 41)):
        x, c, o, first = 3**a-10, -10, 0, None
        for t in range(crossing+1):
            need('full integer source identity', (1 << t)*x == 3**(a+o)+c)
            if c+(1 << t) >= 0 and first is None:
                first = t
            if a == 10 and t == 16:
                need('bit-length counterexample state', (x, o, c, c+(1 << t))
                     == (478766, 12, -4651033, -4585497))
            if x & 1:
                x, c, o = (3*x+1)//2, 3*c+(1 << t), o+1
            else:
                x //= 2
        need('bit-length crossing counterexample', first == crossing)
    for a, eps, start, expected_tau in ((3, -1, 5, None), (3, -1, 17, None),
                                       (5, 1, 13, 190), (5, 1, 17, 113)):
        gamma, x, ss, o, t = F(eps, a-2), start, F(0), 0, 0
        while t == 0 or x != start:
            if x & 1:
                x, o = (a*x+eps)//2, o+1
            else:
                ss += F(1 << t, a**o)
                x //= 2
            t += 1
            need('cycle replay finite', t <= 20)
            need('shifted E-sum identity', x+gamma
                 == F(a**o, 1 << t)*(start+gamma+gamma*ss))
        mu = F(a**o, 1 << t)
        need('cycle multiplier or limiting sum',
             (mu > 1 and ss/(1-1/mu) == start-1) if a == 3 else mu == F(125, 128))
        x, c, tau = start, start-(start+4 if a == 3 else 25), None
        for t in range(301):
            if c > 0:
                tau = t
                break
            if x & 1:
                x, c = (a*x+eps)//2, a*c+eps*(1 << t)
            else:
                x //= 2
        need('control positive-carry entry', tau == expected_tau)
    need('conditional price threshold', A0+DA*1120 < 2**47 <= A0+DA*1121
         and 3*(32*1100000000*F(11, 10)*(47*F(7, 10))**2+1) < 2**47)
    need('barrier exact mass margins', F(16*719, 2500) > F(23, 5)
         and 2**23 > 24**5 and 5*(1+F(625, 188)) < 22)
    print('finite-length, shifted-cycle and exact constant repairs checked')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    traps()
    absolute_cap()
    relative_banks()
    long_payment()
    lattice_certificates()
    binary_blocks()
    controls()
    small_repairs()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
