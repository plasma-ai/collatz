"""Pinned mathematical values and coverage for the freshly recomputed panels."""
from fractions import Fraction as F
from math import gcd
import json

from common import TMP, need
from arithmetic import lift
import levels as lr
import terminal_phase


def reset_and_lifts():
    n = 4194303
    left = [lr.partial_rows(lr.original(n, 22), b) for b in range(1, 23)]
    right = [lr.partial_rows(lr.original(n, 26), b) for b in range(1, 27)]
    count, best = 0, None
    for a in left:
        for b in right:
            for q in a.keys() & b.keys():
                row = lr.pair(a[q], b[q])
                need(not row['zero'], 'reset rows are nonzero')
                count += 1
                if best is None or row['Q'] > best['Q']:
                    best = row
    need(count == 134, 'complete all-offset all-level reset')
    need(best['Q'] == F(134217728, 13305716929), 'reset optimum')
    need((best['bi'], best['bj'], best['q']) == (22, 23, 7), 'reset witness')
    a = left[21][18]
    b = lr.partial_rows(lr.original(n, 38), 19)[18]
    row = lr.pair(a, b)
    need((row['A'], row['B'], row['rho'], row['nu']) ==
         (-7845265125, -9032253157, 18, 36), 'same-source 383 repair')
    need((a['p'], b['p'], a['k'], b['k']) ==
         (1247009699, 425768827, 5, 0), 'literal repair terminals')
    shifted = (7845265125, 1186988032)
    expected = [(21, 6078832729722174645, 854835852438822101827),
                (25, 15387045351794621109, 66122888839083588487)]
    rows = []
    for t, scalar, price in expected:
        paid = lift(n+1, t, *shifted)
        need(paid is not None and (paid['scalar'], paid['price']) == (scalar, price),
             'full earlier-anchor scalar and price')
        rows.append(paid)
    need(lift(n+1, 38, *shifted) is None, 'actual later floor excludes this direction')
    (TMP/'reset_and_lifts.json').write_text(json.dumps(
        dict(n=n, reset_rows=count, best=best, repair=row, lifts=rows),
        indent=2, default=str)+'\n')


def terminal_controls():
    path = TMP/'terminal_controls.json'
    terminal_phase.main(path)
    report = json.loads(path.read_text())
    need((report['balanced_pairs'], report['lifts']) == (6771, 5144),
         'complete inherited terminal-phase panel')
    need({4591, 6811} <= {r['n'] for r in report['exit_family']},
         'both required original histories present')


def coverage():
    def read(name):
        return json.loads((TMP/(name+'.json')).read_text())

    binary = read('gebin')
    minima = [row['z'] for row in binary['floors']]
    need(len(minima) == 20 and minima[-1] == 695043993217074413482397858526745180,
         'twenty-macro full enumeration endpoint')
    need(all(x < y for x, y in zip(minima, minima[1:])), 'no finite global-minimum plateau')
    need(sum(len(x['comparisons']) for x in binary['rows']) == 1277,
         'all phase comparisons')
    need(sum(len(p['lifts']) for x in binary['rows'] for p in x['comparisons']) == 1268,
         'eligible phase lifts')
    moving = read('moving_period')
    need(sum(len(x['rows']) for x in moving) == 1540, 'all period windows')
    need(sum(len(p['lifts']) for x in moving for p in x['rows']) == 2543,
         'all eligible period lifts')
    phase = read('phase_transport')['summary']
    need((phase['sources'], phase['transitions'], phase['even_X'],
          phase['min_increment'], phase['max_increment']) == (22, 1386, 420, -28, 28),
         'complete neighbor-phase scope')
    palette = read('clock_bank')['palettes']
    expected = [(3630,124,124,26,22),(442,12,0,42,45),(1714,91,0,43,45),
                (2609,73,5,47,45),(1554,122,64,66,62),(2026,53,29,69,65),
                (5205,167,97,71,65)]
    need(len(palette) == len(expected), 'all original clock palettes')
    for p, values in zip(palette, expected):
        c = p['counts']
        need((c['all'],c['aligned'],c['eligible'],p['maximum_precision'],p['floor']) == values,
             'exact palette counts and floor')
    paid = palette[3]['best']['eligible']['right_lift']
    need((paid['scalar'],paid['price']) == (342320438676505743,181082640512293999),
         'moving-left genuine repair price')
    banks = read('synchronized_top')
    need([b['count'] for b in banks] == [1,4], 'complete available synchronized banks')
    need(read('paid_pencil')['count'] == 60, 'all signed odd pencil combinations')
    repeated = read('run_lock')
    need(len(repeated) == 2, 'both exact primitive repetition fixtures')
    need(all(x['u']['paid'] and x['v']['paid'] for x in repeated), 'all repeated paid lifts')
    ratios = [F(x['v']['paid']['price'],x['u']['paid']['price']) for x in repeated]
    need(min(ratios) < 1 < max(ratios), 'no uniform representation-price direction')
    run = read('run_precision')
    need(sum(x['checks'] for x in run['binary']) == 81, 'all selected junction identities')
    need((run['native']['rows'],run['native']['aligned']) == (2664,81), 'native quinary scope')
    contents = read('content_congruence')['rows']
    need(len(contents) == 5 and all(x['G'] == 1 for x in contents),
         'entire two-bank simultaneous-capture first test')
