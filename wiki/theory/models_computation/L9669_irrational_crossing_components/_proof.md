---
name: theory/models_computation/L9669_irrational_crossing_components/_proof
desc: "Small conjugate components exist but are irrational on positive rational sources with irrational growth root."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:49:28Z
---

# theory/models_computation/L9669_irrational_crossing_components/_proof

***

All indices are cyclic. The source equation and the definition of t give

    rho b_(j+1)=3b_j+t_j.

Summing yields sum_j b_j=W/(rho-3)=K bbar. Thus sum_j d_j=0 and

    rho d_(j+1)=3d_j+t_j-W/K.

At a strict crossing d_j<0<d_(j+1), this equation implies
3d_j>W/K-t_j>-t_j and rho d_(j+1)<t_j. Since
rho t_(j+1)=2^{e_j}t_j, division proves the claimed strict bounds.

To show the strict crossings exist, write K=dk and A=da with
gcd(k,a)=1. The number rho=2^{a/k} has degree k: Bezout expresses
2^{1/k} using rho and a rational power of two, and X^k-2 is Eisenstein.
For every j,

    bbar/t_j = (1/K) sum_l x_l (t_l/t_j).

The ratios t_l/t_j are positive rational multiples of powers of rho.
Reducing the powers in the basis 1,rho,...,rho^{k-1} leaves positive
rational coefficients in every residue class, because the K indices contain
each class and all x_l are positive. When k>1, this expression is not
rational. Since eta_j=x_j-bbar/t_j and x_j is rational, eta_j is
irrational. No d_j is zero. Their zero sum now supplies a strict cyclic
crossing from negative to positive.

If rho were rational, its reduced denominator would divide its numerator
because rho^K is an integer; hence rho would be an integer. D>0 would
then give rho>=4. But sum_j t_j x_j/W=1/(rho-3)<=1, incompatible
with all x_j>1. Thus that class satisfies the irrationality hypothesis.

## What trace extraction does and does not give

In the full-rank algebra of L9668, the trace expression for x_j has a
real-embedding contribution bbar/t_j. Its remaining embedding contributions
sum to eta_j. This follows directly by evaluating B at rho in the
coefficient projection of L9668. The small quantity in the statement is
therefore an actual conjugate component, but it is not a literal residual:
integer combinations of the rational source list are rational.

The same recurrence for p x+1 gives bounds -1/p and 2^{-e_j}.
For p x-1 the opposite crossing gives 0<eta_j<1/p and
-2^{-e_j}<eta_(j+1)<0. In the native 3x-1 cycle (5,7),

    eta_0=(10-7 sqrt(2))/4,
    eta_1=(7-5 sqrt(2))/2.

Both are nonzero and smaller than one in magnitude; every nonzero even-sum
literal integer residual on that cycle has magnitude at least two.
Taking a partial product of conjugates does not repair integrality in
general either: 2^{1/3}-1 has norm one and real value strictly between
zero and one.

This obstructs extraction from a selected component. It does not refute
a source-dependent integer trace functional that cancels the irrational
parts and separately proves parity, strict nonvanishing and a literal bound.
