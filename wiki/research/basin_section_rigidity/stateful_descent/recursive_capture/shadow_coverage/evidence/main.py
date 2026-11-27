"""Author evidence for guarded shadow capture and its restricted obstructions.

Run from the repository root:
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/main.py

Exact integers and Fractions, normally a few minutes for the full domain.
Finite domains, required witnesses, shared decoder dependencies and limitations
are specified in ../finite_domains.md. No external theorem or orbit oracle is
used. The all-length conclusions also require their written reductions.
"""

from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
OUT.mkdir(exist_ok=True)
SHARED = HERE.parents[1] / 'packet_interfaces' / 'evidence' / 'util'
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE / 'util'))


def run(name, *arguments):
    old = sys.argv
    try:
        sys.argv = [str(HERE / 'util' / (name + '.py')), *map(str, arguments)]
        with redirect_stdout(StringIO()):
            runpy.run_path(sys.argv[0], run_name='__main__')
    finally:
        sys.argv = old


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def fixed_exit(check):
    run('first_tests')
    rows = read('first_tests')
    check.check('unpruned first-integer queries cover j=0 through18',
                [x['j'] for x in rows['chain']] == list(range(19)))
    check.check('407 p continuations and60 earlier originals replay literally',
                rows['repaired_count'] == 407 and len(rows['delayed']) == 60)
    check.check('native controls remain in distinct completed basins',
                rows['controls'] == [dict(a=3, c=-1, minima=[5, 17]),
                                     dict(a=5, c=1, minima=[13, 17])])
    check.check('135135 calibration and nonpaying loops are checked', rows['calibration'])


def samples(check):
    from first_tests import inverse, step, require, letter, forward
    fixtures = json.loads((HERE / 'assets' / 'shadow_samples.json').read_text())
    result = []
    for family in fixtures:
        q, fam = family['q'], family['family']
        rows = family['rows']
        require([r['t'] for r in rows] == list(range(4, 201)), 'sample domain')
        counts = Counter()
        excess = []
        for row in rows:
            t = row['t']
            packet, base = (2*t, -3) if fam == 'ou' else (t, -1)
            n = q*(8 if fam == 'ou' else 2)**t + base
            y = n
            for _ in range(packet):
                y = step(y)
            if row.get('j') is None:
                counts['unresolved'] += 1
                continue
            j = row['j']
            if row['kind'] == 'descent':
                # The retained discovery format counts j before taking this step.
                for _ in range(j+1):
                    y = step(y)
                require(y < n, 'literal sample descent')
                counts['descent'] += 1
                continue
            a = b = 0
            gamma = F(base)
            for _ in range(j):
                c = letter(y)
                a += c != 'p'
                b += 1 if c == 'o' else 2
                gamma = forward(gamma, c)
                y = step(y)
            tail = row['tail']
            if fam == 'o' or row['kind'] == 'A':
                word = row['W'] + 'V'*tail
            else:
                require(tail % 2 == 0, 'even UV tail length')
                word = row['W'] + 'UV'*(tail//2)
            z = F(y)
            for c in word:
                z = inverse(z, c)
                require(z.denominator == 1 and z >= 0, 'integer sample inverse')
            require(z < n, 'sample unchanged original')
            meet = int(z)
            for _ in word:
                meet = step(meet)
            require(meet == y, 'sample meeting')
            for c in row['W']:
                gamma = inverse(gamma, c)
            require(gamma == (-1 if fam == 'o' or row['kind'] == 'A' else -3),
                    'sample head target')
            counts[row['kind']] += 1
            excess.append(2*b-3*a)
        result.append(dict(family=fam, q=q, counts=dict(counts), twice_excess=excess))
        check.check('all retained certificates replay: '+fam+',q='+str(q),
                    sum(counts.values()) == 197)
    check.check('ou family contains169 actual shadow certificates',
                result[0]['counts'].get('A', 0) == 37
                and result[0]['counts'].get('B', 0) == 132)
    (OUT / 'samples.json').write_text(json.dumps(result, indent=2)+'\n')


def productions(check):
    fixed_exit(check)
    samples(check)
    run('press_replay')
    rows = read('press_replay')
    check.check('252 u productions and30 delayed originals replay literally',
                rows['packet_count'] == 252 and rows['delayed_count'] == 30
                and rows['offset'] == 193651)
    check.check('six hybrid binary/ternary cylinders capture their own originals',
                rows['hybrid_count'] == 6
                and all(r['n_mod_81'] == 70 for r in rows['hybrid']))


def residuals(check):
    run('residual_symbolic')
    rows = read('residual_symbolic')
    check.check('all-r decoder agrees with2240 direct complete queries',
                rows['complete_comparisons'] == 2240)
    check.check('the exact paying D list is preserved on3 through48',
                {r['D'] for r in rows['rows'] if r['paying']}
                == {3, 4, 5, 7, 8, 10, 11, 14, 16, 28, 29, 31, 35})
    run('head_sets')
    rows = read('head_sets')
    check.check('the small complete suffix domain contains87381 words',
                rows['checked'] == 87381 and rows['found'] == [])
    check.check('the small-surplus bound has the stated literal counterexample',
                rows['maxgap']['g'] == 'upppppppu'
                and rows['maxgap']['spectrum'] == [1, 2, 7, 8]
                and rows['maxjump']['jump'] == 5)


def transfer(check):
    run('transfer_counter')
    rows = read('transfer_counter')
    c = rows['counter']
    check.check('complete reset spectrum and direct eventual cutoff',
                c['spectrum'] == [54, 55, 74, 75, 76, 77]
                and c['direct_cutoff'] == 259 and c['D'] == [21, 22, 23, 24])
    check.check('all extensions through eight letters fail the factored transfer',
                rows['repair'] is None
                and [r['unresolved'] for r in rows['levels']] == [3**i for i in range(1, 9)])
    run('all_reset_heads')
    rows = read('all_reset_heads')
    check.check('every reset head, including nonsurplus heads, fails for every r',
                set(rows) == {'1', '2', '21', '22', '23', '24'}
                and all(not x['family'] and not x['fallback'] for rr in rows.values() for x in rr))


def continuation(check):
    run('continuation', 240, 9, 7, 11, 15, 19, 23, 27, 31)
    rows = read('continuation')
    by_h = {r['h']: r for r in rows}
    check.check('h9 and h19 have no prescribed head through240 added binary bits',
                all(by_h[h]['answer'] is None and by_h[h]['binary_cost'] == 240 for h in (9, 19)))
    check.check('the h11 continuation supplies the uniform3/8 suffix',
                by_h[11]['B'] == 'uoppoopuooop'
                and by_h[11]['answer']['price'] == '3/8')


def terminal(check):
    run('terminal')
    rows = read('terminal')
    check.check('4606 sparse endpoints complete literally without an orbit oracle',
                rows['max_t'] == 512 and rows['completed'] == 4606)
    check.check('only61 fails the necessary completed-reset count test on the stated domain',
                rows['excluded'] == [dict(t=2, I=1, target=-5, A_count=0, B0_count=0, B1_count=0)])


def diagnostics(check):
    from classes import det_word
    import joint_tree
    from nontrivial_R import returns
    from shadow import FWD
    unc = []
    has_return = 0
    for r in range(0, 1 << 14, 2):
        w = det_word(r, 14)
        if joint_tree.cover(w)[0] in ('A', 'B'):
            continue
        unc.append(r)
        z = F(-3)
        for j in range(len(w)+1):
            reverse = ''.join({'o': 'V', 'u': 'U', 'p': 'P'}[c] for c in reversed(w[:j]))
            if returns(z, reverse):
                has_return += 1
                break
            if j < len(w):
                z = FWD[w[j]](z)
    check.check('the retained level14 probe reports3168 unresolved binary nodes', len(unc) == 3168)
    check.check('its nontrivial-return diagnostic reports1745 returns and1423 absences',
                has_return == 1745 and len(unc)-has_return == 1423)
    (OUT / 'diagnostics.json').write_text(json.dumps(dict(
        level=14, unresolved=unc, nontrivial_return_count=has_return), indent=2)+'\n')


def main():
    sections = dict(productions=productions, residuals=residuals, transfer=transfer,
                    continuation=continuation, terminal=terminal, diagnostics=diagnostics)
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['all', 'fixed_exit', *sections], default='all')
    args = parser.parse_args()
    if args.section == 'fixed_exit':
        selected = dict(fixed_exit=fixed_exit)
    elif args.section == 'all':
        selected = sections
    else:
        selected = {args.section: sections[args.section]}
    check = Checker()
    for name, function in selected.items():
        print('Checking '+name, flush=True)
        try:
            function(check)
        except Exception as error:
            check.check(name+' completed every obligation', False, repr(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
