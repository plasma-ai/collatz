"""Separate integer frontier and native positive-cycle pumping tests."""
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / 'output'
CORPUS = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
N0, P = 181549864782, 188286357654
SOURCE = 'OOE'*10+'EOOO'


def need(ok, text):
    if not ok:
        raise RuntimeError(text)


def v3(n):
    need(n != 0, 'finite valuation input')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def frontier():
    # Independent numerator recurrence with denominator 2^(34-level).
    states = [(383742806391, 0, '')]
    counts, maxima, minima = [], [], []
    for level in range(35):
        counts.append(len(states))
        maxima.append(max(o for _, o, _ in states))
        minima.append(str(min(F(a, 2**(34-level)) for a, _, _ in states)))
        for a, o, _ in states:
            need(a >= 2**(34-level), 'all finite anchor values at least one')
            need(2**level*3**23 >= 2**34*3**o,
                 'no strict leading gain in first 34 letters')
        if level == 34:
            break
        nxt = []
        for a, o, w in states:
            nxt.append((a-2**(33-level), o, w+'E'))
            if a % 3 == 0:
                nxt.append((a//3, o+1, w+'O'))
        states = nxt
    primary = json.loads((ROOT/'anchor_frontier.json').read_text())
    need(counts == primary['depth_counts'], 'independent complete frontier counts')
    need(minima == primary['minimum_anchor_by_depth'], 'independent minima')
    # Minimum coefficient for every small endpoint. Extra visits on the
    # positive 1,2 cycle multiply the coefficient by 4/3, hence cannot improve.
    best = {}
    witnesses = {}
    for endpoint in range(1, 8):
        h, word, seen = endpoint, '', set()
        while h not in seen:
            seen.add(h)
            for a, o, prefix in states:
                if a != h:
                    continue
                inv = word[::-1]
                ell = 34 + len(inv)
                oo = o + inv.count('O')
                ratio = F(2**(ell-34)*3**23, 3**oo)
                if endpoint not in best or ratio < best[endpoint]:
                    best[endpoint] = ratio
                    witnesses[endpoint] = prefix+inv
            if h % 2 == 0:
                h = 3*h//2
                word += 'O'
            else:
                h = (h+1)//2
                word += 'E'
    need(best[1] == 1, 'original reconstruction at anchor one')
    need(all(best[a] >= 2 for a in range(2,8)), 'first-crossing price obstruction')
    need(best[2] == 2 and best[4] == F(16,3), 'all-height canonical anchor endpoints')
    return dict(depth_counts=counts, max_odd= maxima, total_states=sum(counts),
                minima=minima, small_endpoint_min_ratios={str(k):str(v) for k,v in best.items()},
                small_endpoint_words=witnesses)


def nmod(j, digits):
    d = 3**23
    modulus = 3**digits
    numerator = 2**36*pow(2, N0+P*j, d*modulus)+17*2**30
    need(numerator % d == 0, 'ordinary exponent progression')
    return (numerator//d-5) % modulus


def unit_state(j):
    digits = 8
    while nmod(j, digits) == 0:
        digits *= 2
        need(digits <= 512, 'bounded test valuation')
    k = v3(nmod(j,digits))
    digits = 8
    while True:
        mm = nmod(j, k+digits)//3**k
        a = (pow(4,k,3**digits)*mm+1) % 3**digits
        if a:
            return k, v3(a)
        digits *= 2
        need(digits <= 512, 'bounded test terminal valuation')


def least_r(k):
    r = 0
    while 2**(r+1+2*k) >= 3**(r+k):
        r += 1
    return r


def lift_target(target, digits):
    need(target % 3 == 0, 'target in the image of the exponent progression')
    j, modulus = 0, 1
    for depth in range(2,digits+1):
        hits = [j+t*modulus for t in range(3)
                if nmod(j+t*modulus, depth) == target % 3**depth]
        need(len(hits) == 1, 'unique ordinary ternary exponent lift')
        j, modulus = hits[0], 3*modulus
    return j, modulus


def replay(word, j):
    nn = N0+P*j
    u,b,d = 1,0,1
    for c in word:
        u,b,d = (2*u,2*b+d,d) if c == 'E' else (2*u,2*b,3*d)
        need((4*u*pow(2,nn,d)-4*u-b)%d == 0, 'native whole divisor')
        need(nn > (4*u+b).bit_length()+2, 'positive native source at each prefix')
    L = d*2**36-4*u*3**23
    K = d*(17*2**30-4*3**23)+(4*u+b)*3**23
    need(nn > abs(K).bit_length()+2, 'exact actual price sign')
    mod3 = ((4*u*pow(2,nn,3*d)-4*u-b)//d)%3
    need(L > 0 and word.endswith('O') and mod3 != 0, 'strict canonical original payment')
    return dict(e=word.count('E'), o=word.count('O'), length=len(word), L=L, K=K)


def pumping(check):
    bridge = check['small_endpoint_words'][2]
    need(len(bridge) == 35 and bridge.count('O') == 23, 'rank 2R bridge')
    rows = []
    for k in range(1,33):
        r = least_r(k)
        modulus = 3**r
        base = (-pow(4**k,-1,modulus)) % modulus
        m = next(base+t*modulus for t in range(3) if v3(4**k*(base+t*modulus)+1)==r)
        target = 3**k*m
        j, modj = lift_target(target,k+r+1)
        need(unit_state(j) == (k,r), 'native pump valuation')
        word = bridge+'EO'*k+'O'*r
        witness = replay(word,j)
        ratio = F(2**(r+1+2*k),3**(r+k))
        constant = F(2**(r+1),3**r)
        need(ratio<1 and constant<1, 'symbolic all-height strict price')
        rows.append(dict(k=k,r=r,j=j,j_modulus=modj,ratio=str(ratio),
                         constant=str(constant),witness=witness))
    inputs = json.loads((CORPUS/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/assets/native_inputs.json').read_text())
    fixed = []
    for label,j in [('j0',0),('j8',8)]+[(x,inputs[x]) for x in ('paid_j','eoe_j','ee_j')]:
        k,t = unit_state(j)
        fixed.append(dict(label=label,k=k,t=t,required=least_r(k),paid=t>=least_r(k)))
    # An actual ordinary counter-cylinder to universal pumping: t=0.
    j,modj = lift_target(3,3)
    need(unit_state(j)==(1,0), 'ordinary unpaying pump control')
    alternative = []
    suffix = 'OOEEOOEOOOOO'
    for k in (1,2,3):
        modulus = 3**9
        base = (41*pow(256*4**k,-1,modulus)) % modulus
        m = next(base+s*modulus for s in range(3)
                 if v3(256*4**k*(base+s*modulus)-41)==9)
        jj,mm = lift_target(3**k*m,k+10)
        word = bridge+'EO'*k+suffix
        witness = replay(word,jj)
        need(unit_state(jj)==(k,3), 'signed suffix stays in the t=3 branch')
        alternative.append(dict(k=k,j=jj,modulus=mm,
                                ratio=str(F(2**(13+2*k),3**(9+k))),
                                constant=str(-F(1312,19683)),witness=witness))
    need(F(2**21,3**13)>1, 'fixed signed suffix does not pay k=4 asymptotically')
    return dict(bridge=bridge,unbounded_family_tests=rows,fixed_inputs=fixed,
                uncovered_ordinary_class=dict(j=j,modulus=modj,k=1,t=0),
                signed_suffix=suffix,signed_suffix_tests=alternative)


def controls():
    def word_aff(word,a,c):
        p,q,d=1,0,1
        for x in word:
            if x=='O': p,q=a*p,a*q+c*d
            d*=2
        return p,q,d
    # Literal source/donor identity uses 3, and the sign changes its bridge.
    source=word_aff('OOEO',3,1)
    donor=word_aff('OOOEE',3,1)
    need(source==(27,23,16) and donor==(27,19,32), 'native bridge coefficients')
    aa,cc,dd=word_aff(SOURCE,3,1)
    need((aa,cc,dd)==(3**23,366562937207,2**34), 'exact 34-letter source affine map')
    need(cc+2**34==383742806391, 'ternary anchor constant')
    need(cc-452462283127==-5*2**34, 'actual cut H0=4*2^N-4')
    def native(n,word,a,c):
        for x in word:
            need((n%2==1)==(x=='O'), 'control native word')
            n=(a*n+c)//2 if x=='O' else n//2
        return n
    need(native(11,'OOEO',3,1)==native(23,'OOOEE',3,1), '+1 native bridge')
    binary_residue=(-452462283127*pow(3**23,-1,2**34))%(2**34)
    native(binary_residue,SOURCE,3,1)
    need(binary_residue%16==11, 'source bridge guard throughout progression')
    need(native(5,'OOEO',3,-1)==native(9,'OOOEE',3,-1), '-1 changed-sign bridge')
    # On the 3x-1 control cycle source5 has k=0 and v3(5-1)=0: no pump payment.
    need(v3(5)==0 and v3(5-1)==0, '-1 cycle remains unpaid')
    s5=word_aff('OOEO',5,1); d5=word_aff('OOOEE',5,1)
    beta=F(2*s5[1]-d5[1],d5[0])
    need(beta==F(47,125), '5x+1 bridge requires nonintegral translation')
    cycles = []
    for a,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        n=start; values=[]
        while n not in values and len(values)<100:
            values.append(n)
            n=(a*n+c)//2 if n%2 else n//2
        need(n==start, 'literal positive control cycle')
        cycles.append(dict(multiplier=a,sign=c,source=start,cycle=values))
    return dict(plus_bridge=[source,donor],minus_cycle_source=5,cycles=cycles,
                five_multiplier_required_translation=str(beta),
                role='Local priced classes do not assert an all-orbit control-map supplier.')


def main():
    f=frontier()
    p=pumping(f)
    out=dict(independent_frontier=f,pumping=p,controls=controls())
    (ROOT/'frontier_validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print('frontier exact',f['total_states'],f['small_endpoint_min_ratios'],flush=True)
    print('unbounded pump tests',len(p['unbounded_family_tests']),flush=True)
    print('fixed',json.dumps(p['fixed_inputs']),flush=True)
    print('uncovered',p['uncovered_ordinary_class'],flush=True)
    print('signed suffix tests',[(r['k'],r['ratio']) for r in p['signed_suffix_tests']],flush=True)
    print('controls',out['controls'],flush=True)


if __name__=='__main__':
    main()
