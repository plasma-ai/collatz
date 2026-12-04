"""An unbounded positive-height supplier with growing two-coordinate cost."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from pathlib import Path
from random import Random
import json

def choose(p):
    a = 3 ** (p - 1)
    rows = []
    for q in (1, 2):

        def good(l):
            return 2 ** (a + l + q) > 3 ** (p + l)
        hi = 1
        while good(hi):
            hi *= 2
        lo = 0
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if good(mid):
                lo = mid
            else:
                hi = mid
        l = lo
        K = p + l
        A = a + l + q
        ok = 2 ** (16 * A) > 2 * 3 ** (16 * K) and 2 ** (2 * A) < 2 * 3 ** (2 * K)
        rows.append((q, l, K, A, ok))
    require(any((r[-1] for r in rows)), 'two-offset surplus selector')
    return (a, next((r for r in rows if r[-1])), rows)

def prefix(p, a, label):
    return block(((1, 2) if label == 0 else (2, 1)) + (1,) * (p - 3) + (a - p,))

def tail(l, q, positions):
    w = [1] * l
    for i in positions:
        w[i] += 1
    require(len(positions) == q, 'tail excess')
    return block(tuple(w))

def literal(blocks, p, u):
    full = block(sum((b.word for b in blocks), ()))
    r = full.b
    for e in full.word[:p]:
        raw = 3 * r + full.D
        require(raw % 2 ** e == 0, 'native numerator recurrence')
        r = raw // 2 ** e
    N = u * r - full.b
    require(u % 2 == 1, 'even coefficient sum')
    require(N % 2 == 0 and 0 < N < 2 * full.D, 'literal strict band')
    return dict(K=full.k, A=full.a, N_hex=hex(N), D_hex=hex(full.D), numerator_bits=N.bit_length(), conductor_bits=full.D.bit_length())
rng = Random(9629)
reports = []
lines = []
require(3 ** 16 > 2 ** 25 and 3 ** 8 < 2 ** 13, '9/16 < log2(3/2) < 5/8')
require(32 ** 16 < 2 * 31 ** 16, '1-2^(-1/16) > 1/32')
for p in range(3, 9):
    a, (q, l, K, A, ok), choices = choose(p)
    Tp = 2 ** a
    Qp = 3 ** p
    u = (Tp + 1) // Qp
    require(Qp * u == Tp + 1, 'growing Bezout identity')
    Ps = [prefix(p, a, j) for j in (0, 1)]
    require(Ps[1].b == 15 * 3 ** (p - 2) - 2 ** (p + 1), 'prefix maximum')
    Cmax = block((q + 1,) + (1,) * (l - 1)).b
    T = 2 ** A
    Q = 3 ** K
    D = T - Q
    require(32 * Q < 31 * T, 'uniform positive margin')
    Xmax = F(3 ** l * Ps[1].b + Tp * Cmax, D)
    Cbound = F(Xmax + u * Ps[1].b, Tp)
    if p >= 6:
        require(0 < Cbound < 2, 'uniform positive height proof')
    row = dict(p=p, a=a, q=q, l=l, K=K, A=A, selector_choices=choices, prefix_numerators=[P.b for P in Ps], u=str(u), coordinate_bound=str(Cbound), literal=[])
    if Cbound < 2:
        for m in (1, 2, 5):
            Ws = []
            for j in range(m):
                pos = [0] * q if j == 0 else [l - 1] * q if j == 1 else [rng.randrange(l) for _ in range(q)]
                Ws.append(cat(Ps[j % 2], tail(l, q, pos)))
            r = literal(Ws, p, u)
            r['m'] = m
            if m == 2:
                require(2 ** r['A'] < 2 * 3 ** r['K'], 'complete two-block source is thin')
                require(Ws[0].word != Ws[1].word, 'primitive two-block markers')
            row['literal'].append(r)
    reports.append(row)
    lines.append(f'p={p}, a={a}, q={q}, tail length={l}, block type={(K, A)}, ' + f"u bits={u.bit_length()}, bound<2={Cbound < 2}, literal cases={len(row['literal'])}")
output_stem.with_suffix('.json').write_text(json.dumps(reports, indent=2) + '\n')
print('\n'.join(lines), flush=True)
output_stem.with_suffix('.out.txt').write_text('\n'.join(lines) + '\n')
