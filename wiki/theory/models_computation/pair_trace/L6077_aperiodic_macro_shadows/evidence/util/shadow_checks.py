"""Complete fixed-affine macro classification and actual finite replays."""
from fractions import Fraction as F
from itertools import product
from support import info, source, replay, require
A="110"
B="110101"
C="110101101"

RECIPES = [(F(1, 4), F(-15, 4), '110', '111001'), (F(3, 8), F(-41, 8), '101', '110011'), (F(11, 16), F(-57, 16), '101', '011110'), (F(9, 16), F(-115, 16), '011', '100111')]

def guard_info(p, q, w, v):
    N, O, C = info(w)
    M, P, D = info(v)
    require((N, O) == (M, P), '(N, O) == (M, P)')
    require(D == p * C + (2 ** N - 3 ** O) * q, 'D == p * C + (2 ** N - 3 ** O) * q')

def run():
    carries6 = {info(''.join(bs))[2]: ''.join(bs) for bs in product('01', repeat=6) if bs.count('1') == 4}
    recovered = []
    for v0 in ('110', '101', '011'):
        D0 = info(v0)[2]
        for D1, v1 in sorted(carries6.items()):
            p = F(D1 - 17 * D0, 16)
            if 0 < p < 1:
                recovered.append((p, 5 * p - D0, v0, v1))
    require(set(recovered) == set(RECIPES), 'set(recovered) == set(RECIPES)')
    checks = 0
    first = []
    for p, q, v0, v1 in RECIPES:
        guard_info(p, q, A, v0)
        guard_info(p, q, B, v1)
        least = None
        for K in range(1, 9):
            for bits in product((0, 1), repeat=K):
                w = ''.join(((A, B)[b] for b in bits))
                v = ''.join(((v0, v1)[b] for b in bits))
                n = source(w + A + A)
                m = p * n + q
                require(m.denominator == 1 and 0 < m < n, 'm.denominator == 1 and 0 < m < n')
                nn, mm = (n, int(m))
                for b in bits:
                    ow, iw = ((A, B)[b], (v0, v1)[b])
                    nn = replay(nn, ow)
                    mm = replay(mm, iw)
                    require(F(mm) == p * nn + q, 'F(mm) == p * nn + q')
                    N, O, C0 = info(iw)
                    old = (2 ** N * mm - C0) // 3 ** O
                    require(2 ** N * mm - C0 == 3 ** O * old and old > 0, '2 ** N * mm - C0 == 3 ** O * old and old > 0')
                    checks += 1
                guard_info(p, q, w, v)
                if least is None or n < least[0]:
                    least = (n, int(m), w)
        N, O, C0 = info(C)
        D = p * C0 + (2 ** N - 3 ** O) * q
        carries9 = {info(''.join(bs))[2] for bs in product('01', repeat=9) if bs.count('1') == 6}
        require(D.denominator == 1 and int(D) not in carries9, 'D.denominator == 1 and int(D) not in carries9')
        first.append(dict(slope=str(p), offset=str(q), output_A=v0, output_B=v1, least_checked_source=least[0], donor=least[1], failed_011_carry=int(D)))
    require(source(A + A) == 59 and source(B) == 43, 'source(A + A) == 59 and source(B) == 43')
    controls = []
    for a, s in ((3, -1), (5, 1)):
        w = A + B + A
        N = len(w)
        O = carry = 0
        for j, b in enumerate(w):
            if b == '1':
                carry = a * carry + s * 2 ** j
                O += 1
        n = -carry * pow(a, -O, 2 ** N) % 2 ** N
        replay(n, w, s, a)
        vals = [p * n + q for p, q, _, _ in RECIPES]
        require(all((z.denominator > 1 for z in vals)), 'all((z.denominator > 1 for z in vals))')
        controls.append(dict(multiplier=a, sign=s, source=n, proposed_donors=list(map(str, vals))))
    require(replay(5, A, -1, 3) == 5 and F(5 - 15, 4).denominator == 2, 'replay(5, A, -1, 3) == 5 and F(5 - 15, 4).denominator == 2')
    report = dict(guard_checks=checks, recipes=first, controls=controls, complete_macro_contraction_class=len(recovered), first_two_block_source_residues=[59, 43])
    return report
