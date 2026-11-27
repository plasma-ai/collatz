---
name: theory/models_computation/L7957_mechanical_gap_survival
desc: |
  L7957: open uniform logarithmic survival bound for the positive-integer difference map driven by every phase of the critical coefficient-three mechanical word.
tags: []
sources: []
id: L7957
statement: |
  There exists C>0 such that for every t in [1,2), every integer d>=1,
  and every integer k>=0, define e_i=floor(log2(t*3^i))-
  floor(log2(t*3^(i-1))) for 1<=i<=k. Starting at d_0=d, apply
  G_1(v)=2*v/3 only when3 divides v, and G_2(v)=floor((4*v+1)/3).
  If all k steps are defined, then k<=C*log2(d+1).
status: open
depends_on: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T18:57:20Z
---

# theory/models_computation/L7957_mechanical_gap_survival

[[theory/models_computation/_index|..]]

***

**Standing.** Open. The finite all-phase test and the exact reduction
to this map do not establish an asymptotic bound.

The critical driver has symbols one and two. Its phase $t\in[1,2)$
is the exponential of the usual rotation phase. Survival means that
all divisibility guards at symbol one pass; symbol two is always
defined. Zero is excluded: it survives forever.

[[theory/models_computation/L7956_native_gap_duality/_index|L7956]]
proves that this statement would give logarithmic depth in the literal
mechanical family. No equivalence to that restricted estimate, or
strict weakness relative to boundedness, is claimed. The single-valued
gap rule fails for multiplier five but holds for both signs at three;
this distinction does not provide the separately needed forward FAST
input.

**Finite evidence.** From the repository root run
`uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py`.
It tests initial gaps $1\le d\le2048$ against all 121 exact phase
cells for 120-block drivers. Every tested gap exits, with maximum
survival 21; the initial phase $t=1$ has maximum 12. No output-size
cutoff is imposed. These facts neither prove nor refute the stated
unknown-constant bound.

## Roadmap

[[research/record_depth_duality/gap_survival|The full gap-map route]]
keeps the exact affine corrections and identifies unbounded local
valuation resets. A global estimate across successive resets remains
open. [[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]]
excludes bounded infinite survivors, while
[[research/record_depth_duality/gap_returns|the visit-count continuation]]
retains the unbounded and quantitative gaps. A positive valuation credit with uniformly bounded local reset
is false; that counterexample has logarithmic lifetime and therefore
does not refute this claim.
