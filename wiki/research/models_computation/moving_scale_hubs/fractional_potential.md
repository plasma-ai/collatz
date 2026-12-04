---
name: research/models_computation/moving_scale_hubs/fractional_potential
title: Fractional prices for complete first-exit components
desc: A 5/3-power price pays the entire remote future linearly and leaves two uniform arithmetic estimates open; exact controls reject sign and norm shortcuts.
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T03:23:11Z
---

# Fractional prices for complete first-exit components

The target is boundedness of every positive integer Collatz orbit. The
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|boxed predecessor consumer]]
reduces it to a cofinal largest first-exit fibre bound
\(\Phi(A)=o(A^{21/32})\). All results here are author-recorded. The
uniform upper estimate and boundedness remain open.

## Whole-target sketch and exact gap

Use \(p=5/3\), \(\mu=21/10\), \(t=10/21\), and the complete
original-source definitions in
[[theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_index|L8718]].
The return price is \(Q_A\), its initial energy \(E_A\), and the
birth price \(B_A\). The signed original-cohort discrepancy is
\(u_j(f)=2N_j(f)-L_j(f)\), with complete price
\(Z_A=\sum_{j,f}t^j|u_j(f)|^p\).

1. The complete identity is \(Q_{2A}=\mu(Q_A-E_A)+B_A\).
2. At \(J=\lceil2\log_2(A)/3\rceil\), height
   \(H=2^JA<2A^{5/3}\), the finite quantities \(F_A,\widehat Z_A\)
   satisfy \(Q_A-F_A\le10A/11\) and \(Z_A-\widehat Z_A<12A\).
3. Centering at \(N=L/2\) and paying positive covariance by Holder and
   Young gives \(B_A\le(63/64)\mu(Q_A-E_A)+(22/3)Z_A\).
4. **Open:** fixed constants must satisfy
   \(F_A\le2E_A+K_QA\) and \(\widehat Z_A\le K_ZA\) for every
   sufficiently large dyadic \(A\). These are
   [[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|L8719's two uniform suppliers]].
5. Those inputs would give \(Q_{2A}\le\mu Q_A+O(A)\), hence
   \(\Phi(A)=O(A^{(3/5)\log_2(21/10)})\). The exponent is below
   \(21/32\), proving the target conditionally.

The price is chosen so that \((3/2)^{5/3}<2<\mu<2^{(5/3)(21/32)}\).
Both the complete linear remainder and the final exponent fit these margins.
The return and discrepancy suppliers are not established by the identities.
No equivalence or strict weakening of boundedness is claimed.
The [[research/models_computation/moving_scale_hubs/pair_potential|quadratic heavy-component supplier]]
is a separate open route; the fractional hypotheses do not prove it here.

## Relaxed sufficient errors and the signed return bank

The linear errors are stronger than this consumer needs. Suppose, for some
fixed \(1\le\beta<35/32\), both inequalities hold eventually on dyadic
scales with \(A\) replaced by \(A^\beta\) in their error terms. The
complete linear tails give \(Q\le2E+O(A^\beta)\) and
\(Z=O(A^\beta)\). Thus
\[
 B\le(63/64)\mu(Q-E)+O(A^\beta)
   \le\mu E+O(A^\beta),\qquad
 Q_{2A}\le\mu Q_A+O(A^\beta).
\]
Iterating at dyadic scales yields
\[
 Q_A=O(A^{\max(\beta,\log_2\mu)})
\]
when the exponents differ, with one additional \(\log A\) factor at
equality. Since \(\Phi\le Q^{1/p}\), any such \(\beta<35/32=p(21/32)\)
still gives \(\Phi=o(A^{21/32})\) and the same boundedness consumer.
In particular \(\beta=17/16\) preserves the original power exponent,
because the exact comparisons are
\[
 21^{16}>2^{17}10^{16},\qquad21^{32}<2^{35}10^{32}.
\]
Fixed powers of \(\log A\) multiplying a linear error are therefore
affordable. Both relaxed uniform antecedents remain open; this argument
does not prove either original L8719 estimate.

The return estimate has an exact signed formulation independent of residue
mixing. Write \(K_j=K_{A,j}\); let \(g_j\) be the gain in p-energy
from merging the surviving height-\(2^{j-1}A\) components, and \(h_j\)
the p-energy of components which disappear before height \(2^jA\).
Original components never split, so \(K_j-K_{j-1}=g_j-h_j\). Hence
\[
 (1-t)F_A=E_A+\sum_{j=1}^Jt^j(g_j-h_j)-t^{J+1}K_J.
\]
For example \(F_A\le2E_A+K_QA\) is equivalent to
\[
 \sum_{j=1}^Jt^j(g_j-h_j)
 \le E_A/21+(11/21)K_QA+t^{J+1}K_J.
\]
The terminal term and positive merger charges cannot be discarded. At the
actual plus-map scale \(A=512\), complete price enclosures give
\(2.8670548860<(F_A-2E_A)/A<2.8670548861\). This finite failure of
the zero-error inequality is not a refutation at an unknown eventual
threshold.

The [[research/models_computation/moving_scale_hubs/residue_forcing|exact forced residue hierarchy]]
has a proved logarithmic oscillation bound but an open mean-price estimate.
The [[research/models_computation/moving_scale_hubs/root_first_dip|root first-dip repair]]
retains a weighted cost for distinct landings which later merge. Neither
bound pays the signed return bank above.

## Boundary roots and failed shortcuts

Within one future fibre of the original integers below \(2A\), every
doubling ray with odd bottom has exactly one representative in \([A,2A)\).
Thus its number of odd original vertices is \(N\). Let \(r\) count odd
original vertices whose immediate image is at least \(2A\), and let \(R\)
count original vertices with a positive odd inverse below \(2A\). Then
\[
 N=R+r,\qquad \delta=3R-L-N=u-3r.
\]
Consequently the centered covariance splits exactly as
\[
 C=\sum_{j,f}t^jL^{2/3}u=C_\delta+3C_{\rm root}.
\]
The root contribution is nonnegative. For the complete plus panel \(A=256\),
certified rational enclosures give
\[
 65141/100<C_\delta<65143/100,\qquad
 35537/100<C_{\rm root}<17769/50.
\]
Therefore a nonpositive corrected covariance is already false at that scale.
The corrected covariance is also positive at 512,1024,2048 and in the minus
panels. The evaluated quinary corrected covariance is negative, but its root
term and unresolved future cannot be discarded. None of these finite signs
separates the desired map.

An arbitrary-input return norm at most four also fails for this fractional
price. The eighteen inhabited labels of
[[theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four/_index|the quadratic norm witness]]
at \(A=512\) merge to 1079 at height 1024. Unit mass at each label gives
fractional return ratio at least
\[
 1+(10/21)18^{2/3}>4,
\]
since \(324000>250047\). This tests arbitrary label masses; it does not
refute the actual-vector return supplier with an additive linear error.
Even for the actual vector, the zero-error inequality \(F_A\le2E_A\)
fails at 256,512,1024. No assertion about an unknown eventual threshold
is refuted by those three finite failures.

The quantitative repair pays covariance by
\(X^{2/5}Z^{3/5}\), where \(X=\mu(Q-E)\), and pays the Taylor remainder
by \(2^{-5/3}Z\). Its conditional comparison is proved, while its uniform
linear \(Z\)-input is open. The crude \(Z=O(A^p)\) bound yields only a
linear bound on \(\Phi\), insufficient for the boxed consumer.

## Complete finite first tests and controls

All tests use the same original integers \(1\le n<4096\). Both ternary
maps complete all 4095 trajectories by actual repetition. For \(5x+1\),
407 complete and 3688 cross the declared height \(2^{22}\); their entire
remaining price is enclosed geometrically. They are not called divergent.
Integer cube roots enclose each \(v^{5/3}\) with error at most \(2^{-32}\),
and all subsequent decisions use rational interval arithmetic.

| Map | Complete return bound on 256,512,1024,2048,4096 | Complete discrepancy bound on 256,512,1024,2048 |
|---|---|---|
| \(3x+1\) | \(Q\le2E+3A\) | \(Z\le11A\) |
| \(3x-1\) | \(Q\le2E\) | \(Z\le5A\) |
| \(5x+1\) | \(Q\le2E+4A\) | \(Z\le7A\) |

These constants are calibrated finite bounds, not uniform predictions.
The two-cohort tests stop at 2048 to retain the same source limit. The plus
complete birth drift \(B-\mu E\) is positive at 256,512,1024 and negative
at 2048, retaining all births, mergers and absorption.

The identities and tail estimates apply to all three maps. A separating
uniform estimate would need literal arithmetic of the plus inverse
\((2y-1)/3\); none is proved here. The final conditional step uses the
plus map's boxed floor, with no control-map floor imported. Minus cycles
are consistent with the boundedness target.

The [[research/models_computation/moving_scale_hubs/evidence/_index|credit-only evidence entry point]]
recomputes every finite comparison and the counterexamples. The
[[research/models_computation/moving_scale_hubs/coalescence_credit|integer insertion and signed-bank account]]
explains the complete component charges underlying this repair.

The remaining task is a quantitative arithmetic estimate for the actual
source vectors, retaining the positive covariance and boundary roots.
A larger finite census alone cannot settle either eventual supplier.
