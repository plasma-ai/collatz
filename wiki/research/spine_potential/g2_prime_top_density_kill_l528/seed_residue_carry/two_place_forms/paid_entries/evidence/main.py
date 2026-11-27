"""Exact finite evidence for GE entry factorization and paid prefix repairs.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/evidence/main.py

Checks the domains in _index.md with integer and Fraction arithmetic. Requires
only the repository Python package and standard library. Full run is ordinarily
under one minute and under 4 GiB, sequential and single threaded. No infinite
coverage claim follows from the finite searches. The real-power inequalities
are proved in the claim text; the code checks their exact algebraic ingredients.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def records(text):
    decoder = json.JSONDecoder()
    out = []
    while text.strip():
        text = text.lstrip()
        obj, end = decoder.raw_decode(text)
        out.append(obj)
        text = text[end:]
    return out


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    values = {}
    names = ('carry_graphs', 'comparisons', 'lookahead', 'direct_maxima',
             'same_count', 'finite_maxima', 'entry_states', 'entry_prefixes',
             'late_entries', 'proof_checks', 'mixed_stacks')
    for name in names:
        command = [sys.executable]
        if sys.flags.optimize:
            command.append('-O')
        command.append(str(here / 'util' / (name+'.py')))
        if name == 'proof_checks':
            # This input is generated afresh earlier in this invocation. Cached
            # output is never an acceptance premise or a standalone certificate.
            if 'finite_maxima' not in values:
                check.check('fresh finite maxima available', False)
                continue
            command.append(str(output / 'finite_maxima.json'))
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        check.check(name+' completed', result.returncode == 0, result.stderr[-1500:])
        if result.returncode:
            continue
        try:
            data = records(result.stdout)
            check.check(name+' produced exact data', bool(data))
            if not data:
                continue
            values[name] = data
            (output / (name+'.json')).write_text(result.stdout)
            for record in data:
                if isinstance(record, dict) and 'failures' in record:
                    check.check(name+' internal obligations', not record['failures'],
                                str(record['failures']))
        except (ValueError, TypeError) as error:
            check.check(name+' parse', False, str(error))
    try:
        carry = values['carry_graphs'][0]
        check.check('unchanged complete histories',
                    [r['K'] for r in carry['inverse']['retained']] == [12,24,36]
                    and [r['first_one'] for r in carry['inverse']['retained']]
                    == [530,1189,1544])
        check.check('offset finite cores', carry['offset']['graph_count'] == 124
                    and len(carry['offset']['nonempty']) == 8
                    and not carry['offset']['branching']
                    and all(r['core'] == r['fixed'] for r in carry['offset']['nonempty']))
        direct = values['direct_maxima'][0]
        target = next(row for row in direct if row['m'] == 343)
        check.check('full entry maximum', target['origin']['Q'] == '27/16'
                    and target['origin']['source'] == 7335)
        check.check('full later maximum', target['later']['Q'] == '4782969/1048576'
                    and target['later']['source'] == 5151)
        check.check('whole-price increase', target['excess'] == '729/512')
        same = values['same_count'][:-1]
        check.check('same-count domain', [r['J'] for r in same] == list(range(1, 9))
                    and sum(r['words'] for r in same) == 510
                    and sum(r['nodes'] for r in same) == 655497)
        check.check('no cheaper same-count word', all(not r['hits'] for r in same))
        full = values['finite_maxima'][0]
        check.check('finite maximum coverage', full['N'] == 2100000
                    and full['states'] == 3338842 and full['tested'] == 480)
        check.check('strict finite witnesses', len(full['strict_increases']) == 29)
        check.check('preceding-block domain', full['past_tested'] == 4
                    and [r['m'] for r in full['two_block_tests']] == [5138,18391,24466,30167]
                    and all(not r['strict'] for r in full['two_block_tests']))
        state = values['entry_states'][0]
        check.check('bounded entry domain', state['scale_cap'] == 10
                    and state['greedy_cap'] == 48
                    and [r['K'] for r in state['cases']] == [12,24,36])
        check.check('greedy finite result', all(c['improving_state_count'] == 0
                    for r in state['cases'] for c in r['checkpoints']))
        pref = values['entry_prefixes'][:-1]
        check.check('non-greedy search caps', values['entry_prefixes'][-1]['depth'] == 24
                    and values['entry_prefixes'][-1]['scale_cap'] == 10)
        check.check('non-greedy prefix domain', [r['K'] for r in pref] == [12,24,36]
                    and [r['states'] for r in pref] == [143,145,145]
                    and [r['nodes'] for r in pref] == [1604,1145,2543])
        check.check('bounded prefix result', all(not r['wins'] for r in pref))
        late = values['late_entries'][0]
        check.check('late anchor domain', len(late['tests']) == 12
                    and sum(r['nodes'] for r in late['tests']) == 7861)
        check.check('late anchor result', all(not r['wins'] for r in late['tests']))
        check.check('long known witnesses retained', any(r['known_entry_exceeds_search_cap']
                    for r in late['tests']))
        proof = values['proof_checks'][0]
        check.check('all strict witnesses factored', proof['checks'] == 1312
                    and len(proof['strict_maximum_factorizations']) == 29)
        check.check('outside-GE crossing witness', proof['outside_GE_crossing']
                    == dict(reverse_step=22, previous_s=0, previous_d=376, b=1, new_s=-1))
        mixed = values['mixed_stacks'][0]
        check.check('finite bank domain', mixed['heads'] == 75
                    and mixed['checks'] == 8896 and mixed['nonzero_powers'] == 2662
                    and mixed['native_five_cases'] == 1298 and mixed['stack_slots'] == 3
                    and mixed['words'] == ['1','10','11101','11111010111100','1110110','1101110'])
        comp = values['comparisons'][0]
        check.check('mixed family domain', len(comp['family_examples']) == 40)
        check.check('offset and rational graph domains', comp['offset_checks'] == 530
                    and comp['rational_graph_count'] == 489
                    and len(comp['rational_nonempty']) == 6)
        lookahead = values['lookahead'][0]
        check.check('lookahead scale domain', [r['k'] for r in lookahead]
                    == [1,23,46,82,105,128,256,512,1024])
        check.check('lookahead resolutions', [r['resolved_at'] for r in lookahead]
                    == [2,3,3,3,3,3,3,3,3])
    except (KeyError, IndexError, StopIteration, TypeError) as error:
        check.check('all required output domains present', False, str(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
