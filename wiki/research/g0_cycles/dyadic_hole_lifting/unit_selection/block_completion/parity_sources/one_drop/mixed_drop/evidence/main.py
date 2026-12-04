"""Exact finite evidence for mixed one-drop sources and bounded wrap aliases.

Rebuilds all retained literal words. Checks fixed-type block injectivity,
closing compensation and properness, the degree-count mechanism, exact
cylinders and full cyclic responses, canonical and bounded primitive
identities, local norm projections, and the native control cycles.
The asymptotic theorems are author proofs, not finite-check conclusions.
"""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser

EVIDENCE = Path(__file__).resolve().parent
OUTPUT = EVIDENCE / 'output'
CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def run(name, *args):
    product = OUTPUT / (name + '.json')
    product.unlink(missing_ok=True)
    print('Rebuilding ' + name, flush=True)
    with (OUTPUT / (name + '.log')).open('w') as stream:
        result = subprocess.run(
            [sys.executable, '-O', str(EVIDENCE / 'util' / (name + '.py')),
             *map(str, args), str(product)],
            stdout=stream, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, name + ': optimized exact obligations pass')
    require(product.is_file(), name + ': fresh result exists')
    return json.loads(product.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    pins = run('pin_candidates', 24)
    require((pins['limit'], pins['count'], pins['distinct']) == (24, 24, 19),
            'complete declared slope-data domain and its rational root count')
    require(all(Fraction(q).numerator % 3 == 0 and
                Fraction(q).denominator % 3 != 0 for q in pins['roots']),
            'every retained slope-data root is a ternary nonunit')
    closing = run('closing_entropy')
    require(len(closing['blocks']['mixed_injective_counts']) == 16 and
            [r['same_root_assignments'] for r in closing['blocks']['joint_aliases']] == [4, 16, 64],
            'all four-block type patterns and exact joint-injectivity failures')
    require(len(closing['shift']['shifts']) == 51 and closing['shift']['hits'] == [17],
            'all closing shifts and a nonempty unique resonance')
    require(len(closing['cylinders']) == 3 and
            all(r['distinct'] == 64 for r in closing['cylinders']),
            'three complete 64-completion prime cylinders')
    require(len(closing['properness']) == 4 and
            all(r['proper_completions'] >= 1 for r in closing['properness']),
            'literal one-block properness responses in both laws')
    require(len(closing['controls']) == 4, 'all four native control cycles retained')
    require([r['k'] for r in closing['mixed']] == [5335, 5213, 5227] and
            all(sum(r['gcd_degrees'].values()) == 1584 for r in closing['mixed']),
            'three literal mixed inputs and all declared crossing triples')
    forms = run('mixed_forms')
    require(sum(r['stats']['forms'] for r in forms['matched']) == 8111 and
            sum(r['stats']['matched_comparisons'] for r in forms['matched']) == 4327,
            'complete declared mixed matched-top domain')
    require(sum(r['stats']['literal_remainders'] for r in forms['projection']) == 9835 and
            sum(r['stats']['small_local_norm'] for r in forms['projection']) == 25,
            'local projections retain genuine finite small-norm cases')
    require(sum(r['stats']['inactive_anchor'] for r in forms['ordinary']) == 104 and
            all(len(r['responses']) == 2 for r in forms['transport']),
            'inactive anchors and both full cyclic response directions')
    bounded = run('bounded_wrap')
    require(len(bounded['polynomial_entropy']) == 9,
            'all declared degrees and count-interval sizes in polynomial entropy')
    require(sum(r['stats']['forms'] for r in bounded['wrap']) == 25674 and
            sum(r['stats']['inactive_anchor'] for r in bounded['wrap']) == 1232,
            'complete declared bounded wrap domain including inactive anchors')
    require(sum(r['stats'].get('common_degree_1', 0) for r in bounded['wrap']) == 121 and
            sum(r['stats'].get('strict', 0) for r in bounded['wrap']) == 312,
            'nonzero common factors and genuine finite strict presentations retained')
    witness = json.loads((EVIDENCE / 'assets' / 'bounded_root.json').read_text())
    hits = [r for row in bounded['wrap'] if row['seed'] == witness['seed']
            for r in row['roots'] if all(r.get(k) == v for k, v in witness.items() if k != 'seed')]
    require(len(hits) == 1, 'literal 64/5 witness has its complete primitive polynomials')
    alias = run('bounded_alias')
    fixed = json.loads((EVIDENCE / 'assets' / 'long_gap_alias.json').read_text())
    require(all(alias[k] == v for k, v in fixed.items()),
            'long-gap alias has its retained labels, heights, blocks and common root')
    require(alias['stats']['completions'] == alias['stats']['unchanged_height_recipes'] ==
            alias['stats']['exact_factorizations'] == 64,
            'all 64 literal completions retain the same recipe and exact norm projection')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
