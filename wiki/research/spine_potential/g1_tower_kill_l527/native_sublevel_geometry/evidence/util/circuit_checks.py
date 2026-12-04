"""Exact native source-circuit witnesses; no finite check certifies an infinite H1 claim."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def require(test, message):
    if not test:
        raise ValueError(message)


def valuation(n, p):
    require(n > 0, "positive valuation input")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def native_heads(n, count, a=3, c=1):
    """Keep every state and connector; chart v=(a-2)x+c."""
    require(n > 0 and a % 2 == 1 and a >= 3 and c in (-1, 1), "chart")
    x, t, heads, states = n, 0, [], []
    for b in range(count):
        v = (a-2)*x+c
        require(v > 0, "nonzero positive chart")
        d = valuation(v, 2)
        m = v >> d
        start_t = t
        start_x = x
        for j in range(d):
            require(x % 2 == 1, "all original odd steps retained")
            states.append(x)
            x = (a*x+c)//2
            t += 1
        u = (a-2)*x+c
        require(u == a**d*m and x % 2 == 0, "actual even-input label")
        states.append(x)
        x //= 2
        t += 1
        heads.append(dict(b=b, tau=start_t, x=start_x, v=v, d=d, m=m,
                          u=u, L=d+1, q=F(v)*F(2,a)**start_t))
    return heads, states, x, t


def normal_form(n, count):
    hs, states, _, _ = native_heads(n, count)
    beta = F(1)
    increments = []
    for b,h in enumerate(hs):
        require(h["q"] == F(n+beta, 3**b), "source-dependent affine normal form")
        increment = F(2,3)**h["d"] * F(2,3)**h["tau"] * 3**b
        if b:
            require(increment/increments[-1] == 2*F(2,3)**h["d"], "native increment ratio")
        increments.append(increment)
        if b+1 < len(hs):
            require(hs[b+1]["q"]/h["q"] == F(h["u"]+1, 3*h["u"]), "one-head ratio")
        beta += increment
    return hs, increments


def first_returns():
    out = []
    for n, count, i, j, k in [(2386, 13, 0, 9, 2), (1934, 28, 0, 22, 2)]:
        hs, inc = normal_form(n, count)
        require(hs[i]["q"]*hs[j+k]["q"] == hs[i+k]["q"]*hs[j]["q"], "specified native circuit")
        first = sum(inc[i:i+k], F(0))/inc[i]
        middle = sum(inc[i+k:j], F(0))/inc[i]
        last = sum(inc[j:j+k], F(0))/inc[i]
        require(last > first, "positive source sign")
        require(F(hs[i]["u"]) == first*(first+middle)/(last-first), "full original state bill")
        a = hs[i+1]["d"]
        b = hs[j+1]["d"]
        ta, tb = 1+2*F(2,3)**a, 1+2*F(2,3)**b
        require(ta/hs[i]["u"] == tb/hs[j]["u"], "two-head toll equality")
        require(hs[i]["u"] != hs[j]["u"] and a != b, "not a one-head repeated state")
        out.append(dict(source=n, indices=[i,i+k,j,j+k], depths=[h["d"] for h in hs],
                        even_labels=[hs[i]["u"],hs[j]["u"]], internal_depths=[a,b],
                        tolls=[str(ta),str(tb)], common_ratio=str(ta/hs[i]["u"]),
                        a=str(first), b=str(middle), c=str(last), source_bill=str(first*(first+middle)/(last-first))))
    return out


def positive_integer_roots(coefficients):
    """Exact roots for a rational polynomial of degree at most two."""
    a,b,c = coefficients
    den = 1
    for x in coefficients:
        den = den*x.denominator//gcd(den,x.denominator)
    a,b,c = [int(x*den) for x in coefficients]
    if a == 0:
        if b == 0:
            require(c != 0, "nonzero eliminated polynomial")
            return []
        r = F(-c,b)
        return [r.numerator] if r.denominator == 1 and r > 0 else []
    disc = b*b-4*a*c
    if disc < 0:
        return []
    root = isqrt(disc)
    if root*root != disc:
        return []
    candidates = {F(-b+sgn*root,2*a) for sgn in (-1,1)}
    return sorted(r.numerator for r in candidates if r.denominator == 1 and r > 0)


def actual_sources_for_u(u, a_depth, b_depth):
    """Initial depth is allowed to vary; source 0 is deliberately excluded."""
    out = []
    if u % 2 == 0:
        return out
    for d0 in range(valuation(u,3)+1):
        n = 2**d0*(u//3**d0)-1
        if n <= 0:
            continue
        hs, _, _, _ = native_heads(n,4)
        if [h["d"] for h in hs[:3]] == [d0,a_depth,b_depth]:
            out.append((n,d0))
    return out


def small_circuits():
    rows = []
    for a,b in product(range(4),repeat=2):
        if a+b > 3:
            continue
        r,t = 2*F(2,3)**a, 2*F(2,3)**b
        require(r*t > 1, "complete positive rectangle enumeration")
        u = (1+r)/(r*t-1)
        sources = actual_sources_for_u(u.numerator,a,b) if u.denominator == 1 else []
        for n,d0 in sources:
            hs,_,_,_ = native_heads(n,4)
            require(hs[0]["q"]*hs[3]["q"] == hs[1]["q"]*hs[2]["q"], "actual rectangle replay")
        rows.append(dict(kind="rectangle", a=a,b=b,u=str(u),sources=sources))
    forward = [(1,b) for b in range(4)]+[(2,b) for b in range(2)]+[(0,0)]
    for a,b in forward:
        r,t = 2*F(2,3)**a, 2*F(2,3)**b
        eps = r*(1+t)-2
        require(eps > 0, "positive forward cubic coefficient")
        roots = positive_integer_roots((eps,F(-3),F(-1)))
        sources = [(n,d0,u) for u in roots for n,d0 in actual_sources_for_u(u,a,b)]
        for n,d0,u in sources:
            hs,_,_,_ = native_heads(n,4)
            require(hs[0]["q"]**2*hs[3]["q"] == hs[1]["q"]**3, "forward cubic replay")
        rows.append(dict(kind="forward_cubic",a=a,b=b,eps=str(eps),roots=roots,sources=sources))
    reverse = [(0,b) for b in range(3)]+[(1,b) for b in range(3)]+[(2,b) for b in range(2)]+[(3,0),(4,0)]
    for a,b in reverse:
        r,t = 2*F(2,3)**a, 2*F(2,3)**b
        p,c = 1+r,r*t
        require(2*c > p, "complete positive reverse cubic enumeration")
        coeff = (2*c-p,c*c+2*c*p-2*p*p,-p**3)
        roots = positive_integer_roots(coeff)
        sources = [(n,d0,u) for u in roots for n,d0 in actual_sources_for_u(u,a,b)]
        for n,d0,u in sources:
            hs,_,_,_ = native_heads(n,4)
            require(hs[0]["q"]*hs[3]["q"]**2 == hs[2]["q"]**3, "reverse cubic replay")
        rows.append(dict(kind="reverse_cubic",a=a,b=b,coefficients=[str(x) for x in coeff],roots=roots,sources=sources))
    actual = {record[0] for row in rows for record in row["sources"]}
    require(actual == {1,2}, "complete native small-circuit source list")
    # The only unbounded-depth face in the classification is a=0, b=D.
    # Its analytic valuation proof is in the report. These guards check the
    # reduced exponential equation, not a replacement for that proof.
    for k in range(1,101):
        require(4**(k+1) > 3**(k+1)+1, "unbounded face has no ternary integer root")
    return rows


def balanced_relations():
    out = []
    for a in product(range(-3,4),repeat=4):
        if sum(a) or sum(i*a[i] for i in range(4)):
            continue
        degree = sum(x for x in a if x > 0)
        nonzero = [x for x in a if x]
        if not nonzero or nonzero[0] < 0 or degree > 3:
            continue
        g = 0
        for x in nonzero:
            g = gcd(g,abs(x))
        if g == 1:
            out.append(a)
    require(set(out) == {(1,-2,1,0),(0,1,-2,1),(1,-1,-1,1),(2,-3,0,1),(1,0,-3,2)}, "all primitive balanced circuits of degree <=3 on four heads")
    for n in (1,2,4):
        hs,_,_,_=native_heads(n,4)
        relations=[a for a in out if all(h["q"] > 0 for h in hs)
                   and product_of_powers(hs,a) == 1]
        require(relations, "full four-head classification witnesses")
    return out


def product_of_powers(hs, exponents):
    result=F(1)
    for h,e in zip(hs,exponents):
        result *= h["q"]**e
    return result


def source_polynomial(depths, exponents):
    require(len(depths) == len(exponents) and sum(exponents) == 0, "equal-degree circuit")
    offsets=[F(0)]
    rho=F(1)
    for i in range(len(depths)-1):
        if i:
            rho *= 2*F(2,3)**depths[i]
        offsets.append(offsets[-1]+rho)
    def linear_product(sign):
        coefficients=[F(1)]
        for offset,e in zip(offsets,exponents):
            for _ in range(max(0,sign*e)):
                nxt=[F(0)]*(len(coefficients)+1)
                for k,value in enumerate(coefficients):
                    nxt[k] += offset*value
                    nxt[k+1] += value
                coefficients=nxt
        return coefficients
    plus,minus=linear_product(1),linear_product(-1)
    e=sum(i*x for i,x in enumerate(exponents))
    coefficients=[a-F(3)**e*b for a,b in zip(plus,minus)]
    while len(coefficients)>1 and coefficients[-1] == 0:
        coefficients.pop()
    denominator=1
    for value in coefficients:
        denominator=denominator*value.denominator//gcd(denominator,value.denominator)
    numerators=[int(value*denominator) for value in coefficients]
    content=0
    for value in numerators:
        content=gcd(content,abs(value))
    return coefficients,dict(depths=depths,exponents=exponents,offsets=[str(v) for v in offsets],
                             compensation=str(F(3)**e),coefficients=[str(v) for v in coefficients],
                             full_denominator=str(denominator),full_numerators=[str(v) for v in numerators],
                             integer_content=str(content))


def general_construction_checks():
    rows=[]
    for n,count,terms in [(2386,12,[(0,1),(2,-1),(9,-1),(11,1)]),
                          (1934,25,[(0,1),(2,-1),(22,-1),(24,1)]),
                          (146,5,[(0,1),(2,-2),(4,1)]),
                          (97,5,[(0,1),(2,-2),(4,1)])]:
        hs,_,_,_=native_heads(n,count)
        exponents=[0]*count
        for i,e in terms:
            exponents[i]=e
        coefficients,row=source_polynomial([h["d"] for h in hs],exponents)
        require(sum(v*hs[0]["u"]**i for i,v in enumerate(coefficients)) == 0, "complete P14 original root")
        require(product_of_powers(hs,exponents) == 1, "complete P14 native character relation")
        row.update(source=n,ordinary_even_label=hs[0]["u"])
        rows.append(row)
    for depth in (0,1,2,10,100):
        coefficients,row=source_polynomial([0,0,depth,0],[2,-3,0,1])
        require(coefficients == [F(-1),F(-3),4*F(2,3)**depth], "P14 unbounded cubic face")
        row.update(calibration="formal polynomial only; no ordinary source is asserted")
        rows.append(row)
    return rows


def width_four_rectangles():
    """All new positive rectangles of span four, except two analytic tails."""
    rows=[]
    for a,b in product(range(6),range(4)):
        r,t=2*F(2,3)**a,2*F(2,3)**b
        base=r*t-1-r
        require(base != 0, "no binary zero face")
        if base > 0:
            require((a,b) in ((0,0),(1,0)), "only two unbounded tails")
            continue
        c=0
        while True:
            z=2*F(2,3)**c
            f=r*t*(1+z)-1-r
            if f <= 0:
                break
            u=(1+r)**2/f
            sources=[]
            if u.denominator == 1 and u.numerator % 2:
                for d0 in range(valuation(u.numerator,3)+1):
                    n=2**d0*(u.numerator//3**d0)-1
                    if n <= 0:
                        continue
                    hs,_,_,_=native_heads(n,5)
                    if [h["d"] for h in hs[:4]] == [d0,a,b,c]:
                        require(hs[0]["q"]*hs[4]["q"] == hs[2]["q"]**2, "full span-four native replay")
                        sources.append((n,d0))
            rows.append(dict(a=a,b=b,c=c,u=str(u),sources=sources))
            c+=1
            require(c < 100, "finite positive list has closed")
    # (a,b)=(0,0): u=9*3^c/(3^c+2^(c+3)); c>=1 denominator
    # is coprime to 3 and >1, while c=0 gives u=1 and source zero.
    # (a,b)=(1,0): u=49*3^(c-1)/(3^c+2^(c+4)); c=0 is
    # 49/51, c=1 has denominator 35, and c>=2 denominator >49.
    require(3**2+2**6 > 49, "second tail denominator bound")
    sources=sorted({n for row in rows for n,d0 in row["sources"]})
    require(sources == [1,2,97,146], "complete span-four middle-square source list")
    return dict(rows=rows,all_sources=sources)


def minimal_core():
    out=[]
    for n in (97,146):
        hs,_,_,cut=native_heads(n,5)
        require([h["m"] for h in hs] == ([49,37,7,95,3] if n == 97 else [147,37,7,95,3]), "full five-head labels")
        require(hs[0]["q"]*hs[4]["q"] == hs[2]["q"]**2, "native three-head progression")
        gamma=hs[4]["tau"]-2*hs[2]["tau"]
        require(gamma == (1 if n == 97 else 2), "all time compensation retained")
        require(hs[2]["q"]/hs[0]["q"] != 1, "one actual coupled Haar coordinate")
        x,states=n,[]
        while x != 1:
            require(x not in states and len(states) < 1000, "finite convergence replay")
            states.append(x)
            x=(3*x+1)//2 if x % 2 else x//2
        states.append(1)
        out.append(dict(source=n,cut=cut,heads=[{key:str(value) if isinstance(value,F) else value for key,value in h.items()} for h in hs],
                        core=[0,2,4],deleted=[1,3],gamma=gamma,ratio=str(hs[2]["q"]/hs[0]["q"]),orbit_to_one=states))
    return out


def deep_native_pairs():
    out = []
    for d in (0,1,2,4,8,16,32,64):
        for extra in (0,1):
            e = d+extra
            modulus = 2**(e+2)
            residue = ((2**(e+1)-1)*pow(3**d,-1,modulus)) % modulus
            for shift in (0,1,7):
                m = residue+modulus*shift
                n = 2**d*m-1
                if n <= 0:
                    m += modulus
                    n = 2**d*m-1
                hs,states,_,cut = native_heads(n,2)
                require([h["d"] for h in hs] == [d,e], "two prescribed actual depths")
                require(hs[0]["u"] == 3**d*m, "full source height")
                qratio = hs[1]["q"]/hs[0]["q"]
                require(F(1,3) < qratio < 1, "nontrivial Haar character conditional on w")
                out.append(dict(d=d,e=e,m=str(m),source=str(n),cut=cut,
                                first_even_label=str(hs[0]["u"]),qratio=str(qratio),
                                relative_toll=str(F(1,hs[0]["u"])),
                                head_labels=[str(h["v"]) for h in hs]))
    return out


def controls():
    out = []
    for a,c,n,period in [(3,1,1,2),(3,-1,5,3),(3,-1,17,11),(5,1,13,7),(5,1,17,7)]:
        x,states = n,[]
        for _ in range(period):
            states.append(x)
            x = (a*x+c)//2 if x % 2 else x//2
        require(x == n and len(set(states)) == period, "state period control")
        heads=sum(x % 2 == 0 for x in states)
        hs,_,_,_ = native_heads(n,2*heads+2,a,c)
        for i in range(heads):
            require(hs[i]["u"] == hs[i+heads]["u"], "repeated even state retained")
            require(hs[i]["q"]*hs[i+heads+1]["q"] == hs[i+1]["q"]*hs[i+heads]["q"], "one-head circuit compatible with cycle")
        out.append(dict(a=a,c=c,source=n,state_period=period,head_period=heads,
                        state_multiplier=f"1-s^{period}",energy_bound=2+2*period))
    return out


def width_checks():
    # Fixed width 4: exhaustive calibration through depth 5, plus first
    # unbounded-depth faces. The theorem in the report covers all depths.
    cases=0
    closest=None
    for ds in product(range(6), repeat=3):
        increments=[F(1)]
        for d in ds:
            increments.append(increments[-1]*2*F(2,3)**d)
        a=sum(increments[:2],F(0))
        b=F(0)
        c=sum(increments[2:4],F(0))
        f=c-a
        require(f != 0 and f.numerator % 2 != 0, "odd numerator, no zero face")
        if f > 0:
            u=a*(a+b)/f
            if closest is None or f < closest[0]:
                closest=(f,ds,u)
        cases+=1
    for last in (10,100,1000):
        r=F(2)
        t=2*F(2,3)**last
        require(r*(1+t)-2 > 0, "higher multiplicity can approach a zero face")
    return dict(cases=cases,closest_positive=[str(closest[0]),closest[1],str(closest[2])],
                width_bound_formula="2*4^K*3^((K+3)*(3^(K-1)-1))")
