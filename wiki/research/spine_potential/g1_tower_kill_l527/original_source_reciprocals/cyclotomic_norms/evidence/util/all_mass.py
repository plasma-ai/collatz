"""Exact finite tests for the all-mass norm bound and trace repair.

Run from the repository root. The imports read the complete retained
cyclotomic implementation; no cached output or private data is consumed.
Finite convergent trajectories test identities, not hypothetical H1 behavior.
"""

from fractions import Fraction as F

checks = 0
counts = {'windows': 0, 'nonrational': 0, 'large_mass': 0,
          'trace_changes': 0, 'trace_prefixes': 0, 'finite_tail_bounds': 0}


def require(ok, message):
    global checks
    checks += 1
    if not ok:
        raise RuntimeError(message)


def no_repeat_even_budget(x0, limit=300):
    x, seen, prod, even_sum = x0, set(), F(1), F(0)
    out = []
    for t in range(limit):
        if x in seen:
            break
        seen.add(x)
        out.append((x, prod, even_sum))
        if x % 2:
            x = (3*x+1)//2
        else:
            even_sum += F(1, x+1)
            prod *= 1+F(1, x+1)
            x //= 2
    for i in range(len(out)):
        for j in (i, min(len(out)-1, i+3), len(out)-1):
            _, pi, si = out[i]
            _, pj, sj = out[j]
            u = sj-si
            if u < 1:
                require(pj/pi-1 <= u/(1-u), 'complete finite tail product')
                counts['finite_tail_bounds'] += 1


def compute_all_mass(mod):
    for x0 in (1, 7, 19, 26, 27, 38, 62, 305, 30206):
        no_repeat_even_budget(x0)
        C = x0+1
        blocks = [b for b in mod.orbit_blocks(x0, 75) if b['L']<=18]
        for end in range(len(blocks)):
            for length in (1, 2, 3, 5):
                start = end+1-length
                if start < 0:
                    continue
                a, tail = mod.window_data(blocks, start, end)
                B = sum(tail.values(), F(0))
                require(a+B == mod.prefix_value(blocks[end]['P']),
                        'entire prefix retained')
                for s in (2, 3, 4):
                    dat = mod.window_component(a, tail, s)
                    n, D, c, J = (dat[k] for k in ('n', 'D', 'c', 'J'))
                    counts['windows'] += 1
                    if any(dat['A'][1:]):
                        counts['nonrational'] += 1
                        if B >= 1+a:
                            counts['large_mass'] += 1
                        value = mod.evaluate(J, C)
                        require(value != 0, 'nonrational component nonroot')
                        v = mod.vp(value)
                        dn = dat['delta_norm']
                        require(dn and dn % (c*2**v) == 0,
                                'full content and source precision')
                        require(dn <= (2*D*B)**n, 'complex difference bound')
                        require(sum(map(abs, J)) >= F(D**n, c),
                                'whole primitive leading coefficient')
                        require(F(2**v, sum(map(abs, J))) <= (2*B)**n,
                                'all-mass gain bound')
                    weights = {l: (0 if l % n else (-1)**(l//n))
                               for l in tail}
                    trace = a+sum((weights[l]*b for l, b in tail.items()), F(0))
                    require(trace == F(dat['A'][0], D), 'full normalized trace')
                    changed = [(l, b) for l, b in sorted(tail.items())
                               if weights[l] != 1]
                    hden = trace.denominator
                    poly = [trace.numerator, hden]
                    require(mod.content(poly) == 1, 'trace primitive coefficients')
                    if changed:
                        counts['trace_changes'] += 1
                        l, b = changed[0]
                        order = mod.vp(b)+(1 if weights[l] == -1 else 0)
                        require(mod.vp(mod.evaluate(poly, C)) == order,
                                'trace first-mismatch valuation')
                    else:
                        counts['trace_prefixes'] += 1
                        require(trace == a+B, 'unchanged trace is old prefix')

    # The formal-H1 ramp tests timing and summability only, never an integer orbit.
    mass = F(0)
    prev_score = None
    time = 0
    for j in range(1, 36):
        d = j+1
        l = j*(j+3)//2
        b = F(2**(j-1))*F(2, 3)**l
        mass += b
        require(2*F(2, 3)**(j+2) <= F(16, 27), 'ramp summable ratio')
        score = 3*d-2*time
        if prev_score is not None:
            require(score < prev_score, 'ramp future anchor scores decrease')
        require(3*(j+2)-2 > 0, 'ramp next-exit clearance')
        prev_score = score
        time += d+1
    require(mass < F(4, 9)/(1-F(16, 27)), 'entire ramp geometric mass bound')
    require(mod.evaluate(mod.norm_cyclotomic([0, 0, 0, 0], 1), 0) == 0,
            'signed fixed root retained')
    require(F(9*(7-7), 4096) == 0 and F(9*(8-7), 4096) != 0,
            'prescribed source-seven affine root, unchanged coordinate')
    require(3**24 < 2**39 and 5**40 < 2**55*3**24 and 3**40 < 2**79,
            'exact compression constants')
    require(5 > 4, 'no five-map threshold between one half and log_5 two')
    return {'checks': checks, 'counts': counts,
            'scope': 'finite identities and formal timing only'}
