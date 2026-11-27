"""Complete paid-pencil transport at two actual adjacent anchors."""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
HERE = OUTPUT
from pencil_saturation import saturation
from synchronized import make
from arithmetic import paid_sections, pairs, form, record
from controls import main as controls

def main():
    rows = []
    for n, i in [(187514304134603531135242843, 91), (816508163550063162840476631831643, 112)]:
        bank = [make(n, i, i + 7, r) for r in (1, 2)]
        nextbank = [make(n, i + 7, i + 14, r) for r in (6, 7)]
        if not all(bank + nextbank):
            rows.append(dict(n=n, i=i, complete_two_pencil=False, available=[x is not None for x in bank + nextbank]))
            continue
        a = saturation(n, i, i + 7, 1)
        b = saturation(n, i + 7, i + 14, 6, a['target'][0])
        need(a['target'] == b['target'] and a['nu'] == b['nu'] and (a['Q'] == b['Q']), "a['target'] == b['target'] and a['nu'] == b['nu'] and (a['Q'] == b['Q'])")
        need(b['beta'] == 243 * a['beta'] and b['odd_evaluation'] == 243 * a['odd_evaluation'], "b['beta'] == 243 * a['beta'] and b['odd_evaluation'] == 243 * a['odd_evaluation']")
        need(b['coefficients'] == tuple((243 * x for x in a['coefficients'])), "b['coefficients'] == tuple((243 * x for x in a['coefficients']))")
        need(b['primitive_selection'] == a['primitive_selection'], "b['primitive_selection'] == a['primitive_selection']")
        rows.append(dict(n=n, i=i, complete_two_pencil=True, first=a, second=b))
    all_sections = paid_sections()
    need(len(all_sections) == 12, 'len(all_sections) == 12')
    required = [r for r in all_sections if (r['A'], r['d']) == (63, 1)]
    need([r['primitive'] for r in required] == [[15309, 28484], [1701, 2710]], "[r['primitive'] for r in required] == [[15309, 28484], [1701, 2710]]")
    need(all((r['raw_gcd'] == 1621665 and r['row_content'] == 9 for r in required)), "all((r['raw_gcd'] == 1621665 and r['row_content'] == 9 for r in required))")
    need(all((r['reduced_content'] == 180185 for r in required)), "all((r['reduced_content'] == 180185 for r in required))")
    need(all((r['price'] == 17765055 and r['reduced_price'] == 1973895 for r in required)), "all((r['price'] == 17765055 and r['reduced_price'] == 1973895 for r in required))")
    controls()
    (HERE / 'transport_and_controls.json').write_text(json.dumps(dict(transport=rows, prefix_controls=all_sections), indent=2, default=str) + '\n')
    for r in rows:
        print('source', r['n'], 'complete two-pencil transport', r['complete_two_pencil'])
        if r['complete_two_pencil']:
            a, b = (r['first'], r['second'])
            print('same primitive selection', a['primitive_selection'], 'Q', a['Q'])
            print('reduced original prices', a['reduced_price'], b['reduced_price'])
    print('PASS: all twelve original-prefix sections; full controls; exact transport where both pencils available')
if __name__ == '__main__':
    main()
