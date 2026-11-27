"""Actual binary guard replay plus complete symbolic shared-reserve queries."""

from symbolic_decoder import compile_B, at_k, eventual
from coupled_runs import affine
from pathlib import Path
from fractions import Fraction as F
import json, time, sys

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
SOURCE = ROOT / Path(
    'wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/assets/joint_stress.json'
)
D = int(sys.argv[1]) if len(sys.argv) > 1 else 128
cases = json.loads(SOURCE.read_text())
if len(sys.argv) > 2:
    cases = [row for row in cases if row['E'] == int(sys.argv[2])]
mod = 1 << D
stable = (pow(9, 1 << D - 2, 1 << 2 * D + 1) - 1 >> D + 1) % mod


def step(n):
    if n & 1:
        return ((3 * n + 1) // 2, 'o')
    if n % 4 == 0:
        return (3 * n // 4, 'u')
    return ((n - 2) // 4, 'p')


def slim(row):
    return {key: value for key, value in row.items() if key != 'trace'}


start = time.monotonic()
out = []
for case in cases:
    h = case['h']
    k = h + 1
    Ah = stable if h >= D - 2 else (pow(9, 1 << h, 1 << h + 3 + D) - 1 >> h + 3) % mod
    x = (pow(3, k, mod) * Ah - 1) % mod
    B = ''
    a = b = c = 0
    query_count = 0
    maxcut = 0
    got = None
    checkpoint96 = None
    while b < D:
        y, ch = step(x)
        db = 1 if ch == 'o' else 2
        if b + db > D:
            break
        c = 3 * c if ch == 'o' else (3 * c if ch == 'u' else c) + (1 << b)
        a += ch != 'p'
        b += db
        B += ch
        x = y
        comp = compile_B(B)
        query_count += len(comp)
        maxcut = max(maxcut, max((row['cutoff'] for row in comp)))
        rows = [row for row in at_k(B, k) if (row['rmin'] - 1).bit_length() <= h]
        if b == 96:
            checkpoint96 = dict(B=B, affine=[a, b, c], paying=len(rows))
        if rows:
            best = min(rows, key=lambda row: F(row['price']))
            got = dict(B=B, affine=[a, b, c], row=slim(best))
            break
        compile_B.cache_clear()
        eventual.cache_clear()
    if affine(B) != (a, b, c):
        raise ValueError('affine guard accumulator')
    if checkpoint96 is not None and case['checked_binary_cost'] == 96:
        if checkpoint96['B'] != case['actual_B'] or checkpoint96['affine'] != [
            case['affine'][x] for x in ('a', 'b', 'c')
        ]:
            raise ValueError('frozen prefix disagrees')
    row = dict(
        E=case['E'],
        h=h,
        certificate=got,
        checked_binary_cost=b,
        actual_B=B,
        affine=[a, b, c],
        count_queries=query_count,
        max_cutoff=maxcut,
    )
    out.append(row)
    print(
        json.dumps(
            dict(
                E=case['E'],
                h=h,
                b=b,
                paid=got is not None,
                price=None if got is None else got['row']['price'],
                seconds=round(time.monotonic() - start, 2),
            )
        ),
        flush=True,
    )
    compile_B.cache_clear()
    eventual.cache_clear()
label = f'_{sys.argv[2]}' if len(sys.argv) > 2 else ''
(HERE / f'joint_symbolic_{D}{label}.json').write_text(
    json.dumps(dict(cases=out, depth=D, seconds=time.monotonic() - start), indent=2)
)
