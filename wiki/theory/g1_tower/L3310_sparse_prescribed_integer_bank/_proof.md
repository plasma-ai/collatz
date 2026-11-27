---
name: theory/g1_tower/L3310_sparse_prescribed_integer_bank/_proof
desc: An exact negative-tail recurrence constructs the prescribed dyadic bank and isolates the missing reset coefficient identity.
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# theory/g1_tower/L3310_sparse_prescribed_integer_bank/_proof

Put z0=2/3. All congruences below have odd denominators, so reduction
modulo a power of two is defined.

## The negative-tail construction

First take m=0 and prescribe any positive odd M. Put T_0=-3M.
Given a negative odd integer T_j, set q_j=2^(Delta_j+1) and let r_j
be its least nonnegative residue modulo q_j. The residue r_j is odd.
Choose b_j=r_j when (T_j-r_j)/q_j is odd, and b_j=r_j+q_j otherwise.
If j=m and this choice is 1, add 2q_j. This last adjustment preserves
the parity of the quotient and ensures b_m>1. In every case

$$
 0<b_j<2^{\Delta_j+3},\qquad
 T_{j+1}=3^{\Delta_j}\frac{T_j-b_j}{2^{\Delta_j+1}}
       \quad\hbox{is a negative odd integer}.
$$

The construction therefore continues indefinitely. Its defining
recurrence telescopes to the exact rational identity

$$
 -3M-\sum_{j<k}2^j b_j z_0^{p_j}
     =2^k z_0^{p_k}T_k.
$$

The right side has dyadic valuation exactly p_k+k. Hence the series
converges dyadically to -3M, and v2(2^j b_j)=j holds at every supported
coefficient. These are identities for one fixed ordinary integer M.

## Prescribing a finite literal prefix

For m>0 require b_j=1 for j<m. Let V=p_m+m, Q=2^(V+1), and choose
M to be the positive residue modulo Q satisfying

$$
 -3M\equiv\sum_{j<m}2^j z_0^{p_j}+2^V\pmod {2^{V+1}}.
$$

This residue exists because 3 is invertible modulo Q, and is odd because
the sum has odd constant term. Put

$$
 T_j=\frac{-3M-\sum_{i<j}2^i z_0^{p_i}}{2^jz_0^{p_j}}
       \qquad(0\leq j\leq m).
$$

These are negative odd integers. To see integrality, multiply the
numerator by 3^p_j; all its denominators then clear, and the displayed
congruence gives divisibility by 2^(p_j+j). For j<m its exact valuation
is p_j+j because the first unremoved term is 2^j z0^p_j and every
following term has larger valuation. At j=m the added 2^V gives that
exact valuation directly. Negativity follows from M>0 and the positive
partial sum. The recurrence above holds with b_j=1 before m.

Starting from this T_m, apply the negative-tail construction and its
adjustment at j=m. It preserves the prescribed prefix and ensures that
the resulting source fails the literal reset rule.

For the Thue support the minimal-residue construction gives Y=2M=1020042
when m=4, with first changed odd part b_4=43. At m=8 it gives
Y=411012623644987530 and b_8=4057. With m=0 and M=1 the first three
odd parts are 13,5,15. They illustrate different fixed integer banks;
no limit of banks is used.

## Real convergence and formal nonrationality

Since Delta_j tends to infinity, j/p_j tends to zero. The coefficient
bound and Delta_j=o(p_j) imply

$$
 \frac{\log_2(2^j b_j)}{p_j}
       <\frac{j+\Delta_j+3}{p_j}\longrightarrow0.
$$

Infinitely many coefficients are positive integers, so the radius is
exactly 1. In particular the real series converges at 2/3 to a positive
number. Its dyadic value remains -3M; values at the two places are not
identified.

If Phi were rational over Q(z), its coefficients would obey an eventual
linear recurrence of fixed order. A sufficiently late zero block longer
than that order would propagate to an identically zero tail. The gaps
Delta_j tend to infinity, while every supported coefficient is nonzero,
so this is impossible.

Finally f=z Phi has dyadic value -2M at z0. In the original-bank affine
form this is the fixed positive integer Y=2M. It can be retained exactly
in full polynomial source graphs and their evaluated images.

## The constraint that the construction does not satisfy

A literal reset source requires

$$
 c[p_j]=(2^{g_j}-1)2^{G_j},\qquad G_{j+1}-G_j=g_j.
$$

Here v2(c[p_j])=j would force G_j=j and g_j=1, hence b_j=1 at every
index. The strict inequality b_m>1 contradicts this requirement. Thus
the construction cannot refute a claim about actual reset words or H1
integer orbits. It shows exactly why those words cannot be replaced by
the listed positivity, sparsity, valuation and convergence conditions.
No nonzero specialization is assumed and no admissible root is removed.
