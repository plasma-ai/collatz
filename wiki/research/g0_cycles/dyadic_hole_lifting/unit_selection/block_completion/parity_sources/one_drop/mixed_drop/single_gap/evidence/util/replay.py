"""Run one declared exact domain; exceptions remain active under -O."""
from pathlib import Path
import json
import sys
from bootstrap import OUTPUT

mode = sys.argv[1]
if mode == 'gaps':
    import gap_checks
    out = dict(invariants=gap_checks.invariant_audit(), recipes=gap_checks.recipes_and_joint())
elif mode == 'shifts':
    import local_shifts
    out = dict(structural=local_shifts.structural(), fiber=local_shifts.fiber(), alias=local_shifts.alias())
elif mode == 'wraps':
    import wrap_forms
    import wrap_polynomials
    out = []
    for seed in (10, 27, 2473):
        wrap_polynomials.stats.clear()
        wrap_polynomials.examples.clear()
        wrap_forms.wrap(seed)
        out.append(dict(seed=seed, counts=dict(wrap_polynomials.stats),
                        examples=list(wrap_polynomials.examples)))
elif mode == 'endpoints':
    import endpoint_checks
    out = dict(separated=[endpoint_checks.run(s) for s in (10, 27, 2473)],
               pairs=[endpoint_checks.pair_run(s) for s in (10, 27, 2473)])
elif mode == 'clusters':
    import cluster_checks
    out = cluster_checks.run(10)
elif mode == 'alignment':
    import alignment_checks
    alignment_checks.main()
    out = json.loads((OUTPUT / 'alignment.json').read_text())
elif mode == 'diagnostics':
    import gap_source
    out = dict(ba=gap_source.ba_fiber(),
               samples=[gap_source.sample(s) for s in (10, 27, 2473)])
else:
    raise ValueError(mode)
Path(sys.argv[2]).write_text(json.dumps(out, indent=2))
