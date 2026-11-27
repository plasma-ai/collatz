"""Check finite controls for the open aggregate paired-run budget.

Run with uv run --no-sync python -O followed by this file's path.
Both modes enumerate exact first returns through 18 blocks at every
ordinary height, compare depth 8 with unpruned literal enumeration,
replay the rational and heterogeneous integer controls, and check the
local consumer constants. Runtime is seconds. Integer and Fraction
arithmetic only; Python and the repository Checker are required.
The three-centre identity, its full ordinary criterion and tight two-run
cancellation divisors are also checked with exact arithmetic.
No finite check proves the open uniform inequality or its zero-return case.
"""

import importlib.util
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util.controls import (
    heterogeneous_returns,
    local_run_consumer,
    native_rational_control,
    repetition_price,
)
from util.core import affine, replay
from util.cover import run
from util.run_calculus import run_calculus_checks


def direct_returns(depth):
    """Unpruned words, independently recomputed root residue and row replay."""
    records = {}
    for length in range(1, depth + 1):
        for tail in itertools.product(range(3), repeat=length-1):
            word = (2,) + tail
            k, a, tau = affine(word)
            P, Q = 2**a, 3**k
            if P <= Q:
                continue
            upper = None
            for cut in range(1, length):
                kk, aa, tt = affine(word[:cut])
                if 2**aa > 3**kk:
                    bound = (tt-1)//(2**aa-3**kk)
                    upper = bound if upper is None else min(upper, bound)
            residue = (-tau*pow(Q, -1, P)) % P
            lower = max(11, (tau+P-Q-1)//(P-Q))
            root = residue + max(0, (lower-residue+P-1)//P)*P
            if upper is not None and root > upper:
                continue
            values = replay(root, word)
            if any(z <= root for z in values[1:-1]) or values[-1] > root:
                raise ValueError('direct first-return inequalities failed')
            x = 18*root+1
            for label in word:
                for exponent in [1]*label+[2, 2]:
                    numerator = 3*x+1
                    actual = (numerator & -numerator).bit_length()-1
                    if actual != exponent:
                        raise ValueError('literal integer odd-row valuation failed')
                    x = numerator//2**exponent
            if x != 18*values[-1]+1:
                raise ValueError('literal odd-row and block endpoints differ')
            records[''.join(map(str, word))] = (root, values[-1], upper)
    return records


def endpoint_check():
    out = []
    for copies in (1, 2, 4, 8, 16, 32, 64):
        word = [2, 1]*copies
        k, a, tau = affine(word)
        while 3**k >= 2**a:
            word.append(0)
            k, a, tau = affine(word)
        P, Q = 2**a, 3**k
        D = P-Q
        root = (-tau*pow(Q, -1, P)) % P
        endpoint = (Q*root+tau)//P
        drop = root-endpoint
        if P*drop != D*root-tau or drop % D != (-tau*pow(P, -1, D)) % D:
            raise ValueError('endpoint-drop lattice failed')
        for lift in range(3):
            z = root+lift*P
            if z-(Q*z+tau)//P != drop+lift*D:
                raise ValueError('endpoint-drop lift failed')
        out.append({'copies': copies, 'drop_bits': abs(drop).bit_length()})
    return out


def native_controls():
    path = (Path(__file__).resolve().parents[2]
            / 'L13057_paired_subcritical_height/evidence/main.py')
    spec = importlib.util.spec_from_file_location('paired_native_controls', path)
    if spec is None or spec.loader is None:
        raise ValueError('native control module unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.native_controls()


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        cover = run(18)
        direct = direct_returns(8)
        small = run(8, keep_records=True)['records']
        if direct != small:
            raise ValueError('unpruned direct enumeration differs from interval cover')
        if sum(cover['nodes_by_depth']) != 1871089:
            raise ValueError('cover node count changed')
        if sum(cover['return_words_by_depth']) != 327813:
            raise ValueError('return-word count changed')
        if cover['zero_returns'] or cover['strong_64_power_failures']:
            raise ValueError('the retained finite observations failed')
        rational = native_rational_control()
        mixed = heterogeneous_returns()
        repetitions = repetition_price()
        local = local_run_consumer()
        endpoints = endpoint_check()
        controls = native_controls()
        calculus = run_calculus_checks()
        if not Fraction(14, 11)*Fraction(149, 176)**2 < 1:
            raise ValueError('cycle block count constant failed')
        if not Fraction(149, 176)**4 < Fraction(9, 16):
            raise ValueError('strict return block count constant failed')
    except (ValueError, ArithmeticError) as error:
        checker.check('exact return obligations', False, str(error))
        return checker.finish()
    checker.check('lossless cover agrees with unpruned words and literal native rows',
                  direct == small)
    checker.check('all-height first-return words pass the finite depth-18 tests',
                  sum(cover['return_words_by_depth']) == 327813)
    checker.check('a literal rational zero return refutes rational aggregation',
                  rational['literal_rows_checked'] == 140)
    checker.check('heterogeneous ordinary returns preserve exact integer reset quotients',
                  len(mixed) == 16 and mixed[-1]['expansions'] == 512)
    checker.check('repeated-map pricing and endpoint-drop congruences replay',
                  len(repetitions) == 6 and len(endpoints) == 7)
    checker.check('local run estimates exclude only their stated bounded-run cases',
                  local == {'unrestricted_max_excluded_runs': 13,
                            'certified_CF_max_excluded_runs': 35})
    checker.check('native positive, negative and multiplier-five controls are preserved',
                  len(controls) == 8
                  and [c['start'] for c in controls if c['cyclic_paired']] == [1])
    checker.check('centre-jump identity retains the full ordinary divisibility criterion',
                  calculus['centres']['mixed_words'] == 19818
                  and calculus['centres']['false_positive']['denominator'] == 5)
    checker.check('two-run cancellation uses the stated constants five and seven',
                  calculus['two_runs']['positive_cells'] == [25887, 18794])
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output/'checks.json').write_text(json.dumps(
        {'cover': cover, 'direct_return_count': len(direct),
         'rational_control': rational, 'heterogeneous_returns': mixed,
         'repetition_prices': repetitions, 'local_run_consumer': local,
         'endpoint_lattices': endpoints, 'native_controls': controls,
         'run_calculus': calculus}, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
