"""A connected integer floor-cycle defeats monotone pulse domination.

This is not an ordinary unit cycle: every remainder is retained, and the
strict one is positive. The exact full binary matching detects that defect.
"""
from pathlib import Path
import json
from bit_transport import cap, rational_cycle, trajectory
from boolean_invariants import machine

def fast_machine(e):
    lengths = [e[(i - 1) % len(e)] for i in range(len(e))]
    offsets = []
    n = 0
    for length in lengths:
        offsets.append(n)
        n += length
    E = n

    def pack(buf, h):
        return sum((x << o for x, o in zip(buf, offsets))) + sum((x << E + i for i, x in enumerate(h)))

    def step(state):
        buf = [state >> o & (1 << l) - 1 for o, l in zip(offsets, lengths)]
        h = [state >> E + i & 1 for i in range(len(e))]
        nb, nh = ([], [])
        for i, v in enumerate(e):
            target = buf[(i + 1) % len(e)] >> v - 1 & 1
            q = (buf[i] & 1) + h[i] - target
            bit = q % 2
            carry = (q + bit) // 2
            if not carry in (0, 1):
                raise AssertionError('Failed obligation: carry in (0, 1)')
            nb.append((buf[i] << 1 | bit) & (1 << lengths[i]) - 1)
            nh.append(carry)
        return pack(nb, nh)
    return (lengths, offsets, E, pack, step)

def main():
    path = []
    y = 27
    while y != 1:
        path.append(y)
        z = 3 * y + 1
        y = z // (z & -z)
    choices = []
    for i, y in enumerate(path):
        for j, x in enumerate(path[:i]):
            z = 3 * y + 1
            for e in range(1, z.bit_length()):
                if z >> e == x and z % (1 << e):
                    choices.append((max(path[j:i + 1]), i - j + 1, j, i, e))
    maxval, k, j, i, closing_e = min(choices)
    vals = path[j:i + 1]
    e = []
    for y in vals[:-1]:
        z = 3 * y + 1
        e.append((z & -z).bit_length() - 1)
    e.append(closing_e)
    shift = next((s for s in range(k) if cap(e[s:] + e[:s])))
    e = e[shift:] + e[:shift]
    vals = vals[shift:] + vals[:shift]
    R = [3 * vals[t] + 1 - (1 << v) * vals[(t + 1) % k] for t, v in enumerate(e)]
    if not all((0 <= r < 1 << v and r % 2 == 0 for r, v in zip(R, e))):
        raise AssertionError('Failed obligation: all((0 <= r < 1 << v and r % 2 == 0 for r, v in zip(R, e)))')
    if not sum((r > 0 for r in R)) == 1:
        raise AssertionError('Failed obligation: sum((r > 0 for r in R)) == 1')
    if not (1 << sum(e) > 3 ** k and sum(e) < 2 * k and cap(e)):
        raise AssertionError('Failed obligation: 1 << sum(e) > 3 ** k and sum(e) < 2 * k and cap(e)')
    fixed = rational_cycle(e)
    if not all((x > y for x, y in zip(fixed, vals))):
        raise AssertionError('Failed obligation: all((x > y for x, y in zip(fixed, vals)))')
    lengths, offsets, E, pack, step = fast_machine(e)
    initial = pack([1] * k, [1] * k)
    buf = [1] * k
    for t, (v, r) in enumerate(zip(e, R)):
        for column in range(1, v):
            if r >> column & 1:
                buf[(t + 1) % k] |= 1 << v - column
    dominating = pack(buf, [1] * k)
    if not (dominating & initial == initial and dominating != initial):
        raise AssertionError('Failed obligation: dominating & initial == initial and dominating != initial')
    state = dominating
    for column in range(1, 1 + max(vals).bit_length() + max(e)):
        state = step(state)
        if not all((state >> off & 1 == y >> column & 1 for off, y in zip(offsets, vals))):
            raise AssertionError('Failed obligation: all((state >> off & 1 == y >> column & 1 for off, y in zip(offsets, vals)))')
    if not state == 0:
        raise AssertionError('Failed obligation: state == 0')
    unit = initial
    visited = {}
    for column in range(2000):
        if not unit != 0:
            raise AssertionError('Failed obligation: unit != 0')
        if unit in visited:
            break
        visited[unit] = column
        unit = step(unit)
    row = dict(values=vals, word=e, K=k, E=E, remainder=R, cap=True, max=maxval, unit_fixed_values=[str(v) for v in fixed], initial=str(initial), dominating=str(dominating), dominating_zero_steps=max(vals).bit_length() + max(e), unit_checked_steps=len(visited), unit_repeat=unit in visited, unit_period=len(visited) - visited[unit] if unit in visited else None)
    Path(__file__).with_suffix('.json').write_text(json.dumps(row, indent=2) + '\n')
    print(row)
if __name__ == '__main__':
    main()
