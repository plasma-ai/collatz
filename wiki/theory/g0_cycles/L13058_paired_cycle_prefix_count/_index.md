---
name: theory/g0_cycles/L13058_paired_cycle_prefix_count
desc: "Exact integer prefix counts force paired-cycle oscillation above 14/5 and give a power-law range bound."
tags: []
sources: []
id: L13058
statement: |
  Consider a nonbase positive ordinary 3x+1 cycle whose cyclic odd-exponent
  word belongs to (22|122|1122)*. Use its primitive period, with B complete
  blocks and K odd rows. Let m and M be its least and greatest odd states,
  and let Delta be the range of its integer block states z=(x-1)/18.
  Put p=log(2)/log(5/4). Then Delta >= B^p/64. Consuming L328's
  qualified effective irrationality measure, L12550's author-recorded
  K>=8192 floor, and the exact ordinary minimum check retained with
  L13057, every such cycle has M/m>14/5. Let a_j and q_j be the
  partial quotients and convergent denominators of log2(3), indexed from
  a_0=1 and q_0=1. The first 3000 partial quotients are certified and
  max(a_1,...,a_2999)=4878. If q_n<=K<q_(n+1)<=q_2999, then
  m<9(a_(n+1)+2)B^2 and M/m>1+B^(p-2)/(32(a_(n+1)+2)).
status: proved
tier: 0
depends_on: [L328, L12550, L13057]
created: 2026-10-30T07:50:19Z
updated: 2026-10-30T07:50:19Z
---

# theory/g0_cycles/L13058_paired_cycle_prefix_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13058_paired_cycle_prefix_count/_proof|_proof]]: Integer prefix separation, an exact finite-to-uniform band count, and certified continued-fraction height bounds.

[[theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence/_index|evidence/]]: Exact band-word counts, integer continued-fraction enclosures, and native minimum and control checks.

***

**Standing.** Author-recorded mathematics and exact executable evidence;
no independent review or Lean verification is asserted. The
[proof](_proof.md) separates the elementary range estimate, the uniform
band exclusion, and the finite continued-fraction input. The whole paired
branch remains open.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective irrationality measure derived from Rhin's published proposition, with its source-proof qualification unchanged]].
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550 supplies the author-recorded primitive odd-period floor]].
[[theory/g0_cycles/L13057_paired_subcritical_height/_index|L13057 supplies the block-coordinate identities and the exact ordinary minimum check through 548000000]].
That minimum check follows native trajectories to grammar exit or descent;
its checked minimum floor is independent of the cycle's oscillation.

The integer input is essential: two states with the same mass-$L$ prefix
are congruent modulo at least $2^L$. They cannot be distinct integers
in an interval shorter than $2^L$. Positive rational cycles are not subject
to this separation, and the retained rational control is preserved.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter frames the ordinary periodic-point problem]].
[[research/g0_cycles/paired_input_cylinders/_index|The exact-cylinder approach records the whole-branch return gap and alternative input-price suppliers]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence/main.py
```

The checker uses integer arithmetic and exact fractions, takes seconds,
recomputes the finite band counts and certified continued fraction, and
replays the native minimum and control checks. Its finite obligations
feed the explicit uniform argument in the proof; no measured entropy
or extrapolation is used.

## Roadmap

The stated range and band bounds are complete at author standing.
Wide returning windows and cycles beyond the certified continued-fraction
range still require an ordinary arithmetic argument. These estimates do
not establish a uniform excursion price or exclude the entire paired branch.
