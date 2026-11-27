---
name: theory/models_computation/L5622_terminal_auxiliary_exit_overshoot/_proof
desc: "Exact first terminal detour and maximum bounds."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5622_terminal_auxiliary_exit_overshoot/_proof

***

Retain U in the seed F_i=m U X_(i-1)+1, F_U=1+product X_i. The
[[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_index|finite cyclic calculation]]
applies while U is unmutated, replacing m by mU. On a mixed chart
F_U=product_(i in A)Y_i+product_(i not in A)X_i; on T_k it is D+1.
For a nonclosing mutation its numerator specializes to 1 when U=0,
so substitution in F_U merely replaces the old X by the reciprocal
new Y and clears that denominator. At the closing mutation its U=0
value is the product of retained Y's, giving D+1 after cancellation.
No extra U-normalizer divides these monomial U=0 terms.

Order retained Y_1,...,Y_d around the cut, d=n-1, and put Q_r=Y_1...Y_r,
Q_0=1. The terminal exchanges at (D,U) are

    D X=sum_(r=0)^d m^(d-r) U^(d-r) Q_r,
    U V=D+1.

At the source U=1, mutating U and then D gives

    V=D+1,
    Z=[sum_(r=0)^d m^(d-r) V^r Q_r]/D.

Now take m=3 and B=2^E=D+3^n. Every divisor is at least 2, so
Q_r<=B/2^(n-r). Applied to each cyclic closure numerator, this yields

    M <= B[(3/2)^n-1]/D.

Also Q_d>=2^(n-1) and D>=5 by positivity and reduction modulo 8.
Consequently

    Z >= [2(D+1)]^(n-1)/D > B[(3/2)^n-1]/D >= M.

Here is the uniform last comparison. The ratio
(D+1)^(n-1)/(D+3^n) increases for D>=5. At D=5 it suffices that
12^(n-1)>(9/2)^n+5(3/2)^n. For n=3 this reads 144>108;
thereafter the left grows by 12 and the right by at most 9/2.
The lower bound also gives Z>D+1 and Z>Q_d.

All other outgoing slots at this endpoint have explicit formulas. Put

    W=(Z+m^d)/V,
    H_j=sum_(r=0)^(j-1) m^(j-1-r) V^r Q_r,
    A_j=sum_(r=1)^(j-1) m^(d-r) V^(r-1) Q_r.

The U mutation gives W. Mutating retained Y_j gives

    Y'_j=[m^j(W+A_j)^n+H_j Z^(n-1)]/Q_j.

Indeed after U mutation the common Y polynomial is
m^n(D+1)^n+D V^n. Set Y_j=0 in the next D numerator to obtain
R_j=m^(n-j)H_j. The required substitution and cancellation of
m^(n-j) leaves m^j(R_j+Z)^n+H_j V^n Z^(n-1).
Its exchange Laurent denominator is V^n Q_(j-1): each earlier Y_l
normalizes once, later Y's do not occur, V normalizes n times against
Z+m^d, and Z contributes no normalizer. Finally
R_j+Z=V(W+A_j), giving the displayed expression.

For m=3 this is greater than Z^(n-1)/Q_d, hence greater than
Z^(n-2)>=Z>M for n>=3. For n>=5,

    W >= 2^(n-1)(D+1)^(n-2)/D > B[(3/2)^n-1]/D.

Use monotonicity in D again; at D=5,n=5 the stronger comparison is
3456>(3^5+5)(3/2)^5, and growth 12 dominates 9/2 thereafter.
For n=4 positivity forces D>=128-81=47, where the same inequality
holds and its ratio increases with D. No W>M assertion is made for
n=3. At the rational 19/5 cut, W=39/5<49/5.

The native 5x+1 control (13,33,83), cut at 13, gives D=3, V=4,
Z=43 and W=17. Both new labels are below its old maximum 83.
Thus the coefficient-specific bound does not reject this control.
The 3x-1 controls have negative D and literal unit -1, outside the
positive-unit hypotheses. This result blocks this nonincreasing
terminal exit; high intermediate excursions and other exits remain open.

**Verification record.** Author-recorded proof. The evidence checks the
complete symbolic normalization for n=2,3,4 and exact control values.
The uniform inequalities above, not a finite parameter scan, supply the
unbounded statement. Global integrality or positivity of the enlarged
LP algebra is not assumed to prove these particular formulas and bounds.
