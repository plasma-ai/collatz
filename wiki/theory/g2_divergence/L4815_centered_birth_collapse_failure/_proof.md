---
name: theory/g2_divergence/L4815_centered_birth_collapse_failure/_proof
desc: "Author proof of L4815: On source 1, a centered residual direction captures a vanishing fraction of the exact Schur gain over long windows from cut 4, whereas one separated lag pair keeps positive gain."
tags: []
sources: []
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# theory/g2_divergence/L4815_centered_birth_collapse_failure/_proof

***

The block notation uses K as the old-by-new cross matrix, so
z=K* q_o. This adjoint convention applies throughout. Minimizing the
original quadratic form over the old coefficients with a fixed new
vector d gives exactly

```text
b_o + 2 Re(z* d) + d* Sigma d.                         (1)
```

Taking d=-tau z and optimizing tau gives tau=||z||^2/(z*Sigma z),
gain g_c=||z||^4/(z*Sigma z), and old coefficients
q_o+tau A_o^(-1)Kz. Positivity and Cauchy-Schwarz give 0<=g_c<=Gamma.
Thus this is a paid original-graph trial, not an uncentered proposal.

Put B=2M. The old support at cut 4 is {0,(1,1),(-1,-1)} at every r.
Write a=1+2lambda M and c=lambda M. Its Gram matrix at B is

```text
A_o = [[a,c,c],[c,a,0],[c,0,a]],
q_(o,0)=a/(a^2-2c^2),
q_(o,+)=q_(o,-)=-c/(a^2-2c^2).                         (2)
```

In particular b_o tends to 1. Let H=H_(B,r)=O(log B) and
ell=floor(H/2). The exact source autocorrelation, for positive h<B,
is B-h for (h,0) with h even, (B-h+1)/2 for (h,1) with h odd,
and (B-h-1)/2 for (h,-1) with h odd. It vanishes otherwise.
The selected odd columns have spatial difference 1, and negatives
are reflected. From (2), for a new positive even h,

```text
z_h=lambda(B-h)(q_(o,0)+q_(o,+));
z_h=lambda(M-(h-1)/2)(q_(o,0)+2q_(o,+))  for odd h>=3. (3)
```

Negative components agree. The even components are 1+O_r(H/B),
and the odd ones O_r(1/B). The limiting Schur entries for the
even columns indexed by 2j,2l, 0<|j|,|l|<=ell, are

```text
Sigma_(j,l)=1_(j=l)+1+
              4lambda min(|j|,|l|) 1_(jl>0).         (4)
```

To obtain (4), the old regression A_o^(-1)K for an even column
tends to the old constant column. Subtracting it from s^(2j)
multiplies each of the two spatial cycle blocks by z^j-1, z=s^2.
Initial and terminal blocks have same-sign overlap min(|j|,|l|)
and opposite-sign overlap zero. Their two endpoints and two spatial
states give the factor four. The unweighted regression cost supplies
the extra 1 in (4), besides the new-column identity matrix.

These limits suffice with growing H. Indeed each K entry is one
of lambda(B-h) or lambda(B-h+1)/2, or zero. Formula (2) and the
explicit inverse of this three-by-three matrix give a regression
error O_r(H/B), uniformly for h<=H. Substitution into D-K*A_o^(-1)K
gives an entry error O_r(H^2/B) in (4). The remaining, odd-involving
entries are O_r(1+H); their leading bulk cancels under regression
onto the appropriate old odd column. Since there are O(H) columns,
(3) shows that their total contribution, and the errors in the
even quadratic form, are bounded by polynomial powers of H divided
by B. These tend to zero for H=O(log B).

Now ||z||^2=2ell+o(1). Summing (4) against the all-ones even vector
gives

```text
z*Sigma z = 2ell+4ell^2+
            (4lambda/3)ell(ell+1)(2ell+1)+o(1).
g_c ~ 4ell^2/[2ell+4ell^2+
            (4lambda/3)ell(ell+1)(2ell+1)]
    ~ 3/(2lambda ell) -> 0.                          (5)
```

Here sum_(j,l=1)^ell min(j,l)=ell(ell+1)(2ell+1)/6, with two
signs. By contrast restrict the new coordinates to (2,0),(-2,0)
with equal coefficients, allowing full old regression. Their limit
has z=(1,1) and Schur matrix (2+4lambda,1; 1,2+4lambda), so the
permitted gain tends to 2/(3+4lambda)>0. The full Gamma is at least
this gain, proving the stated ratio failure.

The collapsed cost tends to 1 for each fixed r; the same fixed-r
argument and finite nonnegative sums as in
[[theory/g2_divergence/L4814_matched_phase_collapse_failure/_index|L4814]]
exclude both an exponential scale envelope and a bounded growing
scale sum for these trials. All even cuts are full pd. The evidence
checks the exact formulas through B=2^256 by correlations, not by
constructing a huge orbit. It does not replace the limit proof.
Multiple retained directions and updates at intervening cuts remain
outside this counterexample; they are used in L4816.
