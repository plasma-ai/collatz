"""Exact replay of the asynchronous affine-mixing construction.

The four families are checked as polynomial identities, not inferred from
their finite examples. Full-cut exclusions have only their four finite input
words as scope. This is author evidence, not independent verification.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = json.loads((HERE / 'assets/asynchronous_mix_inputs.json').read_text())
CHECKS = 0


def check(ok, reason):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(reason)


def rho(word, multiplier=3):
    result = prefix = 0
    for i, e in enumerate(word):
        result += multiplier**(len(word)-1-i)*2**prefix
        prefix += e
    return result


def valuation(n):
    check(n != 0, 'nonzero valuation input')
    n = abs(n)
    return (n & -n).bit_length()-1


def affine(word, multiplier=3):
    a, b = F(1), F(0)
    for e in word:
        a, b = multiplier*a/2**e, (multiplier*b+1)/2**e
    return a, b


def reconstruct(word, c, multiplier=3):
    d = 2**sum(word)-multiplier**len(word)
    n = c*rho(word, multiplier)
    check(d != 0 and n % d == 0, 'full affine determinant paid')
    initial = x = n//d
    states = []
    for e in word:
        check(x % 2 == 1, 'odd phase')
        states.append(x)
        check(valuation(multiplier*x+c) == e, 'exact row valuation')
        x = (multiplier*x+c)//2**e
    check(x == initial, 'full cyclic seam')
    return states


def primitive(word):
    for length in range(1, len(word)+1):
        if len(word) % length == 0 and word == word[:length]*(len(word)//length):
            return word[:length]
    raise RuntimeError('nonempty word has a primitive root')


def rank(word):
    return sum(word)-len(word), sum(e > 1 for e in word)


def patterns(kind):
    a, b = ('a', 0), ('b', 0)
    if kind == 'even_odd':
        return ([a,2,2,1,2,2,2,2,b], [a,1,2,2,2,1,2,2,b],
                [('a',1),1,3,1,1,1,1,('b',2)],
                [a,3,1,1,1,1,2,1,4,b], F(1,2), F(1,3))
    if kind == 'odd_odd':
        return ([a,2,2,1,2,1,b], [a,1,1,1,2,2,2,b],
                [('a',-1),1,1,5,1,('b',-1)],
                [a,1,2,1,2,2,1,2,b], F(1,4), F(2,3))
    if kind == 'odd_even':
        return ([a,('b',2)], [a,2,b], [a,1,('b',2)],
                [('a',1),b], F(1,2), F(1,4))
    if kind == 'even_even':
        u = [a,1,2,2,1,2,2,2,b]
        v = [a,2,1,2,2,2,1,2,b]
        t = [('a',1),2,1,1,1,1,2,1,('b',2)]
        return u, v, t, t, F(1,2), F(1,2)
    raise RuntimeError('known family')


def instantiate(pattern, a, b):
    return tuple(e if isinstance(e, int) else (a if e[0] == 'a' else b)+e[1]
                 for e in pattern)


# Sparse exact polynomials in s=2^(-a), t=2^(-b).
def add(*terms):
    result = {}
    for term in terms:
        for power, coefficient in term.items():
            result[power] = result.get(power, F(0))+coefficient
    return {power: coefficient for power, coefficient in result.items() if coefficient}


def scale(term, factor):
    return {power: factor*coefficient for power, coefficient in term.items()
            if factor*coefficient}


def mul(left, right):
    result = {}
    for (i,j), a in left.items():
        for (k,l), b in right.items():
            power = i+k, j+l
            result[power] = result.get(power, F(0))+a*b
    return {power: coefficient for power, coefficient in result.items() if coefficient}


ONE = {(0,0): F(1)}


def symbolic_affine(word, multiplier=3):
    a, b = ONE, {}
    for e in word:
        if isinstance(e, int):
            inverse = {(0,0): F(1,2**e)}
        else:
            inverse = {(1,0) if e[0] == 'a' else (0,1): F(2)**(-e[1])}
        a, b = mul(scale(a, multiplier), inverse), mul(add(scale(b, multiplier), ONE), inverse)
    return a, b


def symbolic_families():
    for kind in DATA['parameter_bounds']:
        U,V,P,Q,r,rp = patterns(kind)
        u,b = symbolic_affine(U)
        v,d = symbolic_affine(V)
        p,h = symbolic_affine(P)
        q,j = symbolic_affine(Q)
        check(q == add(scale(v,r), scale(u,1-r)), 'symbolic slope selection')
        check(mul(p,q) == mul(u,v), 'symbolic full product')
        check(j == add(scale(d,r), scale(b,1-r)), 'symbolic second offset')
        check(mul(q,h) == add(scale(mul(v,b),r), scale(mul(u,d),1-r)),
              'symbolic first offset')
        check(scale(q,rp) == scale(u,1-r), 'symbolic intermediate weights')
    U,V,P,Q,r,_ = patterns('even_odd')
    u,_ = symbolic_affine(U,5)
    v,_ = symbolic_affine(V,5)
    q,_ = symbolic_affine(Q,5)
    check(q != add(scale(v,r), scale(u,1-r)), 'these connectors do not transfer to multiplier five')


def free_word(spec):
    ones = (1,)*spec['ones']
    twos = (2,)*spec['twos']
    return ones+twos if spec['order'] == '12' else twos+ones


def family_case(kind, a, b, W):
    up,vp,pp,qp,r,rp = patterns(kind)
    U,V,P,Q = [instantiate(w,a,b) for w in (up,vp,pp,qp)]
    e, f = W+U+W+V, W+P+W+Q
    h = len(W)+len(U)
    check(min(e+f) >= 1, 'positive literal letters')
    check((len(e),sum(e)) == (len(f),sum(f)), 'same complete counts')
    check(r.denominator*rho(f) == r.numerator*rho(e)
          +(r.denominator-r.numerator)*rho(e[h:]+e[:h]), 'whole numerator identity')
    if kind == 'even_even':
        check(f == (W+P)*2, 'literal half-period fold')
    else:
        expected = {'even_odd':5+int(a>1)+int(b>1),
                    'odd_odd':3-int(a>2)-int(b>2), 'odd_even':1}[kind]
        check(rank(e)[1]-rank(f)[1] == expected > 0, 'exact second-rank decrement')
    D = 2**sum(e)-3**len(e)
    if D <= 0:
        return None
    c = D//gcd(D,rho(e))
    xs, ys = reconstruct(e,c), reconstruct(f,c)
    check(min(xs+ys) > 0, 'positive native source and target')
    X,Y = xs[0],xs[h]
    check(ys[0] == r*X+(1-r)*Y, 'first actual interpolation')
    check(ys[len(W)+len(P)] == rp*X+(1-rp)*Y, 'second actual interpolation')
    if primitive(e) == e:
        check(rank(primitive(f)) < rank(e), 'primitive rank descent')
    return {'kind':kind,'a':a,'b':b,'W':W,'K':len(e),'A':sum(e),'c':c,
            'source_min':min(xs),'target_min':min(ys),
            'source_max':max(xs),'target_max':max(ys)}


def finite_families():
    tested = positive = 0
    for kind,(alo,ahi,blo,bhi) in DATA['parameter_bounds'].items():
        for a in range(alo,ahi+1):
            for b in range(blo,bhi+1):
                for w in DATA['free_words']:
                    tested += 1
                    positive += family_case(kind,a,b,tuple(w)) is not None
    calibration = []
    for kind,specs in DATA.get('high_calibrations',{}).items():
        alo,_,blo,_ = DATA['parameter_bounds'][kind]
        for spec in specs:
            result = family_case(kind,alo,blo,free_word(spec))
            check(result is not None and result['source_min'] > 33*result['c'],
                  'actual high-minimum source for this family')
            calibration.append(result)
    separator = DATA['rank_separation']
    result = family_case('even_odd',1,1,free_word(separator))
    check(result is not None, 'rank/minimum separator exists')
    for key in ('c','source_min','target_min'):
        check(result[key] == separator[key], 'retained exact rank-separator value')
    check(result['source_min'] > 33*result['c'], 'rank separator passes the height guard')
    check(result['target_min'] > result['source_min'] and result['target_max'] > result['source_max'],
          'rank descent is neither a minimum nor maximum descent')
    return {'formal_cases':tested,'positive_native_cases':positive,'high_calibrations':calibration}


def decode(n,k,a):
    if k == 0:
        return () if a == 0 and n == 0 else None
    if n.denominator != 1 or n <= 0 or n.numerator % 2 == 0:
        return None
    initial = z = n.numerator
    D = 2**a-3**k
    word = []
    used = 0
    for i in range(k):
        value = 3*z+D
        if value <= 0:
            return None
        e = (value & -value).bit_length()-1
        if e < 1 or used+e > a-(k-1-i):
            return None
        word.append(e)
        used += e
        z = value//2**e
    word = tuple(word)
    return word if used == a and z == initial and rho(word) == initial else None


def full_cut_test(name, spec):
    source = tuple(spec['word'])
    K,A = len(source),sum(source)
    D = 2**A-3**K
    check(len(primitive(source)) == K, 'guard source is primitive')
    reconstruct(source,spec['c'])
    keys = DATA['guard_counts'][name]
    counts = {key:0 for key in keys}
    for phase in range(K):
        e = source[phase:]+source[:phase]
        for cut in range(1,K):
            U,V = e[:cut],e[cut:]
            u,b = affine(U)
            v,d = affine(V)
            check(u != v, 'these odd-period guards have no equal-slope cut')
            gu = gcd(abs(2**sum(U)-3**len(U)),rho(U))
            gv = gcd(abs(2**sum(V)-3**len(V)),rho(V))
            content = gu*gv//gcd(gu,gv)
            for kq in range(K+1):
                kp = K-kq
                allocations = [0] if kq == 0 else ([A] if kp == 0 else range(kq,A-kp+1))
                for aq in allocations:
                    counts['allocation_tests'] += 1
                    ap = A-aq
                    q = F(3**kq,2**aq)
                    r = (q-u)/(v-u)
                    if r in (0,1):
                        continue
                    M = r.denominator
                    counts['forced_dyadic_weights'] += not M & (M-1)
                    unit = gcd(M,D) == 1
                    counts['determinant_unit_weights'] += unit
                    P = decode((r*v*b+(1-r)*u*d)/q*2**ap,kp,ap)
                    if P is None:
                        continue
                    Q = decode((r*d+(1-r)*b)*2**aq,kq,aq)
                    if Q is None:
                        continue
                    counts['literal_returns'] += 1
                    counts['convex_returns'] += 0 < r < 1
                    strict = rank(P+Q)[1] < rank(e)[1]
                    counts['strict_returns'] += strict
                    counts['unit_literal_returns'] += unit
                    admitted = gcd(M//gcd(M,content),D) == 1
                    counts['content_admitted_returns'] += admitted
                    counts['content_admitted_strict_returns'] += admitted and strict
                    check(M*rho(P+Q) == r.numerator*rho(e)
                          +(M-r.numerator)*rho(V+U), 'candidate whole numerator identity')
                    if admitted:
                        ys = reconstruct(P+Q,spec['c'])
                        check(min(ys) > 0, 'content-paid actual positive target')
                        if strict:
                            check(rank(primitive(P+Q)) < rank(e), 'native strict certificate rank')
    check(counts == keys, 'complete all-cut/all-allocation declared scope')
    return {'name':name,**counts}


def carries_and_controls():
    witness = DATA['binary_sum_counterexample']
    e,f = tuple(witness['source']),tuple(witness['target'])
    xs,ys = reconstruct(e,witness['c']),reconstruct(f,witness['c'])
    i,j = witness['phases']
    check(ys[0] == xs[i]+xs[j]-witness['c'] and min(ys) < min(xs),
          'strict binary-target counterexample to the proposed restriction')
    check(set(e) == set(f) == {1,2}, 'both counterexample words are binary')
    source = DATA['guards']['failed_diagonal']
    e,c = tuple(source['word']),source['c']
    target = DATA['mixed_carry_target']
    f = tuple(target['word'])
    xs,ys = reconstruct(e,c),reconstruct(f,c)
    check(ys == target['states'], 'complete retained moving-carry target')
    i,j = target['phases']
    a,b,t = F(1),F(1),F(-1)
    trace = []
    for k,g in enumerate(f):
        check(ys[k] == a*xs[(i+k)%len(e)]+b*xs[(j+k)%len(e)]+t*c,
              'actual moving scalar-carry chart')
        trace.append((str(a),str(b),str(t)))
        a,b,t = a*F(2)**(e[(i+k)%len(e)]-g), b*F(2)**(e[(j+k)%len(e)]-g), (3*t+1-a-b)/2**g
    check((a,b,t) == (F(1),F(1),F(-1)), 'full coefficient and scalar-carry seam')
    check(rank(f) < rank(e), 'the affine-carry witness also supplies rank descent')
    controls = [(3,-1,(1,),1),(3,-1,(1,2),5),(3,-1,(1,1,1,2,1,1,4),17),
                (5,1,(1,1,5),13),(5,1,(1,3,3),17),(3,1,(2,),1)]
    for multiplier,c,word,start in controls:
        values = reconstruct(word,c,multiplier)
        check(values[0] == start and min(values) > 0, 'literal positive control survives')
        if multiplier == 3 and c == -1:
            negative = reconstruct(word,1,3)
            check(negative == [-x for x in values], 'negative ordinary sign conjugacy')
        if multiplier != 3:
            continue
        for kind,(alo,_,blo,_) in DATA['parameter_bounds'].items():
            maximum = max(word)
            for aa in range(alo,maximum+1):
                for bb in range(blo,maximum+1):
                    U = instantiate(patterns(kind)[0],aa,bb)
                    check(all(U != tuple(word[(phase+k)%len(word)] for k in range(len(U)))
                              for phase in range(len(word))), 'control lacks the required source connector')
    return trace


def pole_certificate():
    spec = DATA['guards']['pole17']
    cert = DATA['pole_certificate']
    word = tuple(spec['word'])
    phase, cut = cert['phase'], cert['cut']
    e = word[phase:]+word[:phase]
    U,V = e[:cut],e[cut:]
    P,Q = tuple(cert['P']),tuple(cert['Q'])
    xs,ys = reconstruct(e,spec['c']),reconstruct(P+Q,spec['c'])
    r = F(cert['r'])
    g = gcd(abs(2**sum(U)-3**len(U)),rho(U))
    D = 2**sum(e)-3**len(e)
    check(g == 781 and r == F(-128,6177), 'explicit nonunit certificate')
    check((xs[0]-xs[cut]) % g == 0, 'actual segment content pays the phase difference')
    check(r.denominator//gcd(r.denominator,g) == 87 and gcd(87,D) == 1,
          'remaining denominator is a full-determinant unit')
    check(ys[0] == r*xs[0]+(1-r)*xs[cut], 'signed actual interpolation')
    return {'source_min':min(xs),'target_min':min(ys),'source_max':max(xs),
            'target_max':max(ys),'c':spec['c'],'decrement':rank(e)[1]-rank(P+Q)[1]}


def main():
    symbolic_families()
    families = finite_families()
    cuts = [full_cut_test(name,spec) for name,spec in DATA['guards'].items()]
    trace = carries_and_controls()
    pole = pole_certificate()
    result = {'status':'PASS','active_checks':CHECKS,'families':families,'full_cuts':cuts,
              'mixed_carry_trace':trace,'pole_certificate':pole}
    (HERE/'output/asynchronous_mix_replay_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','active_checks':CHECKS,
                      'formal_family_cases':families['formal_cases'],
                      'positive_native_cases':families['positive_native_cases'],
                      'guard_counts':cuts}))


if __name__ == '__main__':
    main()
