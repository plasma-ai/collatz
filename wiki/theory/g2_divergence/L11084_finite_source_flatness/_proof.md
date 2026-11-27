---
name: theory/g2_divergence/L11084_finite_source_flatness/_proof
title: "Finite source flatness and transported pins \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite source flatness and transported pins — argument

***

Put x=b/a and r=a/b. Extend W by zeroes only for the purpose of a
real recurrence. The states through ell are the given integral ones.
Then y_j=xi_W*r^j-f_j with
f_j=(M/a) sum_(t>=0) W_(j+t)*x^t. For
S=sum_(i=0)^h beta_i*y_(h+1-i), exact substitution gives

```text
a*y_0*q+M*p=b^(h+1)*S.
```

Each contact removes the forcing term in b*S_(n+1)=a*S_n+M*E_n.
Since gcd(a,b)=1 and all the guarded states are integral, b^K divides
S. The tail convolution is

```text
sum_i beta_i*f_(h+1-i)
  = (M/a) sum_(j>=0) x^j*(BW)_(h+1+j).
```

Its first K terms vanish. Each remaining coefficient has absolute
value at most Q because W is binary. Thus its magnitude is at most
c*x^K*Q. Dividing S by b^K proves the price inequality, including
K=0, zero q, singular contact matrices and degree drops. No integral
extension past ell has been used. This is the finite form of
[[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065's full consumer]].

If xi_W<=Xi and the displayed Xi-price is below one, integrality gives
u=0. Hence two nonproportional cheap images cannot have the same
realizer. A cheap image q=0,p!=0 also excludes it. If q!=0 the only
possible source is its pin -M*p/(a*q). Neither a positive integer pin
nor an image-lattice congruence is a converse realization certificate.
If every realizer at xi_W<=Xi is excluded, a minimal positive realizer
rho satisfies rho>Xi-c, because xi_W(rho)<=rho+c.

For the shift formula iterate the recurrence:
b^n*y_n=a^n*y_0+M*C_n. Multiplication of a*y_n*q_n+M*p_n by b^n
gives exactly the stated original-coordinate pair. Compare these
transported images when testing independence. Dividing their numerical
gcd can compare slopes but cannot refund polynomial height without an
integral preimage calculation.

The positive-pin limitation has a complete-three example. Set
(a,b,M)=(3,2,1), W=10110, h=3,K=1 and B=(1-X)^3. Its single
contact vanishes and (q,p)=(1,-3), so its pin is 1. The source 1
realizes W with S=0. The distinct source 2049 realizes the same W
with S=384>0, so the order-three face is eligible for that source.
Its pin is nevertheless the positive integer 1. Eligibility certifies
nonvanishing only for its specified original source.

All statements are finite and transfer to other affine maps with their
own signs and costs. They exclude no complete-three cycle, no
native-five orbit, and no sparse infinite language without an additional
source-dependent certificate.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
