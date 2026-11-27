"""Exact evidence for the unit-carry and periodic-height window tests.

From the repository root:
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/main.py

Default: exact core cutoff, all 1023 small nonterminal starts, 28 named starts,
four controls, constants, transfer controls, rational repair examples, and the
complete compact 797-letter witness. Every horizon uses integers or Fraction;
no floating comparison decides a claim. Expect several minutes and under 2 GiB.
--quick reduces the core and small-start census, never the hard witness. These
finite checks do not prove the universal integer P16 predicate or Collatz.
"""
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util import obligations


def run(group=None):
    parser = evidence_parser(__doc__)
    if group is None:
        parser.add_argument('--select', choices=['all', 'L5011', 'L5012', 'L5013', 'L5014'], default='all')
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    chosen = group if group is not None else args.select
    checks = Checker()
    data = {}
    tasks = []
    if chosen in ('all', 'L5011', 'L5012'):
        tasks += [('exact_constants', obligations.constants),
                  ('integer_and_cycle_controls', lambda: obligations.integer_tests(args.quick)),
                  ('word_transfer_controls', obligations.transfer_controls)]
    if chosen in ('all', 'L5013'):
        tasks += [('period_repair_examples', lambda: obligations.repair_examples(HERE/'assets')),
                  ('compact_height_counterexample', lambda: obligations.compact_witness(HERE/'assets'))]
    if chosen in ('all', 'L5014'):
        tasks += [('finite_rank_cutoff', lambda: obligations.finite_core(args.quick))]
    for name, task in tasks:
        try:
            data[name] = task()
            checks.check(name, True)
        except Exception as exc:
            checks.check(name, False, type(exc).__name__+': '+str(exc))
            break
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir/(chosen+'.json')).write_text(json.dumps(data, indent=2)+'\n')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(run())
