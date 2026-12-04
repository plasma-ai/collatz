"""Exact fourth Fourier moments for six ternary parity-digit characters.

The Fourier tail is included via piecewise-linear autocorrelation.  This
tests a one-relation torus lemma, not a uniform actual-clock estimate.
"""
from fractions import Fraction as F
from flint import fmpz_poly


from .checks import need


def code(j, depth):
    return sum(((j // 3**(depth-1-k)) % 3 % 2) << k for k in range(depth))


def moments(depth):
    n = 3**depth
    mask = (1 << n)-1
    codes = [code(j, depth) for j in range(n)]
    rows = []
    for v in range(1 << depth):
        bits = sum((((v & c).bit_count() & 1) << j) for j, c in enumerate(codes))
        corr = []
        for shift in range(n):
            rotated = ((bits << shift) | (bits >> (n-shift))) & mask
            corr.append(n-2*(bits ^ rotated).bit_count())
        mu = F(n-2*bits.bit_count(), n)
        need(mu == F(1, 3**v.bit_count()), 'mean')
        total_fourth = F(sum(2*c*c+c*corr[(j+1) % n]
                             for j, c in enumerate(corr)), 3*n**3)
        l2 = 1-mu*mu
        l4 = total_fourth-mu**4
        need(0 <= l4 <= l2*l2, 'Fourier fourth-moment range')
        if v and v & (v-1) == 0:
            need(l4 == F(16,81), 'single-digit fourth moment')
        rows.append(dict(v=v,weight=v.bit_count(),mean=str(mu),
                         nonconstant_l2=str(l2),nonconstant_l4=str(l4)))
    l2_avg = sum(F(row['nonconstant_l2']) for row in rows) / (1 << depth)
    l4_avg = sum(F(row['nonconstant_l4']) for row in rows) / (1 << depth)
    need(l2_avg == 1-F(5,9)**depth, 'average second moment')
    baseline3 = ((1+F(1,27))/2)**depth
    baseline4 = ((1+F(1,81))/2)**depth
    closed_fourth = F(2,3)*F(19,27)**depth+F(1,3)*F(11,27)**depth
    need(l4_avg+baseline4 == closed_fourth, 'fourth-moment carry formula')
    if depth == 6:
        need(baseline3 < F(11,40), 'positive square margin')
        need(l2_avg*l4_avg < (F(11,40)-baseline3)**2, 'uniform rank-one bound')
        need(closed_fourth < F(1,12), 'uniform at least four rows')
    return dict(depth=depth,rows=rows,l2_average=str(l2_avg),l4_average=str(l4_avg),
        baseline3=str(baseline3),baseline4=str(baseline4),
        rank_one_r3_below_one_third=(l2_avg*l4_avg < (F(1,3)-baseline3)**2),
        rank_one_r3_diagnostic=float(baseline3)+(float(l2_avg*l4_avg))**.5,
        rank_one_r4_bound=str(baseline4+l4_avg))


def ap4_causal(base=3):
    """All affine one-digit fibers of the vector carrier (1,j), 0<=j<4."""
    from itertools import product
    best = -1
    attaining = []
    for shifts in product(range(base),repeat=4):
        counts = [0,0]
        for a,b in product(range(base),repeat=2):
            value = 0
            for j,c in enumerate(shifts):
                value ^= (a+j*b+c) % base % 2
            counts[value] += 1
        score = max(counts)
        if score > best:
            best,attaining = score,[(shifts,counts)]
        elif score == best:
            attaining.append((shifts,counts))
    if base == 3:
        need(best == 7, 'ternary AP4 conditional maximum')
    return dict(base=base,maximum=str(F(best,base*base)),
                six_layer_bound=str(F(best,base*base)**6),
                attaining=[dict(shifts=list(s),counts=c) for s,c in attaining[:4]],
                number_attaining=len(attaining))


def carry_and_source_checks():
    from itertools import product
    carries = (-1,0,1)
    transition = [[sum(a+b-c-d == 3*old-new
                       for a,b,c,d in product(range(3),repeat=4))
                   for new in carries] for old in carries]
    allowed = [[transition[i][j] if (old-new) % 2 == 0 else 0
                for j,new in enumerate(carries)] for i,old in enumerate(carries)]
    need(transition == [[10,4,1],[16,19,16],[1,4,10]], 'full carry matrix')
    need(allowed == [[10,0,1],[0,19,0],[1,0,10]], 'even-digit carry matrix')
    weights = [F(1,6),F(2,3),F(1,6)]
    need([sum(F(x,27)*weights[j] for j,x in enumerate(row))
          for row in transition] == weights, 'carry stationary weights')
    local_fejer_bound = F(1458*38,2**26)
    need(local_fejer_bound < F(1,1000), 'uniform Fejer error budget')
    z0 = 19932305030914535211302413741624076918186732246173601755682116700
    need((115*z0+172) % 36 == 0, 'original binary coordinate integral')
    y,z = (115*z0+172)//36,z0
    need(y % 115 == 107, 'original conductor')
    max_depth = 0
    for s in [0,1,1]*10:
        need(y % 128 == s, 'fixed original binary digit')
        macro = '1101110' if s == 0 else '1110110'
        start_z = z
        for bit in macro:
            need(((z-1) & 1) == int(bit), 'literal shortcut parity')
            depth = (z & -z).bit_length()-1
            max_depth = max(depth,max_depth)
            z = 3*z//2 if bit == '1' else (z+1)//2
        need(128*z == 243*start_z+172-36*s, 'literal macro affine map')
        y = (243*y-115*s)//128
        need(36*y == 115*z+172, 'same original source throughout')
    need(max_depth == 3, 'bounded depths on fixed-source test')
    h,J = 1000,15000
    mass = (h+1)*h**(h//2)
    need(128**(J+h) > mass*243**h*2**2000, 'normal-gap integer forcing price')
    need(243**J > mass*128**(J+h), 'normal-gap positive component price')
    return dict(transition=transition,allowed=allowed,
        carry_weights=[str(w) for w in weights],
        local_fejer_error_upper=str(local_fejer_bound),
        fixed_source_macro=dict(z0=str(z0),blocks=30,max_depth=max_depth),
        normal_gap_price=dict(h=h,J=J,source_bits=2000,passed=True))


def triple_cosets(depth):
    """Exact maximum on x+y-z=delta, including every real delta."""
    n = 3**depth
    codes = [code(j, depth) for j in range(n)]
    sums = [0]*n
    for v in range(1 << depth):
        signs = [1-2*((v & c).bit_count() & 1) for c in codes]
        p = fmpz_poly(signs)
        reverse = fmpz_poly([signs[0]]+signs[:0:-1])
        product = p*p*reverse
        for i, value in enumerate(product):
            sums[(-i) % n] += int(value)
    need(all(x % (1 << depth) == 0 for x in sums), 'triple Walsh division')
    counts = [x // (1 << depth) for x in sums]
    need(all(0 <= x <= n*n for x in counts), 'triple counts')
    if depth <= 2:
        brute = [sum(codes[i] ^ codes[j] ^ codes[(i+j+k) % n] == 0
                     for i in range(n) for j in range(n)) for k in range(n)]
        need(brute == counts, 'independent triple count')
    best, at = F(-1), None
    for k in range(n):
        t0,t1,t2 = (counts[(k+j) % n] for j in range(3))
        a,b,c = F(t0-2*t1+t2,2),F(t1-t0),F(t0+t1,2)
        points = [F(0),F(1)]
        if a < 0 and 0 < -b/(2*a) < 1:
            points.append(-b/(2*a))
        for phi in points:
            value = (a*phi*phi+b*phi+c)/(n*n)
            if value > best:
                best,at = value,dict(k=k,phi=str(phi),delta=str((k+phi)/n))
    return dict(depth=depth,maximum=str(best),attaining=at)


def clip(poly, a,b,c):
    """Clip a rational polygon by a*x+b*y>=c."""
    out = []
    for p,q in zip(poly, poly[1:]+poly[:1]):
        fp,fq = a*p[0]+b*p[1]-c,a*q[0]+b*q[1]-c
        if fp >= 0:
            out.append(p)
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp/(fp-fq)
            out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
    return out


def ap4(depth):
    """First two-relation test: x,x+t,x+2t,x+3t on the two-torus."""
    from itertools import product
    n = 3**depth
    codes = [code(j, depth) for j in range(n)]
    regions = []
    for carries in product(range(2),range(3),range(4)):
        poly = [(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]
        for j,c in enumerate(carries,1):
            poly = clip(poly,F(1),F(j),F(c))
            if poly:
                poly = clip(poly,F(-1),F(-j),F(-c-1))
            if not poly:
                break
        area = abs(sum(p[0]*q[1]-q[0]*p[1]
                       for p,q in zip(poly,poly[1:]+poly[:1])))/2 if poly else F(0)
        if area:
            count = 0
            for i in range(n):
                ci = codes[i]
                for j in range(n):
                    count += (ci ^ codes[(i+j+carries[0]) % n]
                              ^ codes[(i+2*j+carries[1]) % n]
                              ^ codes[(i+3*j+carries[2]) % n]) == 0
            regions.append(dict(carries=list(carries),area=str(area),count=count))
    need(sum(F(r['area']) for r in regions) == 1, 'carry polygon partition')
    mass = sum(F(r['area'])*r['count'] for r in regions)/(n*n)
    return dict(depth=depth,mass=str(mass),regions=regions)


def run():
    out = dict(tests=[moments(d) for d in (1,2,3,4,5,6)])
    out['triple_cosets'] = [triple_cosets(d) for d in (1,2,6)]
    out['four_term_progression'] = [ap4(d) for d in (1,2,6)]
    out['four_term_progression_causal'] = [ap4_causal(base) for base in (3,5)]
    out['carry_and_source_checks'] = carry_and_source_checks()
    ns = [256,384,576,486,729]
    direction = [1,1,1,-1,-1]
    kernel = [-3,2,0,0,0]
    need(sum(a*b for a,b in zip(ns,direction)) == 1, 'signed sum one')
    need(sum(a*b for a,b in zip(ns,kernel)) == 0, 'exact alias direction')
    aliases = []
    for j in (-10,-2,-1,0,1,2,10):
        vector = [a+j*b for a,b in zip(direction,kernel)]
        need(sum(a*b for a,b in zip(ns,vector)) == 1, 'common-frequency alias')
        aliases.append(dict(j=j,vector=vector,frequency_numerator=1))
    out['actual_five_row_aliases'] = dict(frequencies=ns,aliases=aliases)
    need([row['maximum'] for row in out['triple_cosets']]
         == ['2/3', '4/9', '64/729'], 'all-real-offset triple maxima')
    need([row['mass'] for row in out['four_term_progression']]
         == ['5/9', '1/3', '43/729'], 'exact progression masses')
    need(out['four_term_progression_causal'][1]['maximum'] == '17/25',
         'quinary progression maximum')
    return out
