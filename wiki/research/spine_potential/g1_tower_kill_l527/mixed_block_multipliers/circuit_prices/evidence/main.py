"""Recompute complete quartic prices, growing corrections and short chains.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/main.py

Python integers, Fraction and SymPy perform every acceptance calculation.
The only retained input is the dyadic trial in assets/full_lattice_witness.json;
its original products and entire dual gradient are recomputed. All other
tables and correction coefficients are generated anew. Default and --quick
have the same coverage. Allow several minutes and up to 4 GiB. The infinite
reductions and analytic estimates are the written proofs of L11118-L11120;
this finite check proves no cofinal H1 estimate. Output is disposable.
"""

from fractions import Fraction as Q
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import circuit_price as C
from util import circuit_repair as CR
from util import growing_rank, head_clock, lattice_replay
from util import log_price_certificate, quadratic_repair, scope_replay, toll_chains


def main():
    evidence_parser(__doc__).parse_args()
    out = Path(__file__).resolve().parent / 'output'
    out.mkdir(exist_ok=True)
    check = Checker(quiet=True)
    old, _ = C.solve(76, C.A)
    new, _ = C.solve(84, C.A)
    check.check('quartic complete Gram optima',
                Q(old['energy']) == 60 and Q(new['energy']) == Q(16764929, 262016))
    check.check('quartic product endpoint and separate norms',
                new['terminal_time'] == 106
                and Q(new['multiplier_norm']) == Q(34334578689, 17163096064)
                and Q(new['product_norm']) == Q(1063835330527, 17163096064))
    projected = CR.project_weight(84, CR.EDGES)
    expected = {(0, 0, 0): Q(64)}
    for k in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0)]:
        expected[k] = expected[tuple(-x for x in k)] = Q(1)
    check.check('entire three-generator weight', projected == expected)
    moments = [C.colored_moment(84, k) for k in range(1, 5)]
    check.check('full actual and marked moments',
                [(r['actual'], r['free']) for r in moments]
                == [(84, 84), (30908, 30908), (22385922, 22385922),
                    (22876722476, 22874939756)])
    residual = [C.colored_moment(84, k, True) for k in range(1, 5)]
    check.check('full residual moments',
                [(r['actual'], r['free']) for r in residual]
                == [(62, 62), (8362, 8362), (1704302, 1704302),
                    (460756106, 460750922)])
    lam = Q(1, 10**10)
    credit_lower = -Q(1782720, 4)*lam**4-Q(84**2*22874939756, 5)*lam**5
    credit_upper = -Q(1782720, 4)*lam**4+Q(84**2*22876722476, 5)*lam**5
    check.check('signed credit with positive complete cost',
                credit_lower < credit_upper < 0 and 8*lam-15454*lam**2 > 0)
    (out / 'quartic.json').write_text(json.dumps(dict(
        old=old, new=new, moments=moments, residual=residual,
        signed_lower=str(credit_lower), signed_upper=str(credit_upper),
        complete_increment_lower=str(8*lam-15454*lam**2)), indent=2)+'\n')
    print('Checking complete lattice and logarithmic factorization', flush=True)
    log_price_certificate.main()
    lattice_replay.main()
    head_clock.main()
    toll_chains.main()
    print('Constructing complete growing covariance corrections', flush=True)
    growing_rank.main()
    quadratic_repair.main()
    # These rows were generated above in this invocation, never accepted from
    # a previous successful run. The verifier supplements literal convolutions.
    scope_replay.main()
    factorization = json.loads((out / 'log_price_certificate.json').read_text())
    check.check('uniform old-root bound', factorization['old_conditional_root_upper'] == 345)
    chains = json.loads((out / 'toll_chains.json').read_text())['searches']
    check.check('exhaustive short-lag word domains',
                [(r['time_length_bound'], r['words']) for r in chains]
                == [(6, 5), (10, 36), (14, 286), (17, 1820)])
    rational = chains[2]['native_trials']
    check.check('all three rational candidates are nonintegral realizers',
                len(rational) == 3
                and {r['z'] for r in rational}
                == {'18179/4113', '18179/1041', '38637/607'}
                and all(r['rational_three_chain'] and not r['positive_odd_integer'] for r in rational))
    linear = json.loads((out / 'growing_rank.json').read_text())
    check.check('exact prefix-adapted linear prices',
                [Q(r['energy']) for r in linear['nested_returns']]
                == [Q(6563842, 141607), Q(527194251242, 10659438475),
                    Q(21422715495351010, 396702907077989)])
    nonlinear = json.loads((out / 'quadratic_repair.json').read_text())
    check.check('exact higher mixed prices',
                [Q(r['energy']) for r in nonlinear['rows']]
                == [Q(70180169976060, 1524363546299),
                    Q(90137758459026621026172, 1834923450091323750191),
                    Q(12288817794890298549587058059120441, 229134929220887922014371496577134)])
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
