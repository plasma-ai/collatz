"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
from collections import deque
import json
INITIAL = (1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0)

def mul(bit, c, seen):
    t = 3 * bit + c
    out = t % 2
    cc = t // 2
    if not 0 <= cc <= 2:
        raise ValueError('evidence obligation failed')
    emit = out if seen or out else None
    return (cc, int(seen or out), emit)

def feed_y(state, y):
    st = list(state)
    out = []
    st[6] = (st[6] + st[7] * y) % 3
    st[7] = 2 * st[7] % 3
    st[11] = min(2, st[11] + 1)
    st[2], st[3], z = mul(y, st[2], st[3])
    if z is not None:
        st[8] = (st[8] + st[9] * z) % 3
        st[9] = 2 * st[9] % 3
        out.append(z)
    return (tuple(st), out)

def step(state, bit):
    st = list(state)
    st[4] = (st[4] + st[5] * bit) % 3
    st[5] = 2 * st[5] % 3
    st[10] = min(2, st[10] + 1)
    st[12] = bit
    st[0], st[1], y = mul(bit, st[0], st[1])
    ys = []
    zs = []
    if y is not None:
        ys.append(y)
        st, zs = feed_y(tuple(st), y)
    return (tuple(st), ys, zs)

def flush(state):
    st = list(state)
    ys = []
    zs = []
    while st[0]:
        bit = st[0] % 2
        st[0] //= 2
        if st[1] or bit:
            st[1] = 1
            ys.append(bit)
            st, out = feed_y(tuple(st), bit)
            st = list(st)
            zs.extend(out)
    while st[2]:
        bit = st[2] % 2
        st[2] //= 2
        if st[3] or bit:
            st[3] = 1
            zs.append(bit)
            st[8] = (st[8] + st[9] * bit) % 3
            st[9] = 2 * st[9] % 3
    if not (st[1] == st[3] == 1 and st[11] >= 1):
        raise ValueError('evidence obligation failed')
    return (tuple(st), ys, zs)
start, _, _ = step(INITIAL, 1)
seen = {start}
todo = deque([start])
edges = 0
terminals = 0
halt_targets = 0
while todo:
    st = todo.popleft()
    if st[10] == 2 and st[12] == 1 and (st[4] != 0):
        end, yy, zz = flush(st)
        if not (end[6] != 0 and end[8] != 0):
            raise ValueError('evidence obligation failed')
        terminals += 1
        halt_targets += end[11] == 1
    for b in (0, 1):
        nn, yy, zz = step(st, b)
        edges += 1
        if nn not in seen:
            seen.add(nn)
            todo.append(nn)

def odd(n):
    return n // (n & -n)

def direct(n):
    return odd(3 * n + 1)

def check(n):
    bits = list(map(int, bin(n)[2:][::-1]))
    if not bits[0] == 1:
        raise ValueError('evidence obligation failed')
    st = INITIAL
    ys = []
    zs = []
    for b in bits:
        st, y, z = step(st, b)
        ys.extend(y)
        zs.extend(z)
    if not (st in seen and st[10] == 2 and (st[12] == 1) and (st[4] != 0)):
        raise ValueError('evidence obligation failed')
    end, y, z = flush(st)
    ys.extend(y)
    zs.extend(z)
    if not ys[0] == ys[-1] == zs[0] == zs[-1] == 1:
        raise ValueError('evidence obligation failed')
    y = sum((b * 2 ** i for i, b in enumerate(ys)))
    z = sum((b * 2 ** i for i, b in enumerate(zs)))
    if not (y == direct(n) and z == direct(y)):
        raise ValueError('evidence obligation failed')
    if not (end[4], end[6], end[8]) == (n % 3, y % 3, z % 3):
        raise ValueError('evidence obligation failed')
    if not (end[11] == 1) == (y == 1):
        raise ValueError('evidence obligation failed')
    return (y, z)
inputs = {n for n in range(3, 4096, 2) if n % 3}
inputs.update((n for k in range(2, 100) for n in (2 ** k - 1, 2 ** k + 1, 3 * 2 ** k - 1) if n > 1 and n % 3))
for n in inputs:
    check(n)
for n in (5, 7, 41, 51978239, 1332145439):
    check(n)
record = {'standing': 'complete arithmetic product only; no paying cone', 'states': len(seen), 'edges': edges, 'accepting_terminal_states': terminals, 'terminal_states_with_Sn_equal_1': halt_targets, 'literal_source_tests': len(inputs) + 5, 'state_fields': ['carry1', 'seen1', 'carry2', 'seen2', 'residue_n', 'phase_n', 'residue_Sn', 'phase_Sn', 'residue_S2n', 'phase_S2n', 'source_length_cap2', 'Sn_length_cap2', 'last_source_bit'], 'initial_forced_one_state': start}
json.dump(record, open(O / 'unit_double_product.json', 'w'), indent=2)
print('PASS', record)

if (len(seen),edges,terminals,halt_targets,len(inputs)+5)!=(289,578,96,2,1546):raise ValueError('complete graph and literal coverage')
