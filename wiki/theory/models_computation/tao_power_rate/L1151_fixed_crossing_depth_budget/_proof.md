---
name: theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof
title: "Proof of the fixed-crossing depth budget"
desc: "Finite-place linear forms control separated heights; maximality treats three corners, and retaining deep entries proves the fixed-R budget."
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# Proof of the fixed-crossing depth budget

***

This proves [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151]] at author standing, using
[[theory/models_computation/tao_power_rate/notation|the black-triangle notation]]. The arithmetic depends on
integer numerators and exact divisibility. It is unchanged by negating xi,
and hence is compatible with the 3x-1 control. It makes no assertion about
one positive integer orbit.

## 1. The two-variable bound

**Proved, using the classical Subspace Theorem.** For every fixed B>0 and
eta>0, there is n_0(B,eta) such that the following holds. Suppose

    2^D q - r = 3^N h,
    D,N >= 1,       r,q,h nonzero integers,
    D <= B n,       |r|,|q| <= 3^n.

Then, for n>=n_0,

    |r q| >= 3^N exp(-eta n).                         (A)

The constants are ineffective. There is no restriction that D/N be fixed.

Proof. Set u=2^D q and v=3^N h=u-r. Use the places infinity,2,3. At infinity
take the independent linear forms u-v,u; at each finite place take u,v.
Their product of absolute values is at most

    |r| |2^D q| * 2^(-D) * 3^(-N) = |r q|/3^N.

Also H=max(|u|,|v|)<=exp(C_B n), up to a fixed factor. If (A) failed for
unbounded n, the product would be <=H^(-delta) for a fixed delta>0. The
Subspace Theorem therefore puts all these pairs (u,v) in finitely many rational
lines. The lines u=0, v=0 and u=v are excluded by q,h,r nonzero. On any other
line v=lambda*u,

    |r q|/3^N = |(1-lambda)/lambda| * |h q|
              >= |(1-lambda)/lambda| > 0.

This contradicts its tending to zero, and proves (A). No primitivity of (u,v)
is needed in the version of the theorem used here.

The imported theorem is stated in [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the library result page]].

Apply (A) to two triangle corners with l_j>l_i and l_j-l_i<=B n. Their defining
congruences give

    2^(l_j-l_i) rho_j - rho_i = h 3^min(N_i,N_j).

The integer h is nonzero, since both rho's are odd. Thus

    s_i+s_j <= max(N_i,N_j) log 3 + eta n + 2 log epsilon
             <= n log 3 + eta n.                    (B)

This proves the two-triangle budget at bounded relative height. A typical
Pascal path has total height O(n), with exponentially small failure probability.
A corner above a visited point is at most n log_2(3) rows higher, since its
upward extension divides a nonzero integer of magnitude at most 3^n by 2.
Consequently (B) applies to every pair of its encountered triangles on that
typical-height event.
## 2. Exact corner information

Normalize the lowest top height to zero. For distinct top heights in increasing
order, put

    D_i = l_i-l_1,       x_i = 2^(D_i) rho_i,
    0=D_1<D_2<...<D_r<=Bn.

Choose an integer xi_0 representing 2^(1-l_1) xi modulo 3^n. Then

    x_i = xi_0 modulo 3^(N_i),
    v_2(x_i)=D_i,       3 does not divide x_i.          (C1)

If j_i>1, left maximality gives the additional exact fact

    v_3(x_i-xi_0) is N_i or N_i+1.                    (C2)

Indeed, divisibility by 3^(N_i+2) would make rho_i the same centered numerator
one column to the left, with phase divided by 9; that point would be black.
For j_i=1, N_i=n and only the lower bound on the valuation is asserted.

Two distinct triangles with |D_i-D_j| and |N_i-N_j| bounded cannot both have
sizes tending to infinity. The point (max(j_i,j_j),min(l_i,l_j)) lies in both
triangles once both sizes exceed

    |N_i-N_j| log 3 + |D_i-D_j| log 2.

This contradicts the disjoint triangle decomposition. No monotonicity of the
top-left horizontal coordinates is assumed.

## 3. Fixed dimension with separated top heights

**Proved.** Fix r>=2, B,eta>0. There are constants C_0,n_0 such that, for
n>=n_0, any r corners with top-height span at most Bn and with all consecutive
top-height gaps greater than C_0 satisfy

    sum_i s_i <= (max_i N_i) log 3 + eta n.           (C3)

The constants depend on r,B,eta and are ineffective. For r=1 the inequality
follows immediately from |rho_1|>=1.

Proof. Choose p with N_p=max_i N_i. Apply the Subspace Theorem to the r
integer coordinates x_i. At infinity and at 2 use the coordinate forms. At 3
use x_p and x_i-x_p for i!=p. These forms are independent at each place, and
(C1) gives

    product_(v,i) |L_(v,i)(x)|_v
       <= product_i |rho_i| / 3^(sum_i N_i-N_p)
        = epsilon^r exp(N_p log 3-sum_i s_i).         (C4)

Also max_i |x_i|<=2^(Bn)3^n. Violation of (C3) for arbitrarily large n puts
the vectors in finitely many proper rational subspaces, hence finitely many
rational hyperplanes. There are only r choices of p, so their union is still
finite. Clear denominators in all their equations

    sum_i c_i x_i=0.

Choose C_0 larger than the spread of the 2-adic valuations of the nonzero
coefficients in every equation. With top gaps greater than C_0, the nonzero
term with least D_i has a unique least 2-adic valuation. It cannot cancel.
This excludes every hyperplane and proves (C3).

No extra xi coordinate is needed in the Subspace Theorem application.
The constants still depend on the dimension r.

## 4. Three triangles without height separation

**Proved.** For fixed B,eta>0, any three distinct maximal triangles with
strictly increasing top heights of span at most Bn satisfy, for sufficiently
large n,

    s_1+s_2+s_3 <= max(N_1,N_2,N_3) log 3 + eta n.   (C5)

Proof by contradiction along an unbounded sequence of n. If some s_i<=eta n/4,
the two-triangle bound (B), with error eta n/4, already rules out a violation.
Thus all three sizes exceed eta n/4, and all three N_i tend to infinity.
The Subspace-Theorem product (C4), now in dimension three, puts a subsequence
on one fixed hyperplane c_1 x_1+c_2 x_2+c_3 x_3=0.

Reduction modulo 3^min(N_i) in (C1) forces c_1+c_2+c_3=0. All coefficients
are nonzero: otherwise the same reduction forces a two-term relation to be
a multiple of x_i-x_j=0, impossible because their 2-adic valuations differ.
The unique-minimum argument at 2 then shows D_2-D_1 is bounded by a constant
depending only on this hyperplane.

At 3, rewrite the relation as sum_i c_i(x_i-xi_0)=0. If the smallest N_i
were separated from both others by a sufficiently large fixed constant, (C2)
would give a unique least valuation. (The unique smallest N_i cannot equal n.)
Consequently the smallest two conductors differ by O(1).

Indices 1 and 2 cannot be that pair: their heights already differ by O(1),
and Section 2 would make their large triangles intersect. Thus either
N_1,N_3 are the small pair and N_2 is largest, or N_2,N_3 are the small pair
and N_1 is largest. All O(1) constants here depend only on the fixed relation.

In the first case, x_2-x_1 is a nonzero multiple of 3^(N_1), while

    |rho_1| <= epsilon 3^(N_1) exp(-eta n/4),
    D_2=O(1).

It follows that |rho_2|>=c 3^(N_1) for some fixed c>0. Apply (A) to corners
1 and 3, with error eta n/2. Since |N_1-N_3|=O(1),

    |rho_1 rho_2 rho_3|
       >= c' 3^(N_1+N_3) exp(-eta n/2).

This contradicts the violation of (C5), which would require the same product
to be less than epsilon^3 3^(N_1+N_3) exp(-eta n). The second case is the same:
|rho_1|>=c 3^(N_2), and (A) is applied to corners 2 and 3. This completes the
classification of the three-dimensional exceptional relations.

The argument uses left maximality, not just three arbitrary small residues.
For four or more coordinates the two indices that are close at 2 need not
meet the two that are close at 3; the last case analysis is not an induction.
No full-size version of (C5) for arbitrary fixed r is claimed here.
## 5. Retain only the deep entries

**Proved for every fixed R.** Consider an encountered sequence of at most R
triangles, entered at heights e_i and with top heights l_i, such that
e_i>l_(i-1) for i>1. Define the remaining vertical depths

    d_i=l_i-e_i>=0,       u_i=d_i log 2.

Suppose the top-height span is at most Bn. Then for every fixed eta>0 and all
sufficiently large n (depending on R,B,eta),

    sum_i u_i <= n log 3 + eta n.                    (C6)

Keep the indices with u_i>=eta n/(2R). Between two successive retained
indices the top-height difference is at least eta n/(2R log 2), because the
later entry occurs above all preceding tops. Apply (C3), with error eta n/2,
to the retained collection; there are at most R possibilities for its size,
so all required thresholds can be taken together. Since u_i<=s_i, their
depth sum has the same bound. The discarded depths total at most eta n/2.
This proves (C6), including close-height chains and without needing a full-size
budget for all r corners.

## Limit of the conclusion

All exceptional hyperplanes and thresholds depend on the fixed dimension.
Substituting a growing $R$ is unjustified. Summing the budget over bounded
groups would charge $n\log3$ once per group. The three-corner classification
does not eliminate that repeated charge. The missing uniformity is isolated
in [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152]].
