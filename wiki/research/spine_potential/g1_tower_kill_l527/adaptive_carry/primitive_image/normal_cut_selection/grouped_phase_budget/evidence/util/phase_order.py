"""Complete original-prefix toll identity and selected ternary phase order."""
from local_checks import require
from selector_test import *
import critical_groups as CG

def run_all():
    out = []
    for kind in ('tm', 'burst', 'onebit'):
        word, ats = CG.make('onebit', count=80) if kind == 'onebit' else word_data(kind, 80)
        rows = raw_anchors(word, ats, 40)
        require(ats[0]['t'] == 0 and ats[0]['J'] == 0, "ats[0]['t'] == 0 and ats[0]['J'] == 0")
        future = 0
        phases = []
        total = 0
        for r in reversed(rows):
            A = int(r['A_hex'], 16)
            e = ats[r['i']]['t'] + ats[r['i']]['d']
            phases.append(future + val(A, 3))
            total += (1 << e) * 3 ** future * A
            future += r['D']
        phases.reverse()
        total += 3 ** future
        end_constant = rows[-1]['raw_z'][1] * int(rows[-1]['full_gcd_hex'], 16)
        require(total == end_constant, 'total == end_constant')
        pairs = 0
        for j, r in enumerate(rows):
            if r['good']:
                for i in range(j):
                    require(phases[i] - phases[j] >= r['phase_drop'] > F(r['d'], 32), "phases[i] - phases[j] >= r['phase_drop'] > F(r['d'], 32)")
                    pairs += 1
        out.append(dict(kind=kind, rows=len(rows), checked_phase_pairs=pairs, phases=phases, original_constant_hex=hex(total)))
    (HERE / 'phase_order.json').write_text(json.dumps(out, indent=2) + '\n')
    print('three original-prefix identities and 2460 phase-separation inequalities passed')
