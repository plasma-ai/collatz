---
name: theory/g0_cycles/L2350_two_copy_mean_exchange
desc: "Two actual ordinary rows force an absolute-order exchange and an exact mean valuation containing the next grouped exponent total."
tags: []
sources: []
id: L2350
statement: |
  In the source domain of L2349, suppose k=2. Partition gamma into
  groups ending at the s columns where the two reversal flags differ.
  For group i let N_i,A_i,rho_i be its length, exponent total and
  positive affine numerator; put c=2^H-1, g_i=3^N_i/2^A_i and
  kappa_i=c*rho_i/2^A_i. Carry the two actual difference rows in
  physical order, and put Delta_i=W_i^(0)-W_i^(1),
  Sigma_i=W_i^(0)+W_i^(1). Then v2(Delta_i)=A_i+1 and
  |Sigma_i|>=2*3^N_(i-1). An odd number of groups change the sign
  of Delta_i*Sigma_i. At each such group,
  kappa_i>max(2^A_(i+1),g_i*3^N_(i-1)).
  At the final differing letter alpha of every group its odd pre-letter
  mean V obeys v2(3V-c)=alpha+A_(i+1)>=2H+2.
  If an absolute-order exchange group has no interior common reversal,
  its terminal event belongs, after reduction by its actual denominator
  d_V|2^H-1, to S(d_V) of L2017, with d_V>3, without an eligible-output
  claim. It has positive odd u,v satisfying
  c*rho_i=3^(N_i+N_(i-1))*v+2^(A_i+A_(i+1))*u.
  Such a normal exchange necessarily has rho_i>3^N_i.
  Thus a required exchange is either a mixed normal core of this kind
  or a group with a common reversal. No uniform exclusion of these
  remaining families is asserted.
status: proved
tier: 0
depends_on: ["L2349", "L1084"]
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2350_two_copy_mean_exchange

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2350_two_copy_mean_exchange/_proof|_proof]]: Physical row exchange, exact binary and ternary spacings, the normal mean seed event and two uniform exceptional-core exclusions.

***

**Significance.** The necessary event couples the incoming ternary
spacing of two actual rows to the entire next binary group total.
It leaves a specific normal-core or common-reversal obstruction instead
of only a large flag count.

**Dependency roles.** [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|L2349 supplies the same-source setting and the unsigned local forcing bound]];
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 supplies only the elementary classification of the two prefixes with small positive numerator]].
The [proof](_proof.md) derives exact first-difference valuations and
the normal-mean seed reduction directly.
L2017 supplies the notation $S(d)$, not the mean event or an
eligible-output assertion.

**Standing.** Author-recorded, tier 0; no independent verification.
The identities have changed-forcing analogues with $fc$ in place of $c$.
The two exceptional-prefix exclusion uses $f=1$.

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py`. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/_index|The evidence contract]] distinguishes the written all-period arguments from finite controls and complete finite seed closures.

## Roadmap

The necessary exchange, mean valuation and exceptional-prefix exclusions
are established at author standing.
[[theory/g0_cycles/L2351_all_output_doubled_order_bound/_index|The all-output doubled-order supplier]]
would exclude normal exchange groups if proved. [[theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_index|The exact source denominator, incoming ternary valuation and signed root]] refine its necessary data;
[[theory/g0_cycles/L2356_doubled_threshold_fixed_core/_index|245 fixed-core families are excluded at all heights]].
Groups containing a common reversal still need a reduction to a controlled
seed family; [[theory/g0_cycles/L2359_common_reversal_relocation/_index|automatic relocation fails its full conductor]].
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|The coupled-cylinder attack]] retains both
actual rows and the full conductor obligations in these open cases.
