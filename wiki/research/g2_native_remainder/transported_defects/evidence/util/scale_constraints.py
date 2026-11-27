"""First test of shrinking affine recodings with finite anticipation.

State w is d consecutive binary source symbols. W=(A*z+B[w])/128**d.
For every de Bruijn edge w -> w[1:]+e, the exact deposit is required
to be one of the 21 legal seven-letter, five-one native deposits.
Integrality uses the whole source residue of w. B/128**d in [-7,1]
contains every possible bounded-state solution for 0<alpha<1.

Arc consistency followed by exact finite backtracking. No cap result is
reported as impossibility. This tests specified scales, not all recodings.
"""

from collections import deque
from itertools import combinations, product

DEPOSITS = set()
for zeros in combinations(range(7), 2):
    E = 0
    for t in range(7):
        E = E + 2**t if t in zeros else 3 * E
    DEPOSITS.add(E)


def solve(d, A, cap=200000):
    M = 128**d
    states = list(product([0, 1], repeat=d))
    ix = {w: i for i, w in enumerate(states)}
    residues = []
    domains = []
    for w in states:
        r = 0
        for e in reversed(w):
            r = (128 * r - (172 - 36 * e)) * pow(243, -1, M) % M
        residues.append(r)
        b = -A * r % M
        domains.append({b + k * M for k in range(-8, 2) if -7 * M <= b + k * M <= M})
    edges = []
    neighbors = [[] for _ in states]
    allowed = {}
    for i, w in enumerate(states):
        for e in [0, 1]:
            j = ix[w[1:] + (e,)]
            pairs = set()
            for bi in domains[i]:
                for bj in domains[j]:
                    num = A * (172 - 36 * w[0]) + 128 * bj - 243 * bi
                    if num % M == 0 and num // M in DEPOSITS:
                        pairs.add((bi, bj))
            if i == j:
                domains[i] &= {bi for bi, bj in pairs if bi == bj}
            elif (i, j) in allowed:
                allowed[i, j] &= pairs
            else:
                allowed[i, j] = pairs
                edges.append((i, j))
                neighbors[i].append((i, j))
                neighbors[j].append((i, j))

    def propagate(ds):
        queue = deque(edges)
        while queue:
            i, j = queue.popleft()
            ps = {(bi, bj) for bi, bj in allowed[i, j] if bi in ds[i] and bj in ds[j]}
            ni = {bi for bi, bj in ps}
            nj = {bj for bi, bj in ps}
            if not ni or not nj:
                return False
            if ni != ds[i]:
                ds[i] = ni
                queue.extend(neighbors[i])
            if nj != ds[j]:
                ds[j] = nj
                queue.extend(neighbors[j])
        return all(ds)

    initial_ok = propagate(domains)
    visits = 0

    def dfs(ds):
        nonlocal visits
        visits += 1
        if visits > cap:
            raise RuntimeError("search cap")
        if not propagate(ds):
            return None
        ns = [i for i, D in enumerate(ds) if len(D) > 1]
        if not ns:
            return [next(iter(D)) for D in ds]
        i = min(ns, key=lambda i: len(ds[i]))
        for b in sorted(ds[i]):
            nxt = [set(D) for D in ds]
            nxt[i] = {b}
            ans = dfs(nxt)
            if ans is not None:
                return ans
        return None

    if not initial_ok:
        status = "infeasible by exact arc consistency"
        ans = None
    else:
        try:
            ans = dfs(domains)
            status = "feasible" if ans is not None else "infeasible by complete search"
        except RuntimeError:
            status = "unresolved at cap"
            ans = None
    if ans:
        for i, w in enumerate(states):
            if (A * residues[i] + ans[i]) % M:
                raise AssertionError("integrality")
            for e in [0, 1]:
                j = ix[w[1:] + (e,)]
                E = A * (172 - 36 * w[0]) + 128 * ans[j] - 243 * ans[i]
                if E % M or E // M not in DEPOSITS:
                    raise AssertionError("deposit")
    return dict(
        d=d,
        A=A,
        denominator=M,
        status=status,
        visits=visits,
        state_count=len(states),
        scaled_intercepts=ans,
    )
