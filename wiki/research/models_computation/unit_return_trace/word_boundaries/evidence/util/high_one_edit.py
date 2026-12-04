"""Replay the specified high one-edit counterexample; no discovery search."""
import json
from math import gcd
from pathlib import Path
import sys

from checks import require
from rotation_defect import mechanical, numerator, sparse_edit_flux

BASE = Path(__file__).resolve().parents[1]


def main():
    data = json.loads((BASE / 'assets' / 'inputs.json').read_text())['high_one_edit']
    r, A, b, j = (data[k] for k in ('r', 'A', 'b', 'position'))
    base = mechanical(r, b)
    C, P = numerator(base)
    D = P - 3**r
    require(sum(base) == A and D > 0 and D < 3**r, 'total exponent and determinant')
    require(gcd(C, D) == 1, 'mechanical full denominator')
    w = base[:]
    w[j], w[j+1] = w[j+1], w[j]
    Cp, _ = numerator(w)
    require(gcd(Cp, D) == data['gcd'] < D, 'proper original-unit common factor 23')
    require(gcd(r, A) == 1, 'primitive exponent word')
    phase = lo = hi = Cp
    for a in w:
        require(phase % 2 == 1, 'odd phase numerator')
        require((3*phase + D) % 2**a == 0, 'individual exact dyadic phase equation')
        phase = (3*phase + D) // 2**a
        lo, hi = min(lo, phase), max(hi, phase)
    require(phase == Cp, 'cyclic closure')
    require(lo > 1025*D, 'every ordinary rational phase above 1025')
    require(lo//D == data['min_floor'] and hi//D == data['max_floor'], 'exact height intervals')
    flux = sparse_edit_flux(base, [j], (-pow(b, -1, r)) % r)
    require(flux['cuts'] == data['cuts'] and flux['term_count'] == 3, 'specified three-term construction')
    terms = [sign*2**e*3**f for sign, e, f in data['signed_monomials']]
    require(terms == [int(t['term']) for t in flux['terms']], 'exact signed monomial witness')
    require(gcd(D, sum(terms)) == 23, 'signed defect has common factor 23')
    result = dict(data, all_phases_above_1025=True, primitive=True,
                  unit_denominator_formula='(2**19656-3**12401)/23')
    (BASE / 'output' / 'high_one_edit.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    sys.set_int_max_str_digits(20000)
    main()
