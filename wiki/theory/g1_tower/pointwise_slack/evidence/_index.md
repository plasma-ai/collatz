---
name: theory/g1_tower/pointwise_slack/evidence
desc: |
  Exact fixtures, counterexamples, and finite tree diagnostics for the pointwise-slack claims.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/evidence

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/evidence/main.py
```

The checker uses Python integers, rational arithmetic, and gmpy2. Its
default run replays all retained paths and floors, all chronological
blocks of the 256-edge fixture, the exact uncrossing and tail controls,
source-join identities, positive flags, the explicit Taylor truncations,
the scale rule, an all-subset binary search through twelve edges, and
both packet rules. It also reconstructs the source-one segment loop,
the fixed-source two-edge relation families, a same-clock large-toll
control, saturated prefix kernels, and exact projected-lift denominators.
Complete orthogonal and constant-prefix map/frame heights are computed
at geometric ratios 4,60,100,1000. All maximal minors of the small
shared-boundary tests and arbitrary packet taxes with holes are checked
using integers and rational arithmetic. FLINT supplies exact matrices
and candidate reduced bases; every resulting relation and unimodular
transformation is checked. No shortest-vector claim is made.
Expected runtime is a few minutes or less. `--quick`
omits the full packet-rule and subset-search diagnostics and reduces
random algebra controls; exact counterexamples and complete path replay
remain included. Every theorem obligation uses
the shared Checker and remains active under Python optimization.

The 256-edge and two longer-clock finite witnesses are exact finite
constructions: they do not establish infinite extendibility. The source
one uncrossing path and the two CRT tail controls are explicit local
counterexamples with the scopes stated on their owning claims.
The smaller scaled path checks the distinction between pair gcd credits
and the full arity-dependent credit. No corrected large-arity optimum
is claimed by a numerical surrogate.

Packet selection and displayed exploratory prices use floating logs.
Their chosen integer trees are replayed exactly, but no global optimum
is certified. The interval optimum used for the uncrossing refutation
is instead computed by exact rational products. No finite check proves
the uniform price bound or the infinite clock theorem.
Required inputs live in `assets/`; disposable diagnostic output goes
only to ignored `output/`. No cached success file is a premise.

## Input roles and provenance

`assets/slow_256.json` is the exact source-one 256-edge slow-clock
construction. `assets/clock_120.json` and `assets/clock_160.json` are
finite residue-search constructions from sources seven and eleven with
120 and 80 edges. Their fixed envelope constant is 20. The checker
independently reconstructs every bank from the listed clocks and tolls;
it consumes no search transcript or growth heuristic.

`assets/source_113.json` and `assets/source_one.json` encode the explicit
three-edge gadget and its two-edge entry in L8835. Both use c=2.
`assets/scaled_two_edge.json` multiplies the first two slow-path banks
and tolls by five and retains c=20. The tail controls are constructed
from their specified modular formulas inside the checker, and the
polynomial controls from the formulas on the research tree page.
No finite witness is assumed to have an admissible infinite extension.

The additional controls require no cached search output. Their formulas
are retained in `util/relations.py`, with their scope in
[[research/spine_potential/pointwise_slack/relations|the relation analysis]]
and [[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|the
segment-loop refutation]]. `util/normalization.py` consumes the exact
fixtures and the polynomial paths reconstructed by `util/packets.py`.
The [[research/spine_potential/pointwise_slack/blocks|complete block-price
table]] is regenerated from those inputs; the deciding comparisons use
integer powers. Floating logarithms display sizes and diagnostic required
constants only. Neither a small residual nor successful finite replay
establishes the open arithmetic conversion.

## Profile, tail and signed controls

`util/cycle_scopes.py` replays the five-edge cycle through source one
at 1,10,100,1000 repetitions, retaining the complete scale-60 residual
and its linear carry. These are controls for the distinct T, U and AC
cycle consequences, not a refutation of the path target.
The fixed-bank cycle-ladder implication and conditional compactness
equivalence are proved in prose; no finite enumeration certifies them.

`util/tail_controls.py` reconstructs finite real tails and checks their
multiplicative identity exactly, checks flat packet bounds with all gcds,
and reconstructs the local amplification and sparse-endpoint refutations.
The CRT source formula is retained in that module. Each such finite word
is checked independently; the sources are not identified across lengths.
`util/tail_stopping.py` tests the uniform analytic bound on monotone,
equal, downward-jump and cubic-spike clocks. Its actual paths retain all
banks and floors with c=1. Logarithmic stopping prices are diagnostics,
while the uniform analytic estimate has a separate proof. No estimate
of ordinary-source arithmetic is inferred from a real-tail check.

`util/dual_index.py` constructs the complete canonical source-one frame,
including all 256 edges, and checks its denominator/index trade. It
tests adaptive volume cuts and geometric cuts with actual and floor
weights, all source and block gcds, historical boundary prices and the
coordinate-box normalization. Small native minus and five congruence
modules are enumerated exactly. The paid polynomial entry/return
controls keep their original floor failures.

`assets/short_dual_rows.json` contains the exact integer numerators of
selected unit-source-phase short rows on the 32- and 64-edge prefixes of
`slow_256.json`, generated by integer weighted lattice reduction.
`util/dual_witnesses.py` independently checks each denominator, dual
membership, strict weighted norm, zero evaluation, full prefix support
and exact coordinate valuations. No candidate generator or optimality
claim is required to use these witnesses. Their large coefficient costs
are diagnostic examples, not a bound over all short rows.

All these exact checks also run in quick mode. Required formulas and
witnesses are in this evidence home; no result depends on a search
transcript or temporary research file. The shared Checker remains
active under Python optimization.

`assets/finite_prefix_controls.json` retains nonempty finite paths from
sources one and seven with K in [k,k+8], k in {96,128,160,192}, c=20,
and D>=2. They were selected by a width-ten search through forty edges,
testing every D allowed by the envelope window at visited states.
The retained checker independently replays the paths and their diagnostic
supplier ratios. It does not depend on the search trace, infer a uniform
constant, or claim that a failed search prefix has no extension.
