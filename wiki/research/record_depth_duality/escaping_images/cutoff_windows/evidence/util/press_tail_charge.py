"""Finite-tail interval identity, cohort mass checks, and vertex-price test."""
import json
from pathlib import Path
from .press_cohorts import records_to_cap, cohorts, components
HERE = Path(__file__).resolve().parents[1] / 'output'

def tail_union(N, a, c, m):
    diff = [0] * (N + 2)
    for x in range(1, N):
        v = x
        peak = x
        for _ in range(m):
            v = (a * v + c) // 2 if v & 1 else v // 2
            peak = max(peak, v)
            if peak >= N:
                break
        if peak >= N:
            continue
        v = (a * v + c) // 2 if v & 1 else v // 2
        r = min(v, N)
        if r > peak:
            diff[peak + 1] += 1
            diff[r + 1] -= 1
    union = []
    s = 0
    for y in range(1, N + 1):
        s += diff[y]
        union.append(bool(s))
    return union

def cohort_union(N, rows):
    return [any((b < y <= P for P, (b, _) in rows.items())) for y in range(1, N + 1)]

def check_prefixes(N, a, c, m, rows):
    owner = {}
    active = []
    for P, (b, x) in rows.items():
        if not b < P:
            raise ValueError('failed exact obligation')
        path = []
        v = x
        for j in range(m + 1):
            if not (v <= b and v < P):
                raise ValueError('failed exact obligation')
            if not v not in owner:
                raise ValueError((P, owner.get(v), v))
            owner[v] = P
            path.append(v)
            v = (a * v + c) // 2 if v & 1 else v // 2
        active.append(P)
    if not len(owner) == (m + 1) * len(active):
        raise ValueError('failed exact obligation')
    if not (m + 1) * len(active) < N:
        raise ValueError('failed exact obligation')
    return dict(cohorts=len(active), charged_vertices=len(owner))

def cap_cohorts(rows, N):
    result = {}
    for P, (b, x) in rows.items():
        P = min(P, N)
        if b < P and (P not in result or b < result[P][0]):
            result[P] = (b, x)
    return result

def main():
    identities = []
    for a, c in ((3, 1), (3, -1), (5, 1)):
        N = 1 << 12
        rs = records_to_cap(N, a, c)
        for m in (8, 16, 32, 48, 64):
            rows = cohorts(rs, m)
            if not tail_union(N, a, c, m) == cohort_union(N, rows):
                raise ValueError('failed exact obligation')
            identities.append(dict(a=a, c=c, m=m, **check_prefixes(N, a, c, m, rows)))
    rs = records_to_cap(1 << 18, 3, 1)
    mass = []
    crossing = None
    for q in range(10, 19):
        lo, hi = (1 << q - 1, 1 << q)
        for C in (2, 3, 4, 5, 6, 8):
            rows = cap_cohorts(cohorts(rs, C * q), hi)
            ints = [(max(b, lo), min(P, hi), x, P, b) for P, (b, x) in rows.items() if min(P, hi) > max(b, lo)]
            cs = components(rows, lo, hi)
            total = sum((r - l for l, r, *_ in ints))
            union = sum((cc['right'] - cc['left'] for cc in cs))
            mass.append(dict(q=q, C=C, mass=total, union=union, width=hi - lo, cohort_count=len(ints)))
            if q == 17 and C == 3:
                crossing = dict(q=q, C=C, components=cs)
    examples = []
    for B in (12, 41, 53, 306, 665):
        P = 3 ** B - 1
        m = B - 1
        b = 2 * 3 ** (B - 1) - 1
        x = 2 ** B - 1
        path = [3 ** j * 2 ** (B - j) - 1 for j in range(B + 1)]
        if not all((y == (3 * z + 1) // 2 for z, y in zip(path, path[1:]))):
            raise ValueError('failed exact obligation')
        if not (max(path[:-1]) == b and path[-1] == P):
            raise ValueError('failed exact obligation')
        if not P - b == 3 ** (B - 1):
            raise ValueError('failed exact obligation')
        if not 2 * (P - path[4]) > P:
            raise ValueError('failed exact obligation')
        examples.append(dict(B=B, m=m, x=x, b=b, P=P, width=P - b, fixed_lag=4, width_lower_bound=P - path[4]))
    native_crossing = []
    used = set()
    for x, P, b in ((13137, 125252, 38546), (12591, 1 << 18, 122714)):
        v = x
        path = []
        seen = set()
        peak = x
        t = 0
        while True:
            path.append(v)
            peak = max(peak, v)
            if v >= 1 << 18 or v in seen:
                break
            seen.add(v)
            v = (3 * v + 1) // 2 if v & 1 else v // 2
            t += 1
        if not min(peak, 1 << 18) == P:
            raise ValueError('failed exact obligation')
        prefix = path[:52]
        if not (len(prefix) == 52 and max(prefix) == b):
            raise ValueError('failed exact obligation')
        if not (len(set(prefix)) == 52 and (not used.intersection(prefix))):
            raise ValueError('failed exact obligation')
        used.update(prefix)
        native_crossing.append(dict(x=x, P=P, b=b, m=51, prefix=prefix, capped_peak_time=t))
    out = dict(finite_tail_identity=identities, cohort_mass=mass, matched_crossing=crossing, native_crossing=native_crossing, vertex_price_counterfamily=examples)
    (HERE / 'press_tail_charge.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(identities=identities, matched_crossing=crossing, mass=[r for r in mass if r['C'] == 4], failed_mass_detection=[r for r in mass if r['mass'] >= r['width'] > r['union']]), indent=2))
if __name__ == '__main__':
    main()
