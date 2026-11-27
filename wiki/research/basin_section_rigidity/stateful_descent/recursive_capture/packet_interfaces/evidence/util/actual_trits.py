"""Bounded literal inverse search on symbolic n_h=8^(2^h)-3.
For every retained word, its guard is computed modulo 3^A. Acceptance is
exact slope <1 plus an explicit original lower bound dominating the offset.
A capped search proves nothing about absent words.
"""

from pathlib import Path
import json, time, heapq

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
SOURCE = ROOT / Path(
    'wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/assets/joint_stress.json'
)


def nres(h, A):
    modulus = 3**A
    period = 2 * 3 ** (A - 1)
    return (pow(8, pow(2, h, period), modulus) - 3) % modulus


def search(h, A, cap):
    p3 = [3**i for i in range(A + 1)]
    res = nres(h, A)
    heap = [(0, 0, res, 0, 0, '')]
    best = {(0, res): 0}
    serial = 0
    visits = 0
    start = time.monotonic()
    while heap:
        e, _, y, f, c, word = heapq.heappop(heap)
        if best.get((f, y)) != e:
            continue
        visits += 1
        if visits > cap:
            return dict(
                status='cap',
                visits=visits,
                queued=len(heap),
                seconds=time.monotonic() - start,
            )
        if 2**e < p3[f]:
            if h + 1 <= abs(c).bit_length() + 1:
                raise ValueError('symbolic original size bound unavailable')
            check = nres(h, f) if f else 0
            if f and (2**e * check + c) % p3[f]:
                raise ValueError('final affine guard')
            nn = res + p3[A]
            x = nn
            for ch in word:
                if ch == 'P':
                    x = 4 * x + 2
                elif ch == 'U':
                    if x % 3:
                        raise ValueError('U guard')
                    x = 4 * x // 3
                else:
                    if x % 3 != 2:
                        raise ValueError('V guard')
                    x = (2 * x - 1) // 3
            if p3[f] * x != 2**e * nn + c:
                raise ValueError('affine replay')
            return dict(
                status='paid',
                e=e,
                f=f,
                c=c,
                word=word,
                visits=visits,
                seconds=time.monotonic() - start,
            )
        if 2 ** (e + A - f) >= p3[A]:
            continue
        successors = [
            (e + 2, (4 * y + 2) % p3[A - f], f, 4 * c + 2 * p3[f], word + 'P')
        ]
        if f < A:
            if y % 3 == 0:
                successors.append(
                    (e + 2, 4 * y // 3 % p3[A - f - 1], f + 1, 4 * c, word + 'U')
                )
            if y % 3 == 2:
                successors.append(
                    (
                        e + 1,
                        (2 * y - 1) // 3 % p3[A - f - 1],
                        f + 1,
                        2 * c - p3[f],
                        word + 'V',
                    )
                )
        for ee, yy, ff, cc, ww in successors:
            key = (ff, yy)
            if best.get(key, 10**9) <= ee:
                continue
            best[key] = ee
            serial += 1
            heapq.heappush(heap, (ee, serial, yy, ff, cc, ww))
    return dict(
        status='exhausted_slope_query', visits=visits, seconds=time.monotonic() - start
    )


cases = json.loads(SOURCE.read_text())
out = []
for E in (5, 9, 13, 20, 23, 27, 32):
    row = next((row for row in cases if row['E'] == E))
    h = row['h']
    A = E + 8
    answer = search(h, A, 250000)
    item = dict(E=E, h=h, A=A, answer=answer)
    out.append(item)
    print(json.dumps(item), flush=True)
(HERE / 'actual_trits.json').write_text(json.dumps(out, indent=2))
