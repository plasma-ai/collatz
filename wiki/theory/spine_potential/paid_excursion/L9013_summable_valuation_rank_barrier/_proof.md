---
name: theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier/_proof
desc: "Proof of L9013."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier/_proof

***

For a reduced rational a=r/s, s>0, write H(a)=|r|+s. A rational center is
allowed unless it is a positive integer. The latter exclusion keeps evaluation
finite on every positive source; it is a real hypothesis of the statement.

## Statement

Let q>9/8. Let alpha_a,beta_b be nonnegative weights on countable rational
center sets, and suppose

    sum_a alpha_a(1+log H(a)) + sum_b beta_b(1+log H(b)) < infinity.       (1)

Let h(n)=o(log(n+1)) as n tends to infinity through positive integers. Define

    F(n)=log_q(n+1)+h(n)
           +sum_a alpha_a v_3(n-a)-sum_b beta_b v_2(n-b).                 (2)

There is no such F with

    F(T_W(n))-F(n)>=1                                                  (3)

for every positive integer n and every literal primitive edge W. In fact it
is enough to require (3) for W=1 and W=110.

Repeated centers are combined into one weight. If a center is not in Z_p,
v_p(n-a)=v_p(a) for every integer n, so it contributes only a constant and
may be dropped. Thus the ternary centers can be assumed in Z_3 and binary
centers in Z_2. All valuation series in (2) converge absolutely: for n>=1,

    0<=v_p(n-r/s)=v_p(sn-r)<=log_p((n+1)H(r/s))                          (4)

when p does not divide s. The nonzero integer sn-r has ordinary absolute
value at most (n+1)H(r/s). Condition (1) then suffices.

## Isolating a ternary atom without hiding the infinite tail

Write g_1(x)=(3x+1)/2, g_B(x)=(9x+5)/8. They are the actual forward
maps of 1 and 110. Suppose alpha_a>0. Fix either W and a positive integer
n_0 literally following W. For each large K choose the least positive CRT
solution

    n_K == a (mod 3^K),
    n_K == n_0 (mod 2^floor(sqrt(K))).                                  (5)

The second congruence makes W literal once its precision exceeds the word
length. It also makes n_K and g_W(n_K) tend in Q_2 to the fixed positive
integers n_0 and g_W(n_0), neither of which is a permitted binary center.
The construction gives

    1<=n_K<=3^K 2^floor(sqrt(K)),       g_W(n_K)=O_W(n_K+1).              (6)

The sequence tends to infinity in ordinary height: otherwise some positive
integer repeats infinitely often and equals a in Q_3, contrary to the
allowed-center hypothesis.

For any fixed ternary center c, ultrametricity and (4)-(6) give

    v_3(n_K-c)/K -> 1 if c=a, and 0 otherwise;
    v_3(g_W(n_K)-c)/K -> 1 if c=g_W(a), and 0 otherwise.                 (7)

At the matching center the lower bound is K+O_W(1); (4)-(6) bound it above
by K+o(K)+O_c(1). Nonmatching valuations are eventually constant.

Every binary valuation, at source or endpoint, divided by K tends to zero:
its argument tends to a fixed positive integer different from that center.
For both prime families, (4)-(6) bound each normalized summand by a fixed
multiple of 1+log H(c), uniformly in K. This integrable majorant is the
reason the height moment in (1) is present. Dominated convergence applies
to the complete countable banks, not only a truncation.

The logarithmic height increment is bounded, while h(n_K)/K and
h(g_W(n_K))/K tend to zero. Divide (3) by K and take the limit:

    alpha_(g_W(a)) >= alpha_a,                                        (8)

with weight zero at a missing center. This holds for both W. A positive
weight cannot have infinitely many distinct forward images under g_1,
since every image has at least the same weight and the total weight is
finite. The sole finite forward orbit of the real affine expansion g_1 is
its fixed point -1. Thus every positive alpha atom would have to lie at -1.
But g_B(-1)=-1/2; (8) forces a positive atom there too. Contradiction.
All alpha weights vanish.

## Isolating a binary atom

Write f_1(x)=(2x-1)/3 and f_B(x)=(8x-5)/9, the literal inverse maps.
For any b in Z_2, f_W(b) belongs to W's binary admission cylinder. If
beta_b>0, choose n_K to be the least positive representative of f_W(b)
modulo 2^K. If f_W(b) is a positive integer, this sequence can be held
constant, so instead use n_K=r_K+2^K, where r_K is the least positive
representative. In all cases

    2^K<n_K<=2^(K+1),
    n_K -> f_W(b) in Q_2,     g_W(n_K) -> b in Q_2.                     (9)

This explicitly handles a preimage that falls outside the allowed centers.
For sufficiently large K every n_K literally follows W.

The same height majorant and dominated-convergence argument gives

    [F(g_W(n_K))-F(n_K)]/K -> beta_(f_W(b))-beta_b.                     (10)

If f_W(b) is a positive integer, its weight is zero and every source
valuation term has normalized limit zero; the endpoint limit is still
beta_b. Thus (10) also covers that case. Equation (3) forces

    beta_(f_W(b))>=beta_b.                                             (11)

A summable positive atomic weight cannot follow infinitely many distinct
iterates of f_1 with nondecreasing weight. Since f_1 has no real periodic
point except -1, all such weight would have to be at -1. But
f_B(-1)=-13/9 is different. Hence all beta weights vanish as well.

## The remaining sublogarithmic correction

Now F(n)=log_q(n+1)+h(n). For each r>=1 the actual positive source

    n_r=8^r-5

follows (110)^r to z_r=9^r-5, with every intermediate edge primitive.
Furthermore

    (z_r+1)/(n_r+1)<=2(9/8)^r.

Adding (3) over these r literal edges gives

    r <= r log_q(9/8)+log_q 2+h(z_r)-h(n_r).

The last difference is o(r). Since q>9/8, division by r and the limit
contradict the inequality. This finishes the proof.

This last family has moving originals. It refutes a certificate asserted on
all primitive edges; it does not refute a price with a paid dependence on
one fixed original. Ordinary positivity enters (4) and the actual admitted
positive sources used in both CRT tests and the repeated-word family.

## Evidence and scope

The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
checks the height majorant, CRT instances and explicit bank constructions.
The countable-bank conclusion rests on dominated convergence and the two
affine atom relations above, not on a finite truncation test.
The [[research/spine_potential/paid_excursion/arithmetic/bank_repairs|concrete bank repairs]]
retain the geometric-tail and renormalized counterexamples.
