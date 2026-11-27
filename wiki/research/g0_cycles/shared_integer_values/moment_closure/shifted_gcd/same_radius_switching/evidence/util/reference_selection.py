"""Exact tests for source-conditioned reference selection.

No cycle census or actual-constant cycle exclusion is asserted.  All ordinary
cycles below have their changed offset explicitly retained.  The two adjacent
period-radius least sources, and both complete futures, are checked separately.
"""
from .checks import require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(0)
K = 1551848006402113504948370330097145984603738386486617026684794267558205
C = K // 5


def data(w, s0=422, r0=266, prime=3):
    p, q, ss = 1, 1, 0
    for x in w:
        aa, bb = prime**(r0+x), 2**(s0+x)
        p, q, ss = aa*p, bb*q, aa*ss+bb*q
    return p, q, ss


def fixed(w, c, s0=422, r0=266, prime=3):
    p, q, ss = data(w, s0, r0, prime)
    require(q > p, 'reference selection: q > p')
    return F(c*ss, q-p)


def rotate(w, i):
    i %= len(w)
    return w[i:]+w[:i]


def val(n, p):
    require(n, 'reference selection: n')
    n, e = abs(n), 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def context(w, i, j):
    return tuple(w[(i+t) % len(w)] for t in range(-j, j+1))


def residue(w, i, j, c, s0=422, r0=266):
    future = [w[(i+t) % len(w)] for t in range(j+1)]
    rr, ee = 2**(s0+future[-1]), s0+future[-1]+1
    for x in reversed(future[:-1]):
        rr = ((rr-c)*pow(3, -(r0+x), 2**ee) % 2**ee) << (s0+x)
        ee += s0+x
    m2 = 2**ee
    m3, r3 = 3**r0, c % 3**r0
    for t in range(-j, 0):
        x = w[(i+t) % len(w)]
        m3 *= 3**(r0+x)
        r3 = (c+3**(r0+x)*r3*pow(2, -(s0+x), m3)) % m3
    return rr+m2*((r3-rr)*pow(m2, -1, m3) % m3), m2*m3


def check_future(z, letters, c, s0=422, r0=266):
    require(z.denominator == 1, 'reference selection: z.denominator == 1')
    z = int(z)
    for x in letters:
        require(val(z, 2) == s0+x, 'reference selection: val(z, 2) == s0+x')
        z = 3**(r0+x)*(z//2**(s0+x))+c
    return z


def swapped(w, k):
    require(w[k] != w[k+1], 'reference selection: w[k] != w[k+1]')
    return w[:k]+(w[k+1], w[k])+w[k+2:]


def endpoint_valuations():
    # Same length and weight. First/last mismatches fix the exact valuations;
    # all intermediate cancellation is retained in the coprime residual H.
    rows = []
    for s0, r0, maxlen in ((2, 1, 8), (422, 266, 6)):
        tested = 0
        for n in range(2, maxlen+1):
            for weight in range(1, n):
                words = [w for w in product((0, 1), repeat=n) if sum(w) == weight]
                cache = {w: data(w, s0, r0) for w in words}
                for w, v in combinations(words, 2):
                    p, q, sw = cache[w]
                    pp, qq, sv = cache[v]
                    require((p, q) == (pp, qq), 'reference selection: (p, q) == (pp, qq)')
                    h = next(i for i in range(n) if w[i] != v[i])
                    ell = max(i for i in range(n) if w[i] != v[i])
                    e2 = s0+sum(s0+x for x in w[:h])
                    e3 = r0+sum(r0+x for x in w[ell+1:])
                    delta = sv-sw
                    require(val(delta, 2) == e2 and val(delta, 3) == e3, 'reference selection: val(delta, 2) == e2 and val(delta, 3) == e3')
                    if q > p:
                        require(gcd(q-p, 6) == 1, 'reference selection: gcd(q-p, 6) == 1')
                    tested += 1
        rows.append(dict(s0=s0, r0=r0, maxlen=maxlen, pairs=tested))
    return rows


def source_reference_tests(w, s0=422, r0=266):
    # At the actual slopes, retain one explicit CHANGED-C ordinary cycle.
    # Repeat its word three times before editing: at radius m-1 there is no
    # unprotected position in a reference of length m.
    p, q, ss = data(w, s0, r0)
    d = q-p
    c = d//gcd(d, ss)
    m, j = len(w), len(w)-1
    base = w*3
    p3, q3, ss3 = data(base, s0, r0)
    d3 = q3-p3
    require(fixed(base, c, s0, r0) == fixed(w, c, s0, r0), 'reference selection: fixed(base, c, s0, r0) == fixed(w, c, s0, r0)')
    sources = []
    for i in (0, 1):
        z = fixed(rotate(w, i), c, s0, r0)
        rho, mm = residue(w, i, j, c, s0, r0)
        require(z.denominator == 1 and int(z) == rho and 5*z < mm, 'reference selection: z.denominator == 1 and int(z) == rho and 5*z < mm')
        # Complete old/new futures of the SAME source, not independent lifts.
        check_future(z, rotate(w, i), c, s0, r0)
        sources.append((int(z), mm))
    require(check_future(F(sources[0][0]), w[:1], c, s0, r0) == sources[1][0], 'reference selection: check_future(F(sources[0][0]), w[:1], c, s0, r0) == sources[1][0]')
    # The shortest compatible periodic reference at period radius is the
    # actual primitive word.  Its coordinate is ZERO, including at q=1.
    for length in range(1, m):
        for candidate in product((0, 1), repeat=length):
            require(context(candidate, 0, j) != context(w, 0, j), 'reference selection: context(candidate, 0, j) != context(w, 0, j)')
    shortest = [candidate for candidate in product((0, 1), repeat=m)
                if context(candidate, 0, j) == context(w, 0, j)]
    require(shortest == [w], 'reference selection: shortest == [w]')
    for i, (z, mm) in enumerate(sources):
        exact_ref = fixed(rotate(w, i), c, s0, r0)
        require(exact_ref.denominator == 1 and exact_ref == z, 'reference selection: exact_ref.denominator == 1 and exact_ref == z')
    free = tuple(range(m+1, 2*m+1))
    require(len(free) == m, 'reference selection: len(free) == m')
    one_swaps = []
    for k in free[:-1]:
        if base[k] == base[k+1]:
            continue
        v = swapped(base, k)
        pv, qv, sv = data(v, s0, r0)
        require((pv, qv) == (p3, q3), 'reference selection: (pv, qv) == (p3, q3)')
        sign = 1 if base[k] else -1
        pp, qp, _ = data(base[:k], s0, r0)
        pt, qt, _ = data(base[k+2:], s0, r0)
        require(sv-ss3 == sign*3**r0*2**s0*qp*pt, 'reference selection: sv-ss3 == sign*3**r0*2**s0*qp*pt')
        g = gcd(d3, c)
        require(gcd(d3, c*sv) == g, 'reference selection: gcd(d3, c*sv) == g')
        coords = []
        for i, (z, mm) in enumerate(sources):
            require(context(v, i, j) == context(w, i, j), 'reference selection: context(v, i, j) == context(w, i, j)')
            zz = fixed(rotate(v, i), c, s0, r0)
            require(zz.denominator == d3//g, 'reference selection: zz.denominator == d3//g')
            coord = F(zz.denominator*z-zz.numerator, mm)
            require(coord.denominator == 1 and coord != 0, 'reference selection: coord.denominator == 1 and coord != 0')
            rw, rv = rotate(base, i), rotate(v, i)
            sw, svv = data(rw, s0, r0)[2], data(rv, s0, r0)[2]
            require(coord == -F(c*(svv-sw), g*mm), 'reference selection: coord == -F(c*(svv-sw), g*mm)')
            coords.append(dict(phase=i, bits=abs(int(coord)).bit_length(),
                               v2=val(int(coord),2), v3=val(int(coord),3)))
        # The reference at the new phase is the rotation of this reference:
        # defect is zero, and both integer coordinates satisfy the same edge.
        old = fixed(v, c, s0, r0)
        new = fixed(rotate(v, 1), c, s0, r0)
        k0 = F(old.denominator*sources[0][0]-old.numerator, sources[0][1])
        k1 = F(new.denominator*sources[1][0]-new.numerator, sources[1][1])
        gamma = F(3**(r0+w[-j % m]), 2**(s0+w[(j+1) % m]))
        require(k1 == gamma*k0, 'reference selection: k1 == gamma*k0')
        one_swaps.append(dict(index=k, word=''.join(map(str,v)), coords=coords,
                              reduced_denominator_bits=old.denominator.bit_length()))

    # Best repair: all count-preserving completions of the unprotected block,
    # rather than imposing one sign or pretending multiple swaps stay monomial.
    weight = sum(base[k] for k in free)
    completions = []
    for bits in product((0, 1), repeat=m):
        if sum(bits) != weight:
            continue
        v = base[:free[0]]+bits+base[free[-1]+1:]
        if v == base:
            continue
        delta = data(v, s0, r0)[2]-ss3
        u, vv = val(delta, 2), val(delta, 3)
        hh = delta//(2**u*3**vv)
        require(gcd(hh, 6) == 1, 'reference selection: gcd(hh, 6) == 1')
        g = gcd(d3, c*hh)
        zz = fixed(v, c, s0, r0)
        require(gcd(d3, c*data(v,s0,r0)[2]) == g, 'reference selection: gcd(d3, c*data(v,s0,r0)[2]) == g')
        require(zz.denominator == d3//g, 'reference selection: zz.denominator == d3//g')
        coords = []
        for i, (z, mm) in enumerate(sources):
            require(context(v,i,j) == context(w,i,j), 'reference selection: context(v,i,j) == context(w,i,j)')
            rr = fixed(rotate(v,i),c,s0,r0)
            kk = F(rr.denominator*z-rr.numerator,mm)
            require(kk.denominator == 1 and kk != 0, 'reference selection: kk.denominator == 1 and kk != 0')
            coords.append(int(kk))
        # Record exact inputs and diagnostics; no universal selector inferred.
        completions.append(dict(word=''.join(map(str,v)), residual_H=str(hh),
                                cancellation_over_single=g//gcd(d3,c),
                                coordinate_bits=[abs(k).bit_length() for k in coords],
                                coordinate_v2=[val(k,2) for k in coords],
                                coordinate_v3=[val(k,3) for k in coords],
                                maximum_coordinate=str(max(map(abs,coords)))))
    best = min(completions,key=lambda row:int(row['maximum_coordinate']))
    if w == (0,0,1,1):
        require(best['cancellation_over_single'] == 1, "reference selection: best['cancellation_over_single'] == 1")
        require(all(int(row['maximum_coordinate']) > int(best['maximum_coordinate'])
                   for row in completions if row['cancellation_over_single'] == 7), "reference selection: all(int(row['maximum_coordinate']) > int(best['maximum_coordinate']) for row in completions if row['cancellation_over_single'] == 7)")
    return dict(word=''.join(map(str,w)), changed_offset=str(c),
                s0=s0,r0=r0,radius=j,reference_length=len(base),
                source_bits=[z.bit_length() for z,mm in sources],
                shortest_reference_is_original_with_zero_coordinate=True,
                both_sources_least=True,both_sources_in_lowest_fifth=True,
                full_next_future_and_same_source_checked=True,
                one_swaps=one_swaps,completions=completions,
                best_completion=best,
                maximum_extra_cancellation=max(r['cancellation_over_single'] for r in completions))


def padded_reference_tests():
    report=[]
    for s0,r0,w in ((2,1,(0,1)),(422,266,(0,0,1,0,1))):
        p,q,ss=data(w,s0,r0)
        c=(q-p)//gcd(q-p,ss)
        z=fixed(w,c,s0,r0)
        require(z.denominator==1, 'reference selection: z.denominator==1')
        # v differs from w in one adjacent interchange; v^p is not asserted
        # to be the actual future. Prefix/suffix copies of w preserve contexts.
        k=next(i for i in range(len(w)-1) if w[i]!=w[i+1])
        v=swapped(w,k)
        delta_v=c*(data(v,s0,r0)[2]-ss)
        rows=[]
        for left in (2,3):
            for right in (1,2,3,4):
                ref=w*left+v+w*right
                D=q**(left+right+1)-p**(left+right+1)
                exact_num=p**right*q**left*delta_v
                rr=fixed(ref,c,s0,r0)
                require(rr-z==F(exact_num,D), 'reference selection: rr-z==F(exact_num,D)')
                g=gcd(D,delta_v)
                require(g==gcd(D,c), 'reference selection: g==gcd(D,c)')
                require(rr.denominator==D//g, 'reference selection: rr.denominator==D//g')
                require(rr.denominator*abs(rr-z)==abs(exact_num)//g, 'reference selection: rr.denominator*abs(rr-z)==abs(exact_num)//g')
                rho,mm=residue(w,0,len(w)-1,c,s0,r0)
                require(z==rho and context(ref,0,len(w)-1)==context(w,0,len(w)-1), 'reference selection: z==rho and context(ref,0,len(w)-1)==context(w,0,len(w)-1)')
                coord=F(rr.denominator*z-rr.numerator,mm)
                require(coord.denominator==1 and coord!=0, 'reference selection: coord.denominator==1 and coord!=0')
                # The extra prefix copy also preserves the appended input
                # in the next context; one copy need not do so for the toy V.
                z1=fixed(rotate(w,1),c,s0,r0)
                rho1,mm1=residue(w,1,len(w)-1,c,s0,r0)
                require(z1==rho1 and context(ref,1,len(w)-1)==context(w,1,len(w)-1), 'reference selection: z1==rho1 and context(ref,1,len(w)-1)==context(w,1,len(w)-1)')
                rr1=fixed(rotate(ref,1),c,s0,r0)
                coord1=F(rr1.denominator*z1-rr1.numerator,mm1)
                require(rr1.denominator==rr.denominator and coord1.denominator==1, 'reference selection: rr1.denominator==rr.denominator and coord1.denominator==1')
                gamma=F(3**(r0+w[1]),2**(s0+w[0]))
                require(coord1==gamma*coord, 'reference selection: coord1==gamma*coord')
                require(check_future(z,w[:1],c,s0,r0)==z1, 'reference selection: check_future(z,w[:1],c,s0,r0)==z1')
                check_future(z,w,c,s0,r0)
                check_future(z1,rotate(w,1),c,s0,r0)
                rows.append(dict(left=left,right=right,
                                 real_error_num=str(abs(rr-z).numerator),
                                 real_error_den=str(abs(rr-z).denominator),
                                 coordinate_bits=abs(int(coord)).bit_length(),
                                 coordinate_abs=str(abs(int(coord))),
                                 next_coordinate_bits=abs(int(coord1)).bit_length(),
                                 next_coordinate_abs=str(abs(int(coord1))),
                                 both_contexts_and_futures_checked=True,
                                 canceled_divisor_bits=g.bit_length()))
        for left in (2,3):
            chunk=[row for row in rows if row['left']==left]
            for a,b in zip(chunk,chunk[1:]):
                require(F(int(a['real_error_num']),int(a['real_error_den']))>F(int(b['real_error_num']),int(b['real_error_den'])), "reference selection: F(int(a['real_error_num']),int(a['real_error_den']))>F(int(b['real_error_num']),int(b['real_error_den']))")
                require(int(a['coordinate_abs'])<int(b['coordinate_abs']), "reference selection: int(a['coordinate_abs'])<int(b['coordinate_abs'])")
        report.append(dict(s0=s0,r0=r0,word=''.join(map(str,w)),
                           changed_offset=str(c),rows=rows))
    return report


def positive_three_control():
    # For multiplier 5 the adjacent interchange has an extra factor (5-2)=3.
    # A concrete ordinary changed-system control has cancellation of that 3.
    w=(0,0,1)
    v=swapped(w,1)
    p,q,ss=data(w,3,1,5)
    d=q-p
    c=d//gcd(d,ss)
    sv=data(v,3,1,5)[2]
    require(fixed(w,c,3,1,5).denominator==1, 'reference selection: fixed(w,c,3,1,5).denominator==1')
    require(fixed(v,c,3,1,5).denominator==1, 'reference selection: fixed(v,c,3,1,5).denominator==1')
    require(d//gcd(d,c)==3 and d//gcd(d,3*c)==1, 'reference selection: d//gcd(d,c)==3 and d//gcd(d,3*c)==1')
    return dict(prime=5,s0=3,r0=1,word='001',new_word='010',
                changed_offset=c,D=d,delta_S=sv-ss,
                wrong_three_formula_denominator=d//gcd(d,c),
                correct_five_formula_denominator=d//gcd(d,3*c))


def fixed_prime_cancellation_test():
    # For W=0011, P/Q has exact order 3 modulo 7 and v7(Q^3-P^3)=1.
    # Binomial expansion gives v7(Q^(3*7^k)-P^(3*7^k))=k+1.
    # Check by modular exponentiation, without constructing the enormous words.
    p,q,_=data((0,0,1,1))
    require((p*pow(q,-1,7)) % 7 == 2, 'reference selection: (p*pow(q,-1,7)) % 7 == 2')
    rows=[]
    for k in range(13):
        n=3*7**k
        mod=7**(k+2)
        remainder=(pow(q,n,mod)-pow(p,n,mod)) % mod
        require(remainder % 7**(k+1) == 0 and remainder != 0, 'reference selection: remainder % 7**(k+1) == 0 and remainder != 0')
        rows.append(dict(k=k,repeats=n,v7_D=k+1))
    return rows


def native_controls():
    rows=[]
    for mult,off,cyc in ((3,-1,(5,7)),(5,1,(13,33,83)),(5,1,(17,43,27))):
        exponents=[]
        for i,z in enumerate(cyc):
            y=mult*z+off
            e=val(y,2)
            require(y//2**e == cyc[(i+1) % len(cyc)], 'reference selection: y//2**e == cyc[(i+1) % len(cyc)]')
            exponents.append(e)
        rows.append(dict(multiplier=mult,offset=off,cycle=cyc,exponents=exponents))
    return rows


def check_all():
    asset = json.loads((Path(__file__).resolve().parents[1]/'assets/reference_witnesses.json').read_text())
    require(gcd(C,6) == 1 and C < min(3**266,2**422), 'actual offset is a small positive unit at six')
    valuations = endpoint_valuations()
    require([row['pairs'] for row in valuations] == [8533,574], 'endpoint-valuation coverage')
    require([row['word'] for row in asset['ordinary_sources']] == ['0011','00101','001011'], 'ordinary source domains')
    for case in asset['ordinary_sources']:
        result = source_reference_tests(tuple(map(int,case['word'])))
        require(result['changed_offset'] == case['offset'], 'retained changed offset')
        require(result['radius'] == case['radius'], 'retained period radius')
        require(result['reference_length'] == case['reference_length'], 'retained complete reference length')
        require(len(result['completions']) == case['completions'], 'free-completion coverage')
        require(result['best_completion']['word'] == case['best_word'], 'exact minimum-coordinate comparison')
        for witness in case['extra_cancellation']:
            rows = [row for row in result['completions'] if row['word'] == witness['word']]
            require(len(rows) == 1, 'extra-cancellation reference retained')
            require(rows[0]['residual_H'] == witness['H'], 'exact residual H')
            require(rows[0]['cancellation_over_single'] == witness['factor'], 'exact extra cancellation')
    padding = padded_reference_tests()
    require(len(padding) == len(asset['padding']) == 2, 'padding domains')
    for result,case in zip(padding,asset['padding']):
        require(result['word'] == case['word'] and result['changed_offset'] == case['offset'], 'padding source')
        require(result['s0'] == case['s0'] and result['r0'] == case['r0'], 'padding exponents')
        require([(r['left'],r['right']) for r in result['rows']] == [(l,t) for l in case['left_repetitions'] for t in case['right_repetitions']], 'padding domain coverage')
    require(positive_three_control() == asset['five_multiplier'], 'five-multiplier control')
    fixed_prime_cancellation_test()
    native = native_controls()
    require(json.loads(json.dumps(native)) == asset['native_controls'], 'native cycle inputs')
    return valuations
