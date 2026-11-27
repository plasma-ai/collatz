"""Exact evidence for the primitive-content supply claims L4000-L4009.

Default is the full declared check; --quick is intentionally unavailable.
Uses integer/Fraction arithmetic and SymPy over ZZ, with approximate logs
only in disposable diagnostic output. Checks retained matching witnesses,
all 58653 pairs of the OH counterexample, nine actual integer fixtures,
three modular Z_a occurrences and symbolic ancestry specializations,
the fixed rotation certificates, specified selector prefixes and controls,
72 growing linear spans, four slow Thue-Morse periods and 64 slow de Bruijn
periods, and the exact resultant divisor on all 68 slow periods.
The infinite conclusions use the separately written mathematical proofs.
Run from the repository root with uv run --no-sync python <this path>.
Typical runtime is a few minutes; memory is below 4 GiB, one CPU thread.
"""

from copy import deepcopy
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import json
import sys

from tools import evidence_parser
from util import attack_checks as a, contact_avoiding_selector as contact
from util import cross_stage_supply as cross, energy_and_oh as energy
from util import growing_span_probe as growing, lab_first_test as actual
from util import perturbed_excursions as distinct, phase_biased_excursions as phase
from util import stage_resultant_probe as resultant
from util.checks import checker, require

EVIDENCE_DIR = Path(__file__).resolve().parent
ASSETS = EVIDENCE_DIR / 'assets'


def load(name):
    return json.loads((ASSETS / name).read_text())


def check_matchings():
    certificate = load('contact_matchings.json')
    require(certificate['block_length'] == 51, 'matching block length')
    require(certificate['allowed_relative_even_slots'] == [20, 144], 'matching window')
    require(certificate['phase_cell_count'] == 1433, 'matching cell count')
    require(certificate['beta_bounds'] == ['50508/31867', '125743/79335'], 'matching beta enclosure')
    require(3**31867 > 2**50508 and 3**79335 < 2**125743, 'exact beta power comparisons')
    low = Q(50508, 31867)-1
    high = Q(125743, 79335)-1
    previous = Q(0)
    for a4, k in certificate['events']:
        left, right = Q(a4, 4)-k*high, Q(a4, 4)-k*low
        require(previous < left <= right < 2, 'uniform phase-event ordering')
        previous = right
    contact.verify_saved_certificate(certificate)
    require(True, 'all retained matching witnesses validated')
    for mutation in ('missing_cell', 'out_of_domain', 'omitted_event'):
        broken = deepcopy(certificate)
        if mutation == 'missing_cell':
            broken['matching_offsets'].pop()
        elif mutation == 'out_of_domain':
            broken['matching_offsets'][0][0] = 67
        else:
            broken['events'].pop()
        try:
            contact.verify_saved_certificate(broken)
        except ValueError:
            rejected = True
        else:
            rejected = False
        require(rejected, 'matching rejects '+mutation)
    contact.check_arithmetic_bounds()
    return contact.prefix_test(4)


def check_oh():
    row = load('oh_witness.json')
    z0, word = row['z0'], list(map(int, row['word']))
    T, _, _ = energy.word_data(word)
    require(T == row['T'] == 342 and len(word) == 96, 'OH word domain')
    zs, ps, es, _ = energy.orbit(z0, T)
    require(min(zs) > 0 and len(set(zs)) == len(zs), 'OH distinct positive orbit')
    cursor = 0
    for depth in word:
        require(a.v_p(zs[cursor], 2) == depth, 'OH actual prescribed depth')
        cursor += depth+1
    peak = max(zs)
    require(peak == row['peak'], 'OH peak')
    best_s, best_h, best_t = 0, 1, 0
    count = 0
    for s in range(1, T+1):
        for t in range(s):
            aa = ps[s]-2**(s-t)*ps[t]
            bb = es[s]-2**(s-t)*es[t]
            g = gcd(aa, bb)
            h = (abs(aa)+abs(bb))//g
            require(aa*z0+bb == 2**s*(zs[s]-zs[t]) != 0, 'OH same-seed nonzero identity')
            require(2**(s+11)*z0 < peak*h, 'OH exact failed height inequality')
            if 2**s*best_h > 2**best_s*h:
                best_s, best_h, best_t = s, h, t
            count += 1
    require(count == row['pair_count'] == 58653, 'OH exhaustive pair count')
    require([best_t, best_s] == row['best_pair'] and best_h == row['best_height'], 'OH exact maximum')
    return {'pairs': count, 'best_pair': [best_t, best_s]}


def check_occurrences():
    fixtures = load('integer_fixtures.json')
    records = [item for row in fixtures for item in actual.check_history(row)]
    require(len(fixtures) == 9 and len(records) == 12, 'actual fixture coverage')
    roots = [actual.check_modular_root(row) for row in load('modular_occurrences.json')]
    require(len(roots) == 3, 'modular fixture coverage')
    for exponent in (6, 16, 26, 36):
        root = (28*16**exponent-8)//11
        tail = 7*(3**(3*exponent+2)-1)//22
        t, odds, deposit = actual.data('3'*exponent+'2')
        require(3**odds*root+deposit == 2**t*tail, 'ancestry exact endpoint')
        for row in roots:
            alpha, beta = row['za_pair']
            aa = alpha*3**odds
            bb = alpha*deposit+2**t*beta
            extra = min(3*exponent+2+a.v_p(alpha, 3), a.v_p(row['C'], 3))
            require(gcd(aa, bb) == 3**extra, 'ancestry complete gcd')
            require(11*(aa+bb) == 171*alpha*27**exponent+row['C']*16**exponent, 'ancestry height identity')
            require(aa*root+bb == 2**t*(alpha*tail+beta) > 0, 'ancestry nonzero evaluation')
    return {'ordinary': records, 'symbolic_roots': roots}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    output = {}
    output['cut_counterexample'] = a.cut_counterexample()
    output['mismatch_family'] = a.nonp5_residual()
    bits, zs = a.actual(4, 3, q=3, sign=-1)
    require(bits == (1, 1, 0) and zs == [4, 6, 9, 4], 'signed actual cycle')
    require((3**2-2**3)*4-4 == 0, 'signed cycle form vanishes')
    output['occurrences'] = check_occurrences()
    output['oh'] = check_oh()
    output['energy'] = energy.energy_test()
    print('Actual histories, pullbacks and finite refutations checked.', flush=True)

    distinct.rational_rotation_checks()
    output['distinct'] = [distinct.family(128, 3), distinct.family(32, 5)]
    output['phase_cover'] = phase.cover()
    output['phase_prefixes'] = [phase.run(128), phase.run(128, True)]
    output['least_interval'] = cross.phase_certificate()
    output['avoidance_interval'] = cross.avoidance_phase_certificate()
    output['cross_stage'] = [cross.run(160, 3), cross.run(40, 5), cross.run(128, 3, True), cross.run(40, 5, True)]
    print('Rotation intervals, prescribed selectors and controls checked.', flush=True)

    prefix = check_matchings()
    output['contact_prefix'] = prefix
    print('All 1433 matching cells and the 204-stage prefix checked.', flush=True)
    growing.rotation_bounds()
    parameters = prefix['parameters']
    stages = [growing.local_stage([j+8, j+9, j+10, j+8+c], e) for j, (c, e) in enumerate(parameters)]
    pairs = sorted({(j, j+k) for j in range(8, 101, 4) for k in (isqrt(j), j//2, j) if j+k < len(stages)})
    output['growing_linear'] = growing.certificates(stages, pairs, 'linear_contact_avoiding')
    require(len(output['growing_linear']) == 72, 'growing linear count')
    ms = [4, 8, 16, 32]
    slow = growing.make_slow((max(ms)+1)**2+1)
    pairs = [(m*m+m//2, m*m+m) for m in ms]
    output['slow_thue_morse'] = growing.certificates(slow, pairs, 'slow_thue_morse')
    pairs = sorted({(m*m+offset, m*m+offset+k) for m in (8, 16, 24, 32)
                    for offset in (0, m//4, m//2, m) for k in (1, m//4, m//2, m)
                    if m*m+offset+k < len(slow)-1})
    output['slow_de_bruijn'] = growing.certificates(growing.make_slow(len(slow), 'de_bruijn'), pairs, 'slow_de_bruijn')
    require(len(output['slow_de_bruijn']) == 64, 'slow de Bruijn count')
    output['resultants'] = [resultant.check(row, selector) for key, selector in
                            [('slow_thue_morse', 'thue_morse'), ('slow_de_bruijn', 'de_bruijn')]
                            for row in output[key]]
    require(len(output['resultants']) == 68, 'resultant full domain')
    print('Growing periods, de Bruijn windows and all 68 resultant divisors checked.', flush=True)
    destination = EVIDENCE_DIR / 'output'
    destination.mkdir(exist_ok=True)
    (destination / 'checks.json').write_text(json.dumps(output, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
