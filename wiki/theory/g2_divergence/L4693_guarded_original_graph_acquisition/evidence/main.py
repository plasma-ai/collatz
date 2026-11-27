"""Check the exact guarded original acquisition of L4693.

Reconstruct the complete binary/ternary cylinder, the affine word identity,
original depths and price, literal positive trajectories and native cycles.
The infinite continuation is the written deduction from L4689; no finite
sample is treated as divergence evidence. Exact integers and fractions only.
No inputs or outputs outside this file; runtime a few seconds or less.
From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4693_guarded_original_graph_acquisition/evidence/main.py
"""
from fractions import Fraction as F
from tools import Checker, evidence_parser

I = '110'
P = '11110110111011011110'
V = '1111110101010011011111100110'
TAIL = '11011011011011110101110011100101101101111010111001'


def affine(word, p=3, sign=1):
    a, b = F(1), F(0)
    for bit in word:
        a, b = (p*a/2, (p*b+sign)/2) if bit == '1' else (a/2, b/2)
    return a, b


def run(n, length, p=3, sign=1):
    word = ''
    for _ in range(length):
        bit = n % 2
        word += str(bit)
        n = (p*n+sign)//2 if bit else n//2
    return n, word


def depth(n):
    u = n+1
    return (u & -u).bit_length()-1


def price(n):
    d = depth(n)
    return ((n+1) >> d)**9 << d


def cylinder(word):
    a, b = affine(word)
    mod = 1 << len(word)
    return (-int(b*mod)*pow(int(a*mod), -1, mod)) % mod, mod


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    residue, mod = cylinder(P+I*6)
    lift = (64-residue)*pow(mod, -1, 81) % 81
    n0, period = residue+mod*lift, 81*mod
    m0, mperiod = (631*n0+35)//324, 631*(1 << 36)
    c.check('complete original cylinder', n0 == 17831996532847 and
            period == 81*(1 << 38) and 0 < n0 < period and n0 % 81 == 64)
    c.check('source progression', m0 == 34728363617983 and
            324*m0 == 631*n0+35 and 324*mperiod == 631*period)
    c.check('exact depths persist throughout the cylinder',
            depth(n0) == 4 and depth(m0) == 6 and
            period % (1 << 5) == 0 and mperiod % (1 << 7) == 0)
    c.check('strict whole-cylinder price constant', 631**9 < 512*324**9)
    av, bv = affine(V)
    ap, bp = affine(P)
    c.check('word lengths and odd counts',
            (len(P), P.count('1'), len(V), V.count('1')) == (20,15,28,19))
    c.check('both coefficients of the endpoint identity',
            av*F(631,324) == F(631,1024)*ap and
            av*F(35,324)+bv == F(631,1024)*(bp+5)-5)
    c.check('input and output progression preserve all certified bits',
            period % (1 << len(P+I*6)) == 0 and mperiod % (1 << len(V)) == 0)
    for j in (0,1,2,11,81):
        n, m = n0+period*j, m0+mperiod*j
        x, iw = run(n,20)
        y, ow = run(m,28)
        c.check(f'actual fixed originals at lift {j}',
                run(n,38)[1] == P+I*6 and ow == V and iw == P and
                y == F(631,1024)*(x+5)-5 and m > n > 0 and
                depth(n) == 4 and depth(m) == 6 and 128*price(m) < price(n))
    qword = P+(I*8+'0')*2+I*6
    qr, qm = cylinder(qword)
    qn = qr+qm*((64-qr)*pow(qm,-1,81) % 81)
    for j in (0,1,3):
        n = qn+81*qm*j
        m = (631*n+35)//324
        x, iw = run(n,70)
        y, ow = run(m,78)
        c.check(f'unchanged original through Q at lift {j}',
                iw == qword[:70] and ow == V+TAIL and
                y == F(1893,1024)*(x+5)-13 and 128*price(m) < price(n))
    for p, sign, starts in ((3,-1,(1,5,17)), (5,1,(1,13,17))):
        for start in starts:
            x, seen, valid = start, set(), True
            for _ in range(100):
                if x in seen:
                    break
                seen.add(x)
                bit = x % 2
                z = (p-2)*x+sign
                xx = (p*x+sign)//2 if bit else x//2
                valid &= 2*((p-2)*xx+sign) == p**bit*z+sign*(1-bit)
                x = xx
            c.check(f'native cycle {p},{sign},{start}', valid and x == start)
        av, bv = affine(V,p,sign)
        ap, bp = affine(P,p,sign)
        c.check(f'unchanged acquisition does not transfer to {p},{sign}',
                (av*F(631,324),av*F(35,324)+bv) !=
                (F(631,1024)*ap,F(631,1024)*(bp+5)-5))
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
