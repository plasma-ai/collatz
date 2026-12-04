"""Pure unit transport on the retained source-word and rotation graph."""

from math import gcd
from util.arithmetic import require, rho


def necklace(word):
    t = len(word)
    return min((tuple((word[(i + j) % t] for j in range(t))) for i in range(t)))


def analyse(k, w):
    n = len(w)
    t, two_a = (n // 2, sum(w))
    a = two_a // 2
    D, M = (2**a - 3**t, 2**a + 3**t)
    require(
        n % 2 == 0 and two_a % 2 == 0 and (t % 2 == 1),
        'n % 2 == 0 and two_a % 2 == 0 and (t % 2 == 1)',
    )
    require(k * rho(w) % (D * M) == 0, 'k * rho(w) % (D * M) == 0')
    h = [sum((w[(i + j) % n] for j in range(t))) - a for i in range(n)]
    rows, classes = ([], {})
    for i in range(n):
        if h[i] < 0 or w[(i + t - 1) % n] <= h[i]:
            continue
        P = [w[(i + j) % n] for j in range(t)]
        Q = [w[(i + t + j) % n] for j in range(t)]
        v1 = P[:-1] + [P[-1] - h[i]]
        v2 = Q[:-1] + [Q[-1] + h[i]]
        require(
            min(v1) >= 1 and sum(v1) == a and (sum(v2) == a),
            'min(v1) >= 1 and sum(v1) == a and (sum(v2) == a)',
        )
        r1, r2 = (rho(v1), rho(v2))
        require(r1 == rho(P) and r2 == rho(Q), 'r1 == rho(P) and r2 == rho(Q)')
        sD = k * (r1 + 2 ** h[i] * r2)
        sM = k * (r1 - 2 ** h[i] * r2)
        require(sD % D == 0 and sM % M == 0, 'sD % D == 0 and sM % M == 0')
        rows.append(
            dict(
                i=i,
                h=h[i],
                v1=v1,
                v2=v2,
                g1=gcd(r1, D),
                g2=gcd(r2, D),
                unitD=gcd(r1, D) == 1,
                unitD_scaled=gcd(k * r1, D) == 1,
            )
        )
        for lab, v in (('v1', v1), ('v2', v2)):
            classes.setdefault(necklace(v), []).append((i % t, i, lab))
    shared = {str(c): occ for c, occ in classes.items() if len({o[0] for o in occ}) > 1}
    return dict(
        forcing=k,
        t=t,
        a=a,
        D=D,
        M=M,
        gcd_kD=gcd(k, D),
        gcd_kM=gcd(k, M),
        H=[abs(x) for x in h[:t]],
        normal_forms=len(rows),
        rows=rows,
        distinct_classes=len(classes),
        shared_classes=shared,
    )


def rotation_multiplier(v, s, m):
    """rho(rot^s v) = 3^s 2^(-(v_0+...+v_(s-1))) rho(v) modulo any m | D."""
    return pow(3, s, m) * pow(2, -sum(v[:s]), m) % m


def monodromy(k, w):
    """Relations among rho classes modulo m=D/gcd(D,k): source edges and exact
    rotations inside a necklace class. Consistency checks include backtracking;
    they are not a cycle-space rank. A unit annihilator forces the root residue
    to vanish, but no useful annihilator is presumed to exist."""
    n = len(w)
    t, a = (n // 2, sum(w) // 2)
    D = 2**a - 3**t
    m = D // gcd(D, k)
    h = [sum((w[(i + j) % n] for j in range(t))) - a for i in range(n)]
    nodes, adj = ({}, {})

    def add(u, x, mult):
        adj.setdefault(u, []).append((x, mult))
        adj.setdefault(x, []).append((u, pow(mult, -1, m)))

    for i in range(n):
        if h[i] < 0 or w[(i + t - 1) % n] <= h[i]:
            continue
        P = [w[(i + j) % n] for j in range(t)]
        Q = [w[(i + t + j) % n] for j in range(t)]
        v1 = tuple(P[:-1] + [P[-1] - h[i]])
        v2 = tuple(Q[:-1] + [Q[-1] + h[i]])
        nodes[v1] = nodes[v2] = True
        add(v1, v2, -pow(2, -h[i], m) % m)
    words = list(nodes)
    for x in words:
        for y in words:
            if x < y and necklace(list(x)) == necklace(list(y)):
                for s in range(t):
                    if tuple(x[s:] + x[:s]) == y:
                        add(x, y, rotation_multiplier(list(x), s, m))
                        break
    seen, loops, bad = ({}, 0, [])
    for root in words:
        if root in seen:
            continue
        seen[root] = 1
        stack = [root]
        while stack:
            u = stack.pop()
            for x, mult in adj.get(u, []):
                val = seen[u] * mult % m
                if x not in seen:
                    seen[x] = val
                    stack.append(x)
                else:
                    loops += 1
                    if val != seen[x]:
                        bad.append(val * pow(seen[x], -1, m) % m)
    return dict(m=m, nodes=len(words), loops=loops // 2, nontrivial=bad)


def check_normal_form_transport(joint):
    rows = []
    units = 0
    for case in [*joint['controls'], *joint['mirror_controls']]:
        rec = analyse(case['forcing'], case['word'])
        mon = monodromy(case['forcing'], case['word'])
        require(
            not mon['nontrivial'],
            'no nontrivial closed-walk multiplier on these fixtures',
        )
        for row in rec['rows']:
            r1, r2 = rho(row['v1']), rho(row['v2'])
            require(
                gcd(r1, mon['m']) == gcd(r2, mon['m']), 'transport preserves gcd class'
            )
            units += gcd(r1, mon['m']) == 1
        rows.append(rec)
    require(
        sum(r['normal_forms'] for r in rows) == 44 and units == 43,
        'declared normal forms and reduced unit classes',
    )
