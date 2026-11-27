"""Exact evidence for L9103--L9106 and the row-operation research sketch.

From the repository root:
  uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/main.py
Default and --quick both check the full retained finite domains. Expected
runtime is about twenty seconds, single-threaded, using Python integers and
Fractions. No external algebra package, private paths or cached verdicts are
required. Frozen source lists are checked as actual primitive cyclic inputs;
the recipes and closure sets are regenerated. Outputs are disposable.
The analytic proofs and the unproved ordinary cyclic-source supplier are not
certified by this finite replay. Every obligation survives python -O.
"""
import json
import sys
from pathlib import Path
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from arithmetic import CHECK, HERE, ROOT, cycle_at, require, step
import examples
import constructions
from trades import trades


def main():
    evidence_parser(__doc__).parse_args()
    ROOT.mkdir(exist_ok=True)
    sources = json.loads((HERE / 'assets' / 'cyclic_sources.json').read_text())
    for row in sources:
        c, q, d = row['states'], row['q'], row['d']
        require(c and len(set(c)) == len(c) and min(c) == c[0], 'primitive source list')
        require(all(n > 0 and n % 2 for n in c), 'positive odd source states')
        require(all(step(n, q, d)[0] == c[(i+1) % len(c)] for i, n in enumerate(c)),
                ('source endpoint matching', q, d, c[0]))
        require(cycle_at(c[0], q, d) == c, 'exact frozen cyclic source')
    jobs = [
        ('elementary', examples.elementary),
        ('ordinary_paths', examples.ordinary_paths),
        ('closed_group_witness', examples.closed_witness),
        ('product_arrival_support_failures', examples.star_targets),
        ('partial_factor_witness', examples.partial_factor_witness),
        ('larger_supported_control', examples.larger_supported_control),
        ('degree_one', constructions.degree_checks),
        ('quotient_endpoint_constructor', constructions.native_constructor),
        ('mixed_constructor', constructions.mixed_constructor),
        ('residue_characters', constructions.residue_characters),
        ('binary_closures', constructions.finite_closure_checks),
        ('product_controls', constructions.product_controls),
        ('negative_controls', constructions.negative_product_controls),
        ('cubic_and_phase_controls', constructions.cubic_trade_and_private_primes),
    ]
    result = {}
    for name, operation in jobs:
        print('Checking', name, flush=True)
        result[name] = operation()
    inventory = []
    for q, d, start in [(3,1,1), (3,-1,5), (3,-1,17), (5,1,13), (5,1,17),
                         (3,47,65), (3,5,347), (3,137,41), (3,313,47)]:
        c = cycle_at(start, q, d)
        r = trades(c, q, d, True)
        require(r['count'] == 0, ('three-over-two inventory', q, d, start))
        inventory.append(dict(q=q, d=d, start=start, **r))
    for start in (2375, 2639):
        c = [start]
        while c[-1] not in (1, 5):
            c.append(step(c[-1], 3, 1)[0])
        r = trades(c[:-1], 3, 1, False)
        require(r['count'] == 0, ('ordinary path three-over-two inventory', start))
        inventory.append(dict(q=3, d=1, start=start, **r))
    result['three_over_two'] = inventory
    (ROOT / 'witnesses.json').write_text(json.dumps(result, indent=2)+'\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
