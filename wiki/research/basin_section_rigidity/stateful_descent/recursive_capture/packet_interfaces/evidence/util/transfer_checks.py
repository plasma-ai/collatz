"""Independent integer checks of the packet potential and trit obstruction."""

from fractions import Fraction
from pathlib import Path
import json
from packet_budget import query, step
from balanced_transfers import catalogue

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def F2(y):
    z = 3 * y + 1
    if z % 10 == 0:
        q = z // 10
        if q > 0 and q & q - 1 == 0 and ((q.bit_length() - 1) % 2 == 0):
            return 98 * q * q
    return z * z


edges = 0
sources = list(range(2, 100001)) + [(10 * 4**j - 1) // 3 for j in range(65)]
for y in sources:
    if not 50 * F2(y) >= 49 * (3 * y + 1) ** 2:
        raise ValueError(
            'Exact arithmetic obligation failed: 50 * F2(y) >= 49 * (3 * y + 1) ** 2'
        )
    outgoing = [(4 * y + 1, 4)]
    if y % 3 == 2:
        outgoing.append(((4 * y + 1) // 3, 1))
    if y % 3 == 0:
        outgoing.append((2 * y // 3, -1))
    for z, d in outgoing:
        if not Fraction(F2(z), F2(y)) <= Fraction(2) ** d:
            raise ValueError((y, z, d))
        edges += 1
cat = catalogue(14)
if cat['unresolved']:
    raise ValueError(('Unresolved native classification', cat['unresolved']))
for row in cat['rows']:
    if not 3 * row['y'] + 1 <= 7 * 2 ** row['a']:
        raise ValueError(
            "Exact arithmetic obligation failed: 3 * row['y'] + 1 <= 7 * 2 ** row['a']"
        )
orbits = []
union = set()
for m in range(9):
    path = []
    x = m
    while x not in path:
        path.append(x)
        if x == 0:
            break
        x = step(x)
    if not path[-1] == 0:
        raise ValueError('Exact arithmetic obligation failed: path[-1] == 0')
    union.update(path)
    orbits.append(path)
if not (max(union) == 26 and 15 not in union):
    raise ValueError(
        'Exact arithmetic obligation failed: max(union) == 26 and 15 not in union'
    )
if not 7 not in set((x for p in orbits[:7] for x in p)):
    raise ValueError(
        'Exact arithmetic obligation failed: 7 not in set((x for p in orbits[:7] for x in p))'
    )
rows = []
for t in range(1, 7):
    for s in range(1, 7):
        mod = 3**s
        qr = 10 * pow(8**t, -1, mod) % mod
        for j in (1, 2):
            q = qr + j * mod
            n = q * 8**t - 3
            x = q * 9**t - 3
            if not (n % mod == 7 % mod and n >= s * mod):
                raise ValueError(
                    'Exact arithmetic obligation failed: n % mod == 7 % mod and n >= s * mod'
                )
            ans = query(x, n, 2 * t + s)
            if not ans['status'] == 'exhausted':
                raise ValueError((t, s, q, ans))
            rows.append(dict(t=t, s=s, q=q, n=n, x=x, answer=ans))
out = dict(
    potential_sources=len(sources),
    potential_edges=edges,
    transfer_count=len(cat['rows']),
    transfer_bound=cat['bound'],
    small_orbits=orbits,
    small_union=sorted(union),
    packet_queries=rows,
)
(HERE / 'transfer_checks.json').write_text(json.dumps(out, indent=2))
print(
    json.dumps(
        dict(
            potential_sources=len(sources),
            potential_edges=edges,
            transfers=len(cat['rows']),
            packet_queries=len(rows),
            small_union=sorted(union),
        )
    )
)
