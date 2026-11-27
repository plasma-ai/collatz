"""Reproduce the declared exact finite tests and exact witnesses."""

from paths import OUTPUT, REPOSITORY, require
import json
from pathlib import Path

import records
import record_census
import height_residues
import field_norms
import phase_minors
from sources import SOURCES


def main():
    p = OUTPUT
    records.main()
    record_census.main()
    height_residues.main()
    field_norms.main()
    phase_minors.main()
    cases=[(name,w,mu,c) for name,w,mu,c in SOURCES if name.endswith('306')]
    rec=json.loads((p/'height_residues.json').read_text())['modular_cancellation']
    cases.append(('929-cancelling 306',rec['word'],3,1))
    ad={}
    bo={}
    clear={}
    for name,w,mu,c in cases:
        ad[name]=phase_minors.adaptive(w,mu,c)
        bo[name]=phase_minors.borders(w,ad[name]['best'],mu,c)
        print('adaptive/borders',name,ad[name]['subunit'],ad[name]['best']['norm_approx'],
              bo[name]['subunit'],bo[name]['best']['norm_approx'],flush=True)
        # Reconstruct the literal ordinary offset clearing. The new forcing
        # is q, and degree-n forms really scale by q^n.
        unit=phase_minors.matrix_data(w,mu,c)
        q=unit[4]
        cleared=phase_minors.matrix_data(w,mu,c*q)
        require((cleared[4]==1 and cleared[8]==unit[8]), 'phase_tests: cleared[4] == 1 and cleared[8] == unit[8]')
        require((all(x.denominator==1 and x.numerator%2 for x in cleared[2])), 'phase_tests: all((x.denominator == 1 and x.numerator % 2 for x in cleared[2]))')
        from fractions import Fraction as F
        chosen=ad[name]['best']
        raw=phase_minors.det([[cleared[-1](r,s) for s in chosen['columns']] for r in chosen['rows']])
        cleared_norm=phase_minors.core(raw,mu)
        require((cleared_norm==q**3*F(chosen['norm']) and cleared_norm>=1), "phase_tests: cleared_norm == q ** 3 * F(chosen['norm']) and cleared_norm >= 1")
        clear[name]={'forcing':str(c*q),'degree':3,'norm':str(cleared_norm),'unit_norm':chosen['norm'],
                     'clearing_identity':'cleared norm = q^3 * unit norm'}
    (p/'adaptive_minors.json').write_text(json.dumps(ad,indent=2))
    (p/'bordered_minors.json').write_text(json.dumps(bo,indent=2))
    (p/'literal_clearings.json').write_text(json.dumps(clear,indent=2))
    print('PASS: all attack finite identities, census, controls and declared minor families',flush=True)


if __name__=='__main__':
    main()
