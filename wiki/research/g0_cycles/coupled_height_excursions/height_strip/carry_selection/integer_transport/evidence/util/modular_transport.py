"""Finite modular edits and literal transport, with exact seam acceptance.

An exhausted state cap is inconclusive. Intermediate modular states need not
have legal heights. Acceptance requires a full unedited literal half circuit.
"""

from collections import deque

from .model import profile, valuation2


def setup(word, forcing):
    p = profile(word)
    if any((forcing * x).denominator != 1 for x in p['x']):
        raise ValueError('one ordinary source at the specified forcing required')
    S = [int(forcing * x) for x in p['S'][:p['t']]]
    B = [int(forcing * (s - abs(u)) / 2)
         for s, u in zip(p['S'][:p['t']], p['U'][:p['t']], strict=True)]
    return p, S, B


def literal(p, S, forcing, state):
    i, R = state
    if not 0 < R < S[i] or valuation2(R) > p['H'][i]:
        return None
    value = 3 * R + forcing * (R & -R)
    divisor = 2**p['alpha'][i]
    if value % divisor:
        return None
    V, j = value // divisor, (i + 1) % p['t']
    if not 0 < V < S[j] or valuation2(V) > p['H'][j]:
        return None
    return j, V


def target(p, S, forcing, state):
    current, path = state, [state[1]]
    for _ in range(p['t']):
        current = literal(p, S, forcing, current)
        if current is None:
            return None
        path.append(current[1])
    return tuple(path) if current == state else None


def search(word, forcing, cut=0, cap=300000):
    p, S, B = setup(word, forcing)
    seed = (cut, B[cut])
    todo, seen, parent = deque([seed]), {seed}, {}
    while todo:
        state = todo.popleft()
        path = target(p, S, forcing, state)
        if path is not None:
            trace, current = [], state
            while current != seed:
                before, operation = parent[current]
                trace.append(dict(before=before, operation=operation, after=current))
                current = before
            return dict(accepted=True, complete=False, target_state=state,
                        target_path=path, construction=list(reversed(trace)))
        i, R = state
        edges = [('double', (i, 2 * R % S[i]))]
        nxt = literal(p, S, forcing, state)
        if nxt is not None:
            edges.append(('literal', nxt))
        for operation, nxt in edges:
            if nxt[1] == 0 or nxt in seen:
                continue
            if len(seen) >= cap:
                return dict(accepted=False, complete=False, visited=len(seen))
            seen.add(nxt)
            todo.append(nxt)
            parent[nxt] = (state, operation)
    return dict(accepted=False, complete=True, states=seen)
