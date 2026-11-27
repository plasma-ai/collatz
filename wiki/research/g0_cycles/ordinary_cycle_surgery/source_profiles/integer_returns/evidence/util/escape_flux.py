"""Portable exact replay of the escape-flux and source-marked return first tests.

Scope: finite graphs, explicit native controls and finite constructor dictionaries.
The general least-visit argument is a written proof; no ordinary cycle supplier
or uniform bound on a future return is inferred from these tests.
"""
import json
from math import gcd
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
N = 0


def check(ok, reason):
    global N
    N += 1
    if not ok:
        raise RuntimeError(reason)


def v2(n):
    check(n != 0, 'nonzero valuation argument')
    n = abs(n)
    return (n & -n).bit_length() - 1


def step(y, c, q=3):
    z = q*y+c
    return z // 2**v2(z)


def reconstruct(e, c, q=3):
    k = len(e)
    total = sum(e)
    denominator = 2**total-q**k
    numerator = 0
    prefix = 0
    for i, a in enumerate(e):
        numerator += q**(k-1-i)*2**prefix
        prefix += a
    check(denominator != 0 and (c*numerator) % denominator == 0,
          'full determinant paid')
    seed = c*numerator//denominator
    ys = []
    y = seed
    for a in e:
        ys.append(y)
        check(y > 0 and y % 2 == 1, 'positive odd source or target')
        check(v2(q*y+c) == a, 'literal exponent')
        y = (q*y+c)//2**a
    check(y == seed, 'full literal cyclic seam')
    return ys, denominator


def terminal(seed, c, cache):
    path = []
    seen = {}
    y = seed
    while y not in seen and y not in cache and len(path) < 50000:
        seen[y] = len(path)
        path.append(y)
        y = step(y, c)
    check(y in seen or y in cache, 'declared finite trajectory actually closes')
    if y in seen:
        cyc = path[seen[y]:]
        word = [v2(3*z+c) for z in cyc]
        check(reconstruct(word, c)[0] == cyc, 'independent terminal-cycle affine reconstruction')
        result = min(cyc)
    else:
        result = cache[y]
    for z in path:
        cache[z] = result
    return result


def dual_graph(xs, c, J):
    k = len(xs)
    scale = 2**J
    m = min(xs)
    vertices = [(i,y) for i,x in enumerate(xs) for y in range(c+2,2*scale*x,2)]
    edges = {}
    degree = Counter()
    exits = Counter()
    source_word = [v2(3*x+c) for x in xs]
    for v in vertices:
        i,y = v
        j = (i+1) % k
        z = step(y,c)
        if z <= c or z >= 2*scale*xs[j]:
            edges[v] = None
            exits['base' if z <= c else 'upper'] += 1
        else:
            target = (j,z)
            edges[v] = target
            degree[target] += 1
            u = y
            up = z
            h = hp = 0
            while u < scale*xs[i]: u *= 2; h += 1
            while up < scale*xs[j]: up *= 2; hp += 1
            a = v2(3*y+c)
            nu = h+a-source_word[i]-hp
            check(nu in (-1,0,1), 'unit reset on the actual retained edge')
            check(Fraction(2)**(source_word[i]+nu)*up == 3*u+c*2**h,
                  'literal reset equation')
    original_degree = degree.copy()
    queue = deque(v for v in vertices if degree[v] == 0)
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        z = edges[v]
        if z is not None:
            degree[z] -= 1
            if degree[z] == 0: queue.append(z)
    remaining = [v for v in vertices if degree[v] > 0]
    check(all(y >= m for i,y in remaining), 'no strict recurrent vertex in native19 graph')
    potential = {v:0 for v in remaining}
    for v in reversed(order):
        z = edges[v]
        potential[v] = int(v[1] < m)+(potential[z] if z is not None else 0)
    for v in vertices:
        z = edges[v]
        check(potential[v]-(potential[z] if z is not None else 0) == int(v[1] < m),
              'dual equation with both exits retained')
    left = sum(v[1] < m for v in vertices)
    right = sum((1-original_degree[v])*potential[v] for v in vertices)
    check(left == right == k*((m-c)//2-1), 'unweighted full Green identity')
    positive = sum(max(0,1-original_degree[v])*potential[v] for v in vertices)
    negative = sum(min(0,1-original_degree[v])*potential[v] for v in vertices)
    weights = {v:Fraction(1,3*v[1]+c) for v in vertices}
    incoming = Counter()
    for v,z in edges.items():
        if z is not None: incoming[z] += weights[v]
    wl = sum((weights[v] for v in vertices if v[1] < m),Fraction())
    wr = sum(((weights[v]-incoming[v])*potential[v] for v in vertices),Fraction())
    check(wl == wr, 'reciprocal weighted full Green identity')
    check(max(potential.values()) == 4, 'exact native19 maximum visit count')
    return {'J':J,'vertices':len(vertices),'base_exits':exits['base'],
            'upper_exits':exits['upper'],'flux':right,'positive_flux':positive,
            'negative_flux':negative,'maximum_potential':max(potential.values())},potential


def first_returns_19():
    bad = set(range(7,19,2))
    result = {}
    for seed in sorted(bad):
        y = step(seed,5)
        seen = set()
        while y > 5 and y not in bad and y not in seen:
            seen.add(y)
            y = step(y,5)
        result[seed] = y if y in bad else ('base' if y <= 5 else 'good_cycle')
    check(result == {7:13,9:'base',11:'good_cycle',13:11,15:'base',17:7},
          'complete first-return forest on all six subminimum native seeds')
    return result


def mixed_family(xs, c, e):
    k = len(xs)
    m = min(xs)
    cache = {}
    strict = 0
    literal = 0
    literal_strict = 0
    for i,x in enumerate(xs):
        for j in range(i,k):
            seed = x+xs[j]-c
            low = terminal(seed,c,cache)
            strict += c < low < m
            y = seed
            values = []
            letters = []
            for unused in range(k):
                values.append(y)
                letters.append(v2(3*y+c))
                y = step(y,c)
            if y == seed and sum(letters) == sum(e):
                literal += 1
                literal_strict += c < min(values) < m
    return {'cases':k*(k+1)//2,'strict_eventual_cycles':strict,
            'literal_same_count_returns':literal,'literal_strict_returns':literal_strict}


def main():
    inputs = json.loads((HERE/'assets/escape_flux_inputs.json').read_text())
    sources = {name:reconstruct(inputs[name]['word'],inputs[name]['c'])[0]
               for name in ('native19','native187','pole17','failed_diagonal')}
    check(all(gcd(*(x-inputs[name]['c'] for x in xs)) == 2 for name,xs in sources.items()),
          'all four native centered gcds equal two')
    graphs = []
    prior = None
    for J in inputs['potential_scales']:
        record,potential = dual_graph(sources['native19'],5,J)
        if prior is not None:
            check(all(potential[v] >= value for v,value in prior.items()),
                  'exact increasing-scale restriction')
        check(all(potential[i,y] == {7:3,9:1,11:1,13:2,15:1,17:4}[y]
                  for i in range(3) for y in range(7,19,2)),
              'subminimum potential already stable at scale zero')
        graphs.append(record)
        prior = potential
    forest = first_returns_19()
    # One reflected native path visits smaller values but joins the original cycle.
    check([step(y,5) for y in (33,13,11,19,31,49)] == [13,11,19,31,49,19],
          'smaller transients are not a smaller cycle')
    check(all(terminal(2*x-5,5,{}) == 19 for x in sources['native19']),
          'all three native19 reflections return to the original cycle')
    xs = sources['failed_diagonal']
    c = inputs['failed_diagonal']['c']
    m = min(xs)
    check(m == 931457 and m > 33*c, 'guarded failed source has the actual large minimum')
    check(sum(inputs['failed_diagonal']['word'])*5 < len(xs)*8, 'density below eight fifths')
    cache = {}
    check(all(terminal(2*x-c,c,cache) == 101 for x in xs), 'all seventeen diagonal seeds fail')
    signed = 0
    for x in xs:
        for a in range(1,v2(x-c)):
            signed += 1
            check(terminal(c+(x-c)//2**a,c,cache) == 101,
                  'every integral negative-height seed fails')
    check(signed == 52, 'complete negative-height dictionary')
    positive = 0
    for h in inputs['dilation_positive_heights']:
        for x in xs:
            positive += 1
            seed = c+2**h*(x-c)
            y = seed
            for unused in range(h//2):
                check(v2(3*y+c) == 2, 'forced initial exponent-two corridor')
                y = step(y,c)
            check(y == c+3**(h//2)*2**(h%2)*(x-c), 'complete corridor peel')
            check(terminal(seed,c,cache) in (101,956537), 'positive-height finite repair still misses')
    check(positive == 204, 'complete declared positive-height dictionary')
    target = inputs['mixed_target']
    ys = target['states']
    check(reconstruct(target['word'],c)[0] == ys, 'explicit mixed-phase target independently reconstructs')
    i,j = target['phases']
    check(ys[0] == xs[i]+xs[j]-c == 2840953, 'source-first two-phase seed')
    check(min(ys) == 508705 and c < min(ys) < m, 'strict nonbase target minimum')
    check(len(ys) == len(xs) and sum(target['word']) == sum(inputs['failed_diagonal']['word']),
          'full unchanged native count cell')
    _, D = reconstruct(inputs['failed_diagonal']['word'],c)
    check(D == 5077565 and D % c == 0, 'actual source determinant and forcing')
    check(gcd(D,D*xs[0]//c) == 355, 'complete source gcd')
    check(all(target['word'] != target['word'][:p]*(len(ys)//p)
              for p in range(1,len(ys)) if len(ys)%p == 0), 'primitive target word')
    # The identity is over integers, stronger than a congruence.
    def numerator(e):
        rho = 0; B = 0
        for t,a in enumerate(e): rho += 3**(len(e)-1-t)*2**B; B += a
        return rho
    e = inputs['failed_diagonal']['word']
    check(numerator(target['word']) == numerator(e[i:]+e[:i])+numerator(e[j:]+e[:j])-D,
          'literal numerator sum identity')
    scale = 2**target['J']
    phase = target['source_phase']
    U = []; heights = []
    for n,y in enumerate(ys):
        u=y;h=0
        while u < scale*xs[(phase+n)%len(xs)]:u*=2;h+=1
        check(u < 2*scale*xs[(phase+n)%len(xs)], 'mixed target fits every source band')
        U.append(u);heights.append(h)
    resets = []
    for n,y in enumerate(ys):
        t = (n+1)%len(ys)
        nu = heights[n]+target['word'][n]-e[(phase+n)%len(e)]-heights[t]
        resets.append(nu)
        check(nu in (-1,0,1), 'mixed target unit reset')
        check(Fraction(2)**(e[(phase+n)%len(e)]+nu)*U[t] == 3*U[n]+c*2**heights[n],
              'mixed target closes the actual graph flow')
    check(all(z == 0 for z in resets), 'this witness has zero resets; other witnesses need not')
    families = {}
    for name in sources:
        families[name] = mixed_family(sources[name],inputs[name]['c'],inputs[name]['word'])
    check([families[name]['strict_eventual_cycles'] for name in sources] == [0,80,32,88],
          'exact mixed-phase first-test outcomes')
    check(families['pole17']['literal_same_count_returns'] == 0,
          'guarded pole source blocks the universal same-count pair factorization')
    for x in range(3,1000,2):
        exponent = v2(3*x+1)
        xp = (3*x+1)//2**exponent
        image = step(2*x-1,1)
        if exponent == 1:
            check(image == step(x,-1) and image < x, 'exact ordinary local reflection and strict first drop')
            check(step(2*x-1,1) == step((x-1)//2,1), 'the old-one reflection is a lower-seed alias')
        else:
            check(image == 2**(exponent-1)*xp-1, 'exact high-letter reflection')
    check(all(terminal(2*x-1,1,{}) == 1 for x in (3,7,15,27,31,43,63,95,127,255,511)),
          'declared ordinary local reflections reach the base')
    controls = [(3,-1,[1,2]),(3,-1,[1,1,1,2,1,1,4]),(5,1,[1,1,5]),(5,1,[1,3,3]),(3,1,[2])]
    for q,offset,word in controls:
        values,_ = reconstruct(word,offset,q)
        for n,y in enumerate(values):
            check(step(y,offset,q) == values[(n+1)%len(values)], 'positive control retained')
            if offset == -1:
                check(step(-y,1,3) == -values[(n+1)%len(values)], 'negative ordinary sign control retained')
    result = {'graphs':graphs,'native19_first_returns':forest,'mixed_families':families,
              'failed_diagonal':{'positive_heights':positive,'negative_heights':signed},
              'mixed_target':{'seed':ys[0],'minimum':min(ys),'K':len(ys),'A':sum(target['word']),
                              'J':target['J'],'source_phase':phase,'resets':resets},'checks':N}
    (HERE/'output/escape_flux_replay_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':N,'graphs':len(graphs),'mixed_families':families,'mixed_target':result['mixed_target']}))
    print('PASS finite exact tests; ordinary source-forced strict recurrence remains unproved')


if __name__ == '__main__':
    main()
