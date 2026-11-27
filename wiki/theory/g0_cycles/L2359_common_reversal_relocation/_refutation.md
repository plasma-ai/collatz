---
name: theory/g0_cycles/L2359_common_reversal_relocation/_refutation
desc: "Automatic relocation of a common reversal fails the complete ordinary difference conductor even while preserving the sum and primitive rank. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2359_common_reversal_relocation/_refutation

***

Take $H=3$, $B=8$, $\gamma=(5,2,5)$, $\beta=\gamma^2$ and
forcing $f=13653891641$. Use zero-based reversal positions
$\{0,3,5\}$. Both copies share the reversal at column zero and differ
at column two. The complete original paired phases are

|phase|$l$|$\sigma$|
|---|---:|---:|
|0|6010127597|128317817|
|1|3509711273|123766697|
|2|6045756365|3506297933|
|3|993473773|755399545|
|4|3980022569|64977785|
|5|6398489837|3462206249|

All are positive odd, and the paired recurrence closes with original
literal primitive rank 12. Its sum phases are

$$
(7036670133,4499844849,34096139829)
$$

repeated twice. Delete reversals zero and three, and toggle positions
two and five. The new reversal set is $\{2\}$. The unique closed sum
and the literal primitive rank are unchanged, but the first inverse pair
becomes

$$
(l_0,\sigma_0)=(4089636737/5,3886714241/5).
$$

Every new inverse phase has denominator five, and
$W_0=-27004077191/5$. The recurrence and full rational closure are
recomputed exactly by the evidence. This contradicts the universal
ordinary-relocation assertion, not the forcing-one target.

The local defect explains what must be repaired. With just one interior
common reversal at $j$ moved to the end of a group of length $N$, total
$A$ and prefix totals $P_k$, the two maps have the same linear part,
but their offsets differ, up to orientation, by

$$
\frac{2C}{2^A}\sum_{k>j}3^{N-1-k}2^{P_k},\qquad C=f(B-1).
$$

The sum is nonzero and prime to three. Holding the outgoing phase fixed
requires an incoming correction with denominator
$3^{\max(N-\nu_3(C),0)}$. At odd height and forcing one it is
nonintegral. A whole-source change may alter the other phases too;
this calculation is not a prohibition on all global surgery. Such a
repair must prove its full conductor cancellation instead of assuming it.

Four symmetric changed-forcing controls permit the move because their
forcing clears the new conductor. Four further retained controls and
the displayed compact witness fail. A positive control therefore cannot
be extrapolated into the universal operation.
