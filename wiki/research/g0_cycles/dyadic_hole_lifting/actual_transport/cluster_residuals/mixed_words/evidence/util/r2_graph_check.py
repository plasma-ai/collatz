"""Check finite graph closure, SCCs, and a concrete rational infinite control."""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from r2_transducer import next_phases, transition, phases_after, val2
BASE = Path(__file__).resolve().parents[1] / 'output'
from vw_tree import admissible, forced_word, mod2, x_class

def apply(w, x):
    for e in w:
        x = (3 * x + 1) / 2 ** e
    return x

def inverse(w, y):
    for e in reversed(w):
        y = (2 ** e * y - 1) / 3
    return y

def main():
    data = json.loads((BASE / 'r2_graph.json').read_text())
    states = [(Q(a), Q(b), tuple(map(tuple, xp)), tuple(map(tuple, yp))) for a, b, xp, yp in data['states']]
    require(states[0] == (Q(25, 9), Q(4, 9), phases_after((1, 3)), phases_after((3,))), 'states[0] == (Q(25, 9), Q(4, 9), phases_after((1, 3)), phases_after((3,)))')
    edges = {(i, e): (j, tuple(out)) for i, j, e, out in data['edges']}
    ids = {s: i for i, s in enumerate(states)}
    for i, s in enumerate(states):
        a, b, xp, yp = s
        require(val2(a) in (0, 1, 2) and (a + b).denominator % 2 == 1, 'val2(a) in (0, 1, 2) and (a + b).denominator % 2 == 1')
        for e in (1, 3):
            result = transition(s, e)
            if result is None:
                require((i, e) not in edges, '(i, e) not in edges')
                continue
            ns, out = result
            require(ns in ids and edges[i, e] == (ids[ns], out), 'ns in ids and edges[i, e] == (ids[ns], out)')
            for xx in (Q(1), Q(17)):
                oldx = (2 ** e * xx - 1) / 3
                require(apply(out, a * oldx + b) == ns[0] * xx + ns[1], 'apply(out, a * oldx + b) == ns[0] * xx + ns[1]')
    adjacency = [[] for _ in states]
    for (i, e), (j, out) in edges.items():
        adjacency[i].append(j)
    index, low, stack, on, components = ({}, {}, [], set(), [])

    def visit(i):
        index[i] = low[i] = len(index)
        stack.append(i)
        on.add(i)
        for j in adjacency[i]:
            if j not in index:
                visit(j)
                low[i] = min(low[i], low[j])
            elif j in on:
                low[i] = min(low[i], index[j])
        if low[i] == index[i]:
            c = []
            while True:
                j = stack.pop()
                on.remove(j)
                c.append(j)
                if i == j:
                    break
            components.append(c)
    visit(0)
    require(len(index) == len(states), 'len(index) == len(states)')
    cyclic = [c for c in components if len(c) > 1 or c[0] in adjacency[c[0]]]
    report = []
    for component in cyclic:
        ints = [(i, j, e, list(o)) for (i, e), (j, o) in edges.items() if i in component and j in component]
        require(all((e == 1 and out == [1] for i, j, e, out in ints)), 'all((e == 1 and out == [1] for i, j, e, out in ints))')
        report.append(dict(states=component, edges=ints))
    summary = json.loads((BASE / 'r2_transducer.json').read_text())
    todo = [(0, (1, 3), (3,))]
    representatives = 0
    max_length = max_exponent = max_threes = 0
    while todo:
        i, uw, vw = todo.pop()
        representatives += 1
        x, bits = x_class(uw)
        y = mod2(Q(25, 6) * (x + 1) - 1, bits - 1)
        decoded, status, _ = forced_word(y, bits - 1)
        require(status == 'open' and tuple(decoded) == vw, "status == 'open' and tuple(decoded) == vw")
        g = uw[2:]
        max_length = max(max_length, len(g))
        max_exponent = max(max_exponent, sum(g))
        max_threes = max(max_threes, g.count(3))
        for e in (1, 3):
            nw = uw + (e,)
            if admissible(nw):
                xx, bb = x_class(nw)
                yy = mod2(Q(25, 6) * (xx + 1) - 1, bb - 1)
                dd, ss, _ = forced_word(yy, bb - 1)
                require((ss == 'open') == ((i, e) in edges), "(ss == 'open') == ((i, e) in edges)")
                if (i, e) in edges:
                    j, out = edges[i, e]
                    require(tuple(dd) == vw + out, 'tuple(dd) == vw + out')
            else:
                require((i, e) not in edges, '(i, e) not in edges')
            if (i, e) in edges:
                j, out = edges[i, e]
                if (i, j) != (18, 7):
                    todo.append((j, nw, vw + out))
    ux = tuple([1, 1] + summary['entry_word_x'])
    uy = tuple([1, 1] + summary['entry_word_y'])
    x = inverse(ux, Q(-1))
    y = inverse(uy, Q(-1))
    require(y + 1 == Q(25, 6) * (x + 1), 'y + 1 == Q(25, 6) * (x + 1)')
    require(ux[:3] == (1, 1, 1), 'ux[:3] == (1, 1, 1)')
    require(apply(ux, x) == apply(uy, y) == -1, 'apply(ux, x) == apply(uy, y) == -1')
    for xx, word in ((x, ux), (y, uy)):
        for e in word + (1,) * 40:
            require(val2(3 * xx + 1) == e, 'val2(3 * xx + 1) == e')
            xx = (3 * xx + 1) / 2 ** e
    result = dict(graph_complete=True, states=len(states), edges=len(edges), direct_cylinder_representatives=representatives, acyclic_max_length=max_length, acyclic_max_exponent=max_exponent, max_threes=max_threes, cyclic_components=report, control=dict(x=str(x), y=str(y), xprefix=ux, yprefix=uy, tail=[1]))
    (BASE / 'r2_graph_check.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))
if __name__ == '__main__':
    main()
