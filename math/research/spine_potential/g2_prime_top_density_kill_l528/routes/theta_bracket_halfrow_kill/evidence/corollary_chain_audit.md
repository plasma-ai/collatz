---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/theta_bracket_halfrow_kill/evidence/corollary_chain_audit
title: "Whole-chain audit of Corollary B"
desc: |
  Refutation-first audit of the tier-0 candidate proof of Corollary B
  (not a result of record), composing the audited Theorem A' with the
  inherited bounds over the certified finite record.
tags: []
sources: []
created: 2026-07-31T00:48:17Z
updated: 2026-09-17T15:18:18Z
---

# Whole-chain audit of Corollary B

***

This is a refutation-first audit of a tier-0 candidate proof, not a result of
record.  It composes the already-audited Theorem A′ with the inherited
theta-bracket, parity-conversion, height-envelope, firing, and seed-cylinder
legs.

## Outcome first

The extended nonrealizability argument for each fixed
`0 < theta < 1/2` survives, but not literally as written.  The ground page's
claim that `F_theta(x)` is nonintegral at every positive integer for every
real `theta` is false.  A concrete admissible exceptional parameter is given
below.  Replacing

```
epsilon(x) in (0,1),     rho_j - (j-1)^theta in (c-,c+)
```

by

```
epsilon(x) in [0,1),    rho_j - (j-1)^theta in [c-,c+)
```

repairs the whole chain.  The upper strip, which is the only side consumed by
the height envelope, is unchanged.  The lower strip remains strong enough for
NT and carry convergence.  Lemma AS also admits `epsilon=0`, since
`Lambda(x,0)` is equal to `Lambda(x,t)` for every sufficiently small positive
`t` (there are only finitely many coordinates).

Thus this audit supports a **candidate proof after an explicit endpoint
repair**, not the page's strict-comparison sublemma verbatim.

## Exact counterexample to the strict-comparison sublemma

Put

```
mu = log_2(3),  lambda = mu-1,  beta = 2-mu,
R = 19 mu - 29,  theta = log_10(R).
```

The following are exact integer-power comparisons.

1. `3^19 > 2^30`, so `19 mu > 30` and `R > 1`.
2. `3^57 < 2^91`, so `57 mu < 91` and `R < 4/3`.
3. `4^8 < 10*3^8`, so `(4/3)^8 < 10`; hence
   `0 < theta < 1/8 < 1/2`.
4. `9^8 > 2*8^8`, so `alpha=log_2(9/8)>1/8>theta`.

Consequently
`x0=(theta/alpha)^(1/(1-theta))<1`, and the construction has `J0=2`.
But `10^theta=R`, and therefore, exactly,

```
F_theta(10)
 = (R + 10 beta)/lambda
 = ((19mu-29) + (20-10mu))/(mu-1)
 = 9.
```

So this is an integer hit in the post-seam range `10 >= J0`.
`exceptional_theta.py` checks the four integer certificates and records
non-certifying decimal orientations in `exceptional_theta.json`.

The error in the page's proof is the phrase “if `x^theta` is irrational the
right side is transcendental (Gelfond--Schneider, `x^theta` algebraic
irrational).”  For an arbitrary real `theta`, `x^theta` need not be algebraic.
The same issue affects the blanket strictness assertion for
`A mu-B` versus `x^theta`.  For the rational parameters used by the executable
word generator (`1/4` and `2/5`), the stated Gelfond--Schneider dichotomy is
valid; the defect is in the universal real-parameter prose.

## Repaired dependency chain

### 1. Word and strip

For `j >= J0`, the derivative bound still gives
`0 < F_theta(j)-F_theta(j-1) < 1`; this needs no nonintegrality assertion.
Thus the ceiling increments are in `{0,1}`.  Telescoping gives, without any
endpoint assumption,

```
a_j = ceil(F_theta(j-1)) + Delta0,
delta_j = ceil(F_theta(j-1))-F_theta(j-1) in [0,1),
rho_j = (j-1)^theta + (lambda*Delta0-beta) + lambda*delta_j.
```

Hence the repaired strip is `[c-,c+)`.  It still implies
`rho_j -> infinity`, `sum 2^(-rho_j)<infinity`, and the stated positive carry
series convergence.  Eventual periodicity would change `rho` by a fixed
nonzero amount per period (nonzero by unique factorization), contradicting
the unbounded sublinear strip.  Thus the word is aperiodic.

### 2. Theorem A′ at an endpoint

At an exceptional integer start, the actual parameter in the label is
`epsilon=0`.  For fixed `x`, choose positive `t` smaller than every positive
fractional part among the finitely many `G_i(x)`.  Integer coordinates satisfy
`ceil(G_i-t)=ceil(G_i)`, and noninteger coordinates do too for this choice.
Therefore `Lambda(x,0)=Lambda(x,t)` belongs to the same arc-label set used by
Lemma AS.  The arc-sharing count and the near/far split require no new label.

The audit in `audit.md` found the separate `x=n-1` one-slice error.  Assigning
the start `n=X0` to the near part and beginning the far part at `n=X0+1`
repairs it within the displayed `J0+1` allowance.  Consequently, for each
fixed `theta <= 1/2`,

```
p_depth(q) = O_theta(q^2).
```

The report's literal small-`q` sentence
`X0 <= (2q)^(1/(1-theta))` forgets the `max(J0,...)`; the safe bound is
`X0 <= J0+(2q)^(1/(1-theta))`.  This changes only a theta-dependent constant
and not the quadratic conclusion or Corollary B.

### 3. Parity conversion

A gap-one depth block has parity form `1^(d_j)0` and length `d_j+1` in
`{2,3}`.  A length-`K` parity factor is determined by:

- its offset (at most three choices) in the opening block; and
- at most `ceil(K/2)+1` consecutive depth letters.

Starts before the fixed `J0` seam contribute at most the finite parity length
of that prefix, bounded by `3(J0+1)`.  Hence

```
p_w(K) <= 3 p_depth(ceil(K/2)+1) + 3(J0+1) = O_theta(K^2).
```

The conversion is one-way in the correct direction: collisions between
descriptions only reduce the parity-factor count.

### 4. A hypothetical realization has the required envelope

Let its initial mantissa be `M`.  The exact positive-carry recurrence gives

```
m_j = 2^(rho_j+d_0-d_j) (M+S_j)
    <= 2^(rho_j+1) (M+S_infinity),
```

because `d_0=2` and `d_j>=1`.  For `j>=J0`, the repaired upper strip yields

```
m_j <= 2^((j-1)^theta+c+ +1) (M+S_infinity).
```

Within block `j`, every orbit value satisfies
`x_n+1 <= 3^(d_j)m_j <= 9m_j`.  Each completed block consumes at least two
parity positions, so `j <= n/2`.  This gives

```
x_n+1 <= C(theta,M) 2^((n/2)^theta)
```

on the tail.  Enlarging `C(theta,M)` over the finitely many pre-seam positions
gives a nondecreasing envelope on all `n`.  This finite enlargement is safer
than relying on the ground page's displayed constant at pre-seam positions
and has no asymptotic cost.

### 5. Firing contradiction and cylinder conclusion

If a positive orbit revisits a value, determinism makes its parity word
eventually periodic.  Because zeros delimit the recurring gap-one blocks, the
depth word would then be eventually periodic, contradicting Step 1.  The
orbit is therefore pairwise distinct.

L260(T1)'s tier-0 parity-residue bijection gives the firing inequality

```
2^K+2 <= Phi(p_w(K)).
```

With the envelope above and `p_w(K)=O_theta(K^2)`,

```
log_2 Phi(p_w(K)) = O_theta(1)+O_theta(K^(2theta)) = o(K)
```

for `theta<1/2`, contradicting the firing inequality for all sufficiently
large `K`.

Finally, the nested full-cylinder representatives are nondecreasing.
Boundedness would make them eventually constant at a positive integer
realizing every prefix, which was just excluded.  Thus `(r_N)` is unbounded.
The filed lane-closure equivalence then gives unbounded `(rbar_N)` and a
non-positive-integer 2-adic seed.  This last equivalence is elementary but is
currently inherited at tier-0 composition strength, so the conclusion stays
candidate-grade.

## Remaining risks

1. This is an author audit, not an independent verification and not a tier
   promotion.
2. Theorem A′'s simultaneous-collision perturbation remains a concise
   mathematical argument rather than a formal proof assistant artifact.
3. The exact finite-depth floor formula advertised after Corollary B was not
   re-derived here; only the qualitative nonrealizability/seed-escape chain
   was audited.
4. Nothing here approaches a kill of the whole G2′ residual.  It excludes the
   explicit theta-bracket family for `theta<1/2`.
