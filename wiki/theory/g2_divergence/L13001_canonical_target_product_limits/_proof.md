---
name: theory/g2_divergence/L13001_canonical_target_product_limits/_proof
title: "Exact three-place products and canonical target spacing"
desc: "Primitive reduction, positive real-tail recurrences and monotone birth increments prove the scoped target limits."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Exact three-place products and canonical target spacing

Normalize |p|_p=1/p and write h=log H. For q=E/A in lowest terms
with f=v3(q)<0, E and b=E-nA are3-adic units and

    A=V2^max(-e,0)3^(-f), |EA|_2=2^(-|e|), |bA|_3=3^f.

Multiplying these terms with A^2|q-k| gives

    Pi(q;k)=UV|k/q-1|.                                 (1)

This includes negative dyadic valuation. It is the product for forms
(b-(k-n)A,A) at infinity, (b+nA,A) at2, and(b,A) at3.

## Tail floors

The positive real tail R_t is the sum over future odd steps of
2^j/3^(number of odd steps through j). There are infinitely many odd
steps, because P_t tends to infinity. The m-th such step is at an index
at least m, so R_t>=sum_{m>=0}2^m/3^(m+1)=1. Its recurrences are

    R_t=(2R_(t+1)+1)/3 at an odd step,
    R_t=2R_(t+1) at an even step.

After the first odd step all actual X_t are prime to3. If a=v2(X_t),
the next a steps are even, so R_t=2^a R_(t+a). Formula(1) on Q_t^0
therefore yields R_t/2^a>=1.

For d=v2(X_t+1) and b3=v3(X_t+1), the next d steps are odd and then
one step is even. Thus

    R_t-1=(2/3)^d(R_(t+d)-1), R_(t+d)>=2,
    Pi(Q_t^+;kappa)=(R_t-1)/(2^d3^b3)>=3^(-d-b3).       (2)

The second formula requires b3<s_t. Since R_t>=1, Q_t^+<=kappa,
and(X_t+1)/3^s_t=Q_t^+/2^t<=kappa/2^t<1 eventually; the required
orientation is consequently eventual.

The missing ternary factor has an exact control. The ordinary prefix
331,497,746,373,560,280,140,70,35 reaches X_8=35 with d=b3=2 and
Q_8^+=1024/3. Attach formal110(1110)^infinity. The periodic1110 real
tail is23/11, so at35

    R-1=(2/3)^2(2*(23/11)-1)=140/99,
    R=239/99, Pi=35/891<1/9.

The future formal run lengths satisfy3d_j<=6+2j. Only the prefix
through the following110 is asserted to be the ordinary331 orbit.
This tests the reduced formula, not the existence of a divergent
positive integer with that infinite parity word.

## Heights and lagged targets

For nu=0 or1, reducing2^t(X_t+nu)/3^s leaves a positive integer
multiple of2^t in the numerator. Also3^s<=2^t X_t and
X_t+1<=(n+1)(3/2)^t. Hence

    2^t<=H(Q_t^nu)<=2^t(X_t+1)<=(n+1)3^t.              (3)

Both canonical rows are nondecreasing and tend to kappa. Q^0 increases
by1/(3P_j) exactly at odd steps; Q^+ increases by1/P_j exactly at
even steps. Before the first odd step following s, P only decreases.
The first even step following s is at s+d_s. Since P_j<=(3/2)^j,
after the respective first active injection,

    Q_t^0-Q_s^0>=(2/3)^s/3,
    Q_t^+-Q_s^+>=(2/3)^(s+d_s).                        (4)

Here d_s<=log_2(n+1)+s log_2(3/2). An initial all-even run has length
at most log_2 X_s and an all-odd run has length d_s, both O_n(s+1).
Thus if s=o(t), the active injection has occurred before t eventually.

Equation(3) shows that h(Q_s)=o(h(Q_t)) exactly when s=o(t). For
large t, (1) has V_t=1, U_t>=1 and Q_t<=kappa, so with k=Q_s,

    Pi(Q_t;Q_s)>= (Q_t-Q_s)/kappa >= exp(-O_n(s+1)).     (5)

This cannot be at most H(Q_t)^(-epsilon), which by(3) is at most
2^(-epsilon t), for fixed epsilon>0 when s=o(t). Normalizing a moving
target introduces height costs with logarithm O_n(s+1); these do not
alter the comparison. Equality Q_s=Q_t on one inactive run is not a
cofinal exception, by the run-length bounds.

For another complete row paying at the same t,
[[theory/g2_divergence/L13000_paid_original_height_bounds/_index|L13000 gives a positive lower bound on the logarithmic height ratio]],
so the small-target premise itself fails.

At shallow points d_t<=V, (2) and (3) show that fixed-target power
smallness would require X_t+1>=2^(epsilon t)/3^V, up to the fixed
height-comparison constants when using(b,A). In particular it cannot
hold on a subsequence with log X_t=o(t). This is a necessary condition
for the chosen forms, not a proved exponential-growth property of H2.

All floors use positive ordinary values and their actual parity runs.
They exclude neither signed-three cycles nor native-five orbits: they
are failures of a chosen approximation prerequisite, not convergence
theorems.
