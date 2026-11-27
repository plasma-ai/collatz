# evidence: full
"""Replay L4632-L4639 and the accompanying finite controls.

Exact integers and Fractions; only optional size displays use floats.
Inputs: assets/words.json and the retained L4620 periodic word asset.
Full ranges: 2046 height-cutoff tests, six complete original paired
histories, local resets and all binary output words through length 18,
72 canonical windows, 257 canonical resets, two paid bridge witnesses,
seven replenishment and eight cofactor exponent certificates.
No infinite ordinary realization or L528 supplier is certified.
Run from the repository root with uv run --no-sync python at this path.
"""
from contextlib import redirect_stdout
import json
from tools import evidence_parser
from util import envelopes, residual_resets, structural_tests, clearing, returns
from util.arithmetic import CHECKER, OUT, ASSETS, need

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/'replay.txt').open('w') as log, redirect_stdout(log):
        envelopes.family()
        envelopes.fixtures()
        local = residual_resets.local_resets()
        exits = residual_resets.full_exit_resets()
        counts, hits = residual_resets.search()
        need(not hits and len(counts)==18, 'through-length-18 exclusion only')
        need(all(row['states']==2**row['length'] for row in counts), 'all binary output histories counted')
        mixed = residual_resets.actual_mixed()
        formal = structural_tests.formal_ratio()
        windows = structural_tests.binomial_windows()
        need(len(windows)==72, 'complete specified canonical-window grid')
        positive = structural_tests.positive_poles()
        need(sum(row['positive_runs_checked'] for row in positive)==9003, 'complete positive-pole fixture count')
        budget = structural_tests.boundary_budget()
        clearing.main()
        bridge = returns.zero_bridge()
        originals = [returns.original_bridge(bridge, flag) for flag in (False,True)]
        for row, pin in zip(originals, ASSETS['original_witnesses'], strict=True):
            need(all(row[k]==v for k,v in pin.items()), 'retained original witness and whole-future values')
        completion = returns.symbolic_output_completion(originals[0])
        replenishment = returns.replenishment()
        unchanged = returns.unchanged_control()
        height = returns.paid_head_obstruction()
        counterfamily = returns.reset_cofactor_counterfamily(bridge)
        result = dict(local=local, local_exits=exits, search_counts=counts,
            mixed=mixed, formal=formal, canonical_windows=windows,
            positive_poles=positive, boundary_budget=budget, bridge=bridge,
            originals=originals, output_completion=completion,
            replenishment=replenishment, unchanged_control=unchanged,
            height_barrier=height, reset_counterfamily=counterfamily)
        (OUT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
