"""Exact bad-cutoff compression by shared future maxima, with witnesses.

Every computation is finite and capped at N. Reaching N truncates a future
maximum to N; it never asserts the future beyond N is bounded.
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'output'

def records_to_cap(N, a, c):
    records = [[] for _ in range(N)]
    for x in range(1, N):
        v = x
        peak = x
        t = 0
        seen = {x}
        rs = []
        while True:
            v = (a * v + c) // 2 if v & 1 else v // 2
            t += 1
            if v > peak:
                rs.append((min(v, N), t))
                peak = v
            if v >= N or v in seen:
                break
            if v < x:
                for p, s in records[v]:
                    if p > peak:
                        rs.append((p, t + s))
                        peak = p
                break
            seen.add(v)
        records[x] = rs
    return records

def cohorts(records, m):
    rows = {}
    for x, rs in enumerate(records[1:], 1):
        if not rs:
            continue
        P = rs[-1][0]
        b = x
        for v, t in rs:
            if t > m:
                break
            b = v
        if b < P and (P not in rows or b < rows[P][0]):
            rows[P] = (b, x)
    return rows

def components(rows, lo, hi):
    ints = sorted(((max(b, lo), min(P, hi), x, P, b) for P, (b, x) in rows.items() if min(P, hi) > max(b, lo)))
    cs = []
    for row in ints:
        l, r, *_ = row
        if not cs or l > cs[-1]['right']:
            cs.append(dict(left=l, right=r, intervals=[row]))
        else:
            cs[-1]['right'] = max(cs[-1]['right'], r)
            cs[-1]['intervals'].append(row)
    for cc in cs:
        l, r = (cc['left'], cc['right'])
        cc['single_cohort'] = any((v[0] == l and v[1] == r for v in cc['intervals']))
        end = l
        used = []
        while end < r:
            opts = [v for v in cc['intervals'] if v[0] <= end < v[1]]
            best = max(opts, key=lambda v: v[1])
            used.append(best)
            end = best[1]
        cc['greedy_cover'] = used
        cc['cohort_count'] = len(cc.pop('intervals'))
    return cs

def run(N, a, c):
    rs = records_to_cap(N, a, c)
    outputs = []
    for q in range(10, N.bit_length()):
        lo, hi = (1 << q - 1, 1 << q)
        for C in (2, 3, 4, 5, 6, 8):
            m = C * q
            rows = cohorts(rs, m)
            cs = components(rows, lo, hi)
            outputs.append(dict(q=q, C=C, components=cs))
    first = None
    for m in range(1, 100):
        rows = cohorts(rs, m)
        cs = components(rows, 1, N)
        bad = [cc for cc in cs if not cc['single_cohort']]
        if bad:
            first = dict(m=m, component=bad[0])
            break
    return dict(a=a, c=c, N=N, first_non_single=first, blocks=outputs)

def main():
    out = {}
    for a, c in ((3, 1), (3, -1), (5, 1)):
        result = run(1 << 18, a, c)
        out[f'{a},{c}'] = result
        print(json.dumps(dict(map=[a, c], first_non_single=result['first_non_single'], blocks=[r for r in result['blocks'] if r['C'] == 4]), indent=2), flush=True)
    (HERE / 'press_cohorts.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
