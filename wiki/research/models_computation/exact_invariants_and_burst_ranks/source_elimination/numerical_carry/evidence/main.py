"""Exact author evidence for inverse minima and numerical carry exclusions.

Run from the repository environment:
    uv run --no-sync python path/to/evidence/main.py [--group GROUP]
GROUP is bank, anchors, minimum, normal, terminal, middle, or all (the default full check).

The minimum group recomputes the shadow table, literal recurrence comparisons,
originally priced minima through16 E letters, and the later comparison anchor.
The normal group checks the complete one/two-E-block family of total E count
at most64, plus ordinary literal comparisons and signed/quinary controls.
The terminal group recomputes all six fixed Hensel closures and the r=4 moving
reserve/logarithm certificate, plus the ordinary/control comparisons.

Arithmetic is exact integers and fractions. Dependencies are the repository's
installed tools package and Python standard library. Expected full runtime is
under six minutes on a comparable host. Disposable JSON is written only to
output/ beside this file. No output file is read as a premise. The finite
reductions and their mathematical scope remain author-recorded, not a proof of
universal acquisition or an independent review. Every failed obligation exits
nonzero, including under python -O. No reduced quick mode is provided.
"""
import sys

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util.common import CHECKER, require, write_result


def minimum_group():
    from util import check_minimum, compressed_minimum, next_anchor

    literal = check_minimum.run()
    require(literal['comparisons'] == 2592, 'all literal minimum comparisons ran')
    require(literal['shadow_H'] == [0,1,1,1,2,2,3,4,5,6,9,9,12,13,13,14],
            'the entire recomputed shadow table has its stated values')
    solver = compressed_minimum.Solver(7429 + 2**2048)
    target = []
    for d in (3,4,6,8,10,12,14,16):
        row = solver.run(d)
        require(tuple(row['minimum_shifted_affine']) == (512,-400,729),
                f'exact unchanged-original minimum at E budget {d}')
        require(not row['paid'] and row['equals_original'],
                f'no originally smaller predecessor at E budget {d}')
        if d == 3:
            require(row['total_E'] == 3, 'the native attaining witness uses exactly3 E letters')
        target.append(row)
    base_solver = compressed_minimum.Solver(7429)
    base = []
    for d in (4,8):
        row = base_solver.run(d)
        require(tuple(row['minimum_shifted_affine']) == (4096,-6116,6561),
                f'exact distinct-base minimum at E budget {d}')
        require(row['paid'], 'the distinct base has an originally affordable donor')
        base.append(row)
    later = next_anchor.run()
    require([r['d'] for r in later['rows']] == [4,8,12,16],
            'all stated later-anchor budgets ran')
    require(all(not r['paid'] for r in later['rows']),
            'later-anchor minima do not pay the unchanged original')
    result = {'original': 't=7429+2^2048, N=527+243*2^3940*t',
              'original_rows': target, 'distinct_base_t': 7429, 'base_rows': base,
              'later_anchor': later, 'literal': literal,
              'scope': 'complete stated E budgets using the proved shadow cutoff; no universal acquisition'}
    write_result('minimum', result)
    return result


def literal_group():
    from util import check_terminal

    result = check_terminal.run()
    require((result['terminal_panels'], result['terminal_paid_pairs']) == (6320,242),
            'complete literal terminal comparison domain and positive cases')
    require((result['normal_form_panels'], result['normal_form_paid_words']) == (1008,9),
            'complete literal two-block comparison domain and positive cases')
    expected = [
        {'a':3,'c':-1,'orbit':[5,7,10]},
        {'a':3,'c':-1,'orbit':[17,25,37,55,82,41,61,91,136,68,34]},
        {'a':5,'c':1,'orbit':[13,33,83,208,104,52,26]},
        {'a':5,'c':1,'orbit':[17,43,108,54,27,68,34]},
    ]
    require(result['controls'] == expected, 'all four stated native control cycles replay')
    return result


def normal_group():
    from util import full_normal_form

    result = full_normal_form.run(64)
    require(result['E_budget'] == 64 and result['candidates'] == 1447,
            'complete total-E-budget normal-form coverage')
    require(not result['single_block_payers'] and not result['two_block_payers'],
            'no payer within the stated complete normal-form budget')
    require(result['best']['q_plus_one'] == {'A':'512/729','B':'-400/729'},
            'best normal-form candidate is exactly the unchanged original')
    return result


def terminal_group():
    from util import hensel_terminal, moving_log, moving_reserve

    fixed = hensel_terminal.run()
    require([(r['A'],r['B'],r['D']) for r in fixed['rows']] ==
            [(4,-5,3),(8,-13,9),(4,-3,1),(8,-7,3),(16,-17,9),(16,-17,3)],
            'the six complete terminal states use their actual affine formulas')
    require(all(r['complete'] and not r['payers'] for r in fixed['rows']),
            'all six fixed states exclude every terminal block length')
    reserve = moving_reserve.run()
    require(reserve['closed']['d'] == 3786 and reserve['remaining_d'] == [0,3785],
            'the moving-reserve cutoff is recomputed at its stated precision')
    # Fresh mathematical output is passed directly: no JSON cache is a premise.
    moving = moving_log.run(reserve['closed']['d'])
    require(moving['P'] == 3794 and moving['small_log_checks'] == 1224,
            'stated finite-log precision and small-check domain')
    require(moving['d_range'] == [1,3785] and len(moving['least_exponents']) == 3785,
            'every remaining moving reserve was processed')
    require(moving['complete'] and not moving['not_closed_at_P'],
            'all moving terminal exponents reach the all-length closing bound')
    require(not moving['price_tests'] and not moving['payers'],
            'no lower-precision terminal exponent meets the necessary price interval')
    require(len(moving['direct_guard_replays']) == 42,
            'all selected direct high-precision guard replays ran')
    result = {'fixed_states': len(fixed['rows']), 'moving_cutoff': reserve['closed']['d'],
              'moving_precision': moving['P'], 'moving_reserves': len(moving['least_exponents']),
              'scope': 'all genuine two-E-block words with first E length1 through4; arbitrary second E length and odd counts; u=0 degeneracies are excluded from this scope'}
    write_result('terminal', result)
    return result


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--group', choices=('bank','anchors','minimum','normal','terminal','middle','all'), default='all',
                        help='checked clause group; default all is the full evidence')
    args = parser.parse_args()
    checker = Checker()
    print(f'Exact evidence group: {args.group}', flush=True)
    try:
        if args.group in ('bank','all'):
            from util import bank_evidence
            from util.common import OUT
            bank_evidence.run(checker, OUT)
        if args.group in ('anchors','all'):
            from util import anchor_evidence
            from util.common import OUT
            anchor_evidence.run(checker, OUT)
        if args.group in ('minimum','all'):
            minimum_group()
            checker.check('minimum, attaining words, shadow table, and later anchor', True)
        if args.group in ('normal','terminal','all'):
            literal_group()
            checker.check('ordinary literal reductions and all control cycles', True)
        if args.group in ('normal','all'):
            normal_group()
            checker.check('complete total E budget64 normal form', True)
        if args.group in ('terminal','all'):
            terminal_group()
            checker.check('all-length terminal closures through first E length4', True)
        if args.group in ('middle','all'):
            from util import middle_blocks
            require(middle_blocks.literal()==1275,'every literal three-block composition ran')
            rows=middle_blocks.run(8,4,2,3810)
            require(len(rows)==64 and all(row['complete'] for row in rows),
                    'all fixed middle states have complete terminal decisions')
            require(not any(row['payers'] for row in rows),'no listed fixed middle state pays')
            require(sum(len(row.get('price_tests',[])) for row in rows)==15,
                    'all fifteen remaining price tests ran')
            checker.check('64 fixed middle states with complete terminal continuation', True)
    except Exception as error:
        checker.check('requested evidence completed', False,
                      f'{type(error).__name__}: {error}')
    if args.group not in ('bank','anchors'):
        checker.check('all executed arithmetic obligations passed', CHECKER.passed)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
