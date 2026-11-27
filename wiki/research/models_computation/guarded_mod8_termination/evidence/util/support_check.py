"""Exact support checks. Small semigroups, no probabilistic ideal finder."""
from support_checks_common import require, output_file, CHECKER
import json
from collections import deque

def mul(a, b):
    out = []
    for row in a:
        z = 0
        while row:
            bit = row & -row
            z |= b[bit.bit_length() - 1]
            row -= bit
        out.append(z)
    return tuple(out)

def closure(gens, identity, product):
    seen = {identity: ''}
    todo = deque([identity])
    while todo:
        x = todo.popleft()
        for name, y in gens:
            z = product(x, y)
            if z not in seen:
                seen[z] = seen[x] + name
                todo.append(z)
    return seen

def ideal(s, elements, product):
    left = {product(x, s) for x in elements}
    return {product(x, y) for x in left for y in elements}

def minimal(elements, product):
    ideals = [ideal(s, elements, product) for s in elements]
    best = min(ideals, key=len)
    require(all((best <= x for x in ideals)), 'all((best <= x for x in ideals))')
    return best

def sccs(gens):
    n = len(gens[0])
    reach = tuple((1 << i | gens[0][i] | gens[1][i] for i in range(n)))
    for _ in range(n):
        reach = mul(reach, reach)
    unseen = set(range(n))
    out = []
    while unseen:
        i = min(unseen)
        c = {j for j in unseen if reach[i] >> j & 1 and reach[j] >> i & 1}
        out.append(sorted(c))
        unseen -= c
    return out

def row(v, a):
    return mul((v,), a)[0]

def col(a, v):
    return sum((1 << i for i, r in enumerate(a) if r & v))

def check_case(name, gens, h, alpha, beta):
    n = len(gens[0])
    identity = tuple((1 << i for i in range(n)))
    ss = closure(list(zip('01', gens)), identity, mul)
    kk = minimal(ss, mul)
    e = min((x for x in kk if mul(x, x) == x))
    gg = {mul(mul(e, x), e) for x in ss}
    zero = (0,) * n
    omega = mul(gens[0], gens[0])
    require(omega[h] >> h & 1, 'omega[h] >> h & 1')

    def fmul(x, y):
        a, f = x
        b, g = y
        return (mul(a, b), tuple((i | j for i, j in zip(mul(f, b), mul(a, g)))))
    star = (omega, tuple((1 << h if i == h else 0 for i in range(n))))
    fs = closure([('0', (gens[0], zero)), ('1', (gens[1], zero)), ('*', star)], (identity, zero), fmul)
    fk = minimal(fs, fmul)
    require({x[0] for x in fk} == kk, '{x[0] for x in fk} == kk')
    fe = min((x for x in fk if x[0] == e and fmul(x, x) == x))
    f = fe[1]
    hh = {fmul(fmul(fe, x), fe) for x in fs}
    require(len(hh) == len(gg), 'len(hh) == len(gg)')
    require({x[0] for x in hh} == gg, '{x[0] for x in hh} == gg')
    for g, flag in hh:
        require(flag == tuple((i | j for i, j in zip(mul(f, g), mul(g, f)))), 'flag == tuple((i | j for i, j in zip(mul(f, g), mul(g, f))))')
    rho = row(alpha, e)
    kappa = col(e, beta)
    reachable = 0
    coreachable = 0
    for x in ss:
        reachable |= row(rho, x)
        coreachable |= col(x, kappa)
    require(reachable >> h & 1 and coreachable >> h & 1, 'reachable >> h & 1 and coreachable >> h & 1')
    table = []
    for g in sorted(gg):
        plain = bool(row(rho, g) & kappa)
        heavy = bool(row(row(rho, f), g) & kappa)
        table.append({'g': g, 'identity': g == e, 'plain': plain, 'heavy': heavy})
    return {'name': name, 'sccs': sccs(gens), 'S': len(ss), 'K': len(kk), 'flagged_S': len(fs), 'flagged_K': len(fk), 'G': len(gg), 'e': e, 'e_word': ss[e], 'f': f, 'flagged_e_word': fs[fe], 'rho': rho, 'kappa': kappa, 'table': table}

def main():
    old = [(2, 1, 4, 16, 8), (9, 2, 4, 1, 2)]
    new = [(2, 1, 8, 4, 32, 16), (5, 10, 16, 32, 16, 32)]
    results = [check_case('X5', old, 3, 5, 6), check_case('X6', new, 2, 1, 33)]
    require(results[0]['sccs'] == [[0, 1, 3, 4], [2]], "results[0]['sccs'] == [[0, 1, 3, 4], [2]]")
    require(results[1]['sccs'] == [[0, 1], [2, 3], [4, 5]], "results[1]['sccs'] == [[0, 1], [2, 3], [4, 5]]")
    require([(x['S'], x['K'], x['flagged_S'], x['flagged_K'], x['G']) for x in results] == [(10, 4, 196, 4, 2), (6, 2, 168, 32, 2)], 'exact finite support sizes')
    for x in results:
        require(x['G'] == 2, "x['G'] == 2")
        byid = {r['identity']: r for r in x['table']}
        require(byid[True]['plain'] and (not byid[True]['heavy']), "byid[True]['plain'] and (not byid[True]['heavy'])")
        require(byid[False]['plain'] and byid[False]['heavy'], "byid[False]['plain'] and byid[False]['heavy']")
    target = output_file('support_results.json')
    target.write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results, indent=2))
if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
