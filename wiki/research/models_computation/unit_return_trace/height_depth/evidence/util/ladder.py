"""First test of the source-height / depth ladder; exact finite statements.

B_j=256*2^j-1 and k_j=128+512*j. Nothing extrapolates the finite check.
The uniform arithmetic avoidance statement remains open.
"""
from fractions import Fraction as F
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
source = json.loads((BASE / 'height.json').read_text())
controls = json.loads((BASE / 'controls.json').read_text())
edges = {int(n): row for n, row in source['finite_exception_edges'].items()}
require(all((q * nxt == 3 * n + 1 and q & q - 1 == 0 and (nxt > 0) and nxt % 2 for n, (q, nxt) in edges.items())), 'failed check at source line 15')
require(2 ** 8 > 3 ** 5, 'failed check at source line 19')
require(16 ** 5 * 3076 ** 4096 < 21 ** 5 * 3075 ** 4096, 'failed check at source line 20')
targets = (19, 25, 31, 1025, 1027, 3077)
rows = []
for j in (0, 2, 4, 6):
    B, k = (256 * 2 ** j - 1, 128 + 512 * j)
    last = {y: -1 for y in targets}
    maximum_terminal_steps = 0
    maximum_whole_height = 1
    for n in range(1, B + 1, 2):
        v, t = (n, 0)
        seen = set()
        while v != 1:
            require(v not in seen, 'failed check at source line 32')
            seen.add(v)
            maximum_whole_height = max(maximum_whole_height, v)
            if v in last:
                last[v] = max(last[v], t)
            q, v = edges[v]
            t += 1
        maximum_terminal_steps = max(maximum_terminal_steps, t)
    require(all((t < k for t in last.values())), 'failed check at source line 40')
    rows.append(dict(j=j, B=B, k=k, zero_coefficients=list(targets), last_hit_depths=last, maximum_terminal_steps=maximum_terminal_steps, maximum_whole_height=maximum_whole_height))
    print('Exact ladder row:', rows[-1], flush=True)
cycle_rows = []
for c in source['literal_controls']:
    if c['name'] == 'terminal':
        continue
    es = c['edges']
    r = len(es)
    require(es[-1][2] == es[0][0], 'failed check at source line 52')
    for i in range(r):
        require(es[i][2] == es[(i + 1) % r][0], 'failed check at source line 54')
    y = es[0][0]
    hits = []
    for j in (0, 2, 4, 6):
        B, k = (256 * 2 ** j - 1, 128 + 512 * j)
        n = es[-k % r][0]
        require(n <= B, 'failed check at source line 60')
        require((es.index(next((e for e in es if e[0] == n))) + k) % r == 0, 'failed check at source line 61')
        hits.append(dict(j=j, source=n, target=y))
    cycle_rows.append(dict(name=c['name'], finite_source_term='strictly positive', hits=hits))
    print('Control preserves literal returns:', c['name'], hits, flush=True)
rational = []
for c in controls['controls']:
    if not c['name'].startswith('rational'):
        continue
    xs = [F(v) for v in c['values']]
    r = len(xs)
    require(c['denominator'] in (5, 7), 'failed check at source line 72')
    require(all((x.denominator > 1 for x in xs)), 'failed check at source line 73')
    for i, q in enumerate(c['Q']):
        require(q * xs[i] - 3 * xs[i - 1] == 1, 'failed check at source line 75')
    rational.append(dict(name=c['name'], original_unit_denominator=c['denominator'], lifted_sources=[str(xs[-(128 + 512 * j) % r]) for j in (0, 2, 4, 6)], original_integer_lattice_contains_these_sources=False))
out = dict(exact_tail_contraction='(2/3)*(3076/3075)^(512*log_2(3)) < 7/8', source_ladder=rows, integer_controls=cycle_rows, rational_lattice_controls=rational, uniform_ladder_standing='OPEN; these finite rows do not imply the assertion at all j or all y.')
(BASE / 'ladder.json').write_text(json.dumps(out, indent=2))
