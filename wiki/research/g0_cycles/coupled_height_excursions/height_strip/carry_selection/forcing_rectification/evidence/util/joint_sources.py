"""Exact joint-source controls, complete minimum reductions and switch witnesses."""
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import comb, gcd

from .arithmetic import (compositions, primitive_period as primitive,
                         profile as unit_profile, require as need, rho,
                         valuation as val)


def profile(word, d=1):
    """All coordinates here are at the actual forcing d, unlike unit_profile."""
    p = unit_profile(word, d)
    p['d'] = d
    for key in ('P', 'Q', 'S', 'U'):
        p[key] = [d * z for z in p[key]]
    return p


def minimum_bound(t, a, d):
    """Largest integer n with 2^a n^t <= (3n+d)^t, by exact bisection."""
    def allowed(n):
        return (3 * n + d)**t >= (1 << a) * n**t
    lo, hi = 0, 1
    while allowed(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if allowed(mid):
            lo = mid
        else:
            hi = mid
    need((lo == 0 or allowed(lo)) and not allowed(lo + 1), "exact minimum bound")
    return lo


def half_cycles(t, a, d):
    """Complete, proved finite reduction: test every possible odd minimum."""
    bound = minimum_bound(t, a, d)
    hits = []
    for start in range(1, bound + 1, 2):
        x, total, w = start, 0, []
        for _ in range(t):
            z = 3 * x + d
            e = val(z)
            x, total = z >> e, total + e
            w.append(e)
            if x < start or total > a:
                break
        else:
            if x == start and total == a:
                need(d * rho(w) % ((1 << a) - 3**t) == 0, "independent numerator check")
                hits.append(dict(minimum=start, word=w, period=primitive(w)))
    return dict(bound=bound, hits=hits)


def crossing_rows(p):
    out = []
    for i in range(p['t']):
        u, un = p['U'][i], p['U'][i + 1]
        if u * un < 0:
            out.append(dict(i=i, h=p['h'][i], alpha=p['alpha'][i], u=str(u), next_u=str(un)))
    need(out, "antiperiodic nonzero difference crosses")
    return out


def boundary_anchor_check(p):
    t, d, D = p['t'], p['d'], p['D']
    uhat = [F(1 << p['A'][i], 3**i) * p['U'][i] for i in range(t + 1)]
    count = 0
    for q in product(*(sorted({0, h}) for h in p['H'][:t])):
        v = [p['alpha'][i] + q[(i + 1) % t] - q[i] for i in range(t)]
        if min(v) < 1:
            continue
        jset = []
        for i in range(t):
            sigma = -1 if q[i] != 0 else 1
            s = 1 if p['h'][i] >= 0 else -1
            jset.append(sigma * s == -1)
        phi, i = p['U'][0], 0
        while i < t:
            if not jset[i]:
                i += 1
                continue
            start = i
            while i < t and jset[i]:
                i += 1
            phi += uhat[i] - uhat[start]
        N = d * sum(p['c'][i] * (1 << q[i]) for i in range(t))
        need(N == D * p['Q'][0] - 3**t * phi, "exact boundary identity before reduction")
        need(phi != 0, "a primitive source cannot give an anchored half target")
        count += 1
    return count


def graph_edges(state, B=3):
    h, u = state
    injection = ((1 << abs(h)) - 1) * (1 if h >= 0 else -1)
    n = 3 * u - injection
    if n == 0:
        return
    for al in range(1, val(n) + 1):
        un = n // (1 << al)
        for hn in range(-B, B + 1):
            if (hn == 0) == bool(un % 2):
                continue
            e = al + max(-hn, 0) - max(-h, 0)
            f = al + max(hn, 0) - max(h, 0)
            if min(e, f) >= 1:
                yield (hn, un), al, e, f


def graph_first_test():
    """A finite escape witness only; no assertion about closed unit sources."""
    start = (3, 1)
    queue, predecessor = deque([start]), {start: None}
    end = None
    while queue:
        state = queue.popleft()
        if state[0] == 3 and abs(state[1]) > 100:
            end = state
            break
        for target, al, e, f in graph_edges(state):
            if target not in predecessor:
                predecessor[target] = (state, al, e, f)
                queue.append(target)
    need(end is not None, "finite graph escape found")
    edges, cur = [], end
    while cur != start:
        prev, al, e, f = predecessor[cur]
        edges.append((prev, cur, al, e, f))
        cur = prev
    edges.reverse()
    es, fs = [z[3] for z in edges], [z[4] for z in edges]
    need(sum(es) == sum(fs), "same initial and terminal height")
    total, length = sum(fs), len(fs)
    modulus = 1 << (total + 1)
    y = (((1 << total) - rho(fs)) * pow(3**length, -1, modulus)) % modulus
    x = 8 * y + 1
    initial = (x, y)
    values = [initial]
    for prev, target, al, e, f in edges:
        need(val(3 * x + 1) == e and val(3 * y + 1) == f, "ordinary paired exact valuations")
        x, y = (3 * x + 1) >> e, (3 * y + 1) >> f
        hn, un = target
        need((1 << max(-hn, 0)) * x - (1 << max(hn, 0)) * y == un, "ordinary difference")
        need(x > 0 and y > 0, "positive paired values")
        values.append((x, y))
    need((x, y) != initial[::-1], "pair is explicitly not a source cycle")
    # The graph contains the complete positive unit map in one channel.
    for u in range(1, 256, 2):
        al = val(3 * u + 1)
        target = (1, -((3 * u + 1) >> al))
        need((target, al, al, al) in list(graph_edges((1, -u))), "unit-map channel")
    return dict(edges=edges, initial=initial, final=(x, y), values=values,
                max_abs_U=max(abs(z[1][1]) for z in edges), e=es, f=fs)


def check_joint_sources(data):
    out = dict(controls=[], mirror_controls=[], finite_cells=[])
    for rec in data['controls']:
        d, w = rec['forcing'], rec['word']
        p, unit = profile(w, d), profile(w)
        need(primitive(w) == 2 * p['t'] and p['t'] % 2, "primitive odd-half source")
        need(p['a'] < 2 * p['t'] and len(set(p['H'])) > 1, "height and slope scope")
        need(all(z.denominator == 1 and z > 0 and int(z) % 2 for z in p['x']), "ordinary scaled source")
        need(all(z.denominator == d for z in unit['x']), "exact unit denominator")
        need(all(z.denominator == 1 for z in unit['S']), "ordinary unit sum")
        need(gcd(d, p['D']) == 1, "unchanged target test")
        count = hits = 0
        for v in compositions(p['t'], p['a']):
            count += 1
            hits += (rho(v) % p['D'] == 0)
        need(count == comb(p['a'] - 1, p['t'] - 1) and hits == 0, "complete empty unit half cell")
        out['controls'].append(dict(forcing=d, t=p['t'], a=p['a'], D=p['D'], M=p['M'],
                                   Hmax=max(p['H']), min_unit=str(min(unit['x'])),
                                   crossings=crossing_rows(unit), half_words=count,
                                   nonzero_boundary_lifts=boundary_anchor_check(unit),
                                   half_minima=half_cycles(p['t'], p['a'], 1)))
    for rec in data['mirror_controls']:
        d, w = rec['forcing'], rec['word']
        p, unit = profile(w, d), profile(w)
        need(primitive(w) == 2 * p['t'] and p['t'] % 2 and p['a'] < 2 * p['t'], "mirror source scope")
        need(all(z.denominator == 1 and z > 0 and int(z) % 2 for z in p['x']), "one ordinary changed-forcing source")
        need(all(z.denominator == d for z in unit['x']), "reduced denominator d")
        need(all(z.denominator == 1 for z in unit['U']), "full ordinary unit U")
        need(all(z.denominator == d for z in unit['S']), "missing only S integrality")
        need(gcd(d, p['M']) == 1 and p['D'] % d == 0, "denominator supported entirely on D")
        check = half_cycles(p['t'], p['a'], d)
        need(not check['hits'], "empty same-forcing half cell by full minimum census")
        out['mirror_controls'].append(dict(forcing=d, t=p['t'], a=p['a'], D=p['D'], M=p['M'],
                                         min_unit=str(min(unit['x'])), Hmax=max(p['H']),
                                         S0=str(unit['S'][0]), U=list(map(str, unit['U'][:p['t']])),
                                         half_minima=check))
    for t, a in data['finite_cells']:
        check = half_cycles(t, a, 1)
        source_check = half_cycles(2 * t, 2 * a, 1)
        need(not check['hits'] and not source_check['hits'], "finite unit source and half cells both empty")
        out['finite_cells'].append(dict(t=t, a=a, **check))
    p = profile(data['switch_word'], 2617)
    t, D = p['t'], p['D']
    q = [0] * t
    q[7] = 1
    v = [p['alpha'][i] + q[(i + 1) % t] - q[i] for i in range(t)]
    need(min(v) > 0 and sum(v) == p['a'], "legal internal-interval boundary word")
    N = 2617 * sum(p['c'][i] * (1 << q[i]) for i in range(t))
    uhat = [F(1 << p['A'][i], 3**i) * p['U'][i] for i in range(t)]
    phi = p['U'][0] + uhat[8] - uhat[7]
    I = 3**t * phi
    need(N == D * p['Q'][0] - I, "exact anchored switch identity")
    need(N % D == 0 and p['U'][8] % D != 0, "internal interval is not an endpoint-only test")
    y = [F(2617 * rho(v[i:] + v[:i]), D) for i in range(t)]
    need(all(z.denominator == 1 and z > 1 and int(z) % 2 for z in y), "positive ordinary target rows")
    for i in range(t):
        need(val(3 * int(y[i]) + 2617) == v[i], "target exact valuation")
        need((1 << v[i]) * y[(i + 1) % t] == 3 * y[i] + 2617, "all cyclic target equations")
    need(primitive(v) == 9 and primitive(p['word']) == 18 and sum(v) == 15,
         "strict original odd and shortcut target ranks")
    need(not (set(y) & set(p['x'])), "changed target values")
    out['internal_switch'] = dict(D=D, q=q, v=v, N=N, R0=N // D,
                                  phi=str(phi), I=str(I), endpoint=str(p['U'][8]),
                                  endpoint_mod_D=str(p['U'][8] % D), y=list(map(str, y)))
    out['crossing_graph'] = graph_first_test()
    need([r['half_minima']['bound'] for r in out['mirror_controls']] == [6220, 7985],
         'complete mirror-cell minimum bounds')
    need([r['nonzero_boundary_lifts'] for r in out['controls']] == [4, 21, 48, 12, 8],
         'all legal boundary lifts are covered')
    need(out['internal_switch']['R0'] == 19733
         and out['internal_switch']['phi'] == '46150795/6561'
         and out['internal_switch']['I'] == '138452385', 'retained internal switch values')
    return out
