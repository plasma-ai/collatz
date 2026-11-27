"""Packet-normalized actual-trit suppliers via negative companion transfers.

Only a successful literal certificate implies capture. Absence at fixed s
has exactly the tested finite transfer / tail scope, not universal scope.
"""

from pathlib import Path
import json, heapq, sys, time
from fractions import Fraction
from early_trits import original_mod
from adaptive_trits import replay

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def native(y):
    if y % 2 == 0:
        return (3 * y // 2, 'o')
    if y % 4 == 3:
        return ((3 * y - 1) // 4, 'u')
    return ((y - 1) // 4, 'p')


def catalogue(amax, cap=100000):
    bound = (7 * 2**amax - 1) // 3
    out = []
    unresolved = []
    maxsteps = 0
    basins = {}
    for y in range(2, bound + 1):
        z = y
        seen = set()
        word = ''
        f = e = 0
        while z != 2 and z not in seen and (len(word) < cap):
            seen.add(z)
            z, ch = native(z)
            word += ch
            f += ch != 'p'
            e += 1 if ch == 'o' else 2
        maxsteps = max(maxsteps, len(word))
        if len(word) >= cap:
            unresolved.append(y)
            continue
        if z != 2:
            basins[z] = basins.get(z, 0) + 1
            continue
        if f % 2:
            continue
        if not 2 * e - 3 * f >= 0:
            raise ValueError('Exact arithmetic obligation failed: 2 * e - 3 * f >= 0')
        a = e - 3 * f // 2
        if a > amax:
            continue
        H = ''.join(({'o': 'V', 'u': 'U', 'p': 'P'}[ch] for ch in word[::-1]))
        x = -3
        for ch in H:
            if ch == 'P':
                x = 4 * x + 2
            elif ch == 'U':
                if not x % 3 == 0:
                    raise ValueError('Exact arithmetic obligation failed: x % 3 == 0')
                x = 4 * x // 3
            else:
                if not x % 3 == 2:
                    raise ValueError('Exact arithmetic obligation failed: x % 3 == 2')
                x = (2 * x - 1) // 3
        if not x == -y - 1:
            raise ValueError('Exact arithmetic obligation failed: x == -y - 1')
        out.append(dict(y=y, a=a, tmin=f // 2, e=e, f=f, H=H, forward=word))
    return dict(
        amax=amax,
        bound=bound,
        rows=out,
        unresolved=unresolved,
        maxsteps=maxsteps,
        other_basin_first_repeat_counts=basins,
    )


def tail_search(nres, a, y, s, cap=500000):
    p3 = [3**i for i in range(s + 1)]
    z = (2**a * (nres + 3) - y - 1) % p3[s]
    heap = [(0, 0, z, 0, '')]
    best = {(0, z): 0}
    serial = visits = 0
    while heap:
        e, _, z, f, word = heapq.heappop(heap)
        if best.get((f, z)) != e:
            continue
        visits += 1
        if visits > cap:
            return dict(status='cap', visits=visits)
        if 2 ** (a + e) < p3[f]:
            return dict(status='paid', e=e, f=f, word=word, visits=visits)
        if 2 ** (a + e + s - f) >= p3[s]:
            continue
        succ = [(e + 2, (4 * z + 2) % p3[s - f], f, word + 'P')]
        if f < s and z % 3 == 0:
            succ.append((e + 2, 4 * z // 3 % p3[s - f - 1], f + 1, word + 'U'))
        if f < s and z % 3 == 2:
            succ.append((e + 1, (2 * z - 1) // 3 % p3[s - f - 1], f + 1, word + 'V'))
        for ee, zz, ff, ww in succ:
            if best.get((ff, zz), 10**9) <= ee:
                continue
            best[ff, zz] = ee
            serial += 1
            heapq.heappush(heap, (ee, serial, zz, ff, ww))
    return dict(status='exhausted_slope_tail', visits=visits)


def run(s, kind='reference7'):
    amax = 0
    while 2 ** (amax + s) < 3**s:
        amax += 1
    amax -= 1
    cat = catalogue(amax)
    if not not cat['unresolved']:
        raise ValueError(cat['unresolved'])
    h = 696308463521251329
    nres = 7 if kind == 'reference7' else original_mod(h, s)
    out = []
    start = time.monotonic()
    for row in cat['rows']:
        ans = tail_search(nres, row['a'], row['y'], s)
        item = dict(transfer=row, answer=ans)
        out.append(item)
        if ans['status'] == 'paid':
            if original_mod(h, s) == nres % 3**s:
                t = row['tmin']
                cert = replay(h, 2 * t, 2 * t + s, row['H'] + ans['word'])
                item['actual_stress_certificate'] = cert
            print(
                json.dumps(dict(s=s, kind=kind, transfer=row, answer=ans)), flush=True
            )
    result = dict(
        s=s, kind=kind, catalogue=cat, queries=out, seconds=time.monotonic() - start
    )
    (HERE / f'balanced_transfers_{kind}_{s}.json').write_text(
        json.dumps(result, indent=2)
    )
    print(
        json.dumps(
            dict(
                s=s,
                kind=kind,
                amax=amax,
                bound=cat['bound'],
                transfers=len(out),
                max_t=max((x['tmin'] for x in cat['rows'])),
                paid=sum((x['answer']['status'] == 'paid' for x in out)),
                cap=sum((x['answer']['status'] == 'cap' for x in out)),
                seconds=result['seconds'],
            )
        ),
        flush=True,
    )
    return result


if __name__ == '__main__':
    for s in [int(x) for x in sys.argv[1:]] or [4, 8, 12, 16]:
        run(s)
