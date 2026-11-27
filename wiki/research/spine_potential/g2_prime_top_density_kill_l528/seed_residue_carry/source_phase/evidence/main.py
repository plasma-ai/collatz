"""Exact author evidence for L4721--L4725 and source-phase constructions.

Run from the repository root. All declared domains are checked afresh;
assets hold literal positive sources, never cached success output.
"""
import json
from pathlib import Path
from tools import evidence_parser
from util import potential_windows, companions, quinary_windows
from util import occurrence, dynamics, phase_cover, all_tails, controls
from util.checks import checker, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    out = {}
    try:
        out['crt'] = potential_windows.crt_test()
        require(out['crt']['root_counts'] == [45], 'root-only CRT counts')
        require(out['crt']['ballot_safe_counts'] == [0, 45], 'dependent spine counts')
        out['broad'] = potential_windows.transition_test(16)
        out['guarded'] = potential_windows.transition_test(64)
        require((out['broad']['pieces'], out['broad']['nonzero_pieces']) == (408, 336), 'broad rounding failure')
        require(out['guarded']['pieces'] == 72, 'complete guarded intersections')
        out['windows'] = potential_windows.window_fixtures()
        require((out['windows']['prefix_rows'], out['windows']['distinct_sources'], out['windows']['checked_positions']) == (23, 21, 255), 'literal window fixtures')
        out['signed'] = potential_windows.signed_zero()
        out['trim'] = companions.trim_test()
        require(out['trim']['checked'] == {'1': 2048, '-1': 2048}, 'whole-run trim cases')
        out['companion_controls'] = companions.controls()
        out['companion_fixtures'] = companions.fixtures()
        out['compact_failure'] = companions.normalized_carry_test()
        require(out['compact_failure']['positive_source'] == 49078882907, 'positive compact-carry counterexample')
        out['quinary'] = {'pieces': quinary_windows.transition_test(), 'prefixes': quinary_windows.prefix_test()}
        require(out['quinary'] == {'pieces': 18, 'prefixes': (510, 3586)}, 'quinary shadow controls')
        print('potential, shadow and companion checks complete', flush=True)
        out['occurrence'] = occurrence.first_test()
        require(all(r['complete'] for x in out['occurrence'] for r in x['targets']), 'all occurrence graphs closed')
        out['dynamics'] = []
        expected_sizes = [4, 6, 12, 28, 73, 163, 381, 905, 2091, 4721, 10634, 23225, 50112, 107203, 227049]
        for cap, size in zip(range(3, 18), expected_sizes):
            row = dynamics.test(cap) if cap <= 14 else dynamics.larger_test(cap)
            require(row['bank_size'] == size and not row['branching_components'], f'complete nonbranching carry graph cap {cap}')
            out['dynamics'].append(row)
        require(out['dynamics'][-1]['cycles'] == 8 and out['dynamics'][-1]['max_component_size'] == 12, 'cap seventeen cycles')
        out['cover'] = phase_cover.run()
        require((out['cover']['raw_tail_words'], out['cover']['distinct_target_sets'], out['cover']['static_cover'], out['cover']['occurrence_cover']) == (107093, 168, 268710, 268712), 'complete adaptive phase cover')
        require([r['residue'] for r in out['cover']['new_classes']] == [166074, 494073], 'two additional classes')
        out['replays'] = controls.new_cover_replays(out['cover']['new_classes'])
        out['tails'] = all_tails.run()
        expected = {1: set(), 3: set(), 27: {(1,7),(2,13),(3,17),(3,35),(4,47)}, 39: {(2,5),(2,11),(2,19),(3,7),(3,13),(5,119)}, 1275: {(1,1),(1,5),(3,5)}}
        for row in out['tails']:
            require({tuple(r['state']) for r in row['targets']} == expected[row['n']], 'complete all-length target set')
            if row['n'] != 1275:
                require(row['uncapped']['complete'] and not row['uncapped']['root_reached'], 'closed all-cap negative')
            else:
                require(row['uncapped']['root_reached'] and row['uncapped']['word'] == '22', 'positive all-tail control')
            if row['n'] in (27, 39):
                require((row['uncapped']['states'], len(row['uncapped']['graph']), len(row['uncapped']['symbolic_rays'])) == (31,29,2), 'finite closure plus symbolic family')
        out['controls'] = controls.rays_and_controls()
        out['clock'] = controls.bounded_clock_h2_countermodel()
        print('carry occurrence, all-tail and phase controls complete', flush=True)
    except (ArithmeticError, ValueError, RuntimeError) as error:
        checker.check('all declared obligations complete', False, str(error))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(out, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
