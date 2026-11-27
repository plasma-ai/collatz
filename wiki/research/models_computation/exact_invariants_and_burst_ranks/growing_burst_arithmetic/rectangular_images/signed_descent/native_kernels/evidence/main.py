"""Exact finite replay of native twisted kernels and source-conditioned rows.

Default checks all declared banks, retained signed rows, full integer lifts,
digit-series prices, Toeplitz witnesses, and actual signed/quinary controls.
Arithmetic is integer/Fraction and single-threaded python-flint; logarithms
are diagnostics only. See the owning page for domains and limitations.
"""
import json
from pathlib import Path

from tools import evidence_parser
from util import coefficient_height, digit_series, kernel_checks as k, nested
from util.checks import checker, emit, need, records

HERE = Path(__file__).resolve().parent

def retained_signed_rows():
    rows = json.loads((HERE / 'assets' / 'signed_rows.json').read_text())
    need([r['J'] for r in rows] == [60, 96, 128, 200], 'four declared signed witnesses')
    for row in rows:
        word = list(map(int, row['word']))
        t, n, c = row['t'], row['n'], row['c']
        need(len(word) == row['J'] and set(word) <= {0, 1}, 'literal binary input')
        need(t+n == len(word) and len(c) == n+1, 'full witness dimensions')
        ys = k.realize(word, 106)
        original = k.native_pair(ys, word)
        phi, pm, eta = k.slab_values(c, t)
        E = sum(ci*yi for ci, yi in zip(c, ys))
        need(all(sum(c[i]*word[h+i] for i in range(n+1)) == 0 for h in range(t)),
             'every literal Hankel equation')
        need(E != 0 and E % k.Q**t == 0 and abs(phi) > eta, 'nonzero dominant divisible row')
        certificate = (k.F(k.Q**t)-eta)/abs(phi)
        need(certificate < ys[0]+1, 'exact fixed-original signed consumer')
        emit(test='retained_signed_row', J=row['J'], original=str(original),
             certificate=str(certificate), certificate_bits=k.lg(certificate))

def main():
    arguments = evidence_parser(__doc__, quick=False)
    arguments.parse_args()
    try:
        k.checks()
        retained_signed_rows()
        start = len(records)
        k.variable()
        batch = records[start:]
        need(sum(r.get('test') in {'twisted', 'short_chain_twisted'} for r in batch) == 33,
             'all 33 arbitrary-conductor banks')
        need(sum(r.get('test') == 'control' for r in batch) == 4, 'all four literal cycle controls')
        start = len(records)
        nested.run()
        batch = records[start:]
        need(len(batch) == 19 and all(not r['ceiling_equality'] for r in batch),
             'all nineteen fixed-original banks have strict exact ceilings')
        start = len(records)
        coefficient_height.run()
        batch = records[start:]
        need(len(batch) == 4 and all(r['l1'] for r in batch), 'all four coefficient-height repairs')
        digit_series.run()
    except Exception as exc:
        checker.check('complete finite replay', False, str(exc))
        print(type(exc).__name__ + ': ' + str(exc))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'records.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
