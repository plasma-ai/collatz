---
name: research/models_computation/moving_scale_hubs/pair_potential
title: "Complete source-pair potentials and finite heavy components"
desc: "A finite-height quadratic consumer pays remote and light costs, leaving a uniform actual-source heavy-pair comparison open."
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T01:43:19Z
---

# Complete source-pair potentials and finite heavy components

The target is boundedness of every positive integer shortcut Collatz orbit,
L529. The route uses complete first-exit atoms of actual integers. Its exact
identities and conditional reductions are author-recorded; the uniform upper
estimate remains open.

## Whole-target sketch

For \(1\le n<A\), let \(e_A(n)\) be the first iterate at least \(A\), or
zero after a certified repetition below \(A\). Write \(v_A(f)\) for the
number of sources with exit \(f>0\), \(E_A=\sum_fv_A(f)^2\), and
\(\Phi(A)=\max_fv_A(f)\). This \(E_A\) is a square energy, not the
eventual target-hitting count \(E(a)\).

1. On a hypothetical unbounded orbit choose a fixed fertile odd point \(w\).
   [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|The author-recorded boxed floor]]
   at \(X=A/2\), \(A\ge128w\), places at least
   \(2^{-46-21/32}(A/w)^{21/32}\) distinct predecessors in one complete
   first-exit atom. Their paths stay below \(A\) until the common exit.
   [[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299]]
   consequently reduces boundedness to cofinal \(\Phi=o(A^{21/32})\).
2. [[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|The complete pair identity]]
   defines \(Q_A=\sum_{j\ge0}(5/12)^jK_{A,j}\), keeping the original
   sources below \(A\) at every height. It is finite without a universal
   absorption premise and satisfies \(Q_{2A}=(12/5)(Q_A-E_A)+B_A\).
   All newborn pairs, later mergers and completed absorption are retained.
3. [[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|The finite-height reduction]]
   uses \(J_A=\lceil3\log_2(A)/5\rceil\) and the finite potential
   \(F_A=\sum_{j=0}^{J_A}(5/12)^jK_{A,j}\).
   Its last height is between \(A^{8/5}\) and \(2A^{8/5}\).
   Every term is a complete first-exit count, not a time sample.
4. The missing estimate is
   [[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|L8715]]:
   \(\widehat B_A^H\le(12/5)E_A^H+C A^{5/4}\) eventually on dyadic
   scales, for one fixed \(C\). Heavy means destination mass greater than
   \(\lfloor A^{1/4}\rfloor\), after transport; \(E_A^H\) uses the same
   threshold on old atoms.
5. That hypothesis gives \(F_{2A}\le(12/5)F_A+(C+191/21)A^{5/4}\).
   Since \(2^{5/4}<12/5<2^{21/16}\), it implies
   \(\Phi=O(A^\rho)\), \(\rho=\tfrac12\log_2(12/5)<21/32\), and closes
   the consumer. The hypothesis has not been proved.

The remote and light-component costs are bounded uniformly. The remaining
step is still an all-scale arithmetic theorem, sufficient for the whole
target. No converse or strictly weaker keystone classification is established.
The original all-time first-dip recurrence and its three separate upper
suppliers remain open.

## Relation to bounded-weight returns

[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|The completed scale-return law]]
gives \(v_{2A}=G_A(v_A+c_A)+d_A\), with direct quadratic price at most
\(32A\) for weights in \([1,4]\).
[[theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound/_index|L8711]]
asks for the corresponding uniform linear-error reinforced estimate.
The finite-heavy consumer needs no comparison \(F_A\le4E_A\) and does
not prove L8711.

For the complete potential, \(B_A\le(12/5)E_A+KA\) would give
\(Q_{2A}\le(12/5)Q_A+KA\). If additionally \(Q_A\le4E_A\), the
constant-on-exits weight \(h_A=Q_A/E_A\) would realize a bounded-weight
potential. That additional comparison is open.
[[theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope/_index|The interval envelope]]
characterizes existence of bounded weights exactly, up to the direct-price
constant. It is not itself an upper estimate.

## Complete finite certificates

Only original sources \(1,\ldots,4095\) occur. Both ternary cohorts resolve
by actual repetition, with largest visited values 638468 and 417718.
For \(5x+1\), 407 paths resolve and 3688 remain unresolved after first
crossing \(2^{22}\). Their whole future contribution is bounded by the
geometric pair tail, never set to zero.

At source scales \(256,512,1024,2048,4096\), the exact plus-map complete
weights are
\[
 \left(
 \frac{19060085}{8957952},\
 \frac{288384163}{101834496},\
 \frac{69239134657}{31842533376},\
 \frac{4119452923625}{2300736503808},\
 \frac{19673005516573}{19579073200128}
 \right).
\]
They lie in \([1,3)\). These same weights in both adjacent inequalities
give full \(Q\)-drift constant 150 and reinforced-return constant 144 on
the four transitions. The corresponding full-\(Q\) control constants are
9 for minus and 22 for quinary, with explicit unresolved tails.

| Source scale \(A\) | \(J_A\) | Last birth height \(H_A\) |
|---|---|---|
| 256 | 5 | 8192 |
| 512 | 6 | 32768 |
| 1024 | 6 | 65536 |
| 2048 | 7 | 262144 |

On these four source scales, both the finite-heavy estimate and the
finite-\(F\) drift have \(A^{5/4}\) constants 27, 2 and 3 for plus,
minus and quinary respectively. The shared \(F_{4096}\) is evaluated through
1048576. All inequalities are checked with rational arithmetic; positive
residuals are compared by fourth powers with \(C^4A^5\).
No constant has asserted validity outside its listed finite domain.

## Countertests and repairs

The arbitrary-input inequality \(Q_A(v)\le4\|v\|_2^2\) is
[[theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four/_index|false on eighteen actual return labels]].
Retaining the full actual mass vector avoids that counterexample; it does
not prove a uniform actual-mass bound.

The current-transition direct-source price cannot be reused for the complete
future. At \(A=256\), ordered source pairs sharing an exit at height 1024
with at least one originally direct newborn number 6925, greater than
\(8A=2048\). The full \(B_A\) and finite \(\widehat B_A\) keep these pairs.

Old light atoms also cannot be discarded before transport. At \(A=256\),
old exits and masses
\[
 (332,2),(257,1),(263,1),(284,1),(290,1),(293,1)
\]
all reach exit 593 at height 512. Each old mass is at most four, but their
merged mass is seven. The light estimate is applied after this merger.
At height 1024, exit 1376 instead has the seven newborn sources
\[
 271,361,379,407,427,481,505
\]
and no source below 256. Its \(N^2\) term remains in the heavy cost.

A height bound is not a short-clock bound. Source 27 first reaches 512
at its 21st shortcut transition, at exit 593, whereas \(\log_2 256=8\).
The finite potential follows all transitions required for complete first
exits. A parity partition of length \(\log_2 A\) cannot substitute for it.

The
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_centered|centered and root-corrected identities]]
give a signed repair, but their merger and covariance terms can both be
positive. At \(A=256,B=512,f=593\), retaining the exact root correction
still leaves residue covariance \(51\cdot16>0\).
For the four plus panels the finite discounted residue square sum is
less than \(4A\). This first test supports investigating a quantitative
second-moment estimate, not an automatic sign cancellation.
Cauchy-Schwarz alone introduces the unknown old-cohort energy and leaves
the merger and root cross terms unpaid.

The next mathematical step is a joint actual-component comparison that
supplies L8715. Separate sign claims and the refuted arbitrary-input norm
do not give it. Finite success on all three maps supplies no separator:
the needed input is a literal plus-map uniform bound combined with the
plus-map boxed predecessor floor. Minus cycles are allowed bounded
absorption; no quinary finite growth trace proves divergence.

The [[research/models_computation/moving_scale_hubs/evidence/_index|retained checker]]
reconstructs all witnesses and finite certificates in pairs-only mode.
The [[research/models_computation/moving_scale_hubs/coalescence_credit|complete first-coalescence bank]]
keeps merger gains and absorption losses jointly; their separate favorable
sign fails. The
[[research/models_computation/moving_scale_hubs/fractional_potential|fractional price]]
offers a distinct conditional consumer with linear complete tails and two
open uniform suppliers. Neither construction proves the quadratic estimate.

The [[research/models_computation/moving_scale_hubs/record_climbs|record and dip-free comparisons]]
retain only their proved implication directions.
