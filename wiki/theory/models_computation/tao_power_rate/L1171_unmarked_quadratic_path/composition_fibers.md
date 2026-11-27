---
name: theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/composition_fibers
title: Typical composition fibers and coherent rows
desc: A bounded Bezout construction gives a polynomial unit-phase observation on typical height fibers; full averaging still admits coherent local rows.
tags: []
sources: []
created: '2026-10-24T21:00:00Z'
updated: '2026-10-24T21:00:00Z'
---

# Typical composition fibers and coherent rows

***

Use the conditional composition mean psi_(m,h), integer numerator R_m
and row coefficient S_m from the [block proof](_proof.md). The results
here are author-recorded supporting statements, with no independent
review and no numerical premise.

## A typical-composition observation

For dyadic m>=8 and
7m/4<=h<=9m/4,

    1-|psi_(m,h)(t)|^2 >= |1-e(2t)|^2/(64m^6).        (8.11)

Proof. Put m=2^r and L=2r. Use base compositions
b of h-1 with b_m=1 and b_i<=L for i<m. The m words b+e_i lie
in the height-h fiber; their adjacent numerator differences are

    2*3^(i-1)*2^(s_i),
    s_i=sum_(v=i+1)^(m-1)b_v,   s_(m-1)=0.

The decreasing s_i have gaps at most L. There are integers d_i with
sum d_i 3^(i-1)2^(s_i)=1 and |d_i|<=2^L. To construct them, start
R_1=1, choose d_i 2^(s_i)=R_i mod 3 with d_i nearest to
R_i/2^(s_i) in that residue class, and set
R_(i+1)=(R_i-d_i2^(s_i))/3. Then
|R_(i+1)|<=2^(s_i-1), which proves the coefficient bound; take
the final coefficient to be the final remainder. The identity
telescopes. Its square coefficient sum is at most m^5.

Writing z_i=e(tR_m(b+e_i)) and psi=psi_(m,h)(t), it follows that

    |1-e(2t)|^2
      <= m^5 sum_(i<m)|z_(i+1)-z_i|^2
      <= 4m^5 sum_(i<=m)|z_i-psi|^2.

Without the upper part bound, the base count divided by the fiber
count is

    binom(h-3,m-2)/binom(h-1,m-1)
      = (m-1)(h-m)/[(h-1)(h-2)] >= 7/54.

For a uniform base the chance that a particular part exceeds L is
at most ((h-m-1)/(h-3))^L <= (3/5)^L. The union bound is at most
m(3/5)^L=(18/25)^r<1/2, since r>=3. Hence good bases occupy at
least 7/108>1/16 of the full fiber count. Each height-h word occurs
in at most m base/position pairs. Summing the last variance bound
over the bases proves (8.11) with denominator 64m^6.

This proof also supplies bounded Bezout coefficients for the
one-3 packet: a binomial coefficient cost is not necessary, since gaps two allow |d_i|<=3 and square cost at most
9(m-1). That packet's unconditional mass is still exponentially
small in m. Equation (8.11) is the separate typical-fiber repair.

Let

    a_m=P(7m/4<=A_m<=9m/4)/(64m^6)>0.

Since t_B in (8.1) is independent of h, (8.11) implies

    S_m(t)<=1-a_m |1-e(2t)|^2,
    |T_m v(B)|^2
       <= [1-a_m |1-e_q(-xi 2^(1-B))|^2]
             (K^m |v|^2)(B).                         (8.12)

The typical-height restriction is integrated inside the quadratic
comparison; it is not imposed on the realized height increment. It retains the full
starting conductor of the block. This is a valid extension of the
measure interface, not a proof of the missing global observation.

The full conditional mean and the tree mean have different domains:
the moves b+e_i can change the multiset. Jensen has the direction
|psi|^2<=E(|Z_tree|^2 | A_m=h); a loss lower bound for psi therefore
does not transfer to the tree. For example, at m=2,h=4 the numerator
values for (1,3),(2,2),(3,1) are 11,7,5. At t=1/3 each permutation
orbit has constant phase and zero tree loss, but |1-e(2t)|^2=3.
This refutes that comparison, not the larger-m tree conjecture.

## Coherent rows obstruct uniform local contraction

The exact row coefficient S_m admits coherent rows even when every
composition in every height fiber is retained.

Fix 0<s<1 and put M_s=E 2^(s a)=1/(2^(1-s)-1). The ordinary integer
R_m above satisfies

    E R_m^s
      <= sum_(i=1)^m 3^(s(i-1)) M_s^(m-i)
      <= C_s M_s^m,                                   (10.1)

because M_s>3^s. The first inequality uses concavity on the positive
sum defining R_m. The last strict inequality also follows from
Jensen: M_s>=exp(s E[a] log2)=4^s>3^s.

Conditional variance is no larger than squared distance from the
constant one. Since |1-e(x)|^2<=C_s |x|^s, at the primitive row
t=1/3^N,

    1-S_m(1/3^N)
      <= E|1-e(R_m/3^N)|^2
      <= C_s M_s^m 3^(-sN).                           (10.2)

For any alpha<sigma/2 one may choose s>0 sufficiently small that
alpha log M_s<s log3, because (log M_s)/s tends to 2log2 as s tends
to zero. Thus for m<=alpha N the full row coefficient is at least
1-C exp(-cN). A row with this phase is realized by the primitive
frequency xi=-2^B mod 3^N at output height B.

The coefficient S_m(t_B) is sharp for the pointwise comparison (8.2)
at a fixed B. Take v(B-h)=conjugate(psi_(m,h)(t_B)) for m<=h<=H
and zero elsewhere, then let the finite cutoff H tend to infinity.
The ratio of its squared output to (K^m |v|^2)(B) tends to S_m(t_B).
This tests the pointwise row comparison; it does not assert that
the global l2 operator norm attains this ratio.

**Exact scope.** Equation (10.2) disproves a uniform fixed positive
row deficit for blocks occupying less than sigma/2 of their ambient
conductor, even with full composition averaging. It does not say
that such rows carry large actual reached energy late in the full
word. Selecting a new xi for each row would violate the task's
common-frequency requirement. The [[theory/models_computation/tao_power_rate/L1172_permutation_tree_coherence/_index|actual early-head result supplies the separate reached-law obstruction]].

The other attempted shortcut is to let the polynomial observation
coefficient alone do the work at macroscopic m. For J=n/m blocks,
V_j<=4 and a_m<=1/(64m^6), its certified logarithmic loss is at
most a constant times n/m^7. Hence this particular lower bound
cannot provide a positive rate per n when m grows. This is a limit
of the supplied bound, not an upper bound on the actual cancellation.
