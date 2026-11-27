"""Author checks for joint prefix windows and their exact failure scopes.

Inputs are explicit exponent words and integer witnesses, not search scores.
All checks remain active with python -O. No corpus standing is awarded.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CHECKS = 0


def require(value, label):
    global CHECKS
    CHECKS += 1
    if not value:
        raise RuntimeError(label)


def v2(n):
    require(n != 0, 'nonzero valuation argument')
    n = abs(n)
    return (n & -n).bit_length()-1


def numerator(word):
    n, a = 0, 0
    for e in word:
        n = 3*n+2**a
        a += e
    return n


def cycle(word, c):
    d = 2**sum(word)-3**len(word)
    require(d > 0 and (c*numerator(word)) % d == 0, 'full source admission')
    cur = c*numerator(word)//d
    odd, shortcut = [], []
    for e in word:
        require(cur > c and cur % 2, 'positive odd source above forcing')
        odd.append(cur)
        shortcut.append(cur)
        t = 3*cur+c
        require(v2(t) == e, 'literal source exponent')
        t //= 2
        for _ in range(e-1):
            shortcut.append(t)
            t //= 2
        cur = t
    require(cur == odd[0], 'whole source closes')
    return odd, shortcut


def ray_window(alpha, beta, c, word, tlo=None, thi=None):
    """Exact prefix, all states >c, and closing error <2c on alpha+beta*t.

    Returns one integer parameter coset and its open rational interval.
    beta is positive and even; alpha is odd. Bounds tlo,thi are inclusive.
    """
    require(alpha % 2 == 1 and beta > 0 and beta % 2 == 0, 'odd integer ray')
    k, a = len(word), sum(word)
    d, m, rho = 2**a-3**k, 2**(a+1), numerator(word)
    require(d > 0, 'positive target determinant')
    r = ((2**a-rho)*pow(3**k, -1, m)) % m
    g = gcd(beta, m)
    residue = c*r-alpha
    if residue % g:
        return None
    stride = m//g
    tau = ((residue//g)*pow(beta//g, -1, stride)) % stride if stride > 1 else 0
    lo = F(c*rho-d*alpha-c*m, d*beta)
    hi = F(c*rho-d*alpha+c*m, d*beta)
    if tlo is not None:
        lo = max(lo, F(tlo-1))
    if thi is not None:
        hi = min(hi, F(thi+1))
    pp, aa, rr = 1, 0, 0
    # Positivity at the initial and every later odd state.
    for j in range(k+1):
        lo = max(lo, F(c*2**aa-pp*alpha-c*rr, pp*beta))
        if j < k:
            rr = 3*rr+2**aa
            pp *= 3
            aa += word[j]
    nlo = (lo-tau)//stride+1
    h = (hi-tau)/stride
    nhi = -((-h.numerator)//h.denominator)-1
    return dict(tau=tau, stride=stride, lo=lo, hi=hi,
                nlo=nlo, nhi=nhi, count=max(0, nhi-nlo+1))


def direct(alpha, beta, c, word, t):
    z = alpha+beta*t
    if z <= c or z % 2 == 0:
        return False
    cur = z
    for e in word:
        n = 3*cur+c
        if v2(n) != e:
            return False
        cur = n//2**e
        if cur <= c:
            return False
    return abs(cur-z) < 2*c


def window_contains(window, t):
    return (window is not None and (t-window['tau']) % window['stride'] == 0
            and window['lo'] < t < window['hi'])


def gcd_centered(word, c, xs):
    require(gcd(c, xs[0]) == 1, 'minimal native conductor')
    require(1 in word, 'some expanding source row')
    g = 0
    for x in xs:
        g = gcd(g, x-c)
    require(g == 2, 'complete centered affine ideal is twice the integers')


def prefix_tests(floor):
    c, f, z = floor['c'], floor['target_word'], floor['target_seed']
    xs, _ = cycle(floor['source_word'], c)
    gcd_centered(floor['source_word'], c, xs)
    beta = z-c
    win = ray_window(c, beta, c, f, -8, 8)
    for t in range(-8, 9):
        require(window_contains(win, t) == direct(c, beta, c, f, t),
                'joint congruence/interval and literal path agree')
    require(window_contains(win, 1), 'the complete changed-clock branch survives')
    early = ray_window(c, beta, c, f[:1], -8, 8)
    require(not window_contains(early, 1), 'current closing margin is not prefix hereditary')
    n = 3*z+c
    e = v2(n)
    first_end = n//2**e
    require(e == 2 and first_end == 761177 and abs(first_end-z) >= 2*c,
            'exact failure of the pathwise-margin invariant')
    ordinary = ray_window(1, 2, 1, f)
    require(ordinary['count'] == 0, 'prescribed ordinary thin window has no prefix lattice point')
    for cc in [1, 5, 13, 14303]:
        w = ray_window(cc, 2, cc, [2])
        require(w['count'] == cc-1, 'one-row joint window has exactly c minus one points')
        for t in range(-2, min(4*cc+2, 100)):
            require(window_contains(w, t) == direct(cc, 2, cc, [2], t),
                    'one-row window direct check')
    d = floor['target_D']
    m = 2**(sum(f)+1)
    sigma = (c*numerator(f)*pow(m, -1, d)) % d
    margin = (floor['target_end']-z)//2
    require(margin == 1888 and sigma == margin, 'terminal error syndrome')
    require(d*z == c*numerator(f)-m*margin, 'backward terminal window recovers the same seed')
    return dict(ray_parameters=list(range(-8, 9)), survived=1,
                failed_first_error=first_end-z, recovered_final_error=2*margin,
                ordinary_same_word_points=ordinary['count'])


def all_forms(phases, c):
    count, zeros = 0, 0
    best = None
    for i, x in enumerate(phases):
        for j in range(i, len(phases)):
            y = phases[j]
            for kind, n in [('difference', x-y), ('sum', x+y-2*c),
                            ('extrapolate', 2*x-y-c), ('reverse', 2*y-x-c)]:
                count += 1
                if n == 0:
                    zeros += 1
                    continue
                odd = abs(n) >> v2(n)
                require(odd >= c, 'every nonzero all-phase affine form misses strict dyadic separation')
                if best is None or odd < best:
                    best = odd
    return count, zeros, best


def adversary_tests(data):
    word, c = data['word'], data['c']
    require(c == data['D'] == 2**485-3**306 and gcd(c,numerator(word)) == 1,
            'declared complete native conductor and content')
    xs, phases = cycle(word, c)
    require(len(word) == 306 and sum(word) == 485 and gcd(306, 485) == 1,
            'coprime counts force primitive source')
    require(sum(e > 1 for e in word) == 151, 'declared source rank second coordinate')
    require(min(xs) == data['minimum'] and min(xs) > 6621*c, 'large source minimum')
    require(5*sum(word) < 8*len(word), 'source density guard')
    gcd_centered(word, c, xs)
    count, zeros, best = all_forms(phases, c)
    require((count, zeros, best) == (471420, 485, c), 'complete four-family census')
    # Independent all-pair dyadic separation, with shortcut states rather than
    # parity-code prefixes. Literalness makes the two valuations equal.
    least = None
    for i, x in enumerate(phases):
        for y in phases[i+1:]:
            require(x != y, 'primitive shortcut states distinct')
            n = abs(x-y) >> v2(x-y)
            least = n if least is None else min(least, n)
    require(F(least, c) == F(data['phase_sep']) and least > c, 'old separator survives')
    rep = data['repair']
    require(rep['kind'] == 'difference', 'declared next scalar repair')
    L = phases[rep['i']]-phases[rep['j']]
    require(L == rep['L'] and v2(L) == 11, 'first normalized contrast')
    odd = abs(L) >> 11
    require(odd == rep['odd_part'] and c < odd < 3*c, 'nonconstant boundary form')
    require(v2(odd-c) == 2, 'second exact division')
    r = (odd-c)//4
    require(r == rep['d'] and 0 < r < c, 'extra scalar correction makes strict separator')
    z, end = c+8*r, c+6*r
    require(z == rep['z'] and end == rep['end'] and v2(3*z+c) == 2,
            'one-row native near-return is literal')
    require((3*z+c)//4 == end and c < end < z and z-end < 2*c,
            'repaired margin and every positivity guard')
    require((1,1) < (179,151), 'displayed original-rank comparison')
    return dict(forms=count, zeros=zeros, old_phase_ratio=str(F(least,c)),
                repaired_ratio=str(F(r,c)), all_height_one_row_family_refuted=True)


def old_long_repair(floor):
    word = floor['long_near_return']['source_word']
    c = 2**sum(word)-3**len(word)
    xs, _ = cycle(word, c)
    L = 2*xs[12]-xs[265]-c
    require(v2(L) == 10, 'old long control exact extrapolation division')
    d = L//1024
    require(0 < d < c, 'old long control is cut by the dyadic extrapolation repair')
    require(v2(3*(c+8*d)+c) == 2, 'old long repaired prefix')
    return str(F(d,c))


def normalized_coordinate_tests(word, c):
    xs, _ = cycle(word, c)
    branch = {'h1':0, 'h2':0, 'h_ge3':0}
    for x, y in zip(xs, xs[1:]+xs[:1]):
        h = v2(x-c)
        q = (x-c)>>h
        hp = v2(y-c)
        qp = (y-c)>>hp
        if h == 1:
            branch['h1'] += 1
            s = v2(3*q+c)
            require(hp == s and qp == (3*q+c)//2**s, 'height-one normalized source law')
        elif h >= 3:
            branch['h_ge3'] += 1
            require(hp == h-2 and qp == 3*q, 'high-height multiplication law')
            n = 3*q+c
            require(qp % 3 == 0 and (n//2**v2(n)) % 3 != 0,
                    'height forgetting is not a literal accelerated target row')
        else:
            branch['h2'] += 1
            s = v2(3*q+c)
            yy = (3*q+c)//2**s
            require(yy == y and hp == v2(yy-c) and qp == (yy-c)//2**hp,
                    'height-two reset uses complete new valuation')
    return branch


def signed_controls():
    controls = [
        (3, -1, 5, [1,2]),
        (3, -1, 17, [1,1,1,2,1,1,4]),
        (3, 1, -5, [1,2]),
        (3, 1, -17, [1,1,1,2,1,1,4]),
        (5, 1, 13, [1,1,5]),
        (5, 1, 17, [1,3,3]),
        (3, 1, 1, [2]),
    ]
    for multiplier, c, start, word in controls:
        x = start
        phases = []
        for e in word:
            phases.append(x)
            n = multiplier*x+c
            require(v2(n) == e, 'control literal valuation')
            n //= 2
            for _ in range(e-1):
                phases.append(n)
                n //= 2
            x = n
        require(x == start, 'control cycle closes')
        for x in phases:
            for y in phases:
                for n in [x-y, x+y-2*c, 2*x-y-c]:
                    if n:
                        require((abs(n)>>v2(n)) >= 1,
                                'integer signed or multiplier-five control is never separated')
    return len(controls)


def main():
    floor = json.loads((HERE/'assets/scalar_rank_floor_witness.json').read_text())
    adversary = json.loads((HERE/'assets/joint_selector_adversary_witness.json').read_text())
    windows = prefix_tests(floor)
    sparse = adversary_tests(adversary)
    long_repair = old_long_repair(floor)
    height = normalized_coordinate_tests(adversary['word'], adversary['c'])
    controls = signed_controls()
    print(json.dumps(dict(checks=CHECKS, windows=windows, affine=sparse,
                          old_long_repair=long_repair, normalized_source_branches=height,
                          signed_base_multiplier_controls=controls), indent=2))


if __name__ == '__main__':
    main()
