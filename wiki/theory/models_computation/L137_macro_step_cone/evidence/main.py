"""Machine evidence for L137 (macro-step cone).

The claim's decisions stand on Farkas duals: for each LP-decided
grid cell (system, mode) the committed certificate proves the exact
cone system {A x >= b, x >= 0} infeasible, hence (by the exactness
claim, proved in prose) MS-Aff(M, M') is empty for that cell.  This
evidence re-establishes every machine-checkable link in that chain:

1. TABLE VALIDATION: the canonical row tables of both systems (D
   and the 3n-1 rig D') agree with word-level 2-tag simulation on
   an exact state grid — every steppable state steps by exactly one
   row to the state of the stepped word.
2. CERTIFICATE INVENTORY: the committed certificate set is exactly
   one Farkas dual per LP-decided cell — 15 modes x 2 systems = 30
   certificates; the j%16 pair (D and D') is absent BY DESIGN (it
   is decided by theorem — L139 Corollary S through L138's
   localization — not by LP; no author dual exists for it).
3. DUAL VERIFICATION with provenance: every certificate's stored
   system is EXACTLY what this evidence's own generator regenerates
   from the row tables (labels, coefficients, right-hand sides, and
   the weak/strict margin pattern: rhs 1 exactly at T5/T7 corners),
   and the dual satisfies y >= 0, y^T A <= 0, y^T b > 0 — which
   together prove infeasibility with no simplex in the loop.
4. HAND CORES: the two four-line infeasibility chains of the proof
   are re-executed as explicit hand-built duals over the regenerated
   affine systems — D's odd-growth loop (T1/T3/T6/T7 corners plus
   twice the beta[S3] >= 0 row sums to 0 >= 1) and D''s even-branch
   loop (T2/T5 corners plus the beta[S1] >= 0 row sums to 0 >= 1).
5. MUTATION FALSIFIABILITY: (i) a perturbed dual coordinate is
   caught; (ii) a margin-pattern swap (weak corner claimed at
   margin 1 — a per-step-style certificate) is caught by
   provenance; (iii) the D table with D''s T4/T6 increments is
   caught by word validation (the DC1 sign duty).

Certificates live in assets/certs/ (hand-placed pinned inputs;
produced by the documented full-grid search run recorded on the
claim page and read, never written, by this script).

Run: python3 main.py [--quick].  Exit 0 iff every check passes.
Quick verifies the fast-class certificates (affine, i%2, j%2,
i%2,j%2 — both systems); full verifies all 30.
Measured runtime: full about 1 s, quick about 0.2 s.
Exact integer/Fraction arithmetic; stdlib plus tools only.
"""

import copy
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tools import Checker, evidence_parser

from cone import (FAST_LABELS, LP_MODES, SYSTEMS, check_cert,
                  gen_constraints, load_cert, validate_tables)

CERT_DIR = Path(__file__).resolve().parent / 'assets' / 'certs'


def cert_paths():
    return sorted(CERT_DIR.glob('*.json'))


def check_inventory():
    """Leg 2 predicate: the committed set is exactly one cert per
    LP-decided cell, and the j%16 pair is absent."""
    want = {(s, m[0]) for s in SYSTEMS for m in LP_MODES}
    got = {}
    for p in cert_paths():
        cert = load_cert(p)
        cell = (cert['system'], cert['mode'])
        if cell in got:
            return False
        got[cell] = p
    return set(got) == want and not any(
        m == 'j%16' for _, m in got)


def check_duals(labels=None):
    """Leg 3 predicate: every (selected) certificate passes the full
    provenance + dual check against the regenerated system."""
    n = 0
    for p in cert_paths():
        cert = load_cert(p)
        if labels is not None and cert['mode'] not in labels:
            continue
        check_cert(cert)
        n += 1
    return n


def corner_row(cons, row_tag):
    """The (coeffs, rhs) of the unique corner row whose label starts
    with the given tag, from a generated constraint list."""
    hits = [(cs, r) for lab, (cs, r) in cons
            if lab.startswith(row_tag) and lab.endswith(':: corner')]
    assert len(hits) == 1, row_tag
    return hits[0]


def wf_row(cons, var_name):
    """The (coeffs, rhs) of the nonnegativity row of a variable."""
    hits = [(cs, r) for lab, (cs, r) in cons
            if lab == f'wf: {var_name} >= 0']
    assert len(hits) == 1, var_name
    return hits[0]


def check_hand_core(sys_name, corner_tags, wf_var, wf_weight):
    """Leg 4 predicate: the hand dual (weight 1 on the named affine
    corner rows, wf_weight on the named nonnegativity row) has
    y^T A = 0 componentwise and y^T b > 0 — an explicit
    infeasibility proof of the affine cone in four (resp. three)
    lines, matching the proof's chain."""
    cons, names = gen_constraints(SYSTEMS[sys_name]['rows'], None, None)
    picked = [corner_row(cons, tag) for tag in corner_tags]
    picked.append(wf_row(cons, wf_var))
    weights = [Fraction(1)] * len(corner_tags) + [Fraction(wf_weight)]
    combo = [sum(w * cs[j] for w, (cs, _) in zip(weights, picked))
             for j in range(len(names))]
    rhs = sum(w * r for w, (_, r) in zip(weights, picked))
    return all(c == 0 for c in combo) and rhs > 0


def check_perturbed_dual():
    """Leg 5(i): adding 1 to a dual coordinate of the D affine
    certificate must break at least one of the checks."""
    cert = load_cert(CERT_DIR / 'D_affine.json')
    mutated = copy.deepcopy(cert)
    mutated['dual'][0] = str(Fraction(mutated['dual'][0]) + 1)
    try:
        check_cert(mutated)
    except AssertionError:
        return True
    return False


def check_margin_swap():
    """Leg 5(ii): claiming margin 1 on a weak corner (a per-step
    certificate posing as an MS one) must be rejected by the
    margin-pattern provenance."""
    cert = load_cert(CERT_DIR / 'D_affine.json')
    mutated = copy.deepcopy(cert)
    for stored in mutated['rows']:
        lab = stored['label']
        if lab.endswith(':: corner') and 'T6' in lab:
            stored['rhs'] = '1'
            break
    try:
        check_cert(mutated)
    except AssertionError:
        return True
    return False


def check_increment_swap():
    """Leg 5(iii): the D table with D''s T4/T6 increments (+3/+1
    instead of +1/+3) must fail word-level validation."""
    saved = SYSTEMS['D']['rows']
    rows = copy.deepcopy(saved)
    rows[3] = (rows[3][0], rows[3][1],
               ('S2', (3, 1, 0), (1, 0, 1)))   # T4: i + 1 -> i + 3
    rows[5] = (rows[5][0], rows[5][1],
               ('S3', (1, 1, 0), (0, 0, 1)))   # T6: i + 3 -> i + 1
    SYSTEMS['D']['rows'] = rows
    try:
        validate_tables('D', 12, 12)
    except AssertionError:
        return True
    finally:
        SYSTEMS['D']['rows'] = saved
    return False


def main():
    arguments = evidence_parser(
        'Verify the L137 macro-step cone decisions: word-level table '
        'validation, the 30-certificate inventory (j%16 by theorem), '
        'Farkas-dual verification with provenance against the '
        'regenerated systems, the two hand-core infeasibility chains, '
        'and mutation probes.'
    ).parse_args()
    grid = 12 if arguments.quick else 25
    labels = FAST_LABELS if arguments.quick else None
    checker = Checker()

    for sys_name in ('D', 'Dprime'):
        checker.check(
            f'table validation: {sys_name} rows agree with word-level '
            f'2-tag simulation on the state grid (< {grid} x {grid})',
            validate_tables(sys_name, grid, grid) > 0)
    checker.check(
        'certificate inventory: exactly one dual per LP-decided cell '
        '(15 modes x 2 systems = 30), j%16 pair absent by design '
        '(decided by theorem, not LP)',
        check_inventory())
    n = check_duals(labels)
    checker.check(
        f'dual verification with provenance: {n} certificate(s) '
        f'({"fast class" if arguments.quick else "all 30"}) prove '
        f'their regenerated systems infeasible',
        n == (8 if arguments.quick else 30))
    checker.check(
        'hand core, D affine: T1/T3/T6/T7 corners + 2 x '
        'wf beta[S3] sum to 0 >= 1 (the odd-growth loop chain)',
        check_hand_core('D', ('D.T1:', 'D.T3:', 'D.T6:', 'D.T7:'),
                        'beta[S3]', 2))
    checker.check(
        'hand core, D-prime affine: T2/T5 corners + wf beta[S1] '
        'sum to 0 >= 1 (the even-branch loop chain)',
        check_hand_core('Dprime', ("D'.T2:", "D'.T5:"), 'beta[S1]', 1))
    checker.check(
        'mutation probe: a perturbed dual coordinate is caught',
        check_perturbed_dual())
    checker.check(
        'mutation probe: margin 1 claimed on a weak corner (per-step '
        'certificate posing as MS) is caught by provenance',
        check_margin_swap())
    checker.check(
        'mutation probe: the D table with D-prime T4/T6 increments '
        'is caught by word validation (DC1 sign duty)',
        check_increment_swap())
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
