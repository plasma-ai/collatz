"""Replay the finite coefficient-content and cluster-interface evidence.

The complete default check validates 1691 retained canonical gap recipes
against literal corpus words, all 10023 active form references, integer
endpoint identities and reduced congruences, 1440 spread-out canonical
forms, 768 closing words, 8076 cluster cuts, four noncanonical content
witnesses and four literal integer control cycles. It uses exact GMP integer
and rational decisions; descriptive floats carry no check. It imports the
existing literal-source and canonical-form helpers. No S-unit theorem,
uniform probability limit or cycle exclusion is machine-verified.
"""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

import gmpy2 as g
from tools import Checker, evidence_parser

HOME = Path(__file__).resolve().parent
OUTPUT = HOME / 'output'
OUTPUT.mkdir(exist_ok=True)
CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def run(name):
    with (OUTPUT / (name + '.log')).open('w') as stream:
        result = subprocess.run([sys.executable, '-O', str(HOME / 'util' / (name + '.py'))],
                                stdout=stream, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, name + ': optimized exact replay')
    return json.loads((OUTPUT / (name + '.json')).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print('Coverage: full declared finite content and interface replay', flush=True)
    identities = run('identities')
    counts = Counter()
    for row in identities:
        counts.update(row['counts'])
    require(all(counts[k] == v for k, v in dict(
        gaps=1691, form_occurrences=3382, wrap_identity_checks=10,
        splits=8076, leading_relation_gaps=152, relation_splits=704,
        zero_amplitude=16, both_cluster_leading_zero=3,
        single_form_restriction=2707, single_whole_original=264,
        relation_single_restriction=190, relation_single_whole=7,
        whole_original_wide=0).items()), 'declared identities and all split domains')
    congruences = run('congruences')
    require(congruences['named_checks'] == 10 and congruences['counts'] == dict(
        forms=3382, dynamic=3245, dynamic_kappa_gt_width_plus4=0),
        'independent affine identities and reduced cylinder congruences')
    require(len(congruences['both_constant_examples']) == 3,
            'three terminal-constant nonalias witnesses')
    interfaces = run('interfaces')
    require(interfaces['counts'] == dict(cuts=8076, nonempty_trimmed_middle=935,
        unit_tail_layout=935, positive_tail_precision=292, large_response_layout=0,
        large_response_and_positive_tail=0, constant_pair_occurrences=4),
        'all common-block-boundary layouts and exact canonical constant pairs')
    require(g.mpq(interfaces['max_possible_middle_response']) < 4,
            'largest possible tested middle response is below four')
    require(interfaces['repunit_test']['solutions'] == [[1, 2, 1], [3, 2, 2]],
            'finite repunit domain has the two classified solutions')
    require([(x['m'], x['width'], x['kappa2']) for x in interfaces['controls']]
            == [(8, 3, 54), (16, 5, 102), (32, 11, 198), (64, 22, 390)],
            'four noncanonical dynamic-content witnesses')
    content = run('content')
    require(content['forms'] == dict(nonconstant_forms=1440, ordinary_content_bound=1440),
            '1440 spread-out canonical content checks')
    require(content['closing_sweep'] == dict(words=768, v2=7, v3=7,
        max_exponent_excess=4, max_one_run=6), 'closing sweep and cyclic shift bounds')
    references = run('references')
    require(references['counts'] == dict(form_references=10023, ordinary_content_bound=10018,
        prime_2_exception=1, prime_3_exception=4), 'every retained active cut and five necessary exceptions')
    require([(r['q'], r['c'], r['cycle']) for r in references['controls']] == [
        (3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])], 'four literal integer control cycles')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
