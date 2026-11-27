"""Recompute source-qualified kernel and carry witnesses with exact arithmetic.

Run from the repository root: uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
Default and --quick both check all 31 weighted kernels, symbolic bounds,
native comparison fixtures, bounded source cuts, exact rational intervals,
the smaller-source exclusion, source-scale construction, paired-block comparisons, exact symbolic domains,
base-72 boundary rules, the additive-rank certificate and five complete
dyadic carry graphs. Python integers,
Fraction, and python-flint are used. No floating result supports a check.
One thread, within 4 GiB; allow a few minutes for the complete weighted minima.
These author checks establish finite witnesses, not E9, coverage, or boundedness.
"""
import json
from pathlib import Path
from tools import Checker,evidence_parser
from util import (weighted,symbolic,signed,scale_bounds,carry_intervals,lifetimes,
                  selector,near_shift,paid_scale,affine_sums,affine_scale,cyclic_norm,
                  native_structures,paired_blocks,digit_rank,dyadic_graphs)

def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    root=Path(__file__).resolve().parent
    legs=[
      ('all 31 certified weighted minima',weighted,lambda:weighted.main(range(31))),
      ('symbolic bounds and native signed dilations',symbolic,symbolic.main),
      ('fixed denominator-73 source and full control cycles',signed,signed.main),
      ('all bounded positive and signed scale comparisons',scale_bounds,scale_bounds.main),
      ('complete carry intervals and least denominators',carry_intervals,carry_intervals.main),
      ('complete smaller-source lifetime exclusion',selector,selector.main),
      ('complete positive-source lifetime tree through 2^54',lifetimes,lambda:lifetimes.main(54)),
      ('four exact near-shift boundary cases',near_shift,near_shift.main),
      ('source-selected kernel price and complete small cubes',paid_scale,paid_scale.main),
      ('fixed denominator-217 source and native dilations',affine_sums,affine_sums.main),
      ('all bounded affine scale comparisons',affine_scale,affine_scale.main),
      ('cyclic autocorrelation and actual multipliers',cyclic_norm,cyclic_norm.main),
      ('symbolic domains, repeated factors and native boundary controls',native_structures,native_structures.main),
      ('paired-block identities, fixed sources and complete eligible banks',paired_blocks,paired_blocks.main),
      ('exact 65-edge additive digit-rank certificate and lifts',digit_rank,digit_rank.main),
      ('five complete dyadic bounded-carry graphs',dyadic_graphs,dyadic_graphs.main)]
    for label,module,run in legs:
        try:
            run()
            stem=module.__name__.split('.')[-1]
            asset=root/'assets'/(stem+'.json')
            if asset.exists():
                actual=json.loads((root/'output'/(stem+'.json')).read_text())
                expected=json.loads(asset.read_text())
                checker.check(label,actual==expected,'fresh exact result matches retained witness')
            else:
                checker.check(label,True,'all explicit arithmetic obligations passed')
        except Exception as exc:
            checker.check(label,False,str(exc))
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
