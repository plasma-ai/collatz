"""All source windings in one finite graph, with exact cycle or rank certificates."""
from collections import deque
import json

from . import carries as v
from .core import affine, need, orbit, splice_cost
from .carries import v2


def graph(w, d):
    xsq = orbit(w, d)
    need(d > 0 and d % 2 == 1, 'positive odd native offset')
    need(all(x.denominator == 1 for x in xsq), 'ordinary source phases')
    xs = list(map(int, xsq))
    p, k = len(w), w.count('1')
    E = 2*k-p
    need(min(xs) > 2*d and E > 0, 'safe source and positive excess')
    source_A, source_S, source_Q = affine(w)
    need(source_Q > source_A and (source_Q-source_A)*xs[0] == d*source_S,
         'entire source divisor')
    for i, x in enumerate(xs):
        need(x % 2 == int(w[i]), 'literal source parity')
        need(((3*x+d)//2 if x % 2 else x//2) == xs[(i+1) % p],
             'literal source transition')
    vertices = [(i, y) for i, x in enumerate(xs)
                for y in range(1 + (x % 2 == 0), x, 2)
                if y not in (d, 2*d)]
    ids = {v: j for j, v in enumerate(vertices)}
    need(len(vertices) == sum((x-1)//2 for x in xs)-p, 'complete vertex range')
    adj = [[] for _ in vertices]
    rev = [[] for _ in vertices]
    maximum_r = 0
    edges = 0
    for u, (i, y) in enumerate(vertices):
        e = int(w[i])
        j = (i+1) % p
        z = (3*y+d)//2 if e else y//2
        need(z == xs[j] - 3**e*((xs[i]-y)//2), 'source-coupled endpoint')
        if z in (d, 2*d):
            continue
        b = z-2*d
        need(b != 0, 'terminal fixed point removed')
        for r in range(v2(b)//2+1):
            endpoint = 2*d+3**r*(b//4**r)
            dest = ids.get((j, endpoint))
            if dest is None:
                continue
            need(0 < endpoint < xs[j], 'pointwise endpoint cap')
            actual = z
            for _ in range(r):
                need(actual % 4 == 2, 'literal 01 parity')
                need(0 < actual//2 < max(xs), 'inserted half phase cap')
                actual = (3*(actual//2)+d)//2
                need(0 < actual < max(xs), 'inserted endpoint cap')
            need(actual == endpoint, 'literal J composition')
            adj[u].append((dest, r))
            rev[dest].append(u)
            edges += 1
            maximum_r = max(maximum_r, r)
    # Delete sinks. The complement contains a directed cycle iff nonempty.
    outdegree = [len(row) for row in adj]
    queue = deque(u for u, count in enumerate(outdegree) if count == 0)
    removed = [False]*len(vertices)
    rank = [0]*len(vertices)
    while queue:
        u = queue.popleft()
        removed[u] = True
        for parent in rev[u]:
            rank[parent] = max(rank[parent], rank[u]+1)
            outdegree[parent] -= 1
            if outdegree[parent] == 0:
                queue.append(parent)
    live = [u for u in range(len(vertices)) if not removed[u]]
    B = max(2*d-1, max(xs)-2*d-1)
    r_bound = (B.bit_length()-1)//2
    need(maximum_r <= r_bound, 'source-derived local insertion bound')
    result = dict(source_word=w, offset=d, source=xs, source_max=max(xs),
                  source_D=source_Q-source_A,
                  p=p, k=k, E=E, vertices=len(vertices), edges=edges,
                  largest_edge_insertion=maximum_r, surviving_vertices=len(live),
                  acyclic=not live, longest_deleted_path=max((rank[u] for u in range(len(vertices)) if removed[u]), default=0),
                  complete_winding_bound=len(vertices)//p,
                  complete_display_bound=len(vertices)*(1+2*r_bound))
    if not live:
        need(all(rank[u] > rank[t] for u, row in enumerate(adj) for t, _ in row),
             'complete decreasing rank certificate')
        result['rank_counts'] = {j: rank.count(j) for j in range(max(rank)+1)}
        return result
    u = live[0]
    seen, path = {}, []
    while u not in seen:
        seen[u] = len(path)
        t, r = next((t, r) for t, r in adj[u] if not removed[t])
        path.append((u, t, r))
        u = t
    cycle_edges = path[seen[u]:]
    zero = next(j for j, (u, _, _) in enumerate(cycle_edges) if vertices[u][0] == 0)
    cycle_edges = cycle_edges[zero:] + cycle_edges[:zero]
    n = len(cycle_edges)//p
    need(n*p == len(cycle_edges), 'whole source windings')
    need(sum(r for _, _, r in cycle_edges) > 0,
         'a strict-descent graph cycle uses a positive insertion')
    word = ''.join(w[vertices[u][0]]+'01'*r for u, _, r in cycle_edges)
    target = []
    y = vertices[cycle_edges[0][0]][1]
    start = y
    for bit in word:
        need(y % 2 == int(bit), 'full target parity')
        target.append(y)
        y = (3*y+d)//2 if bit == '1' else y//2
    need(y == start and max(target) < max(xs), 'complete closed height descent')
    need(2*word.count('1')-len(word) == n*E > 0, 'faithful nonterminal excess')
    A, S, Q = affine(word)
    need(Q > A and (Q-A)*start == d*S, 'literal full target divisor')
    least = target.index(start, 1) if start in target[1:] else len(target)
    primitive_target = target[:least]
    need(target == primitive_target*(len(target)//least), 'least orbit period')
    cost = splice_cost(w, d, primitive_target)
    result.update(source_windings=n, display_word=word, display_period=len(word),
                  insertions=sum(r for _, _, r in cycle_edges),
                  displayed_target=target, least_period=least,
                  target_max=max(target), full_divisor=Q-A,
                  carries=[dict(phase=vertices[u][0], y=vertices[u][1],
                                h=(xs[vertices[u][0]]-vertices[u][1])//2, r=r)
                           for u, _, r in cycle_edges],
                  proper_arc_cost=cost)
    return result


def main():
    need(v.options(9, 14, 1, 0, 1, 1, 20) == [],
         'ordinary unit local data alone need not give an outgoing edge')
    success = graph('11100', 235)
    need(not success['acyclic'], 'known distributed native descent is included')
    need((success['vertices'],success['edges'],success['surviving_vertices']) == (4997,3322,49),
         'complete positive graph counts')
    need(success['displayed_target'] == [365,665,1115,1790,895,1460,730],
         'literal complete target witness')
    need(success['proper_arc_cost']['seed_native']['e'] == 60
         and success['proper_arc_cost']['seed_unit']['e'] == 30,
         'complete canonical costs at the selected graph output')
    print(json.dumps(success), flush=True)
    hard = graph('0101011011011', 233)
    need(hard['acyclic'] and hard['source_max'] == 6418,
         'native all-period hard instance still excludes the pure-J graph')
    need((hard['vertices'],hard['edges'],hard['longest_deleted_path']) == (24236,16128,15),
         'complete hard graph and rank bound')
    print(json.dumps(hard), flush=True)
