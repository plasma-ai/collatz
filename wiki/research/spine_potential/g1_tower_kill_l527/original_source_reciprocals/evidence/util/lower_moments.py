"""All lower-moment circuits and primitive polynomial guard controls."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod
from .arithmetic import val
from .checking import require

def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [0] * max(len(p), len(q))
    for i, a in enumerate(p):
        r[i] += a
    for i, a in enumerate(q):
        r[i] += a
    return trim(r)


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def evaluate(p, x):
    out = F(0)
    for a in reversed(p):
        out = out * x + a
    return out


def primitive(p):
    p = trim(p[:])
    h = gcd(*(abs(x) for x in p))
    require(h > 0, 'lower_moments.primitive: h > 0')
    out = [x // h for x in p]
    if out[-1] < 0:
        out = [-x for x in out]
    return out, h


def vq(x, p=2):
    x = F(x)
    require(x, 'lower_moments.vq: x')
    return val(x.numerator, p) - val(x.denominator, p)


def source_numerator(f, c):
    a = f["multiplier"]
    fs = [[b, a**s] for b, s in zip(f["B"], f["S"])]
    answer = [0]
    for i, ci in enumerate(c):
        term = [ci * a**f["S"][i]]
        for j, fj in enumerate(fs):
            if j != i:
                term = mul(term, fj)
        answer = add(answer, term)
    return primitive(answer)[0]


def residues_for_numerator(f, g):
    qs = f["Q"]
    rr = [evaluate(g, -qi) / prod(qj-qi for j, qj in enumerate(qs) if j != i)
          for i, qi in enumerate(qs)]
    den = lcm(*(r.denominator for r in rr))
    cc = [int(den*r) for r in rr]
    content = gcd(*(abs(c) for c in cc))
    cc = [c//content for c in cc]
    kappa = F(den, content)
    require(source_numerator(f, cc) == primitive(g)[0], 'lower_moments.residues_for_numerator: source_numerator(f, cc) == primitive(g)[0]')
    image = sum((F(c)/(f["M"]+q) for c,q in zip(cc,qs)), F(0))
    require(image == kappa * evaluate(g, f['M']) / prod((f['M'] + q for q in qs)), "lower_moments.residues_for_numerator: image == kappa * evaluate(g, f['M']) / prod((f['M'] + q for q in qs))")
    return cc, kappa, image


def circuit_tests(f):
    qs, ns = f["Q"], f["N"]
    k = len(qs)-1
    fs = [primitive([b, f["multiplier"]**s])[0]
          for b,s in zip(f["B"],f["S"])]
    rows = []
    for r in range(1,k+1):
        best = None
        count = 0
        for selected in combinations(range(k+1),r+1):
            rr = [F(1)/prod(qs[j]-qs[i] for j in selected if j!=i) for i in selected]
            den = lcm(*(v.denominator for v in rr))
            raw = [int(den*v) for v in rr]
            common = gcd(*(abs(v) for v in raw))
            c = [0]*(k+1)
            for i,ci in zip(selected,raw):
                c[i] = ci//common
            for j in range(r):
                require(sum((F(ci) * q ** j for ci, q in zip(c, qs))) == 0, 'lower_moments.circuit_tests: sum((F(ci) * q ** j for ci, q in zip(c, qs))) == 0')
            image = sum((F(ci)/(f["M"]+q) for ci,q in zip(c,qs)),F(0))
            require(image != 0, 'lower_moments.circuit_tests: image != 0')
            expected = [1]
            omitted = [i for i in range(k+1) if i not in selected]
            for i in omitted:
                expected = mul(expected,fs[i])
            actual = source_numerator(f,c)
            require(actual == expected, 'lower_moments.circuit_tests: actual == expected')
            height = sum(abs(x) for x in actual)
            require(height == prod((sum((abs(x) for x in fs[i])) for i in omitted)), 'lower_moments.circuit_tests: height == prod((sum((abs(x) for x in fs[i])) for i in omitted))')
            require(vq(evaluate(actual, f['M'])) == sum((ns[i] for i in omitted)), "lower_moments.circuit_tests: vq(evaluate(actual, f['M'])) == sum((ns[i] for i in omitted))")
            paid_ratio=F(2**sum(ns[i] for i in omitted),height)
            individual=[F(2**ns[i],sum(abs(x) for x in fs[i])) for i in omitted]
            require(paid_ratio == prod(individual), 'lower_moments.circuit_tests: paid_ratio == prod(individual)')
            if individual:
                require(min(individual) ** len(individual) <= paid_ratio <= max(individual) ** len(individual), 'lower_moments.circuit_tests: min(individual) ** len(individual) <= paid_ratio <= max(individual) ** len(individual)')
            efficiency=abs(image)/sum(abs(ci) for ci in c)
            candidate=(efficiency,selected,paid_ratio)
            if best is None or candidate[0]>best[0]:
                best=candidate
            count+=1
        rows.append(dict(order=r,circuits=count,best_support=best[1],
                         best_real_efficiency=str(best[0]),source_ratio=str(best[2])))
    return dict(name=f["name"],M=f["M"],N=ns,circuits=rows)


def guards(f):
    m, k = f["M"], len(f["Q"])-1
    records=[]
    for L in (1,2,3):
        g=[L*L*m*m+1,-2*L*L*m,L*L]
        require(gcd(*g) == 1 and evaluate(g, m) == 1, 'lower_moments.guards: gcd(*g) == 1 and evaluate(g, m) == 1')
        c,kappa,image=residues_for_numerator(f,g)
        require(vq(kappa) == sum(f['N'][:-1]), "lower_moments.guards: vq(kappa) == sum(f['N'][:-1])")
        require(image != 0 and source_numerator(f, c) == g, 'lower_moments.guards: image != 0 and source_numerator(f, c) == g')
        records.append(dict(guard="centered_square_plus_one",L=L,
                            multiplier_v2=vq(kappa),valuation_at_source=0,
                            residue_max_bits=max(abs(x).bit_length() for x in c)))
    g=[7,0,1]
    c,kappa,image=residues_for_numerator(f,g)
    nu=vq(evaluate(g,m))
    if nu<f["N"][-1]:
        require(vq(kappa) >= sum(f['N'][:-1]) - nu, "lower_moments.guards: vq(kappa) >= sum(f['N'][:-1]) - nu")
    require(image != 0, 'lower_moments.guards: image != 0')
    records.append(dict(guard="X_squared_plus_seven",valuation_at_source=nu,
                        multiplier_v2=vq(kappa),
                        residue_max_bits=max(abs(x).bit_length() for x in c)))
    return records


def split_power(j):
    # pi=(1+sqrt(-7))/2, pi**j=(u+v*sqrt(-7))/2.
    require(j >= 1, 'lower_moments.split_power: j >= 1')
    u,v=1,1
    for _ in range(1,j):
        u,v=(u-7*v)//2,(u+v)//2
    require(u % 2 and v % 2 and (u * u + 7 * v * v == 2 ** (j + 2)), 'lower_moments.split_power: u % 2 and v % 2 and (u * u + 7 * v * v == 2 ** (j + 2))')
    return u,v


def norm_padding(m,j):
    u,v=split_power(j)
    sign=1 if u>0 else -1
    center=F(abs(u),2*m)
    floor=center.numerator//center.denominator
    # Exact piecewise-linear minimization before squaring. Include zero to
    # distinguish the constant-polynomial optimum from a genuine quadratic.
    candidates={0,sign,max(0,floor)*sign,(floor+1)*sign}
    def key(a):
        return ((2*abs(a)+abs(u-2*a*m))**2+7*v*v,abs(a))
    a=min(candidates,key=key)
    raw=[(u-2*a*m)**2+7*v*v,4*a*(u-2*a*m),4*a*a]
    g,h=primitive(raw)
    require(h & h - 1 == 0, 'lower_moments.norm_padding: h & h - 1 == 0')  # The content divides the pure power-of-two value.
    require(evaluate(g, m) == F(2 ** (j + 2), h), 'lower_moments.norm_padding: evaluate(g, m) == F(2 ** (j + 2), h)')
    height=sum(abs(x) for x in g)
    ratio=F(2**vq(evaluate(g,m)),height)
    real_lower=F(u*u,m*m)+7*v*v
    require(key(a)[0] >= real_lower, 'lower_moments.norm_padding: key(a)[0] >= real_lower')
    require(ratio <= F(u * u + 7 * v * v, 1) / real_lower <= m * m, 'lower_moments.norm_padding: ratio <= F(u * u + 7 * v * v, 1) / real_lower <= m * m')
    if m==1:
        require(ratio <= 1, 'lower_moments.norm_padding: ratio <= 1')
    return g,dict(exponent=j,source=m,a=a,degree=len(g)-1,
                  valuation=vq(evaluate(g,m)),height_bits=height.bit_length(),
                  primitive_ratio=str(ratio),content_v2=val(h,2))


def run(fixtures):
    records = []
    for f in fixtures:
        record = circuit_tests(f)
        record['guards'] = guards(f)
        records.append(record)
    a, b, c, m = (5, 1, 8, 5)
    raw = [b * b + c * c, -2 * a * b, a * a]
    g, h = primitive(raw)
    require(h == 5 and g == [13, -2, 5], 'lower_moments.run: h == 5 and g == [13, -2, 5]')
    require(evaluate(g, m) == 128 and F(2 ** vq(evaluate(g, m)), sum((abs(x) for x in g))) == F(32, 5), 'lower_moments.run: evaluate(g, m) == 128 and F(2 ** vq(evaluate(g, m)), sum((abs(x) for x in g))) == F(32, 5)')
    records.append(dict(guard='odd_content_control', M=m, primitive=g, content=h, value=128, height=20, primitive_ratio='32/5'))
    for r in (2, 4, 8, 16, 32):
        c = 2 ** r
        a = c + 1
        b = c + 1 - 2 ** (r // 2)
        require(b % 2 and (b * b + c * c) % a == 0, 'lower_moments.run: b % 2 and (b * b + c * c) % a == 0')
        raw = [b * b + c * c, -2 * a * b, a * a]
        g, h = primitive(raw)
        require(h == a and g == [(b * b + c * c) // a, -2 * b, a], 'lower_moments.run: h == a and g == [(b * b + c * c) // a, -2 * b, a]')
        m = b
        require(vq(evaluate(g, m)) == 2 * r + 1, 'lower_moments.run: vq(evaluate(g, m)) == 2 * r + 1')
        ratio = F(2 ** (2 * r + 1), sum((abs(x) for x in g)))
        require(ratio >= F(c, 4), 'lower_moments.run: ratio >= F(c, 4)')
        records.append(dict(guard='varying_source_positive_quadratic', r=r, M=m, primitive=g, odd_content=h, valuation=2 * r + 1, height=sum((abs(x) for x in g)), primitive_ratio=str(ratio)))
    for m in (1, 5, 7, 13, 497502103):
        for a, c in ((1, 1), (5, 8), (12, 64), (21, 12)):
            g, h = primitive([a * a * m * m + c * c, -2 * a * a * m, a * a])
            require(h == gcd(a, c) ** 2, 'lower_moments.run: h == gcd(a, c) ** 2')
            image = evaluate(g, m)
            ratio = F(2 ** vq(image), sum((abs(x) for x in g)))
            require(image > 0 and ratio <= 1, 'lower_moments.run: image > 0 and ratio <= 1')
    require(F(9 * (8 * fixtures[3]['M'] - 1 - 7), 4096) == 0, "lower_moments.run: F(9 * (8 * fixtures[3]['M'] - 1 - 7), 4096) == 0")
    require(8 == 9 - 1 and 32 == 25 + 7, 'lower_moments.run: 8 == 9 - 1 and 32 == 25 + 7')
    for f in fixtures[:4]:
        m = f['M']
        js = sorted({4, 16, 64, f['N'][-1], 2 * f['N'][-1], 2 * m.bit_length() + 8})
        for j in js:
            g, record = norm_padding(m, j)
            c, kappa, image = residues_for_numerator(f, g)
            require(image != 0, 'lower_moments.run: image != 0')
            record.update(name=f['name'], guard='split_norm_padding', multiplier_v2=vq(kappa), residue_max_bits=max((abs(x).bit_length() for x in c)))
            records.append(record)
    return records
