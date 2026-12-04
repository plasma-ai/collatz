---
name: theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions
desc: At periods at least two to the thirty-sixth, a hypothetical ordinary band-three source forces every short signed-subset collision to compress to zero.
tags: []
sources: []
id: L11001
statement: |
  Suppose a primitive positive ordinary odd 3x+1 cycle has h>2,
  M<=3h+1 and r>=2^36. Let its band polynomial be
  P=sum_{q=0}^{r-1}Y^q-(1/2)sum_{q in J}Y^q in Q[Y]/(Y^r-1/2).
  Put n=floor(log_2 r), L=10(n+1), k=128, and W={Aj mod r:0<=j<L}.
  There exist distinct k-element subsets of {0,...,r-1} whose sums of
  twisted shifts Y^qP agree on W. Every difference Q of such subsets
  has coefficients in {-1,0,1}, l1 norm at most 256, QP nonzero in that
  ring, and zero integer compression after the cancelled window, with
  denominators cleared by four. The existence and forced-zero conclusion
  use the qualified effective measure L328; they do not prove a contradiction.
status: proved
tier: 0
depends_on: ["L10996", "L328"]
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

Suppose a primitive positive ordinary odd 3x+1 cycle has h>2,
M<=3h+1 and r>=2^36. Let its band polynomial be
P=sum_{q=0}^{r-1}Y^q-(1/2)sum_{q in J}Y^q in Q[Y]/(Y^r-1/2).
Put n=floor(log_2 r), L=10(n+1), k=128, and W={Aj mod r:0<=j<L}.
There exist distinct k-element subsets of {0,...,r-1} whose sums of
twisted shifts Y^qP agree on W. Every difference Q of such subsets
has coefficients in {-1,0,1}, l1 norm at most 256, QP nonzero in that
ring, and zero integer compression after the cancelled window, with
denominators cleared by four. The existence and forced-zero conclusion
use the qualified effective measure L328; they do not prove a contradiction.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** At periods at least two to the thirty-sixth, a hypothetical ordinary band-three source forces every short signed-subset collision to compress to zero.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.

The [[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|Green numerator criterion]] proves nonvanishing for a sufficient sign class.
Its [[theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_index|linear-norm consumer]] still needs a uniform simultaneous filter construction;
the restricted signed-subset nonvanishing statement remains open.

The [[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|nonzero compression consumer]]
needs no Green sign; [[theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_index|the
fixed-cardinality fiber theorem]] applies its norm-512 conclusion at
r>=2^15. These stronger sufficient results still leave uniform
nonzero-filter existence and cost open.
