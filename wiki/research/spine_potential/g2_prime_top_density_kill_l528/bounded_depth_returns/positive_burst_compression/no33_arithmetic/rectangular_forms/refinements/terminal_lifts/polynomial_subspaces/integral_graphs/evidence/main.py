"""Exact integral-graph, minimal-index and paid-frame evidence.

Run: uv run --no-sync python <this file's repository-relative path>.
Dependencies: the repository environment, single-threaded python-flint,
Python exact integers/Fractions, and tools.Checker. Inputs resolve relative
 to this file. Checks retained polynomial equations, exact characteristic-zero
minimal indices using lifted witnesses and complete prime-field modules,
odd-frame failure and padding, nonunit-core lifts, primitive cofactors,
all nine existing terminal odd inputs, explicit corner frames and dual tests.
Default also exhausts all binary windows over F_2 for n=3,4,5.
--quick omits the n=5 exhaustive sweep, larger corner orders, and dual n=12;
it retains every counterexample and every stored witness. Expected full
runtime below five minutes and memory below 4 GiB. All obligations remain
active under python -O. Finite tests prove no cofinal selector or L528 result;
the uniform bounds rely on the accompanying written proofs.
"""
import json
import sys
from pathlib import Path

import flint
from tools import Checker, evidence_parser

from util import constructions, graphs
from util.kernel import certificate, exponents, lead, load, module_basis, require

flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
sys.stdout.reconfigure(line_buffering=True)
BASE = Path(__file__).resolve().parent
ASSETS = BASE/'assets'


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    expected = {
        *(f'minimal_tm_shift_{n}.json.gz' for n in (6,8,10)),
        *(f'{kind}_{word}_{n}.json.gz' for kind in ('span','core')
          for word,n in [('tm',6),('tm',8),('tm',10),('p1010010101',8)]),
        *(f'odd_tm_shift_{n}_{L}.json.gz' for n,ls in [(6,[30,36,48,72]),(8,[58,59,60,61,62,64,96]),(10,[90,91])] for L in ls),
        'counter_sparse_convex_8.json','counter_arbitrary_3.json',
        *(f'local_regularity_{n}.json' for n in (3,4,5)),
        *(f'cofactor_{word}_{n}.json.gz' for word in ('tm','p1010010101') for n in (12,18,24,30)),
    }
    checker.check('complete retained input coverage', {p.name for p in ASSETS.iterdir() if p.is_file() and p.suffix != '.md'} == expected)
    def check(name, operation):
        try:
            result = operation()
            checker.check(name, True)
            if result is not None:
                print('    '+json.dumps(result))
        except Exception as exc:
            checker.check(name, False, str(exc))
    check('uniform price arithmetic and native controls', graphs.constants)
    def increment_counterexample():
        d = load(ASSETS/'minimal_tm_shift_6.json.gz')
        _,traces = module_basis(6,exponents(d['bits'],6),None,count=2)
        require(traces[0][-1] == 11 and traces[1][-1] == 24, 'exact rational row increment counterexample')
    check('row increment shortcut',increment_counterexample)
    for name in sorted(expected):
        path = ASSETS/name
        if name.startswith('minimal_') or name.startswith('counter_'):
            def verify(path=path):
                d = load(path)
                ee,rows,degs = certificate(d)
                if path.name.startswith('counter_sparse'):
                    slopes = [b-a for a,b in zip(ee,ee[1:])]
                    require(slopes == sorted(slopes) and max(degs) > max(ee)-min(ee), 'convex spread counterexample')
                elif path.name.startswith('counter_'):
                    require(max(degs) > max(ee)-min(ee), 'unstructured spread counterexample')
                else:
                    binary,_ = module_basis(d['n'],ee,2)
                    d2 = sorted(lead(r)[0] for r in binary)
                    if d['n'] in (8,10):
                        require(d2[-1] == degs[-1]+1, 'strict odd-frame degree obstruction')
                    return dict(n=d['n'],rational_indices=degs,binary_indices=d2)
            check(name,verify)
        elif name.startswith(('span_','odd_')):
            check(name,lambda path=path: graphs.full_graph(load(path)))
        elif name.startswith('core_'):
            check(name,lambda path=path: constructions.core(load(path)))
        elif name.startswith('cofactor_'):
            check(name,lambda path=path: constructions.cofactor(load(path)))
    terminal = BASE.parent.parent/'evidence/assets/filtered'
    for word in ('tm','p10','packet'):
        for n in (6,9,12):
            path = terminal/f'free_{word}_{n}.json'
            check(path.name,lambda path=path: graphs.terminal(load(path)))
    for n in ((2,3,4,6,8) if args.quick else (2,3,4,5,6,8,12,18,24,36)):
        check(f'corner formula n={n}',lambda n=n: constructions.corner(n))
    for n in ((6,9) if args.quick else (6,9,12)):
        for kind in ('tm','p10','zero'):
            check(f'dual certificate {kind} n={n}',lambda n=n,kind=kind: constructions.dual(n,kind))
    for n in (3,4,5):
        def exhaustive(n=n):
            d = load(ASSETS/f'local_regularity_{n}.json')
            record,_ = module_basis(n,exponents(d['worst']['bits'],n),2)
            require(sorted(lead(r)[0] for r in record) == d['worst']['degrees'], 'worst-window witness')
            if args.quick and n == 5:
                print('    reduced coverage: only retained n=5 worst-window witness')
                return
            worst = -1
            for code in range(2**(3*n-1)):
                bits = [(code >> j)&1 for j in range(3*n-1)]
                rows,_ = module_basis(n,exponents(bits,n),2)
                worst = max(worst,max(lead(r)[0] for r in rows))
            require(d['count'] == 2**(3*n-1) and worst == d['worst']['degrees'][-1], 'complete characteristic-two coverage')
            return dict(n=n,count=d['count'],largest_index=worst)
        check(f'characteristic-two regularity n={n}',exhaustive)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
