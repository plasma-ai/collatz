"""Finite countertests for the all-width total-integer-interval theorem."""
import sys


def need(ok, label):
    if not ok:
        raise RuntimeError(label)


def low(n):
    return n & -n


def F(n, alpha):
    r = 3*n+low(n)
    return r//(1 << alpha) if r % (1 << alpha) == 0 else None


def scc(adj):
    sys.setrecursionlimit(20000)
    n = len(adj)
    idx, lows, on = [-1]*n, [0]*n, [False]*n
    stack, answer, clock = [], [], [0]
    def visit(v):
        idx[v] = lows[v] = clock[0]
        clock[0] += 1
        stack.append(v)
        on[v] = True
        for w, a, monotone in adj[v]:
            if idx[w] == -1:
                visit(w)
                lows[v] = min(lows[v], lows[w])
            elif on[w]:
                lows[v] = min(lows[v], idx[w])
        if lows[v] == idx[v]:
            group = []
            while True:
                w = stack.pop()
                on[w] = False
                group.append(w)
                if w == v:
                    break
            answer.append(group)
    for v in range(n):
        if idx[v] < 0:
            visit(v)
    return answer


def run():
    nmax, wmax, amax = 128, 6, 10
    states = [(n, w) for n in range(1, nmax+1) for w in range(wmax+1) if n+w <= nmax]
    codes = {state: i for i, state in enumerate(states)}
    adj = [[] for _ in states]
    edge_count = 0
    for i, (n, w) in enumerate(states):
        for a in range(1, amax+1):
            images = [F(x, a) for x in range(n, n+w+1)]
            if any(x is None for x in images):
                continue
            lo, hi = min(images), max(images)
            monotone = images == sorted(images)
            for z in range(max(1, hi-wmax), min(lo, nmax)+1):
                for width in range(hi-z, wmax+1):
                    if (z, width) not in codes:
                        continue
                    adj[i].append((codes[z, width], a, monotone))
                    edge_count += 1
    groups = scc(adj)
    cyclic_groups, cyclic_states, cyclic_edges = 0, 0, 0
    for group in groups:
        ss = set(group)
        inside = [(v, e) for v in group for e in adj[v] if e[0] in ss]
        if len(group) == 1 and not inside:
            continue
        cyclic_groups += 1
        cyclic_states += len(group)
        cyclic_edges += len(inside)
        need(all(states[v][1] <= 2 for v in group), "cyclic intervals have width at most two")
        need(all(e[2] for v, e in inside), "every cyclic total edge is nondecreasing")
    # Check the exact domain formula, independently of the SCC calculation.
    for a in range(1, 13):
        modulus = 1 << a
        residues = {0, 1 << (a-1)}
        for k in range(a-1):
            mm = 1 << (a-k)
            residues.add((1 << k)*((-pow(3, -1, mm)) % mm))
        need(len(residues) == a+1, "domain residue count")
        need(all((n % modulus in residues) == (F(n, a) is not None)
                 for n in range(1, 8193)), "exact ordinary phase domain")
    need([F(112, 2), F(113, 2)] == [88, 85], "reversal survives admissible-domain repair")
    need(all(x % 3 and x//low(x) > 1 for x in (112,113,88,85)), "3-units, nontrivial cores")
    need(F(13,2) == 10 and F(17,2) == 13 and F(15,2) is None and F(16,2) == 16,
         "ordinary endpoints do not fill their integer hull")
    return {"max_coordinate": nmax, "max_width": wmax, "max_alpha": amax,
                      "states": len(states), "edges": edge_count,
                      "cyclic_sccs": cyclic_groups, "cyclic_states": cyclic_states,
                      "cyclic_edges": cyclic_edges,
                      "domain_checks": {"alpha": [1,12], "n": [1,8192]},
                      "domain_reversal": {"input": [112,113], "output": [88,85]},
                      "hull_obstruction": {"endpoints": [13,17], "images": [10,13],
                                           "undefined_interior": 15, "escaping_interior": [16,16]}}
