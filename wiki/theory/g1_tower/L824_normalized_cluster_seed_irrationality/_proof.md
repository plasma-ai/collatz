---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof
title: "Normalized finite clusters and a near-critical family"
desc: |
  Rationality gives an exact fixed-denominator normalized tail.
  A finite-unit argument bounds its next-cluster error by its
  symbolic height. Arbitrary bounded rounding choices then give
  a quadratic-position DIV*/TENDING family with irrational seeds.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Normalized finite clusters and a near-critical family

This is the author proof of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]],
by Plasma AI. Use the card's literal word and carry conventions.
Write A_k=O_(r_k) and

```text
S_n = C_n/3^O_n
    = sum_(t<n) w_t 2^t/3^O_(t+1),
P_n = 3^O_n/2^n,           Xhat_n=P_n(1+S_n).
```

The alphabet is binary, so S_n≥0. All heights below are ordinary
absolute multiplicative Weil heights; h_2 denotes their base-two
logarithm. The proof consumes
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]] over Q at 2.

## 1. The rational tail has a fixed denominator after normalization

The [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_proof|literal
telescope]] gives

```text
X_j = 2^r_(j+1)/3^A_(j+1),   Y_j=2^(r_j+d_j)/3^A_(j+1),
-nu=1+sum_(j>=0)(X_j-Y_j),   F_k=sum_(j>=k)(X_j-Y_j),
v_2(F_k)=r_k+d_k.
```

At r=r_k the finite telescope yields

```text
F_k = -nu-S_r-2^r/3^A_k,
Z_k = -3^A_k F_k/2^r
    = (3^A_k nu+C_r+2^r)/2^r.                         (1)
```

Suppose nu=a/b is rational in lowest terms, with b>0. Since nu
is a 2-adic integer, b is odd. By the valuation just displayed,
the integer

```text
a 3^A_k + b C_r + b 2^r
```

is divisible by 2^r. Thus the denominator of Z_k divides the
fixed integer b. The absolute value of its numerator over b is
at most

```text
|a| P_r + b C_r/2^r + b
  <= max(|a|,b) Xhat_r + b.
```

For a constant C_nu independent of k, this proves

```text
H(Z_k) <= C_nu(1+Xhat_r),
h_2(Z_k) <= B_k + O_nu(1).                             (2)
```

No integer realization is assumed. The divisibility follows from
rationality and the 2-adic identity. Z_k is nonzero, because F_k
has its stated finite valuation.

## 2. Fixed-dimensional approximation after cancellation

Fix J≥1 and set

```text
ell_k = r_(k+J)-r_k,      e_k=ell_k+d_(k+J).
```

Normalize the next J pairs by 3^A_k/2^r_k:

```text
U_j = 2^(r_(j+1)-r_k)/3^(A_(j+1)-A_k),
V_j = 2^(r_j+d_j-r_k)/3^(A_(j+1)-A_k),
                    k<=j<k+J.
```

They are nonzero {2,3}-units of positive height, and

```text
h_2(U_j), h_2(V_j) <= (log_2 3) ell_k.                  (3)
```

The tuple `(Z_k,U_k,V_k,...,U_(k+J-1),V_(k+J-1))`, with
coefficients `(1,1,-1,...,1,-1)`, has signed sum

```text
-3^A_k F_(k+J)/2^r_k,
```

whose exact 2-adic valuation is e_k. Every subsum containing Z_k
is the negative normalized infinite tail after deletion of some
selected signed terms. The remaining least valuation is unique,
so the subsum is nonzero. This argument treats both signs together.

Suppose `limsup e_k/B_k>1`, with B_k→∞ as assumed. Choose ε>0
so that `e_k>=(1+2ε)B_k` on an infinite subsequence. By (2),
eventually on that subsequence

```text
h_2(Z_k) <= (1+ε)B_k <= (1-a)e_k,
a = ε/(1+2ε)>0.
```

The scalar-product height of the tuple therefore satisfies

```text
hhat_2 <= [1+2J log_2(3)] e_k = M e_k.
```

Choose δ=a/(2M)>0. Then

```text
e_k > h_2(Z_k)+δ hhat_2,
```

which is the source theorem's strict approximation inequality.
Take S to contain infinity, 2, 3 and the primes dividing b.
Equation (1) makes Z_k an S-integer; all other entries are exact
S-units. The nonvanishing conditions were proved above.

These tuples are infinitely many distinct tuples: their nonzero
signed errors tend to zero because e_k→∞. A finite set of tuples
could not have that property. The published theorem gives a
contradiction. Hence every fixed J has `limsup e_k/B_k<=1`.

## 3. Arbitrary choices in a near-critical family

Put alpha=log_2(3), c=alpha−1 and, independently for every j≥0,

```text
d_j=j+6,
epsilon_j in {1,2},
g_j=floor(c d_j)-epsilon_j.
```

Since `3^2>2^3` and `3^5<2^8`, one has `3/2<alpha<8/5`.
In particular g_j≥1. If

```text
E_j=A_j alpha-r_j,
```

then

```text
E_(j+1)-E_j=c d_j-g_j
            = {c d_j}+epsilon_j in [1,3),
j <= E_j < 3j       (j>=1),           E_0=0.            (4)
```

The negative seed contribution of run j at the real place is

```text
2^(-E_j) [1-(2/3)^d_j] <= 2^(-j).
```

Thus 0≤S_n≤2 at every position. At run starts P=2^E_j, so

```text
E_j <= B_j <= E_j+2 < 3j+2       (j>=1).               (5)
```

In particular B_j→∞. The product P_n increases along each
one-run and decreases along its following zero-gap. Its minimum
on that block is at one of the two run starts. By (4), P_n→∞
at all positions, and Xhat_n≥P_n→∞. This is DIV* directly.

For J=2,

```text
ell_j = d_j+g_j+d_(j+1)+g_(j+1)
      > alpha(2d_j+1)-6,
e_j = ell_j+d_(j+2)
    > (2alpha+1)d_j+alpha-4
    > 4j+21.
```

Together with (5), this gives
`liminf e_j/B_j >= 4/3>1`. Section 2 excludes a rational seed
for every choice sequence.

There are continuum many distinct words: their successive gap
lengths recover the epsilon sequence. This is a size statement,
not a substitute for the per-word proof.

## 4. Literal TENDING membership and the remaining complement

At run start r_j put b_j=3d_j−2r_j, the absolute score used in
the pd comparison. Define

```text
Q_j=3d_(j+1)-2g_j,
D_j=5d_j-Q_j=2d_j+2g_j-3.
```

Here D_j>0 and its sum diverges. Also

```text
Q_j > (5-2alpha)d_j+3 > 0,       Q_j -> infinity.
```

Consequently b_(j+1)−b_j=−D_j<0: all future anchor scores
strictly decrease. Inside a one-run the absolute score decreases
by five at each position. At a zero it equals −2t. If h is the
remaining one-depth in run j, its score is
`5h-2(r_j+d_j)`, while the next anchor's score is
`Q_j-2(r_j+d_j)`. That anchor dominates the preceding zero-gap.
It is also the largest later anchor score. Hence

```text
pd(t) in run j if and only if 5h>=Q_j;
no zero position is pd.
```

This is the full suffix comparison, not a finite-prefix census.
Since Q_j→∞, every sufficiently late pd position has depth
greater than any prescribed V. This proves TENDING with its
literal implication quantifier.

Finally

```text
A_j=j(j-1)/2+6j,
r_j=alpha A_j-E_j=(alpha/2)j^2+O(j).
```

Every fixed-J start ratio therefore tends to one. L823's
position-ratio exclusion does not cover this family; the
normalization in Section 1 is essential to the stated extension.

## 5. Strict subcriticality on all one-windows

The family also lies on the unbanked side of the
[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit-forcing
deficit partition]]. This follows directly from its defining
rounding, without a finite-density estimate.

Since `1/2<c<3/5`, for every real x,

```text
{x}+{x+c} >= min(c,1-c) > 2/5.
```

The d_j are consecutive integers. Pairing their fractional parts
in (4) therefore gives, for j≥1,

```text
E_j >= j+(2/5)floor(j/2) > (6/5)j-2/5.
```

An all-one window starting at t=r_j+l has length
`1<=L<=d_j-l`. Its density-only deficit satisfies

```text
delta_hat(t,L) = floor(alpha O_t)-t-L
              >= E_j-d_j-1
               > j/5-38/5.
```

The exact carry-aware deficit is

```text
delta(t,L) = floor(log_2(3^O_t+C_t))-t-L.
```

Because 0≤S_t≤2, one has
`0<=delta-delta_hat<=2`. Thus both deficits tend to positive
infinity on every sequence of all-one windows whose starts tend
to infinity. This proves the final clause of the card and shows
that the exclusion is not just an application of the previously
held supercritical-window argument.

## 6. A surviving DIV*/TENDING class

For a precise boundary, retain the arbitrary choices epsilon_j
and gap rule, but take

```text
d_j=floor(log_2(j+1))+6.
```

These depths tend to infinity and satisfy
`d_j<=d_(j+1)<=d_j+1`. The rounding identity (4) still gives
`j<=E_j<3j`, and the real block sum is still bounded by
`sum 2^(-j)=2`. Therefore DIV* holds and
`j<=B_j<3j+2` for j≥1.

The suffix-score computation remains valid with

```text
Q_j=3d_(j+1)-2g_j > (5-2alpha)d_j -> infinity,
D_j=5d_j-Q_j >= 2d_j+2g_j-3 > 0.
```

It proves TENDING by the same complete suffix comparison.
Every all-one window beginning in run j has
`delta_hat>=E_j-d_j-1>=j-d_j-1`, tending to infinity;
the carry-aware deficit is larger. Thus strict subcriticality
also holds.

For every fixed J the distance to the next endpoint after J runs
is O_J(log j), whereas B_j≥j. Its ratio to B_j tends to zero.
Consequently the implication “DIV*/TENDING forces a sufficient
fixed-cluster margin” is false on an explicit family. The family
contains arbitrary independent gap choices; no periodicity
assumption has been inserted.

The theorem does not determine the seeds of this surviving
family. A general horn argument needs additional arithmetic
information or a different way to group the word; enlarging one
fixed cluster cannot settle this boundary.
