"""Exact exit-class, native-cycle and Mersenne-prefix finite tests."""
from __future__ import annotations

from fractions import Fraction as Q



def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def low(n):
    check(n > 0, 'positive lowbit input')
    return n & -n


def height(n):
    return low(n).bit_length() - 1


def strip(xs, qs):
    points = sorted(set(zip(xs, qs)))
    def half(seq):
        hull = []
        for p in seq:
            while len(hull) > 1:
                a, b = hull[-2:]
                if (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]) > 0:
                    break
                hull.pop()
            hull.append(p)
        return hull
    extreme = sorted(set(half(points)+half(reversed(points))))
    xs, qs = [p[0] for p in extreme], [p[1] for p in extreme]
    slopes = {Q(0)}
    for i in range(len(xs)):
        for j in range(i):
            if xs[i] != xs[j]:
                a = Q(qs[i] - qs[j], xs[i] - xs[j])
                if a > 0:
                    slopes.add(a)
    best = None
    for a in slopes:
        residuals = [a*x-q for x, q in zip(xs, qs)]
        row = (max(residuals)-min(residuals), a)
        if best is None or row < best:
            best = row
    return best


def binary_prefix(r, cap=2000):
    x = (1 << (r+1)) - 1
    xs, es = [], []
    while len(es) < cap:
        a = 3*x+1
        e = height(a)
        if e > 2:
            return xs+[x], es, e
        xs.append(x)
        es.append(e)
        x = a >> e
    raise RuntimeError('declared prefix cap reached')


def coalescence(x, q):
    for h in range(16):
        if q == (1 << h)*x:
            return ['identity', h]
        if q == (1 << h)*(3*x+1):
            return ['forward_rotation', h]
    return None


def prefix_return(r, width, seed):
    xs, es, next_e = binary_prefix(r)
    hmax = max(h for h in range(20) if (1 << h)-1 < 7*width)
    q, qs, hs = seed, [seed], [height(seed)]
    reason, row = None, None
    for i, e in enumerate(es):
        h = height(q)
        if h > hmax:
            reason, row = 'height', i
            break
        join = coalescence(xs[i], q)
        if join is not None:
            reason, row = 'coalescence:'+join[0], i
            break
        numerator = 3*q+(1 << h)
        if numerator % (1 << e):
            reason, row = 'division', i
            break
        nxt = numerator >> e
        hn = height(nxt)
        if e+hn-h < 1 or (e == 1 and hn != h):
            reason, row = 'one_or_legality', i
            break
        q = nxt
        qs.append(q)
        hs.append(hn)
    if reason is None:
        join = coalescence(xs[len(qs)-1], q)
        if join is not None:
            reason, row = 'coalescence:'+join[0], len(qs)-1
        else:
            reason, row = 'source_leaves_binary', len(es)
    best_width, slope = strip(xs[:len(qs)], qs)
    if best_width >= width:
        outcome = 'strip'
    else:
        outcome = reason
    return dict(r=r, width=width, seed=seed, heights=hs, source=xs[:len(qs)],
                lift=qs, exponents=es[:len(qs)-1], event=reason, event_row=row,
                optimal_width=str(best_width), optimal_slope=str(slope),
                outcome=outcome, first_nonbinary_exponent=next_e)


def prefix_seeds(r, width):
    b = 1 << (r+1)
    x = b-1
    hmax = max(h for h in range(20) if (1 << h)-1 < 7*width)
    seeds = set()
    for h in range(hmax+1):
        for k in range(1, 1 << (hmax+1)):
            q = (1 << h)*(b*k-1)
            if x < q < (1 << hmax)*x:
                seeds.add(q)
    return sorted(seeds)


def ordinary_native(e, a, c, start):
    xs, x = [], start
    for exponent in e:
        xs.append(x)
        z = a*x+c
        check(z > 0 and height(z) == exponent, 'literal native exponent')
        x = z >> exponent
    check(x == start, 'native closure')
    exits = set(e)-{1}
    # Same proof applies when a+1 <= 2^r in every exit class.
    check(all(a+1 <= 1 << r for r in exits), 'stated multiplier scope')
    bound = 1+sum(r-1 for r in exits)
    accepted = {}
    for seed in range(start, (1 << bound)*start+1):
        q, qs, hs = seed, [], []
        good = True
        for exponent in e:
            h = height(q)
            if h > bound:
                good = False
                break
            qs.append(q)
            hs.append(h)
            z = a*q+c*(1 << h)
            if z <= 0 or z % (1 << exponent):
                good = False
                break
            nxt = z >> exponent
            hn = height(nxt)
            if hn > bound or exponent+hn-h < 1 or (exponent == 1 and hn != h):
                good = False
                break
            q = nxt
        if not good or q != seed:
            continue
        t = min(hs)
        qs = tuple(q >> t for q in qs)
        hs = tuple(h-t for h in hs)
        width, slope = strip(xs, qs)
        if width < 1 and slope > 0:
            f = [exponent+hs[(i+1)%len(e)]-hs[i] for i,exponent in enumerate(e)]
            accepted[qs] = dict(lift=qs, labels=hs, target=f,
                               exit_loss=sum(x>1 for x in e)-sum(x>1 for x in f),
                               strip_width=str(width))
    # A singleton source has a constant valid floor at any positive slope;
    # its width minimizer alpha=0 is harmless in that separate case.
    if len(set(xs)) == 1:
        accepted[(start,)] = dict(lift=[start], labels=[0], target=list(e), exit_loss=0)
    return dict(e=e, multiplier=a, forcing=c, source=xs, bound=bound,
                accepted=list(accepted.values()))


def abstract_bound_tests():
    tests = []
    for maximum in range(2, 18):
        bound = 1+maximum*(maximum-1)//2
        labels, exponents = [], []
        h = bound
        for e in range(2, maximum):
            labels.append(h)
            exponents.append(e)
            h -= e-1
        check(h == maximum, 'abstract descent reaches last class')
        labels += [maximum, 1, 0]
        exponents += [maximum]*3
        for e in set(exponents):
            powers = [1 << h for h, r in zip(labels, exponents) if r == e]
            check(max(powers)-min(powers) < 3+(1 << e), 'abstract class range')
        target = [e+labels[(i+1)%len(labels)]-labels[i] for i,e in enumerate(exponents)]
        check(min(target) >= 1 and sum(target) == sum(exponents), 'abstract legal closure')
        check(max(labels) == bound, 'abstract bound attained')
        tests.append(dict(exponents=exponents, labels=labels, target=target, bound=bound))
    return tests


def run():
    abstract = abstract_bound_tests()
    native = [ordinary_native(*args) for args in [
        ((2,), 3, 1, 1),
        ((1,2), 3, -1, 5),
        ((1,1,1,2,1,1,4), 3, -1, 17),
        ((1,3,3), 5, 1, 17),
        ((1,1,5), 5, 1, 13),
    ]]
    check(all(any(z['exit_loss'] == 0 for z in case['accepted']) for case in native), 'native identities retained')
    check(any(z['exit_loss'] == 1 for z in native[3]['accepted']), 'five-map allowed descent retained')
    mersenne = []
    for r in (2,4,8,12,16,20,24,28,32,40,64,100):
        x = (1 << (r+1))-1
        seeds = prefix_seeds(r, 1)
        check(seeds == [2*x, 2*x+1, 3*x+2], 'complete height-two Mersenne prefix seeds')
        for width in (1,2,3,4,5,8):
            rows = [prefix_return(r,width,seed) for seed in prefix_seeds(r,width)]
            mersenne.extend(rows)
    check(all(z['outcome'] != 'source_leaves_binary' for z in mersenne
              if z['r'] >= 4 and z['width'] <= 5), 'declared narrow-strip prefix tests')
    # Complete finite parameter table in the W<5 proof, with u=1 mod8.
    narrow_cases = [(t,k) for t in range(5) for k in range(2,12)
                    if Q(1 << t,2)*(k-1) < 5]
    narrow_checks = 0
    for u in range(1,8192,8):
        v = (3*u+1)//4
        for t,k in narrow_cases:
            a,b0 = (1 << t)*k,(1 << t)*(k-1)
            if b0 % 2:
                check(t == 0 and k % 2 == 0, 'first division exclusion')
                narrow_checks += 1
                continue
            b1 = b0//2
            q1 = a*u+b1
            if k == 3:
                check(q1 == (1 << t)*(3*u+1), 'known rotation coalescence')
            elif k == 2:
                check((3*q1+low(q1))//4 == a*v and (3*q1+low(q1)) % 4 == 0,
                      'constant-lift coalescence')
            elif (t,k) in ((1,4),(0,5)):
                check((3*q1+low(q1)) % 4 != 0, 'second division exclusion')
            else:
                check((t,k) in ((1,5),(0,7),(0,9)), 'exhausted narrow table')
                check((3*q1+low(q1)) % 4 == 0, 'exact second row')
                b2 = (3*q1+low(q1))//4-a*v
                check(b0-b2 >= 5, 'second interior-point strip exclusion')
            narrow_checks += 1
    incoming_checks = 0
    for x in range(1,2048,2):
        e = height(3*x+1)
        if e > 2:
            continue
        xn = (3*x+1) >> e
        for b in range(-1,7):
            q = 7*x+b
            numerator = 3*q+low(q)
            if numerator % (1 << e):
                continue
            qn = numerator >> e
            if e+height(qn)-height(q) < 1 or (e == 1 and height(qn) != height(q)):
                continue
            bn = qn-7*xn
            if bn == 6:
                check(b == 6 and e == 1, 'only internal entrance to carry six')
            incoming_checks += 1
    check(low(7*43+3) == 16 and (3*(7*43+3)+16)//2 == 7*65+9,
          'local carry overshoot outside the fixed band')
    payload = dict(abstract_sharpness=abstract, native=native, mersenne=mersenne,
                   narrow_table_cases=narrow_cases,narrow_table_checks=narrow_checks,
                   incoming_carry_checks=incoming_checks)
    summary = dict(abstract_tests=len(abstract), native_counts=[len(c['accepted']) for c in native],
                   native_bounds=[c['bound'] for c in native], prefix_tests=len(mersenne),
                   narrow_table_checks=narrow_checks,incoming_carry_checks=incoming_checks,
                   surviving_prefixes=[{k:z[k] for k in ('r','width','seed','event_row','optimal_width','first_nonbinary_exponent')}
                     for z in mersenne if z['outcome'] == 'source_leaves_binary'])
    return payload, summary
