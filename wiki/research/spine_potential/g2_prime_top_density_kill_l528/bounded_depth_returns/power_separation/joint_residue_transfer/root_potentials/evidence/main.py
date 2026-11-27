# evidence: full
"""Exact evidence for root potentials and moving-centre envelopes.

The default run enumerates the complete least-residue tree below 2^64,
replays finite digit-potential countercertificates and an exact-power failure
of a fitted two-plane potential, and checks canonical roots, literal boundary
guards, CRT escapes, moving-centre recurrences and the proposed growth bound
on the declared finite inputs. It uses integer and rational arithmetic and
reads only retained corpus inputs. No finite test proves the global relaxed
height bound, arbitrary-switch boundary exclusion or unrestricted H2 coverage.
"""

import contextlib
import io
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import census, envelope_checks, local_checks, piecewise
from util.common import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    records = {}

    def leg(name, run):
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                result = run()
            if result is None:
                result = [json.loads(line) for line in stream.getvalue().splitlines()
                          if line]
            checker.check(name, bool(result))
            records[name] = result
            return result
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return None

    leg('complete_64_bit_prefix_bound', census.check)
    rows = leg('exact_digit_obstructions', local_checks.check_potentials)
    if rows:
        checker.check('digit_certificate_scope', rows[0]['potential_witness_edges'] == 165
                      and rows[0]['late_witness_edges'] == 127)
    leg('canonical_root_identities', local_checks.theorem_r)
    leg('fixed_original_powers_and_controls', local_checks.controls)
    leg('literal_periodic_boundaries', local_checks.periodic)
    leg('local_carry_and_linear_register_failures', local_checks.local_families)
    leg('two_plane_counterexample', piecewise.check)
    rows = leg('finite_register_CRT_escapes', envelope_checks.finite_registers)
    if rows:
        checker.check('escaped_five_replenishment_centres', rows['escape_steps'] == 5
                      and rows['escape_center'] == '-11930665/262144')
    rows = leg('finite_centre_enumeration', envelope_checks.completion)
    if rows:
        checker.check('enumeration_scope', rows == {
            'distinct_centers': 256, 'depth': 8, 'exact_matches': 192})
    rows = leg('subcritical_counterfamily_lifts', envelope_checks.power_run_lifts)
    if rows:
        checker.check('lift_scope', len(rows) == 12
                      and rows[-1]['exponent'] == 57327424717275
                      and [r['exponent'] for r in rows[:4]] == [11,219,475,16859])
    rows = leg('relaxed_growth_finite_inputs', envelope_checks.growth_first_tests)
    if rows:
        checker.check('growth_input_scope', rows['small_integers'] == 49152
                      and rows['record_roots'] == 30 and rows['record_cuts'] == 560)
        checker.check('growth_power_scope', [(r['a'],r['cuts']) for r in rows['powers']]
                      == [(40806,5),(1778076,8)])
        checker.check('growth_nonpower_scope', [r['cuts'] for r in rows['nonpowers']]
                      == [1363,46591])
        checker.check('growth_periodic_scope', [r['U'] for r in rows['periodic']]
                      == [247,251,778,768,1088,243,271])
    leg('signed_and_quinary_envelope_controls', envelope_checks.controls)
    rows = leg('whole_family_first_tests', envelope_checks.targeted_tests)
    if rows:
        checker.check('targeted_sources_pass', rows == {
            'two_run_sources':301,'two_run_cuts':422,
            'targeted_sources':2080,'targeted_cuts':2580,'failures':[]})
    checker.check('elementary_logarithm_bounds',
                  3**21 < 2**34 and 3**5 < 2**8 and 27**4 > 2**19 and 3**2 > 2**3)
    checker.check('all_explicit_internal_guards', checks.passed)
    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(records, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
