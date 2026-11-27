"""Replay L8648 using exact integer and rational arithmetic.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L8648_common_tail_forcing/evidence/main.py

The default checks the declared 64 tails, both named counterexamples, the
rational cone fixture and seven native controls. --quick retains only the
two named tails. Normally under a minute; no external data or programs.
Finite replay is author evidence, not a proof of the all-tail quantifier.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from core import controls, examine, parse, primitive, require, rho, word


def common_tails(quick):
    alpha = list(map(int, '2222222211221'))
    beta = list(map(int, '1221122222222'))
    require((len(alpha), sum(alpha), len(beta), sum(beta)) == (13, 23, 13, 23), 'prefix counts')
    u0, v0 = 2**23, 3**13
    D0 = rho(alpha) - rho(beta)
    C = F(rho(alpha[:12]) - rho(beta[:12]), 2**sum(beta[:12]))
    H = F(3**12 * D0, 2**sum(beta[:12]))
    require((D0, C, H) == (22920926, F(3470629, 1048576), F(6090559917183, 1048576)), 'exact constants')
    require(F(0) < C - H / (2 * v0) < C < 5, 'all positive-conductor prefix bound')
    paid_cap = C - H / (F(16, 9) * u0 + v0) + F(2 * 3**12, u0) + F(4 * rho(beta[:12]), u0)
    require(paid_cap == F(385802291892751, 89019090206720) and paid_cap < 5, 'uniform paid cap')
    out = []
    for r in ([13, 35] if quick else range(1, 65)):
        for z in range(1, 3 * r + 3):
            tail = word([0] * z + [2] * (3 * r))
            mu = F(2**sum(tail), 3**len(tail))
            if not F(1) <= mu < F(16, 9):
                continue
            whole = alpha + tail + beta + tail
            require(primitive(whole), 'primitive exponent word')
            labels = parse(whole)
            rows = [row for row in examine(labels) if row['start'] == 0 and row['source_index'] == 12]
            require(len(rows) == 1, 'unique specified excursion')
            row = rows[0]
            require(row['debts'] == [0, 1, 1, 1, 2, 3, 3, 3, 3, 2, 1, 1, 1, 0], 'fixed debt path')
            require(row['tests']['rows']['precision'] == 13, 'excursion row precision')
            require(row['tests']['divisions']['precision'] == 23, 'excursion division precision')
            contribution = F(4 * 3**12 * rho(tail), 2**(row['A'] // 2))
            paid = F(row['sharp_B']) - contribution
            M = F(row['M'])
            require(M == C - H / (u0 * mu + v0), 'fixed-prefix carry formula')
            margin = F(2 * 3**12, u0) / mu + F(4 * rho(beta[:12]), u0)
            require(paid - M == margin, 'actual omitted-forcing identity')
            require(M < paid < paid_cap, 'paid bound below five')
            require(int(row['tests']['rows']['residue']) > paid, 'paid residue comparison')
            out.append(dict(r=r, zeros=z, mu=str(mu), paid_bound=str(paid), omitted_forcing=str(contribution), **row))
    require(len(out) == (2 if quick else 64), 'declared finite tail count')
    for r, z, K, A, floor in [(13, 16, 402, 642, 13110), (35, 43, 1038, 1650, 74071041241)]:
        row = next(record for record in out if record['r'] == r)
        require((row['zeros'], row['K'], row['A']) == (z, K, A), 'witness original counts')
        require(row['crossing'] == 5 and row['seed_debt'] == 3, 'witness crossing cut')
        require(F(1) < F(row['seed_carry']) < F(2), 'nonintegral seed meets real guards')
        require(F(2) < F(row['M']) < F(3), 'witness final carry')
        require(floor < F(row['sharp_B']) < floor + 1, 'witness upper-bound interval')
        require(row['tests']['rows']['residue'] == '5461', 'witness row residue')
        require(row['tests']['divisions']['residue'] == '5592405', 'witness division residue')
        require(not row['tests']['rows']['sharp'], 'row-precision comparison refuted')
        require(row['tests']['whole_lap']['sharp'], 'whole-lap comparison passes witness only')
        if r == 35:
            require(not row['tests']['divisions']['sharp'], 'division-precision repair refuted')
    return out


def rational_cone():
    labels = [0] * 7 + [2] * 3
    require(primitive(word(labels)), 'primitive rational cone fixture')
    rows = [row for row in examine(labels) if row['crossing'] == 11]
    require(len(rows) == 1, 'specified cone excursion')
    row = rows[0]
    require((row['K'], row['A'], row['seed_debt'], row['source_index']) == (26, 46, 3, 18), 'cone fixture cuts')
    require(F(row['seed_carry']) == F(1603629, 1426133), 'cone fixture seed')
    require(F(row['max_ratio']) == F(5807253, 5704532) > 1, 'rational cone refutation')
    require(F(row['M']) == F(3890513, 1426133), 'cone fixture final carry')
    require(F(row['sharp_B']) == F(24548394604375, 5981635346432) < 5, 'cone fixture forcing bound')
    require(row['tests']['rows']['residue'] == '5773', 'cone fixture residue')
    return row


def main():
    args = evidence_parser(__doc__, quick=True).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    if args.quick:
        print('REDUCED: two named tails only; the complete 64-tail replay is omitted.')
    try:
        tails = common_tails(args.quick)
        checker.check('complete declared common-tail witnesses and exact formulas', True)
        cone = rational_cone()
        checker.check('rational cone counterexample with real seed guards', True)
        count = controls()
        checker.check('seven native signed and multiplier controls', count == 7)
        output = HERE / 'output'
        output.mkdir(exist_ok=True)
        (output / 'replay.json').write_text(json.dumps(dict(tails=tails, rational_cone=cone, controls=count), indent=2) + '\n')
        print(f'Checked {len(tails)} common tails; no arbitrary-source bound claimed.')
    except Exception as error:
        checker.check('exact replay', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
