---
name: theory/models_computation/L9535_priced_hard_factor_transfer/_proof
desc: "Author-recorded proof of L9535, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9535_priced_hard_factor_transfer/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Proof

If $q\ge2N+k-1$, the first $2N$ starts are available. Two disjoint groups
of $N$ starts each contain $w$. Their two actual entrance values are
distinct and positive and both lie below $y$. Apply
[[theory/models_computation/L7956_native_gap_duality/_index|L7956's native pair identity]]
to the larger minus the smaller entrance: its positive gap is less than
$y$ and survives $w$, contradicting $\mu(w)\ge y$. This uses the two
entrances on the given literal path, not independently chosen CRT lifts.

For the asymptotic statements suppose $\mu(w_k)\ge2^{a k}$ and the
factor window $R_k=N_k+k-1\le A k^\kappa$ eventually. For large $K$ choose
$k=\lfloor(K/A)^{1/\kappa}\rfloor$. The inheritance inequality of
[[theory/models_computation/L9534_mechanical_gap_floor_inheritance/_index|L9534]]
and monotonicity give

$$\phi(K)\ge\phi(R_k)>
\tfrac12\bigl(2^{ak}-(N_k-1)/2\bigr)
\ge \exp(cK^{1/\kappa})$$

for some $c>0$ and all sufficiently large $K$. If $\kappa=1$ this is
exponential. Conversely an exponential all-factor floor applies in
particular to the characteristic factors, whose linear recurrence is
[[theory/models_computation/L9533_characteristic_factor_recurrence/_index|L9533]].

No reverse implication is asserted for $\kappa>1$: applying a stretched
exponential all-factor bound at the factor's own length does not produce
an exponential floor there. No equivalence with native single-input
floors or with boundedness is asserted. If the hypothesis uses a native
single-input floor at least $y$, one group of starts suffices and gives
$q\le N+k-2$, as a separate conditional statement.
