# Exact toy and weld table

All classifications in this table are assertion-backed by the driver;
the convergence/divergence claims use the exact comparison proofs in
`DERIVATION.md`, not extrapolation from the finite partial sums.

| family | aperiodic | DIV* | H1 | FLOOR series | role |
|---|---|---|---|---|---|
| critical c=1 | True | True | True | divergent | discriminated/excluded class |
| critical c=2 | True | True | True | convergent | critical surviving class; TIF remains open |
| AP ramp d_i=2i+2,g=1 | True | True | True | convergent geometrically | comfortable null; nearby Tschakaloff candidate uses AP rigidity |
| periodic 110 (+ lane) | False | True | False | convergent geometrically | eventually-periodic control; nu=-5 has infinite 2-adic tape |
| periodic 110 (3n-1 twin) | False | plus-word gauge only | False | same convergent series | sign control; twin nu=+5 is the 5-7-10 cycle |
| periodic 10 (+ lane, seed 1) | False | False | False | divergent | finite-tape negative control |

## Complete finite-rung censuses on the convergent critical class

One fixed `c=2` tail can be grafted behind every prefix.  Thus each
complete prefix census below is literally a transversal of the
`H1 + FLOOR-series-convergent` class.

| rung | D | extensions | residue counts | sheet size | sheet count | twin |
|---|---:|---:|---:|---:|---:|---:|
| (8,5) | 13 | 256 | 19..20 | 12 | 236 | 236 |
| (19,12) | 7153 | 524288 | 73..74 | 3410 | 249944 | 249944 |

**Verdict:** the FLOOR condition discriminates the critical infinite
tail (`c=1` versus `c=2`) but is exactly invisible to every finite
tape prefix and every finite continuant rung.
