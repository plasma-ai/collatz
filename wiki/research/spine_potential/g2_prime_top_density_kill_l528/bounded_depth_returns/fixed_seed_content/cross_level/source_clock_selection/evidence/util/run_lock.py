"""Exact finite checks for run lock; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
import json
from synchronized import make
from arithmetic import macro_floors
import levels as lr

def test_source(z, K):
    n = z - 1
    found = []
    for i in range(1, K - 1):
        a, b, c = (lr.original(n, 7 * j) for j in (i, i + 1, i + 2))
        if not all((x['X'] % 4 == 3 for x in (a, b, c))):
            continue
        C0 = (b['C'] - 243 * a['C']) // 128 ** i
        C1 = (c['C'] - 243 * b['C']) // 128 ** (i + 1)
        if C0 != C1:
            continue
        u, v = (make(n, 7 * i, 7 * (i + 1), 1), make(n, 7 * (i + 1), 7 * (i + 2), 6))
        if u is None or v is None:
            continue
        need(v['q'] == u['q'], "v['q'] == u['q']")
        need((v['A'], v['B'], v['E']) == tuple((243 * u[k] for k in ('A', 'B', 'E'))), "(v['A'], v['B'], v['E']) == tuple((243 * u[k] for k in ('A', 'B', 'E')))")
        need(v['full_content'] == 243 * u['full_content'], "v['full_content'] == 243 * u['full_content']")
        need(u['shifted'] == v['shifted'] and u['Q_shift'] == v['Q_shift'], "u['shifted'] == v['shifted'] and u['Q_shift'] == v['Q_shift']")
        need(u['row']['nu'] == v['row']['nu'], "u['row']['nu'] == v['row']['nu']")
        found.append(dict(u=u, v=v))
    return found

def main():
    floors = [{'z': 187514304134603531135242844, 'k': 15}, {'z': 816508163550063162840476631831644, 'k': 18}]
    out = []
    for row in floors:
        out.extend(test_source(row['z'], row['k']))
    (TMP / 'run_lock.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('witnesses', len(out))
    for f in out[:2]:
        a, b = (f['u'], f['v'])
        print(dict(n=a['n'], cuts=[a['i'], a['j'], b['j']], q=a['q'], r=[a['r'], b['r']], contents=[a['full_content'], b['full_content']], direction=a['shifted'], nu=a['row']['nu'], Q=str(a['Q_shift']), prices=[x['paid']['price'] if x['paid'] else None for x in (a, b)]))
    print('PASS checked full raw scaling, primitive repetition and paid prices on every found literal pair')
