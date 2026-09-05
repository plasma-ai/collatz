---
name: theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/l326_global_cap_correspondence
title: L326 GLOBAL CAP / L581-PI statement correspondence
desc: |
  Statement walk for the GLOBAL CAP discharge of the L581-PI fragment:
  the exact cap and PI-core interfaces (premises, r-as-parameter, the
  guard inside the definition), the disclosed probability-free
  telescoping proof route, the sharp-constant addendum (40/27, with
  kernel-certified headroom below the filed analytic constant), and
  the exact obstruction record from 40/27 to 4/3. Companion to the
  kernel_correspondence record; not a tier assertion.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# L326 GLOBAL CAP / L581-PI statement correspondence

Author-recorded correspondence instrument (tier 0 as a record), the
companion statement walk to
[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/kernel_correspondence|kernel_correspondence]].
The record body below is the staged author note, unchanged: it carries the
authoring chain's own provenance line (the byte-original digest and the two
cosmetic defects fixed before staging) and its negative-control kit
description — the kit modules were authoring-run controls and are not corpus
files; the durable evidence is the tracked build of the landed modules.

## Candidate declarations

The candidate module is `GlobalCapDischarge.lean`.  It imports the
already-landed `GlobalCap.lean` interface and introduces five
plain-namespace declarations:

1. `l581_one_add_pow9_le_geometric`;
2. `l581_factor_pow9_le_ratio`;
3. `l581_coprime_six_prod_pow9_le`;
4. `l581_globalCap_of_orbit`;
5. `l581_pi_supercritical_count_escape_of_orbit`.

It deliberately creates no `Collatz.L<n>` claim surface.

Provenance as staged: ATTACK 70.4's correspondence note (byte original
digest `a84f560e…`), with the two CONVERGE-found cosmetic defects fixed at
RESOLVE 70.4 (the missing `+` in the displayed identity; the loose
induction-base sentence) and a sharp-constant addendum appended. The
candidate module bytes are unchanged.

## Exact cap interface

The target is the existing definition:

\[
\begin{aligned}
\operatorname{L581GlobalCap}(x,r) :\!\iff&
  \operatorname{Injective}(j\mapsto \operatorname{l581OddPoint}(x,r,j))
  \to{}\\
&\forall k\ge1,\quad
  \operatorname{l581OddP}(x,r,k)^9
  \le (1552/1000)^9(3k-2).
\end{aligned}
\]

`l581_globalCap_of_orbit` has type

```lean
∀ {x : ℕ → ℤ},
  (∀ n, 1 ≤ x n) →
  (∀ n, x (n + 1) = TInt 3 1 (x n)) →
  ∀ r : ℕ, L581GlobalCap x r
```

Thus:

- positivity and the exact `TInt 3 1` recurrence are the only exposed orbit
  premises;
- `r` is a parameter, not a hypothesis;
- the pairwise-distinct guard remains inside `L581GlobalCap`, exactly as in
  the existing target;
- no infinitude premise is exposed: `l581_tail_odd_times_infinite hpos hT r`
  derives it internally;
- the quantifier is every `k ≥ 1`;
- the exact rational constant and linear factor are definitionally pinned.

The staging kit's mutation legs (an exact-elaboration signature check,
and two negative controls replacing `1552/1000` by `1450/1000` and
`3k-2` by `3k-3`, both failing with a type mismatch) ran green at the
staging pass; their `.lean` bytes are not held in this tree, so a
fidelity auditor re-derives the controls from the signature above
rather than re-running kit files — every module this record otherwise
names lives under `lean/` and re-runs from the tree.

## Exact PI-core interface

`l581_pi_supercritical_count_escape_of_orbit` has precisely the four filed
PI-core premises:

1. `hpos : ∀ n, 1 ≤ x n`;
2. `hT : ∀ n, x (n + 1) = TInt 3 1 (x n)`;
3. `haper : ¬ L581EventuallyPeriodic x`;
4. `htame : L581TameCofinal x r W`.

Its conclusion is copied definition-for-definition from
`l581_pi_of_globalCap`: escape of `l581Nu`, then `l581S`, along
`(W+1)`-tame times, and eventual lower bounds for
`l581Psi x r (W+1)`.  The proof is the direct composition

```lean
l581_pi_of_globalCap hpos hT haper htame
  (l581_globalCap_of_orbit hpos hT r)
```

so no exposed L326 hypothesis remains.

## Proof-route deviation and derivation

The filed proof uses logarithms, an integral bracket, and a certified bound
on `e`.  The candidate proves the exact rational target by a stronger,
probability-free and analysis-free telescoping estimate.

For \(t\ge0\), direct expansion gives

\[
1-(1-9t)(1+t)^9
=45t^2+240t^3+630t^4+1008t^5+1050t^6+
720t^7+315t^8+80t^9+9t^{10}\ge0.
\]

Hence, when \(9t<1\),

\[
(1+t)^9\le(1-9t)^{-1}.
\]

Putting \(t=1/(3m)\) yields, for \(m\ge4\),

\[
\left(1+\frac1{3m}\right)^9\le\frac{m}{m-3}.
\]

Now let \(T\) be a nonempty finite set of positive odd integers coprime to
three. If \(|T|=n\), the resident counting lemma
`l581_card_le_of_coprime_six` gives
\(3n\le \max(T)+2\). Strong induction after removing the maximum therefore
gives

\[
\left(\prod_{m\in T}\left(1+\frac1{3m}\right)\right)^9
\le (4/3)^9(3n-2).
\]

The induction base (\(|T|=1\)) uses the direct estimate
\(1+1/(3M)\le4/3\) from \(M\ge1\) (oddness gives positivity); the ratio
lemma `l581_factor_pow9_le_ratio` (which needs \(m\ge4\)) enters only in
the induction step. In the step, write the remaining cardinality as
\(q\ge1\). Then \(\max(T)\ge3q+1\), and

\[
(3q-2)\frac{\max(T)}{\max(T)-3}\le3q+1,
\]

which is the telescoping cancellation.

For the orbit product there are two exhaustive cases.

- If \(3\nmid x_0\), all first \(k\) odd points form such a set, giving the
  stronger prefactor \(4/3<1552/1000\).
- If \(3\mid x_0\), positivity gives \(x_0\ge3\), so its factor is at most
  \(10/9\); every later odd point is coprime to three.  For \(k=1\) this
  closes directly.  For \(k\ge2\), the tail bound gives
  \[
  P_k^9\le(10/9)^9(4/3)^9(3(k-1)-2)
  \le(1552/1000)^9(3k-2).
  \]

This route proves the fixed target without the `Real.exp` or logarithmic
cast machinery. No novelty claim against the literature is made; it is a
bespoke formal strengthening of the filed proof route.

## Sign-site

The plan correctly declares the two-completion lens inapplicable to this
kernel-composition pose. Nonetheless, the arithmetic proof is not
sign-blind: the sole `+1` consumption is the resident theorem
`l581_oddPoint_not_three_dvd`. Its proof uses

\[
2^{d+1}x_{p+1}=3x_p+1
\]

between consecutive odd points, so divisibility of \(x_{p+1}\) by three
would force \(3\mid1\). The candidate consumes that theorem for every
odd-point index `j ≥ 1`. Replacing the recurrence by the minus-sign twin
invalidates this specific congruence contradiction.

## Kernel scope and exclusions

This candidate renders only L326's exact-rational GLOBAL CAP sentence and
its existing L581-PI consumption. It does **not** render:

- the analytic intermediate inequality with
  \((10/9)e^{1/3}(3k-2)^{1/9}\) as a separate kernel proposition;
- the logarithmic restatement;
- L326's `≥ 41` window form;
- corollaries (i), (ii), (iv), or (v);
- the full L581 card, including its mechanical-word corollary.

Clause (iii) is consumed only through the already-landed
`l581_clause326iii_of_globalCap` and `l581_pi_of_globalCap` bridge chain.
Accordingly this is plain kernel content, not an L326 or L581 claim triple,
and it warrants no tier assertion.

## Sharp-constant addendum (CONVERGE 70.4 new work, RESOLVE-verified)

`GlobalCapSharp.lean` proves the same guarded inequality at the strictly
smaller constant `40/27` (`l581_globalCap_sharp_of_orbit`) and recovers the
filed `L581GlobalCap` from it (`l581_globalCap_of_orbit_via_sharp`),
exhibiting the discharge as factoring through a strictly stronger bound.
The route is the discharge proof with its final widening removed: the
constant step is the exact equality \((10/9)^9(4/3)^9=(40/27)^9\).

`SharpHeadroom.lean` certifies the headroom in the kernel:
`l581_four_thirds_lt_exp_third` (\(4/3<e^{1/3}\), the strict tangent-line
bound at \(1/3\)) and `l581_sharp_constant_lt_filed_analytic`
(\(40/27<(10/9)e^{1/3}\)) — so L326's filed analytic constant is provably
not sharp. Bounded exact search over the extremal coprime-to-six
configurations (an authoring-run computational probe, evidence only) puts
the true constant at exactly \(4/3\), attained at \(k=1\),
\(T=\{1\}\); the obstruction to reaching \(4/3\) by this lemma stack is
recorded below. The two sharp modules are plain-namespace
kernel content with zero claim surface, same as the candidate; they render
no additional filed sentence and warrant no tier assertion.

## Obstruction record: \(40/27 \to 4/3\)

Where the current lemma stack stops, stated exactly:

In case \(3 \mid x_0\) the route bounds the head factor by \(10/9\) and
the coprime tail of size \(k-1\) by \((4/3)^9(3k-5)\). Reaching
\((4/3)^9(3k-2)\) would need \((10/9)^9(3k-5) \le 3k-2\); since
\((10/9)^9 = 10^9/9^9 = 2.5812\ldots\), this holds only for \(k \le 2\)
and fails for every \(k \ge 3\).

The natural repair — extending the coprime packing lemma to sets with at
most one multiple of 3 — does not telescope: for such a set of size
\(n\) the counting lemma only gives \(\max \ge 3n-5\), while the
max-removal step needs \(\max \ge 3n-2\). A deficit of exactly 3
remains, and weakening the target to \((4/3)^9(3n+1)\) reproduces the
same deficit one step later (it needs \(\max \ge 3n+4\) and has
\(3n-2\)).

Closing this needs a genuinely sharper accounting of what including the
3-divisible point costs in slots — new mathematics, not a mechanical
extension. It is NOT attempted and is NOT claimed.

## Standing

**Candidate proof, kernel-checked, survived the authoring chain's two
independent adversarial passes, each with a fresh-clone re-gate — same-chain
scrutiny, not a tier.** The non-author whole-statement fidelity judgment is
separate and not asserted here. No tier is asserted; the L326 and L581 tier
cells are untouched by this record.
