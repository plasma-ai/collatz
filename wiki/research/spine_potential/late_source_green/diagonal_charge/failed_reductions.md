---
name: research/spine_potential/late_source_green/diagonal_charge/failed_reductions
desc: "Height/time weighting, core convolution and progression selection separate valid conditional tools from false shortcuts."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# research/spine_potential/late_source_green/diagonal_charge/failed_reductions

***

Use the original scalar window transfer G and N_p of
[[theory/spine_potential/L8974_fractional_window_norm/_index|the fractional-window payment]],
with p=7/5 and q=7/2. The heavier height/time-weighted reduction is
valid conditionally but asks for more than the diagonal consumer needs.

## Valid Holder reduction and its true occupation

For b=gamma=3/10, theta=p(s+b)=77/100 and r=gamma p=21/50, put

```text
Lambda=sum_g(g+1)^r sum_y y^(bp)(G^g v(y))^p.
```

Spatial Holder over dyadic bands has a finite constant C_b because
bq>1. Generation Holder then gives

```text
sum_g N_p(G^g v) <= C_b zeta(gamma q)^(1/q) Lambda^(1/p),
gamma q=21/20>1.
```

These are extended nonnegative sums, not a proof of Lambda finiteness.
For original m, let d(x)=[lambda_ell(x)(x)x/R(x)]^s and
D_g(m)=product_(i<g)d(R^i m). Exactly,

```text
lambda_tau_g(m)^s=D_g(m)(R^g(m)/m)^s,
Psi(m)=m^(-sp)sum_g(g+1)^r D_g(m)^p (R^g(m))^theta.
```

Dropping D_g makes all-generation occupation infinite for every
original band, as
[[theory/spine_potential/L10841_undamped_window_occupation/_index|the powers-of-two counterexample]]
proves. The repaired occupation is

```text
N_D(K,H)=sum_(m in B_K)2^(p v3(m+1))
              sum_(g:R^g(m) in B_H)(g+1)^r D_g(m)^p,
sum_(m in B_K)v(m)^p Psi(m)
 <=2^(-21K/10)sum_H 2^(theta(H+1)) N_D(K,H).
```

No uniform bound on this corrected quantity is established. Omitting
D_g only on a finite distinct prefix does not provide a bound on the
number of generations or its maximum height. An excursion lower bound
must likewise retain positive carry. If the diagonal part of Lambda
is finite and X is a distinct prefix's largest sampled state at
generation j, its exact term and the integer carry bound give

```text
X^(1+4b) <= C m v(m)^(-4)
           (j+1)^(1/6-4gamma)[log_2(X+1)]^(1/6).
```

Since gamma>1/24, the generation factor is at most one. Thus the
conditional sampled maximum exponent at b=3/10 is 30/11 plus an
arbitrary positive slack, with an additional log_2 3 factor for
intermediate ordinary states. This is not an unconditional bound.

## Core repair

Pointwise finite total mass does not by itself pay the generation
weight: a_g=(g+1)^(-101/100) is summable, whereas
sum_g(g+1)^(21/50)a_g^(7/5)=sum_g(g+1)^(-497/500) diverges.
This is a counterexample to the inference, not an actual orbit.

For the original sum of N_p norms, the finite core is already paid
by the pointwise full-cycle bound. Apply the Holder reduction only
outside it. Alternatively exterior Lambda pays core Lambda: write
the finite-core law as c_(g+1)=Q c_g+J e_g. Each directed cycle of Q
is an actual positive T return with multiplier below one, so Q has
spectral radius below one. Positive carry and Holder bound incoming
core mass by a constant times the exterior weighted p norm, since
(s+b)q=77/40>1. Convolution by Q^j is bounded even with generation
weights because a geometric sequence times (j+1)^gamma is summable
and (g+j+1)^gamma<=(g+1)^gamma(j+1)^gamma. No exit is killed.
This is a conditional core payment, not an exterior estimate.

## Actual first members and source multiplicity

The exact progression T^K(a+2^K j)=T^K(a)+3^o j permutes every
complete block of next parity residues. The
[[theory/spine_potential/L10842_first_progression_member_flat_bound/_index|81809 witness]]
shows why its actual j=1 member cannot be replaced by that mean.
The complete weighted second-window comparisons at K=4,8,12,16 have
approximate actual/flat ratios 0.679806,1.29447,0.877274,0.542303.
Even a whole finite band can exceed the proposed comparison. An
eventual or compensated source-paid version remains open.

Capacity estimates on distinct current states do not control original
source multiplicity: 12 and 13 both satisfy R(m)=5. Finite parity
capacity alone also permits persistent climbing subsets after
enlarging their occupied bands. Actual source-correlated selection,
not the complete-residue law alone, is the missing input.

The full merged-norm route has an additional unpaid collective
future. A crude normalized-capital Holder bound replaces b_g(y)^p
by Z_K^(p-1) times the sum of the diagonal amplitudes. With normalized
capital Z_K=O(2^(-K/2)), its height bound already gives the expanding
initial scale 2^((theta-p/2)K)=2^(7K/100). This crude loss is not an
impossibility theorem for sharper collision or ancestry estimates.
The [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|linear diagonal consumer]]
avoids needing that merger estimate on its own route to L529.

Finally, local normalized damping cannot pay the signed positive
growth reward. For m=2^(K+1)-1, R(m)=2*3^K-1 and lambda=(3/2)^K,
while d(m)^p tends to one. The capital loss is of order 1/m times
that capital, whereas the growth reward increases. The original
priced atom still decays with K, so aggregate source compensation
remains possible. The exact two-window charge retains that price.
