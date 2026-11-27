"""Replay finite register-search witnesses with exact rational arithmetic.

From the repository root, run this file with uv run --no-sync python.
Quick mode has identical coverage. No optimization solver is run: the
geometric-product duals and sampled matrix models are reconstructed from
their exact inputs. Separate bounded solver reports are not certified here.
"""

import json
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path

from tools import Checker, evidence_parser
from comparison_checks import replay_counter_resets
from geometric import problem

HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def replay_duals():
    data = json.loads((HERE/'assets/geometric_products.json').read_text())
    counts = Counter()
    for item in data['results']:
        result = item['result']
        counts[result['verdict']] += 1
        if result['verdict'] == 'UNKNOWN':
            continue
        require(result['verdict'] == 'UNSAT_CERTIFIED', 'unexpected product report')
        rows, rhs, nvars, prod = problem(item['table'], item['multiplier'])
        require(len(prod[3]) == item['states'] and len(prod[1]) == item['edges'],
                'complete product structure')
        dual = {int(i): F(y) for i, y in result['farkas'].items()}
        residual, constant = [F() for _ in range(nvars)], F()
        require(all(y >= 0 for y in dual.values()), 'dual nonnegativity')
        for i, y in dual.items():
            constant += y*rhs[i]
            for j, a in rows[i].items():
                residual[j] += y*a
        require(not any(residual) and constant < 0, 'exact Farkas contradiction')
    return counts


def digits(n):
    out = []
    while n:
        out.append(n % 6)
        n //= 6
    return out


def feature(n, fam):
    out, y = [0]*12, 1
    for d in digits(n):
        out = [fam['a'][d]*v for v in out]
        out[d] += y
        out[6+d] += 1
        y *= fam['e'][d]
    return out


def target(n):
    return (3*n+1)//2 if n & 1 else n//2


def replay_sample_models():
    data = json.loads((HERE/'assets/matrix_basis.json').read_text())
    samples, separators, models = 0, 0, 0
    for result in data['rounds']:
        if result['verdict'] == 'UNKNOWN':
            require(len(result['samples']) == 97, 'unresolved query scope')
            continue
        require(result['verdict'] == 'SAMPLE_SAT_EXACT', 'unexpected sample report')
        weights = [F(item['weight']) for item in result['support']]
        require(all(w >= 0 for w in weights), 'nonnegative output weights')
        denominator = lcm(*(w.denominator for w in weights))
        grouped = {}
        for item, w in zip(result['support'], weights):
            grouped.setdefault(item['family'], []).append((item['feature'], int(w*denominator)))
        def h(n):
            value = 0
            for family, uses in grouped.items():
                coeff = feature(n, data['families'][family])
                value += sum(coeff[j]*w for j, w in uses)
            return value
        for n in result['samples']:
            require(n > 1 and n % 3 and h(n)-h(target(n)) >= denominator*(n & 1),
                    'sampled unit payment')
            samples += 1
        for witness in result['separators']:
            n, m = witness['source'], witness['target']
            diff = F(h(n)-h(m), denominator)
            require(n > 1 and n % 3 and m == target(n), 'literal separator')
            require(diff == F(witness['difference']) and diff < (n & 1),
                    'exact separator cost')
            separators += 1
        models += 1
    return models, samples, separators


def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('89 exact complete-product duals; 16 cases remain unresolved by the solver',
             replay_duals() == Counter(UNSAT_CERTIFIED=89, UNKNOWN=16))
    cc.check('three matrix sample fits, 219 literal obligations and 36 counterexamples',
             replay_sample_models() == (3, 219, 36))
    cc.check('36 clipped one-centre and 24 two-centre literal reset counterexamples',
             replay_counter_resets() == (36, 24))
    return cc.finish()


if __name__ == '__main__':
    raise SystemExit(main())
