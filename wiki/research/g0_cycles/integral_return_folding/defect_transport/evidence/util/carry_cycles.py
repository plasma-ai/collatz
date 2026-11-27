"""Falsify a possible normal-carry rank before proposing it."""
from checks import require
import json
BOUND = 100000
qdigits = {-19 * d % 32: d for d in (0, 2, 6, 5, 9, 15)}

def edges(z):
    out = []
    if z % 8 in (0, 1):
        out.append(((9 * z - z % 8) // 8, 'P'))
    if z % 32 in qdigits:
        out.append(((27 * z + qdigits[z % 32]) // 32, 'Q'))
    return [(v, name) for v, name in out if -BOUND <= v <= BOUND]
color, stackpos, cycles = ({}, {}, [])
for start in range(-BOUND, BOUND + 1):
    if color.get(start, 0):
        continue
    stack = [(start, iter(edges(start)))]
    color[start], stackpos[start] = (1, 0)
    while stack:
        z, outgoing = stack[-1]
        row = next(outgoing, None)
        if row is None:
            color[z] = 2
            del stackpos[z]
            stack.pop()
            continue
        v, name = row
        if color.get(v, 0) == 1:
            cycle = [a for a, _ in stack[stackpos[v]:]]
            for a, b in zip(cycle, cycle[1:] + cycle[:1]):
                require(any((t == b for t, _ in edges(a))), 'any((t == b for t, _ in edges(a)))')
            cycles.append(cycle)
        elif color.get(v, 0) == 0:
            color[v], stackpos[v] = (1, len(stack))
            stack.append((v, iter(edges(v))))
print(json.dumps({'bound': BOUND, 'cycles': cycles}, indent=2))
