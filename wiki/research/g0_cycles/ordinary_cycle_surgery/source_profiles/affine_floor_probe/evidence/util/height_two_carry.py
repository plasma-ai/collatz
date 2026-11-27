"""Exact bounded return, dyadic-cell and two-ended-window calibrations."""
from __future__ import annotations

from fractions import Fraction as F

from .radial_carry import corridor, require
from exit_split import nums


def v2(n):
    require(n != 0, 'nonzero valuation input')
    n = abs(n)
    return (n & -n).bit_length()-1


def vp(n, prime):
    require(n != 0, 'nonzero valuation input')
    n = abs(n)
    value = 0
    while n % prime == 0:
        value += 1
        n //= prime
    return value


def fixed_lifts(e, multiplier, forcing, start):
    ns, delta = nums(e, multiplier)
    xs = [F(forcing*n, delta) for n in ns]
    require(xs[0] == start and all(x.denominator == 1 for x in xs), 'ordinary native source')
    answers = {}
    # Every normalized height<=2 positive lift satisfies X_i<=Q_i<=4X_i.
    for seed in range(start, 4*start+1):
        value = seed
        states = []
        labels = []
        valid = True
        for exponent in e:
            h = v2(value)
            if h > 2:
                valid = False
                break
            states.append(value)
            labels.append(h)
            z = multiplier*value + forcing*(1 << h)
            if z <= 0 or z % (1 << exponent):
                valid = False
                break
            nxt = z // (1 << exponent)
            hn = v2(nxt)
            if hn > 2 or exponent+hn-h < 1 or (exponent == 1 and hn != h):
                valid = False
                break
            value = nxt
        if not valid or value != seed:
            continue
        shift = min(labels)
        qs = tuple(v >> shift for v in states)
        hs = tuple(h-shift for h in labels)
        ys = tuple(v >> h for v, h in zip(qs, hs))
        f = tuple(a+hs[(i+1)%len(e)]-hs[i] for i, a in enumerate(e))
        for i in range(len(e)):
            require(multiplier*ys[i]+forcing == (1 << f[i])*ys[(i+1)%len(e)], 'exact reconstructed native target')
        answers[qs] = dict(lift=qs, labels=hs, states=ys, target=f,
                           exit_loss=sum(a>1 for a in e)-sum(a>1 for a in f))
    return list(answers.values())


def change_window(e, f, multiplier=3, forcing=1):
    ns, delta = nums(e, multiplier)
    nt, other = nums(f, multiplier)
    require(delta == other and sum(e) == sum(f) and e != f, 'distinct same-count words')
    changes = [i for i, (a, b) in enumerate(zip(e, f)) if a != b]
    first, last = changes[0], changes[-1]
    k = sum(e[:first])+min(e[first], f[first])
    suffix = len(e)-1-last
    diff = F(forcing*(ns[0]-nt[0]), delta)
    require(diff != 0, 'distinct anchored points')
    require(v2(diff.numerator)-v2(diff.denominator) == k+v2(forcing), 'exact first-change valuation')
    require(vp(diff.numerator, multiplier)-vp(diff.denominator, multiplier) >= suffix+vp(forcing, multiplier), 'last-change divisibility')
    if multiplier == 3:
        ternary = vp(diff.numerator, 3)-vp(diff.denominator, 3)-vp(forcing, 3)
        if (e[last]-f[last]) % 2:
            require(ternary == suffix, 'odd last-change exact ternary valuation')
        else:
            require(ternary >= suffix+1, 'even last-change extra ternary factor')
    integral = diff.denominator == 1
    if integral and diff > 0 and forcing % 2 and forcing % multiplier:
        require(2**k*multiplier**suffix <= diff, 'joint integral distance lower bound')
        require(diff < F(forcing*ns[0], delta), 'positive smaller target')
    return dict(first=first, last=last, two_exponent=k, common_suffix=suffix,
                delta_difference=diff, source_start=F(forcing*ns[0], delta),
                joint_atom=2**k*multiplier**suffix, integral=integral)


def dyadic_cell(xs, qs):
    """Exact source-dependent denominator bound for a nonempty unit strip."""
    xs, qs = list(map(F,xs)), list(map(F,qs))
    require(all(x.denominator == q.denominator == 1 for x,q in zip(xs,qs)), 'integer cell data')
    candidates = {F(0)}
    for i in range(len(xs)):
        for j in range(i):
            if xs[i] != xs[j]:
                a = (qs[i]-qs[j])/(xs[i]-xs[j])
                if a >= 0:
                    candidates.add(a)
    rows = []
    for a in candidates:
        r = [a*x-q for x,q in zip(xs,qs)]
        rows.append((max(r)-min(r),a,min(r),max(r)))
    width,a,lo,hi = min(rows)
    require(width < 1 and a > 0, 'nonconstant positive-slope unit cell')
    X,m = max(xs),min(xs)
    span = int(X-m)
    require(span > 0 and a.denominator <= span, 'pair-crossing denominator')
    require(1-width >= F(1,span), 'exact rational width margin')
    b = (1-lo-hi)/2
    threshold = int((X+1)*span)
    d = 1 << threshold.bit_length()
    require(threshold < d <= 2*threshold, 'bounded dyadic denominator')
    aa,bb = round(a*d),round(b*d)
    rem = [aa*x+bb-d*q for x,q in zip(xs,qs)]
    require(aa > 0 and all(r.denominator == 1 and 0 < r < d for r in rem), 'exact strict dyadic cell')
    return dict(width=width,optimal_slope=a,centered_offset=b,a=aa,b=bb,d=d,
                remainder_min=min(rem),remainder_max=max(rem),bound=2*threshold)


def run(prior):
    counts = 0
    for n in range(1, 4096):
        def capped(q, c=1):
            return 3*q+c*min(q & -q, 4)
        require(capped(n+1) >= capped(n), 'unit positive capped monotonicity')
        require(capped(n+1, -1) >= capped(n, -1), 'unit negative capped monotonicity')
        counts += 2
    require(3*8+8 > 3*9+1, 'height-three reversal retained')
    require(3*4+5*4 > 3*5+5, 'changed-forcing height-two reversal retained')
    height3 = corridor((1,2,1,2,2,2), (1,5,1,1,1,1))
    require(max(height3['h']) == 3, 'height-three first test')
    require(height3['centered_scaled_width'] >= 1, 'height-three normalized strip cannot fit')
    cases = [
        ((2,),3,1,1),
        ((1,2),3,-1,5),
        ((1,1,1,2,1,1,4),3,-1,17),
        ((1,3,3),5,1,17),
        ((1,1,5),5,1,13),
    ]
    controls = []
    for e, g, c, x in cases:
        lifts = fixed_lifts(e,g,c,x)
        require(any(z['target'] == e for z in lifts), 'identity retained')
        controls.append(dict(e=e, multiplier=g, forcing=c, start=x, lifts=lifts))
    require(any(z['exit_loss'] == 1 and min(z['states']) == 13 for z in controls[3]['lifts']), 'native five-map descent retained')
    for i in (0,1,2,4):
        require(all(z['exit_loss'] == 0 for z in controls[i]['lifts']), 'least/native source not spuriously excluded')
    native_window = change_window((1,3,3),(1,1,5),5,1)
    dyadic = [dyadic_cell((17,43,27),z['lift']) for z in controls[3]['lifts'] if z['exit_loss'] == 1]
    e = tuple(prior['source'])
    normalized_failures = []
    successful_windows = 0
    for z in prior['targets']:
        if F(z['target_min']) >= F(z['source_min']):
            continue
        f = tuple(z['target'])
        ns, delta = nums(e)
        nt, _ = nums(f)
        if nt[0] >= ns[0]:
            continue
        normalized = change_window(e,f)
        actual = change_window(e,f,forcing=z['forcing'])
        require(actual['integral'], 'cleared forcing comparison is integral')
        successful_windows += 1
        if normalized['joint_atom'] >= normalized['source_start']:
            normalized_failures.append(dict(target=f, normalized=normalized, actual=actual))
    payload = dict(monotonicity_checks=counts, height_three_control=height3,
                   controls=controls, native_window=native_window, dyadic_cells=dyadic,
                   exact_integral_windows=successful_windows,
                   false_normalized_minimum_filters=normalized_failures)
    return payload
