"""Exact author checks for the least-source and preparation attacks.

All ordinary sources are fixed before their complete histories are followed.
No finite check asserts a divergent orbit or an H1/H2 occurrence theorem.
"""

from fractions import Fraction as F
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())


def require(test, message):
    if not test:
        raise AssertionError(message)


def step(x, m=3, sign=1):
    return (m * x + sign) // 2 if x & 1 else x // 2


def depth(x):
    return ((x + 1) & -(x + 1)).bit_length() - 1


def orbit(n):
    values, seen = [], set()
    x = n
    while x != 1:
        require(len(values) < 100000, "complete-history cap")
        require(x not in seen, "unexpected cycle")
        seen.add(x)
        values.append(x)
        x = step(x)
    values.extend([1, 2])
    return values


def at(values, t):
    return values[t] if t < len(values) else values[-2 + (t - len(values)) % 2]


def pair(n):
    nv, hv = orbit(n), orbit((n - 1) // 2)
    rows = []
    a = 1
    for t in range(max(len(nv) - 1, len(hv)) + 2):
        x, y = at(nv, t + 1), at(hv, t)
        p, q = 3 ** max(a, 0), 3 ** max(-a, 0)
        c = q * (x + 1) - p * (y + 1)
        rows.append((t, x, y, a, c))
        a += (x & 1) - (y & 1)
    return rows


def inverse_min(a, multiplier, node_cap=300000):
    cap = a * multiplier
    seen, stack = {a}, [a]
    while stack:
        x = stack.pop()
        predecessors = [2 * x]
        if x % 3 == 2:
            predecessors.append((2 * x - 1) // 3)
        for y in predecessors:
            if y <= cap and y not in seen:
                seen.add(y)
                stack.append(y)
                if len(seen) >= node_cap:
                    return dict(endpoint=a, height_cap=cap, minimum=min(seen),
                                states=len(seen), exhaustive=False)
    return dict(endpoint=a, height_cap=cap, minimum=min(seen),
                states=len(seen), exhaustive=True)


def preparations(n):
    """Successive maximal companion runs with every original unit retained."""
    h = (n - 1) // 2
    values = orbit(h)
    rows = []
    t = 0
    while t < len(values) - 2:
        if not values[t] & 1:
            t += 1
            continue
        ell = depth(values[t])
        v = t + ell
        if v >= len(values) - 2:
            break
        b = 0
        while not values[v] & 1:
            b += 1
            v += 1
        ell_next = depth(values[v])
        u = (values[t] + 1) // 2**ell
        u_next = (values[v] + 1) // 2**ell_next
        require(u & 1 and u_next & 1, "maximal-run odd units")
        require(3**ell * u + 2**b - 1 == 2**(b + ell_next) * u_next,
                "exact whole-preparation unit identity")
        require((3**ell * u - (1 - 2**b)) % 2**(b + ell_next) == 0,
                "next-run congruence")
        price = F(3**ell * u + 2**b - 1, 3**ell * u)
        rows.append(dict(clock=t, ell=ell, b=b, ell_next=ell_next,
                         u=u, u_next=u_next, kick_ratio=str(price),
                         after_original_bits=t >= n.bit_length()))
        t = v
    if rows:
        product = F(1)
        for row in rows:
            product *= F(3**row['ell'], 2**(row['b'] + row['ell_next']))
            product *= F(row['kick_ratio'])
        require(product == F(rows[-1]['u_next'], rows[0]['u']),
                "cumulative unit ledger telescopes")
    post = [r for r in rows if r['after_original_bits']]
    return dict(original=n, bits=n.bit_length(), preparations=len(rows),
                post_bit_preparations=len(post),
                post_bit_congruence_lengths=sum(r['b'] + r['ell_next'] for r in post),
                post_bit_unit_increases=[r for r in post if r['u_next'] > r['u']],
                rows=rows)


def checks():
    data = {}
    source_set = [27, 23547, 17023, 5535, 111]
    asset = ROOT / 'wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/assets/ordinary_prefixes.json'
    source_set.extend(int(r['original']) for r in json.loads(asset.read_text())['rows'])
    actual = []
    for n in source_set:
        vals = orbit(n)
        records, high = [], 0
        for t, x in enumerate(vals):
            if x > high:
                high = x
                # The displayed original path is an inverse-tree certificate.
                require(all(z <= x for z in vals[:t+1]), "record inverse height")
                require(all(vals[j+1] == step(vals[j]) for j in range(t)),
                        "record inverse edges")
                records.append(dict(clock=t, endpoint=x))
        actual.append(dict(original=n, history_length=len(vals), records=records,
                           peak=max(vals), peak_clock=vals.index(max(vals))))
    data['fixed_original_records'] = actual

    data['deterministic_inverse_trees'] = [
        inverse_min(a, multiplier)
        for a in (41, 242, 4616, 6560, 531440)
        for multiplier in (1, 4, 16)
    ]
    require(all(row["exhaustive"] for row in data["deterministic_inverse_trees"]),
            "complete inverse-tree coverage")

    # A rigorous family independent of bounded enumerations.
    family = []
    for d in (8, 12, 16, 32, 64, 128, 256):
        n = 2**d - 1
        values = [3**j * 2**(d-j) - 1 for j in range(d+1)]
        require(values[0] == n and values[-1] == 3**d - 1, "inverse family endpoints")
        require(all(values[j+1] == step(values[j]) and values[j+1] > values[j]
                    for j in range(d)), "monotone ordinary family")
        family.append(dict(d=d, original=n, endpoint=values[-1],
                           ratio=str(F(values[-1], n))))
    data['record_family'] = family

    ladder_rows = []
    for d, u in ((2, 7), (2, 5887), (7, 133), (8, 1), (12, 1), (16, 1), (24, 1), (32, 1)):
        n = 2**d * u - 1
        ladder = []
        for k in range(d+1):
            z = 2**k * u - 1
            if z < 1:
                continue
            vals = orbit(z)
            require(at(vals, k) == 3**k * u - 1, "whole ladder identity")
            ladder.append(dict(k=k, original=z, terminal=at(vals, k),
                               time_to_one=vals.index(1)))
        ladder_rows.append(dict(d=d, u=u, original=n, ladder=ladder))
    data['ordinary_ladders'] = ladder_rows

    data['preparations'] = [preparations(n) for n in source_set]
    witnesses = pair(17023)
    require(witnesses[23] == (23, 131041, 43685, 1, -16), "post-bit valuation witness")
    require(depth(witnesses[27][2]) == 13, "post-bit companion burst")
    require(all(row[1] >= 17023 for row in witnesses[:41]), "displayed whole input floor")
    require(witnesses[40] == (40, 177110, 1594322, -2, -324), "burst endpoint")
    data['post_bit_witness'] = [witnesses[t] for t in (23, 27, 40)]

    # Re-derive positive normalization on complete finite ordinary histories.
    normalization_rows = 0
    for n in source_set:
        for original in (n, (n-1)//2):
            values = orbit(original)
            g, norm = F(1), F(original+1)
            for x, nxt in zip(values, values[1:]):
                if not x & 1:
                    norm += 1/g
                g *= F(3 if x & 1 else 1, 2)
                require(F(nxt+1)/g == norm, "exact positive kick sum")
                normalization_rows += 1
    data['normalization_edges'] = normalization_rows

    # Sign and multiplier controls, with no claimed divergent counterexample.
    minus = [5, 7, 10, 5]
    require(all(step(minus[i], sign=-1) == minus[i+1] for i in range(3)), "minus cycle")
    require(F(5-1, 1)/F(9, 8) == F(32, 9) < 4, "negative-kick normalization")
    for x in range(1, 101):
        z = F(x) + F(1, 3)
        z_next = F(step(x, m=5)) + F(1, 3)
        require(z_next == (F(5, 2)*z if x & 1 else (z+F(1, 3))/2),
                "quinary native coordinate")
    for n in range(3, 102, 2):
        h = (n-1)//2
        for m, sign in ((3, 1), (3, -1), (5, 1)):
            offset = F(sign, m-2)
            defect = step(n, m=m, sign=sign)+offset-m*(h+offset)
            require(defect == F(m*(m-2-sign), 2*(m-2)), "native half-source defect")
    data['native_controls'] = dict(minus_cycle=minus, minus_multiplier='9/8',
                                   quinary_coordinate='x+1/3',
                                   quinary_odd_half_source_defect='5/3')
    return data
