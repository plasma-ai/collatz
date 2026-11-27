"""Check L1571's geometric windows and fully guarded finite source bounds.

Run from the repository root with uv run --no-sync python and this path.
Exact integer and Fraction arithmetic; normally takes a few seconds.
Infinite cofinality and nonautomaticity are proved in the adjacent text.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)


def check(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def rs(j):
    return (-1) ** (j & (j >> 1)).bit_count()


def defects(length, initial=F(1)):
    z, points = initial, set()
    while z < length:
        points.add(z.numerator // z.denominator)
        z *= F(11, 10)
    return points


def affine(word, multiplier=3, increment=1):
    a, b = 1, 0
    for k, letter in enumerate(word):
        if letter == '1':
            a *= multiplier
            b = multiplier*b + increment*(1 << k)
    return a, b, 1 << len(word)


def source(p, q, digits, coset):
    modulus = q ** len(digits)
    inverse = pow(p, -1, modulus)
    beta = q*inverse % modulus
    bank = 0
    for digit in reversed(digits):
        bank = (beta*bank + digit) % modulus
    y = (-(p-q)*inverse*bank) % modulus
    if coset is not None:
        y += ((coset-y)*pow(modulus, -1, p-q) % (p-q))*modulus
    if y < 100:
        y += (p-q)*modulus
    return y


def states(p, q, digits, y):
    out = [y]
    for digit in digits:
        numerator = p*out[-1] + (p-q)*digit
        check(numerator % q == 0, 'every intermediate normalized state is integral')
        out.append(numerator // q)
    return out


def native(p, q, digits, ys):
    if (p, q) == (9, 8):
        xs, words = [2*y-5 for y in ys], ('110', '101')
    elif (p, q) == (243, 128):
        check(all((y-106) % 115 == 0 for y in ys), 'complete hard-ratio native coset')
        xs, words = [36*((y-106)//115)+31 for y in ys], ('1110110', '1101110')
    elif (p, q) == (2187, 2048):
        check(all(y % 139 == 0 for y in ys), 'complete near-unit native coset')
        xs, words = [128*(y//139)-17 for y in ys], ('11110111000', '11110110100')
    else:
        return
    for x, target, digit in zip(xs, xs[1:], digits):
        check(x > 0, 'positive native source')
        for letter in words[digit]:
            check(x % 2 == int(letter), 'every literal native parity guard')
            x = (3*x+1)//2 if x % 2 else x//2
        check(x == target, 'complete native endpoint')


def control_cycle(multiplier, increment, path):
    for x, target in zip(path, path[1:]):
        actual = (multiplier*x+increment)//2 if x % 2 else x//2
        check(x > 0 and actual == target, 'genuine positive control transition')
    check(path[0] == path[-1], 'genuine positive control closes')


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    lam, lo, hi = F(11, 10), F(43, 10), F(431, 100)
    check(hi < F(69,16) and lo*lam > F(151,32), 'complete first phase bracket')
    check(hi*lam**4 < F(101,16) and lo*lam**5 > F(215,32), 'complete second phase bracket')
    check(F(1) < hi/lo < lam, 'nonempty phase interval narrower than one rotation')
    for p, q, expected in ((9,8,True),(2187,2048,True),(243,128,False),(3,2,False)):
        check((q**215 > p**202) == expected, 'exact complete entry-clock margin')
    check(128**11 < 243**10, 'all asymptotic clean windows lose at the hard ratio')

    for n in range(5,12):
        t = 1 << n
        i, j, m = 69*t//16, 101*t//16, 13*t//32
        for u in range(t):
            check(rs(4*t+u) == -rs(6*t+u), 'entire binary complement block')
        for u in range(m):
            check(rs(i+u) == -rs(j+u), 'entire selected binary windows')
    for j in range(2048):
        check(rs(2*j) == rs(j), 'even binary kernel identity')
        check(rs(2*j+1) == (-1)**j*rs(j), 'odd binary kernel identity')

    large_samples = []
    for n in (43,54,65):
        t = 1 << n
        i, j, m = 69*t//16, 101*t//16, 13*t//32
        ds = defects(j+m)
        check(not any(i <= d < i+m or j <= d < j+m for d in ds),
              'all exact geometric defects avoid both large windows')
        # This samples coefficients only; the complete large-scale identity
        # is proved by binary concatenation, not by this bounded loop.
        for u in range(2048):
            check(rs(i+u) == -rs(j+u), 'sampled large-window binary coefficient')
        large_samples.append(n)

    check(affine('110') == (9,5,8) and affine('101') == (9,7,8),
          'complete nine-eighths affine words')
    for word, constant in (('11110111000',2363),('11110110100',2491)):
        check(affine(word) == (2187,constant,2048), 'complete near-unit affine word')
        residue = -constant*pow(2187,-1,2048) % 2048
        check(residue % 128 == 111, 'necessary shared native prefix gives integral chart')

    initial = F(3444,25)
    i, j, m, end = 138, 202, 13, 215
    ds = defects(end,initial)
    signs = [-rs(k) if k in ds else rs(k) for k in range(end)]
    check(all(signs[i+u] == -signs[j+u] for u in range(m)), 'complete small geometric fixture')
    corrupted = signs[:]
    corrupted[i] *= -1
    check(not all(corrupted[i+u] == -corrupted[j+u] for u in range(m)),
          'one altered interior coefficient destroys the required complement')
    panels = 0
    for p, q, coset in ((3,2,None),(9,8,None),(243,128,106),(2187,2048,0)):
        check((p-q) % q != 0 and -p % q != 0, 'zero and minus-one force their constant digit')
        for sigma in (-1,1):
            for offset in (0,7):
                for altered in (False,True):
                    digits = [(1+sigma*s)//2 for s in signs[offset:]]
                    if altered:
                        for h in (0,3):
                            digits[h] = 1-digits[h]
                    a, b = i-offset, j-offset
                    check(all(digits[a+u]+digits[b+u] == 1 for u in range(m)),
                          'suffix and finite alteration preserve the late windows')
                    y = source(p,q,digits,coset)
                    ys = states(p,q,digits,y)
                    native(p,q,digits,ys)
                    z = ys[a]+ys[b]+1
                    check(z > 0 and z % q**m == 0, 'nonzero ordinary-source divisibility')
                    check(F(z) < 2*F(p,q)**b*(y+1), 'entire original height and entry clock')
                    check(q**m < 2*F(p,q)**b*(y+1), 'finite source lower bound')
                    for h, digit in enumerate(digits):
                        check(q*(-1-ys[h+1]) == p*(-1-ys[h])+(p-q)*(1-digit),
                              'negative-source reflection retains exact integrality')
                    panels += 1
    check(panels == 32, 'all four ratios, codings, suffixes and finite alterations are covered')
    control_cycle(3,-1,[5,7,10,5])
    control_cycle(5,1,[1,3,8,4,2,1])
    print(f'Complete finite source panels: {panels}; exact large clean scales: {large_samples}')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
