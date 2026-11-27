"""Exact certificates for two literal small-seed return blocks.

Discovery is separate. Every check here uses integer or Fraction arithmetic.
No assertion, solver result, or finite census supplies a universal claim.
"""
from fractions import Fraction as Q
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
A = dict(e=(2,1,2,1,2,3,1,3,1,1,2,1),
         f=(1,1,1,1,1,2,2,1,1,1,1,1), p=531441, q=131072, c=607537)
B = dict(e=(2,1,2,1,3,1,1,3,4,1),
         f=(1,1,1,1,2,2,1,2,1,1), p=59049, q=65536, c=70025)
DA = A['p']-A['q']
DB = B['q']-B['p']
C0 = DA*B['c']+DB*A['c']


def check(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def v2(n):
    n = abs(n)
    check(n != 0, 'valuation nonzero')
    return (n & -n).bit_length()-1


def odd(q):
    q = Q(q)
    return q.numerator % 2 == q.denominator % 2 == 1


def rho(word):
    n, scale = 0, 1
    for e in word:
        n, scale = 3*n+scale, (1 << e)*scale
    return n


def affine_path(block):
    # x_i = sx_i Y+cx_i, y_i = sy_i Y+cy_i.
    sx, cx, sy, cy, h = Q(8), Q(1), Q(1), Q(0), 3
    result = []
    for j in range(len(block['e'])+1):
        us, uc = (sx-(1 << h)*sy, cx-(1 << h)*cy) if h >= 0 else (
            sy-(1 << -h)*sx, cy-(1 << -h)*cx)
        check(us == 0 and uc.denominator == 1, 'difference independent of Y and integral')
        check(abs(h) <= 3, 'height at most three')
        check((int(uc) % 2) == int(h != 0), 'oriented difference parity')
        result.append(dict(sx=sx, cx=cx, sy=sy, cy=cy, h=h, u=int(uc)))
        if j == len(block['e']):
            break
        e, f = block['e'][j], block['f'][j]
        sx, cx = 3*sx/(1 << e), (3*cx+1)/(1 << e)
        sy, cy = 3*sy/(1 << f), (3*cy+1)/(1 << f)
        h += f-e
    check(h == -3 and sx == Q(block['p'], block['q']) and
          cx == Q(block['c'], block['q']), 'endpoint light affine map')
    check(sy == 8*sx and cy == 8*cx+1, 'endpoint heavy affine map')
    check(all(not (q['h'] != 0 and 0 < 3*q['u'] < (1 << abs(q['h']))-1)
              for q in result[1:-1]), 'no earlier small seed')
    check(result[0]['u'] == result[-1]['u'] == 1, 'same small seed')
    modulus = 2*block['q']
    representative = (block['q']-block['c'])*pow(block['p'], -1, modulus) % modulus
    check(representative == (703 if block is A else 31), 'complete ordinary lift residue')
    for row in result:
        for slope in (row['sx'], row['sy']):
            shift = modulus*slope
            check(shift.denominator == 1 and shift.numerator % 2 == 0,
                  'whole residue class preserves every intermediate parity')
    return result


def integer_path(block, y0):
    x, y, h = 8*y0+1, y0, 3
    minimum = y0
    for e, f in zip(block['e'], block['f']):
        check(x > 0 and y > 0 and x % 2 == y % 2 == 1, 'positive odd pair')
        check(v2(3*x+1) == e and v2(3*y+1) == f, 'actual paired valuations')
        x, y = (3*x+1)//(1 << e), (3*y+1)//(1 << f)
        h += f-e
        minimum = min(minimum, x, y)
    check(h == -3 and y == 8*x+1, 'actual swapped endpoint')
    check(block['q']*x == block['p']*y0+block['c'], 'actual return map')
    return x, minimum


def repetition_checks():
    outputs = []
    for k in (1, 2, 16, 64, 128):
        modulus = 1 << (17*k+1)
        start = (-A['c']*pow(DA, -1, modulus)) % modulus
        check(start > 0 and start % 2 == 1, 'positive residue representative')
        for y0 in (start, start+modulus):
            y = y0
            for j in range(k):
                check(v2(DA*y+A['c']) >= 18, 'block clock sufficient')
                yn, minimum = integer_path(A, y)
                check(yn > y and minimum == y, 'no descent within expanding block')
                check(v2(DA*yn+A['c']) == v2(DA*y+A['c'])-17, 'clock drops seventeen')
                y = yn
            outputs.append(dict(k=k, start_bits=y0.bit_length(), end_bits=y.bit_length(),
                                start_clock=v2(DA*y0+A['c']), end_clock=v2(DA*y+A['c'])))
    return outputs


def reset_checks():
    outputs = []
    for k in (1, 2, 16, 64, 128):
        t = 17*k+1
        modulus = 1 << (t+1)
        z0 = ((1 << t)-A['c'])*pow(DA, -1, modulus) % modulus
        # Require B(Y)=z and z to have an exactly prescribed A clock.
        residue = B['c']*pow(B['q'], -1, B['p']) % B['p']
        j = (residue-z0)*pow(modulus, -1, B['p']) % B['p']
        z = z0+modulus*j
        y = (B['q']*z-B['c'])//B['p']
        check(y > z > 0 and (B['p']*y+B['c']) == B['q']*z, 'positive exact B inverse')
        actual, _ = integer_path(B, y)
        check(actual == z, 'reset is a literal ordinary path')
        check(v2(DA*z+A['c']) == t, 'arbitrarily large outgoing A clock')
        check(v2(DA*y+A['c']) == v2(C0), 'bounded incoming A clock')
        outputs.append(dict(k=k, input_clock=v2(DA*y+A['c']), output_clock=t,
                            input_bits=y.bit_length(), output_bits=z.bit_length()))
    return outputs


def cycle(k, ell):
    check((k+ell) % 2 == 1 and k > 0 and ell > 0, 'odd number of swap blocks')
    blocks = [A]*k+[B]*ell
    p = q = 1
    c = 0
    ew, fw = [], []
    for j, block in enumerate(blocks):
        p, c, q = block['p']*p, block['p']*c+block['c']*q, block['q']*q
        ew.extend(block['e' if j % 2 == 0 else 'f'])
        fw.extend(block['f' if j % 2 == 0 else 'e'])
    check(q > p, 'contracting macro monodromy')
    y = Q(c, q-p)
    check(y > Q(B['c'], DB), 'cycle macro minimum above B fixed point')
    ew, fw = tuple(ew), tuple(fw)
    full = ew+fw
    check(sum(ew)-sum(fw) == 6, 'literal half discrepancy three')
    check(Q(rho(full), (1 << sum(full))-3**len(full)) == 8*y+1, 'literal rational source closure')
    check(not any(full == full[:d]*(len(full)//d) for d in range(1, len(full))
                  if len(full) % d == 0), 'selected literal source word is primitive')
    x, z = 8*y+1, y
    minimum, h, max_h, differences = y, 3, 3, set()
    for e, f in zip(ew, fw):
        u = x-(1 << h)*z if h >= 0 else z-(1 << -h)*x
        check(u.denominator == 1, 'closed rational source integral difference')
        differences.add(int(u))
        check(odd(x) and odd(z), 'rational phases have exact dyadic parity')
        x, z = (3*x+1)/(1 << e), (3*z+1)/(1 << f)
        h += f-e
        max_h = max(max_h, abs(h))
        minimum = min(minimum, x, z)
    check(x == y and z == 8*y+1 and h == -3, 'rational half return swaps')
    check(max_h == 3, 'bounded changing height in closed source')
    check(y.denominator > 1, 'selected witness is not an integer cycle')
    d = q-p
    geometric = (A['p']**k-A['q']**k)//DA
    check(d*(DB*y-B['c']) == B['p']**ell*C0*geometric, 'two-run denominator identity')
    return dict(k=k, ell=ell, K=len(full), exponent_total=sum(full),
                light=str(y), minimum=str(minimum), light_denominator_bits=y.denominator.bit_length(),
                height_max=max_h, difference_values=sorted(differences),
                reduced_denominator=str(y.denominator))


def controls():
    result = []
    for m, c, start in ((3,1,1),(3,-1,5),(3,-1,17),(3,1,-1),(3,1,-5),
                        (3,1,-17),(5,1,13),(5,1,17)):
        x, seen = start, []
        for _ in range(100):
            seen.append(x)
            raw = m*x+c
            x = raw//(1 << v2(raw))
            if x == start:
                break
        check(x == start, 'accepted control cycle closes')
        result.append(dict(m=m, c=c, orbit=seen))
    return result


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    ap, bp = affine_path(A), affine_path(B)
    check(all(q['sx'] > 1 and q['sy'] > 1 for q in ap[1:]), 'all A prefix slopes exceed one')
    min_slope = min(min(q['sx'], q['sy']) for q in ap+bp)
    check(min_slope == Q(19683, 32768), 'exact uniform prefix slope lower bound')
    check(integer_path(A, 703)[0] == 2855, 'small explicit expanding witness')
    check(integer_path(B, 31)[0] == 29, 'small explicit contracting witness')
    examples = [cycle(1, 14), cycle(2, 27), cycle(3, 42)]
    obstructing_modulus = (1 << 241)-3**152
    check(obstructing_modulus > C0 > 0, 'base two-run translation is nonzero modulo its conductor')
    repetitions = repetition_checks()
    resets = reset_checks()
    accepted = controls()
    check(C0 == 31976931744 and v2(C0) == 5, 'exact reset constant')
    check([row['K'] for row in examples] == [304, 588, 912], 'declared rational periods')
    check([row['light_denominator_bits'] for row in examples] == [237, 460, 718],
          'declared rational denominator sizes')
    print('All affine prefixes, complete paired words and ordinary residue classes checked.')
    print('Ordinary A repetitions:', [row['k'] for row in repetitions])
    print('B resets to clocks:', [row['output_clock'] for row in resets])
    print('Primitive rational periods:', [row['K'] for row in examples])
    print('Accepted signed-map controls:', len(accepted))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
