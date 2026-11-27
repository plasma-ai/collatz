"""Exact arbitrary-source-group span tests on finite ordinary-integer chains.

No fixture asserts global pd status or an infinite H1 orbit.
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd

CHECKER = None


def check(condition, message):
    if CHECKER is None:
        raise RuntimeError('entry point must supply the shared Checker')
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)


def vp(x, p):
    check(x != 0, 'nonzero valuation')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def out(x):
    return x // (2**vp(x, 2) * 3**vp(x, 3))


def partitions(n):
    groups = []
    def recur(i):
        if i == n:
            yield tuple(tuple(g) for g in groups)
            return
        for g in groups:
            g.append(i)
            yield from recur(i+1)
            g.pop()
        groups.append([i])
        yield from recur(i+1)
        groups.pop()
    yield from recur(0)


def actual_terms(seed, count=8):
    x = seed
    while x % 2:
        x = (3*x+1)//2
    M = x+1
    rows = []
    for _ in range(count):
        previous = x+1
        g = 0
        while x % 2 == 0:
            x //= 2
            g += 1
        d = vp(x+1, 2)
        A = 2**g-1
        for _ in range(d):
            check(x % 2 == 1, 'subsequent odd run')
            x = (3*x+1)//2
        check(2**(g+d)*(x+1) == 3**d*(previous+A), 'actual reset')
        rows.append((g,d,A))
    N = sum(g+d for g,d,A in rows)
    O = sum(d for g,d,A in rows)
    source = 3**O*M
    stack, u, o = [], 0, 0
    for g,d,A in rows:
        stack.append(2**u*3**(O-o)*A)
        while len(stack)>1 and vp(stack[-2],3)<=vp(stack[-1],3):
            stack[-2:] = [stack[-2]+stack[-1]]
        u += g+d
        o += d
    check(source+sum(stack)==2**N*(x+1), 'original-source identity')
    # Pay the actual bounded initial source absorption. No new seed is chosen.
    threshold = vp(source,3)
    first = 0
    while first<len(stack) and vp(stack[first],3)>=threshold:
        first += 1
    if first == len(stack):
        return None
    q = vp(stack[first],2)
    combined = source+sum(stack[:first])
    check(combined % 2**q==0, 'integral source absorption')
    source = combined//2**q
    terms = [t//2**q for t in stack[first:]]
    check(all(t % 2**q==0 for t in stack[first:]), 'exact toll transport')
    N -= q
    check(out(source)<=out(M), 'source outside-part price')
    check(vp(source,2)==0 and vp(terms[0],2)==0, 'two zero clocks')
    check(vp(source,3)>vp(terms[0],3), 'strict source phase')
    check(all(vp(a,2)<vp(b,2) and vp(a,3)>vp(b,3)
              for a,b in zip(terms,terms[1:])), 'opposite prime orders')
    prefix = source
    for t in terms:
        check(vp(prefix,2)==vp(t,2), 'actual prefix clock')
        prefix += t
    check(vp(prefix,2)==N, 'terminal clock')
    return M, source, terms, N, q


def test(seed):
    data = actual_terms(seed)
    if data is None:
        return {'seed':str(seed),'all_absorbed':True}
    M, source, tolls, N, q = data
    terms = [source,*tolls]
    clocks = [vp(t,2) for t in tolls]
    phases = [vp(t,3) for t in terms]
    m = len(tolls)
    total = sum(terms)
    gaps = sorted((b-a for a,b in zip(clocks,clocks[1:])),reverse=True)
    counts = 0
    nonunit_gcd = 0
    best = {}
    max_gcd = 1
    for groups in partitions(m+1):
        R = len(groups)
        if R == 1:
            continue
        values = [sum(terms[i] for i in g) for g in groups]
        source_group = next(g for g in groups if 0 in g)
        j = next(i for i in range(1,m+1) if i not in source_group)
        lam = clocks[j-1]
        divisor = reduce(gcd,values)
        gstar = out(divisor)
        check(vp(divisor,2)==lam, 'first omitted toll gives gcd clock')
        check(vp(divisor,3)==phases[-1], 'last phase gives gcd phase')
        new_source = sum(terms[:j])//2**lam
        check(sum(terms[:j]) % 2**lam==0 and vp(new_source,2)==0,
              'initial actual prefix rebases integrally')
        reduced = {0:new_source}
        reduced.update({i:terms[i]//2**lam for i in range(j,m+1)})
        widths = 0
        raw_product = 1
        for group,value in zip(groups,values):
            indices = [i for i in group if i==0 or i>=j]
            check(sum(reduced[i] for i in indices)==value//2**lam,
                  'source group retains all extra tolls')
            cs = [vp(reduced[i],2) for i in indices]
            ps = [vp(reduced[i],3) for i in indices]
            check(cs.count(min(cs))==1 and ps.count(min(ps))==1,
                  'unique group extrema after rebasing')
            width = max(cs)-min(cs)
            check(out(value)>=2**width, 'positive group span price')
            widths += width
            raw_product *= out(value)
        remaining_gaps = sorted((b-a for a,b in zip(clocks[j-1:],clocks[j:])),
                                reverse=True)
        floor = clocks[-1]-lam-sum(remaining_gaps[:R-2])
        check(widths>=floor, 'all-source-group interval coverage')
        primitive = [total//divisor,*[v//divisor for v in values]]
        W = reduce(lambda a,b:a*b,(out(v) for v in primitive),1)
        HW = F(primitive[0],W)
        check(HW==F(2**(N-lam)*gstar**R,raw_product),
              'full primitive relation identity')
        exponent = N-clocks[-1]+sum(gaps[:R-2])
        check(HW<=2**exponent*gstar**R, 'general paid span bound')
        source_value = sum(terms[i] for i in source_group)
        source_phase = vp(source_value,3)
        other_primitive = reduce(
            lambda a,b:a*b,
            (out(value//divisor) for group,value in zip(groups,values)
             if 0 not in group),1)
        phase_identity = F(total*3**(source_phase-phases[-1]),
                           source_value*out(total//divisor)*other_primitive)
        check(HW==phase_identity, 'exact remaining source phase price')
        check(HW<=F(total,source)*3**(source_phase-phases[-1]),
              'source phase necessary for useful grouped gain')
        if m in source_group:
            carry_outs = [out(value) for group,value in zip(groups,values)
                          if 0 not in group]
            I = reduce(gcd,carry_outs)
            carry_product = reduce(lambda a,b:a*b,carry_outs,1)
            intermediate = F(total*gstar**R,source*out(total)*carry_product)
            root_comparison = F(total*gstar**2,source*out(total)*I)
            check(HW<=intermediate<=root_comparison,
                  'late source group keeps exact root-capture price')
            check(out(total) % gstar==0 and I % gstar==0,
                  'common outside factor divides both residual factors')
            check(root_comparison<=F(total,source),
                  'source-last ceiling has no common-gcd exception')
        if len(source_group)==1:
            r = R-1
            check(out(source) % gstar==0, 'isolated source controls common gcd')
            isolated_exponent=N-clocks[-1]+sum(gaps[:r-1])
            check(HW<=2**isolated_exponent*out(source)**r,
                  'sharper isolated-source bound')
        if R not in best or HW>best[R][0]:
            best[R]=(HW,groups,gstar)
        nonunit_gcd += gstar>1
        max_gcd=max(max_gcd,gstar)
        counts += 1
    return {'seed':str(seed),'bank':str(M),'source_out':str(out(source)),
            'absorbed_clock':q,'N':N,'clocks':clocks,'partitions':counts,
            'nonunit_common_gcd_count':nonunit_gcd,'max_common_out':str(max_gcd),
            'best_by_groups':{R:{'H_over_W':str(v[0]),'groups':v[1],
                                'gstar':str(v[2])} for R,v in best.items()}}


def negative_controls():
    # Strict opposite valuations alone do not pay span without positive terms.
    vals = (3**2, -2**3)
    check(sum(vals)==1 and out(abs(sum(vals)))<2**3,
          'negative toll defeats span price')
    # Opposite orders do not imply an optimal consecutive partition.
    terms = (99,6,44)
    nested = out(terms[0]+terms[2])*out(terms[1])
    left = out(terms[0])*out(terms[1]+terms[2])
    right = out(terms[0]+terms[1])*out(terms[2])
    check((nested,left,right)==(143,275,385), 'nested free-coefficient control')
    # The last-toll source ceiling cannot omit its final-toll hypothesis.
    M, source, tolls, N, q = actual_terms(3,3)
    check((M,source,tolls,N,q)==(9,243,[189,144,192],8,0),
          'earlier-ending source control is an actual fixed-seed prefix')
    bank, carry = source+sum(tolls[:-1]), tolls[-1]
    divisor = gcd(bank,carry)
    primitive = [(bank+carry)//divisor,bank//divisor,carry//divisor]
    gain = F(primitive[0],reduce(lambda a,b:a*b,(out(v) for v in primitive),1))
    check(gain==4 and F(bank+carry,source)==F(256,81),
          'earlier-ending source retains a necessary phase factor')
    check(gain>F(bank+carry,source), 'source-last ceiling cannot drop its hypothesis')
    return {'signed_terms':list(vals),'nested_products':[nested,left,right],
            'earlier_source_control':{'seed':3,'N':N,'gain':str(gain),
                                      'full_carry':str(F(bank+carry,source))}}
