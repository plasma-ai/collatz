"""Exact replay of finite event controls and complete transport residue paths.

This verifies L2378 and L2379 at author standing. No bounded grammar or
finite trajectory is substituted for a complete forcing-one source.
"""
import json
from pathlib import Path
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    import local_paths
    import residue_switches
    import terminal_repair
    import expanded_endpoint_repair
    output = here / 'output'
    output.mkdir(parents=True, exist_ok=True)
    check = Checker()
    local = local_paths.run()
    check.check('five ordinary adjacent-high paths, with actual denominators',
                [x['H'] for x in local['adjacent']] == [3,5,8,21,40])
    seed = local['seed']
    check.check('seed-reachable ordinary grids retain both denominators and fail sum closure',
                (seed['d'], seed['delta'], seed['inter_high_weight'], seed['sum_fixed_point'])
                == (127,43,37,'129/127'))
    check.check('native controls and qualified normal-form checks',
                len(local['controls']) == 7 and local['normal_forms']['mixed_columns'] == 22)
    switches = residue_switches.run()
    check.check('complete finite residue support and original-rank descents',
                switches['ordinary_count'] == 2396745
                and switches['tested_decreases'] == 63
                and switches['best']['mask'] == 183
                and switches['best']['max_floor'] == 95999)
    check.check('full unit unsigned residue obstruction, not only the signed test',
                switches['unit_unsigned_count'] == switches['unit_ordinary_count'] == 0
                and switches['unit_unsigned_zero_count'] == 1)
    terminal = terminal_repair.run(switches)
    check.check('first complete closing-tail repair fails its exact arithmetic condition',
                terminal['bases'] == 1 and terminal['tails'] == 723
                and not terminal['interior_integer_candidates']
                and terminal['unit_unsigned_count'] == 0)
    expanded = expanded_endpoint_repair.run(switches)
    check.check('enlarged endpoint repair independently excludes the complete endpoint product',
                expanded['base_count'] == 4025 and expanded['tail_count'] == 723
                and expanded['global_integer_interval'] == [37946,47128]
                and expanded['indexed_candidates'] == expanded['direct_candidates'] == 0)
    (output / 'local_checks.json').write_text(json.dumps(local, indent=2)+'\n')
    print('Finite ordinary grids are not closed sources. Changed-forcing descents and '
          'bounded word grammars do not exclude E_min. The general source supplier remains open.')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
