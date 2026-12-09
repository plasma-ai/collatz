---
name: theory/g2_divergence/L13587_multiblock_subspace_separation
desc: |
  Multi-block (K + 1)-variable Subspace Separation Lemma for {2, 3}-scaled
  sums d = sum_(m=1)^k c_m d_m (1 <= k <= K) with zero minimum separation
  between blocks, conditional on Schlickewei's finite-place Subspace Theorem
  (as stated by Corvaja-Zannier 2005) at S = {inf, 2, 3}. Non-effective.
tags: []
sources: []
id: L13587
statement: |
  Fix an integer K >= 1 and positive reals C > 0, eps > 0. Write
  ||x|| = min_(n in Z) |x - n| for distance to the nearest integer and
  |z|_p = p^(-v_p(z)) for p in {2, 3}. Assume Schlickewei's finite-place
  version of Schmidt's Subspace Theorem, as stated by Corvaja and Zannier
  (2005), in dimension at most K + 1 at S = {inf, 2, 3}. Then there exists a threshold
  B_0 = B_0(K, C, eps) (not effective) such that for every real B >= B_0 the
  following holds.
  Let Q = 2^(e_2) > 1 and P_3 = 3^(e_3) > 1 (e_2, e_3 >= 1 integers) satisfy
  Q P_3 <= 2^(C B), put theta = Q'/Q where Q' in [0, Q) is the inverse of
  P_3 modulo Q, and let H_0 >= 1 be real. Let 1 <= k <= K, let
  c_1, ..., c_k be positive integers of the form 2^(a_m) 3^(b_m)
  (a_m, b_m >= 0 integers), let D_1, ..., D_k >= 1 be real, and let
  d_1, ..., d_k in Z satisfy 0 < |d_m| <= D_m for all 1 <= m <= k, together
  with:
  (1) prod_(m=1)^k D_m <= 2^(-eps B) H_0,
  (2) max_(1 <= m <= k) (c_m D_m) <= 2^(-eps B) min(Q, P_3).
  Put d = sum_(m=1)^k c_m d_m. If ||theta d|| <= 1/H_0, then d = 0.
  No minimum gap between the scales c_m is required.
  [map: pure Diophantine approximation]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:02:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13587_multiblock_subspace_separation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13587_multiblock_subspace_separation/_proof|_proof]]: Proof of L13587: inductive auxiliary exclusion P(k) using the finite-place
rational Subspace Theorem in dimension k + 1 at S = {inf, 2, 3}, and
deduction of multi-block separation from P(k).

[[theory/g2_divergence/L13587_multiblock_subspace_separation/evidence/_index|evidence/]]: Pure-Python exact checks for L13587: {2, 3}-free part identities,
inductive subspace-elimination algebra, finite-B multi-block separation
for K = 2 and K = 3, and a load-bearing hypothesis-(2) negative control.

***

**For any fixed number of blocks $K\ge1$, a nonzero $\{2,3\}$-scaled sum
$d=\sum_{m=1}^k c_m d_m$ cannot land within $1/H_0$ of an integer under
multiplication by $\theta=P_3^{-1}\bmod Q$ divided by $Q$ once
$\prod D_m\le 2^{-\varepsilon B}H_0$ and $\max c_m D_m\le 2^{-\varepsilon B}\min(Q,P_3)$,
with no minimum separation required between blocks.**

## Statement

Fix an integer $K\ge1$ and positive reals $C>0$, $\varepsilon>0$. Write
$\|x\|:=\min_{n\in\mathbb Z}|x-n|$ for the distance to the nearest
integer and $|z|_p:=p^{-v_p(z)}$ for $p\in\{2,3\}$.

**Claim.** Assuming Schlickewei's finite-place version of Schmidt's
Subspace Theorem, as stated by
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]],
in dimension at most $K+1$ at $S=\{\infty,2,3\}$, there exists
$B_0=B_0(K,C,\varepsilon)$ (not effective) such that for every real
$B\ge B_0$ the following holds.

Let $Q=2^{e_2}>1$ and $P_3=3^{e_3}>1$ ($e_2,e_3\in\mathbb Z_{\ge1}$)
satisfy $Q P_3\le 2^{CB}$, put $\theta=Q'/Q$ where $Q'\in[0,Q)$ is the
inverse of $P_3$ modulo $Q$, and let $H_0\ge1$ be real. Let
$1\le k\le K$, let $c_1,\dots,c_k$ be positive integers of the form
$2^{a_m}3^{b_m}$ ($a_m,b_m\in\mathbb Z_{\ge0}$), let
$D_1,\dots,D_k\ge1$ be real, and let $d_1,\dots,d_k\in\mathbb Z$
satisfy $0<|d_m|\le D_m$ for all $1\le m\le k$, together with:

1. $\displaystyle\prod_{m=1}^k D_m\le 2^{-\varepsilon B}H_0$,
2. $\displaystyle\max_{1\le m\le k}(c_m D_m)\le 2^{-\varepsilon B}\min(Q,P_3)$.

Put $d=\sum_{m=1}^k c_m d_m$. If $\|\theta d\|\le 1/H_0$, then **$d=0$**.

## What it says

**Multi-block separation with zero inter-block gap.** Earlier
separation lemmas in the band-residence line (such as Lemma 6.1 of
`L13504` and Step 6 of
[[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving report]])
applied the two-variable Subspace Theorem to one block at a time,
forcing separate-moment Hölder decompositions across blocks. By lifting
the congruence $Q\mid(P_3 r_0-\sum_{m=1}^k c_m d_m)$ to the
$(k+1)$-dimensional vector $(U,T_1,\dots,T_k)=(P_3 r_0,-c_1 d_1,\dots,-c_k d_k)$
and applying the Subspace Theorem at $S=\{\infty,2,3\}$ inductively on
$k\le K$, the claim separates multi-block sums jointly with no minimum
gap between the scales $c_m$.

**Role of $d=0$ and Terras injectivity.** The statement concludes $d=0$
rather than $d_1=\dots=d_k=0$, because adjacent $\{2,3\}$-scaled blocks
can cancel ($c_1 d_1+c_2 d_2=0$) without violating hypotheses (1)–(2).
In applications to Collatz parity numerators
([[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]]),
Terras's bijection forces $d=C(u)-C(u')=0\iff u=u'$.

## What it does not give

- **No effective threshold $B_0(K,C,\varepsilon)$.** The Subspace
  Theorem yields finitely many proper rational subspaces without
  computing their defining coefficients or heights.
- **No uniformity as $K\to\infty$.** Because the dimension $K+1$ of the
  Subspace Theorem application must be fixed in advance, the lemma does
  not cover growing block counts $K\to\infty$ with $B$ (sublinear-run
  regimes).
- **Hypothesis (2) is load-bearing.** Allowing $c_m D_m\ge P_3$ lets
  $d=P_3 b$ satisfy $\|\theta d\|=|b|/Q\le 1/H_0$ with $d\ne0$ (for
  $|b|\le Q/H_0$), as verified by the negative control in
  `evidence/main.py`.

## What was on file and what is new

- **On file:** two-variable Subspace Theorem separation for a single
  block in
  [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]],
  [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]],
  and Step 6 of
  [[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving report]].
- **New here:** the inductive $(K+1)$-variable multi-block separation
  lemma for arbitrary fixed $K\ge1$ with zero minimum gap between
  blocks.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`, and
`wiki/research/g2_divergence/band_residence/` for multi-block Subspace
separation, `P(k)`, and `c_m d_m`. Only single-block ($k=1$) separation
was on file.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the induction and subspace elimination line by
line on 2026-12-07 (`refutation-failed`).

**Dependency roles.** Imports Schlickewei's finite-place version of
Schmidt's Subspace Theorem, as stated by
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]]
(printed p. 741; library status: claims checked, proof not verified) in
dimension at most $K+1$ at $S=\{\infty,2,3\}$. No corpus claim cards
are consumed.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13587_multiblock_subspace_separation/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (subject to the published-import standing of Corvaja–Zannier
  2005).
- [ ] Investigate whether quantitative Subspace bounds permit slowly
  growing $K=K(B)$ under structured block geometries.
