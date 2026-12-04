"""Exact two-word transducer after the resonant first defect.

After stripping the literal leading ones, X and Y obey Y=(25X+4)/9,
with a preceding X word 13 and a preceding Y word 3. State equality
includes the exact affine map and all surviving BOD block phases.
A repeated state on a directed cycle supplies an infinite local control.
"""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / 'output'

def val2(x):
    if not x:
        return 100000
    n, d = (x.numerator, x.denominator)
    return (abs(n) & -abs(n)).bit_length() - (d & -d).bit_length()

def next_phases(phases, e):
    result = []
    for phase, has3 in phases:
        if e == 3 and has3:
            continue
        np = (phase + 1) % 4
        result.append((np, has3 or e == 3 if np else False))
    return tuple(sorted(set(result)))

def phases_after(w):
    phases = tuple(((i, False) for i in range(4)))
    for e in w:
        phases = next_phases(phases, e)
    return phases

def transition(state, e):
    a, b, xp, yp = state
    xp = next_phases(xp, e)
    if not xp:
        return None
    b = b - a / 3
    a = a * Q(2 ** e, 3)
    out = []
    while True:
        bits = 1 + val2(a)
        require(bits >= 1 and (a + b).denominator % 2 == 1, 'bits >= 1 and (a + b).denominator % 2 == 1')
        ey = val2(3 * (a + b) + 1)
        if ey >= bits:
            if bits >= 4:
                return None
            break
        if ey not in (1, 3):
            return None
        yp = next_phases(yp, ey)
        if not yp:
            return None
        out.append(ey)
        a, b = (a * Q(3, 2 ** ey), (3 * b + 1) / 2 ** ey)
    return ((a, b, xp, yp), tuple(out))

def main():
    start = (Q(25, 9), Q(4, 9), phases_after((1, 3)), phases_after((3,)))
    states = [start]
    parents = [(-1, (), ())]
    depth = [0]
    ids = {start: 0}
    queue = deque([0])
    edges = []
    cycles = []
    last = -1
    limit = 50000
    while queue and len(states) < limit:
        i = queue.popleft()
        if depth[i] != last:
            last = depth[i]
            print(json.dumps(dict(depth=last, states=len(states), frontier=len(queue) + 1, cycles=len(cycles))), flush=True)
        if depth[i] >= 80:
            break
        for e in (1, 3):
            result = transition(states[i], e)
            if result is None:
                continue
            state, out = result
            if state not in ids:
                ids[state] = len(states)
                states.append(state)
                parents.append((i, (e,), out))
                depth.append(depth[i] + 1)
                queue.append(ids[state])
            else:
                p = i
                while p >= 0 and p != ids[state]:
                    p = parents[p][0]
                if p >= 0:
                    cycles.append(dict(source=i, target=p, input=e, output=out))
            edges.append((i, ids[state], e, out))
    xexp = [val2(s[0]) for s in states]
    texp = []
    for a, _, _, _ in states:
        n, d = (a.numerator, a.denominator)
        t = 0
        while n % 3 == 0:
            n //= 3
            t += 1
        while d % 3 == 0:
            d //= 3
            t -= 1
        texp.append(t)
    result = dict(states=len(states), edges=len(edges), frontier=len(queue), max_depth=max(depth), xexp=[min(xexp), max(xexp)], texp=[min(texp), max(texp)], cycles=cycles, closed=not queue and (not cycles))
    if cycles:
        c = cycles[0]
        path, p = ([(c['input'], c['output'])], c['source'])
        while p != c['target']:
            pp, ex, ey = parents[p]
            path.append((ex[0], ey))
            p = pp
        path.reverse()
        result['cycle_word_x'] = [e for e, _ in path]
        result['cycle_word_y'] = [e for _, v in path for e in v]
        result['cycle_state'] = [str(t) for t in states[p]]
        pathx, pathy = ([], [])
        while p >= 0 and parents[p][0] >= 0:
            pp, ex, ey = parents[p]
            pathx.append(ex)
            pathy.append(ey)
            p = pp
        result['entry_word_x'] = [1, 3] + [e for v in reversed(pathx) for e in v]
        result['entry_word_y'] = [3] + [e for v in reversed(pathy) for e in v]
    graph = dict(states=[[str(a), str(b), xp, yp] for a, b, xp, yp in states], edges=edges, parents=parents, depth=depth)
    (BASE / 'r2_graph.json').write_text(json.dumps(graph))
    (BASE / 'r2_transducer.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result), flush=True)
if __name__ == '__main__':
    main()
