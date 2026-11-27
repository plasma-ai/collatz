"""Check full filtered inverses and exact rational filter witnesses.

Run from the repository root with uv run --no-sync python <this file>.
Exact integers/rationals and python-flint; L11244 and L11246 helpers supply
the stated contact construction. Recomputes fifteen periodic/control families,
four boundary defect families, sixteen mean-energy families through J=48,
and three retained minimax witnesses. Expected runtime a few minutes under
4 GiB, single-threaded. No quick mode. Numerical optimization is not replayed;
the retained rational proposals are checked exactly. No cofinal radius bound,
global optimizer or general source theorem follows from these finite tests.
"""

import contextlib
from fractions import Fraction
import json
from pathlib import Path
import sys

from flint import fmpq_mat, fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import defect_bounds
import filtered_inverse
import rational_filter

fam = rational_filter.fam
need = rational_filter.need


def minimax(case, mean):
    e, j = case['word'], case['J']
    c, ps, zs, monos, _, _ = fam.matrices(e, j)
    k = c.nrows()
    den, nums = case['filter_denominator'], case['filter_numerators']
    need(den > 0 and len(nums) == k and nums[0] == den, 'unit rational filter')
    u = fmpz_mat([[nums[r-a] if r >= a else 0 for a in range(k)] for r in range(k)])
    filtered = u*c
    selected, radius, _ = rational_filter.selection(c, filtered)
    need(selected == case['selected_columns'], 'exact greedy minimax selection')
    need(Fraction(radius, den**2) < Fraction(mean['filtered_radius2']),
         'strict improvement over exact mean-energy radius')
    cs = fmpz_mat([[c[r,a] for a in selected] for r in range(k)])
    delta = abs(int(cs.det()))
    aq = delta*fmpq_mat(cs).inv()
    need(all(x.denominator == 1 for row in aq.tolist() for x in row), 'entire integral inverse')
    a = fmpz_mat([[int(x) for x in row] for row in aq.tolist()])
    s = fmpz_mat([[int(r == a+1) for a in range(k)] for r in range(k)])
    cross = a*s*cs
    ts = fmpz_mat([[filtered[r,a] for a in selected] for r in range(k)])
    need(u*s == s*u and ts*cross == delta*s*ts, 'filter cancellation identity')
    bound = 4*(delta + max(fam.norm(col) for col in cross.transpose().tolist()))
    need(str(delta) == case['minor_scalar'] and str(bound) == case['family_bound'],
         'complete retained integer payer')
    need(bound**2*den**(2*k) <= 16*(k+1)**2*radius**k, 'complete Hadamard bound')
    psel = fmpz_mat([ps.tolist()[a] for a in selected])
    zsel = fmpz_mat([zs.tolist()[a] for a in selected])
    rows = delta*zsel-cross.transpose()*psel
    need(max(fam.norm(row) for row in rows.tolist()) <= bound, 'every endpoint coefficient')
    need(not any(fam.qd.efficient_contacts(e, rows, monos, k)), 'all literal contacts')
    p, q = (3,2) if case['label'] == 'control' else (243,128)
    ys = fam.endpoints(e, int(case['source']), p, q)
    values = rows*fmpz_mat([[ys[i]*ys[a]] for i,a in monos])
    need(any(values) and all(int(v) % q**k == 0 for v in values),
         'same-source usefulness and conductor')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for module in [filtered_inverse, defect_bounds]:
        with (output / (module.__name__ + '.txt')).open('w') as stream:
            with contextlib.redirect_stdout(stream):
                module.main()
        cases = json.loads((output / (module.__name__ + '.json')).read_text())
        check.check(module.__name__ + ': complete families and original prices',
                    len(cases) == (15 if module is filtered_inverse else 4))
    assets = HERE / 'assets'
    means = json.loads((assets / 'rational_filters.json').read_text())
    need(len(means) == 16, 'sixteen retained mean-energy witnesses')
    for case in means:
        ans = rational_filter.trial(case['word'], case['J'], case['label'])
        need(ans is not None, 'normal rational-filter block')
        for key in ['filter', 'selected_columns', 'minor_scalar', 'family_bound',
                    'filtered_radius2', 'raw_radius2', 'price']:
            need(ans[key] == case[key], 'exact recomputation: ' + key)
        print('checked mean-energy family', case['label'], case['J'], flush=True)
    odd = next(c for c in means if c['word'] == list(map(int, '0111011110')))
    check.check('mean-energy bottleneck counterexample',
                Fraction(odd['filtered_radius2']) > Fraction(odd['raw_radius2']))
    mins = json.loads((assets / 'minimax_filters.json').read_text())
    need(len(mins) == 3, 'three retained rational minimax witnesses')
    for case in mins:
        mean = next(c for c in means if c['word'] == case['word'] and c['label'] == case['label'])
        minimax(case, mean)
    check.check('three complete exact minimax witnesses', True)
    native = next(c for c in mins if c['label'] == 'native' and c['J'] == 24)
    mean = next(c for c in means if c['word'] == native['word'] and c['label'] == 'native')
    check.check('smaller radius need not lower the actual payer',
                int(native['family_bound']) > int(mean['family_bound']))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
