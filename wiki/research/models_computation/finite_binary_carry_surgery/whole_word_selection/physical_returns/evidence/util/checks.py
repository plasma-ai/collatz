"""Fixed witnesses and exact checks, active also under python -O."""

from fractions import Fraction as F
from math import gcd


SOURCE5 = '111111011101101001011110000'
SOURCE71 = '111011111010101110100011100'
WORD65 = '01110111101110110111110111110110001100110011111100011001101101000'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def num(w, m=3):
    out = 0
    for i, bit in enumerate(w):
        if bit == '1':
            out = m*out + 2**i
    return out


def divisor(w, m=3):
    return 2**len(w)-m**w.count('1')


def phases(w, s=1, m=3):
    x = initial = F(s*num(w,m),divisor(w,m))
    out = []
    for bit in w:
        require(x.denominator % 2 == 1 and x.numerator % 2 == int(bit),
                'literal fixed-word parity')
        out.append(x)
        x = (m*x+s)/2 if bit == '1' else x/2
    require(x == initial, 'literal fixed-word closure')
    return out


def native(w, s=1, m=3):
    xs = phases(w,s,m)
    require(all(x.denominator == 1 and x > 0 for x in xs),
            'every native phase is a positive integer')
    return [int(x) for x in xs]


def word(xs):
    return ''.join(str(x % 2) for x in xs)


def under_cap(start, s, cap, m=3):
    """Decide every trajectory in the specified finite label domain."""
    seen, path = {}, []
    x = start
    while 0 < x < cap and x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = (m*x+s)//2 if x % 2 else x//2
    if x in seen:
        cut = seen[x]
        return 'cycle', path[:cut], path[cut:]
    return 'exit', path, [x]


def bounded_cycles(s, cap, m=3):
    done, cycles = set(), []
    for start in range(1,cap):
        path, at = [], {}
        x = start
        while 0 < x < cap and x not in done and x not in at:
            at[x] = len(path)
            path.append(x)
            x = (m*x+s)//2 if x % 2 else x//2
        if x in at:
            cyc = path[at[x]:]
            pivot = cyc.index(min(cyc))
            cycles.append(cyc[pivot:]+cyc[:pivot])
        done.update(path)
    require(len(done) == cap-1, 'every label in the strict bounded graph visited')
    return sorted(cycles,key=max)


def cycle_records(cycles):
    return sorted((min(c),max(c),len(c),sum(x % 2 for x in c)) for c in cycles)


def pure_trials(source, s, m=3, normalized=False, anchor_only=False):
    n = max(x for x in source if x % 2)
    if normalized:
        require(s > 0, 'positive offset for normalized calibration')
        radius = min(F(min(source),s)-1,(F(n,s)-1)/2).__floor__()
        scale = s
    else:
        radius = min(min(source)-1,(n-1)//2)
        scale = 1
    successes, counts = [], {}
    anchors = [n] if anchor_only else [x for x in source if x % 2]
    for anchor in anchors:
        for b in range(-radius,radius+1):
            z = anchor-scale*b
            require(z > 0, 'source radius gives positive seed numerator')
            e = (z & -z).bit_length()-1
            y = z >> e
            if not 1 < y < n:
                continue
            status, tail, target = under_cap(y,s,max(source),m)
            key = status if status != 'cycle' else ('tail' if tail else 'pure')
            counts[key] = counts.get(key,0)+1
            if status == 'cycle' and not tail:
                require(max(x for x in target if x % 2) < n,
                        'accepted strict shortcut cap implies strict odd cap')
                successes.append((anchor,b,e,y,target))
    return radius, successes, counts


def affine_checks():
    w,v = '101010','111000'
    require(native(w,37)[0] == 37 and native(v,37)[0] == 19,
            'native affine coefficient counterexample')
    require(phases(w)[0] == 1 and phases(v)[0] == F(19,37),
            'unrestricted rational affine coefficients do not transfer unit integrality')
    w,v = '1000','111100111111011011010000'
    d,dv,sw,sv = divisor(w),divisor(v),num(w),num(v)
    require((d,dv,sw,sv) == (13,2428309,1,24469883),
            'nonproportional full-cofactor witness')
    require(dv == 13*186793 and sv == (dv//13)*(sw+10*d),
            'entire cofactor supplied by the affine word identity')
    require(len(w)*v.count('1')-len(v)*w.count('1') == 36,
            'different source and target densities')
    require(native(v,13)[0] == 131 and phases(v)[0] == phases(w)[0]+10,
            'literal nonproportional affine relation')
    require(phases('1100100',1,5)[0] == 17 and phases('1010100',1,5)[0] == F(61,3),
            'unpaid arbitrary swap is not an integral target')
    require(num('01',5)-num('10',5) == 1 and
            num('1010100',5)-num('1100100',5) == 10,
            'local swap defect must include its whole-word factor')
    print('full-cofactor witness and affine coefficient counterexample reconstructed')


def return_checks():
    source = native(SOURCE5,5)
    d,sw = divisor(SOURCE5),num(SOURCE5)
    n = max(x for x in source if x % 2)
    require((len(source),sum(x % 2 for x in source),min(source),max(source),n)
            == (27,17,187,4162,2773), 'complete offset5 source')
    require((d,sw) == (5077565,189900931), 'whole source divisor and numerator')
    require(min(source) > 3*5, 'source normalized minimum above 3')
    target = native('11010',5)
    require(target == [23,37,58,29,46], 'every target phase and parity')
    require(187-5*19 == 4*23 and 4*d*23 == 5*(sw-19*d),
            'pure seed and full-divisor identity')
    require(max(target) == 58 < max(source) and min(target) > 3*5,
            'complete cap and normalized target minimum')
    require(17*5-3*27 == 4 and 2*3-5 == 1,
            'nonzero synchronized exponent drift and positive target excess')
    radius,accepted,counts = pure_trials(source,5,normalized=True,anchor_only=True)
    require(radius == 36 and not accepted and counts == {'tail':32,'exit':22},
            'all 73 normalized maximum-anchor translations decided')
    radius,accepted,counts = pure_trials(source,5,normalized=True)
    require(radius == 36 and len(accepted) == 18 and
            counts == {'tail':886,'exit':313,'pure':18},
            'complete all-phase normalized seed domain')
    require((187,19,2,23,target) in accepted, 'specific pure witness among accepted seeds')
    status,tail,cyc = under_cap(737,5,4162)
    require(status == 'cycle' and tail == [737,1108,554,277,418,209,316,158,79,121,184,92]
            and cyc == [46,23,37,58,29], 'maximum-anchor eventual return with a strict tail')
    require(n+5*35 == 4*737, 'eventual seed uses integral normalized shift')
    u = word(tail)
    coefficient = 4*num(u)+3**u.count('1')*35
    pivot = source.index(n)
    wn = SOURCE5[pivot:]+SOURCE5[:pivot]
    require((u.count('1'),coefficient) == (5,15965), 'prefix coefficient certificate')
    require(16384*d*num(word(cyc)) == divisor(word(cyc))*(243*num(wn)+15965*d),
            'eventual prefix pays full target divisor')
    lower = cycle_records(bounded_cycles(5,4162))
    require(lower == [(1,4,3,1),(5,10,2,1),(19,76,5,3),(23,58,5,3)],
            'complete strict lower graph at offset5')
    require(all(27*k != 17*p for _,_,p,k in lower),
            'no smaller same-density output at any winding')
    source71 = native(SOURCE71,71)
    require((min(source71),max(source71),len(source71),sum(x % 2 for x in source71))
            == (3985,52174,27,17), 'complete offset71 source')
    lower71 = cycle_records(bounded_cycles(71,52174))
    require(lower71 == [(29,262,10,5),(31,496,10,5),(71,142,2,1)],
            'complete strict lower graph at offset71')
    require(min(source71) > 3*71 and all(a <= 71 and 2*k-p == 0 for a,_,p,k in lower71),
            'native positive source window does not force a unit-compatible lower word')
    target71 = native('1011110000',71)
    require(target71 == [31,82,41,97,181,307,496,248,124,62], 'physical offset71 output')
    require(34759-3015 == 2**10*31 and 781*31 == 71*341,
            'raw carry and full modulus in offset71 example')
    require(17*10-5*27 == 35 and 26087-2**10*41 == -15897,
            'physical return can leave the old collar with nonzero drift')
    print('offset5 seed counts', counts, 'lower cycles', lower)
    print('offset71 lower cycles', lower71)


def rotation_defects(w):
    rots = [w[i:]+w[:i] for i in range(len(w))]
    ss = [num(r) for r in rots]
    records = []
    raw_gcd,flank_gcd = 0,0
    for i in range(len(w)):
        for j in range(i):
            diff = abs(ss[i]-ss[j])
            raw_gcd = gcd(raw_gcd,diff)
            if not diff:
                continue
            pre,suf = 0,0
            while pre < len(w) and rots[i][pre] == rots[j][pre]:
                pre += 1
            require(pre < len(w), 'distinct numerator implies distinct rotation')
            while suf < len(w)-pre and rots[i][-suf-1] == rots[j][-suf-1]:
                suf += 1
            h = rots[i][len(w)-suf:].count('1') if suf else 0
            factor = 2**pre*3**h
            require(diff % factor == 0, 'exact common-flank factor')
            delta = diff//factor
            flank_gcd = gcd(flank_gcd,delta)
            records.append((delta,j,i,pre,suf,h))
    require(raw_gcd == flank_gcd == gcd(divisor(w),ss[0]),
            'complete rotation gcd equals original source gcd')
    return ss,records


def defect_checks():
    for w in ['10','101010','11100','1100',SOURCE5,'11010']:
        rotation_defects(w)
    d,sw = divisor(WORD65),num(WORD65)
    xs,records = rotation_defects(WORD65)
    require((len(WORD65),WORD65.count('1'),d,sw)
            == (65,41,420491770248316829,137924565802269063254),
            'fixed 65-letter input')
    require(len(records) == 2080 and
            min(records) == (685339331315819791,14,20,11,0,0),
            'all pairs checked and exact minimum flank defect')
    require(all(row[0] > d for row in records), 'every nonzero flank defect exceeds D')
    require((min(xs),max(xs)) == (68962282901134531627,18312018059943927052600),
            'complete fixed-word phase extrema')
    require(min(xs) > 164*d and max(xs) < 43550*d and gcd(d,sw) == 1,
            'high normalized minimum and nonunit conductor')
    require(xs == native(WORD65,d), 'every rotated numerator is the corresponding native phase')
    cap = max(xs)
    lo,hi = (1-sw+d-1)//d,(cap-1-sw)//d
    require((lo,hi,hi-lo+1) == (-328,43221,43550), 'complete stated integer-translation range')
    accepted = []
    for b in range(lo,hi+1):
        y = initial = sw+b*d
        ones = 0
        for _ in range(65):
            if not 0 < y < cap:
                break
            ones += y % 2
            y = (3*y+d)//2 if y % 2 else y//2
        else:
            if y == initial and ones == 41:
                accepted.append(b)
    require(not accepted, 'no strict same-period translated return at the specified cut')
    print('65-letter all-pair minimum', min(records), 'translation range', (lo,hi))


def control_checks():
    fixtures = [
        (3,1,[1,2]),
        (3,-1,[5,7,10]),
        (3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
        (5,1,[13,33,83,208,104,52,26]),
        (5,1,[17,43,108,54,27,68,34]),
    ]
    expected_nonterminal = [0,0,20,5,0]
    for (m,s,source),expected in zip(fixtures,expected_nonterminal):
        require(native(word(source),s,m) == source, 'complete native control source')
        _,accepted,counts = pure_trials(source,s,m)
        nonterminal = [row for row in accepted if min(row[-1]) > 1]
        require(len(nonterminal) == expected, 'exact stated nonterminal pure-control count')
        print('control',m,s,min(source),counts,'nonterminal',len(nonterminal))
    require(49-9 == 8*5 and under_cap(5,5,76) == ('cycle',[],[5,10]),
            'raw native carry can change conductor to terminal')
    require(F(9,5).denominator == 5, 'raw native carry is not an integral normalized shift')
    require(3*49+5 == 4*(3*11+5) and under_cap(11,5,76)
            == ('exit',[11,19,31,49],[76]), 'inverse-lift seed rejoins source and exits')
    require(3*29+1 == 4*(3*7+1), 'same inverse-lift identity at unit offset')
    require(53 % 12 == 5 and 53+11 == 64 and under_cap(1,1,80)
            == ('cycle',[],[1,2]), 'local unit terminal seed, without source closure')
    # Integer rebasing and its rational-source failure.
    for x in [1,2,3,5,17,27,53]:
        for b in range(1-x,30):
            y,eps,eta = x+b,x % 2,(x+b) % 2
            numerator = 3**eta*b+(3**eta-3**eps)*x+eta-eps
            require(numerator % 2 == 0, 'ordinary integer rebase preserves integrality')
            tx = (3*x+1)//2 if eps else x//2
            ty = (3*y+1)//2 if eta else y//2
            require(tx+numerator//2 == ty, 'exact ordinary rebase recurrence')
    require((F(1)-2*F(19,5)-1)/2 == F(-19,5),
            'integral rebase lattice need not persist for a rational source')
