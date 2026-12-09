---
name: theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount/_proof
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount/_proof

***

The interval and congruence conventions are those of [[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156]].

Take x=97, h=6. Its actual shortcut word is 101011, k=4, and its endpoint
is 125. Retain the actual prefix 1, giving v=146, but propose terminal
segment 10. Then ell=2, d=1, M=3, e=2, C_s=1. Equations (TG2)-(TG3) give

    I=[3965/32,995/8], z=1 mod3.

The unique candidate is 124. It is false, although the source and total
count were the actual ones and the interval satisfies (TG4). Its proposed
middle endpoint is (4*124-1)/3=165, requiring unsigned middle carry

    8*165-9*146=6.

The possible carries for length 3, count 2 are {5,7,10}; 6 is absent.
Thus interval isolation proves uniqueness conditional on native membership,
not membership. This is a counterexample to that stronger implication.

## The relaxed multiplicity error is unbounded even within the count cutoff

This is an obstruction to dropping the middle-word predicate, not a
refutation of HIGH, OH or a guarded two-block estimate. It concerns the
word populations before the additional survival and clock guards.

For each integer q>=1 choose

    h=400q+1, k=392q, m=1, ell=150q,
    prefix=1, terminal segment=1^ell,
    M=250q, e=242q-1.

In particular 100k<99h. The actual native population of this class has
exactly binom(M,e) sources, by the parity-word bijection, and is at most
2^(250q). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The interval-congruence relaxation has far more.

Write S=2^(h-1) and w=(D_max-D_min)/2^ell<1. As the odd original
x=2^h+1+2u ranges over its S possible values, the lower endpoint of
(TG2), normalized by the modulus in (TG3), has phase

    beta + 3^(e+1)*u/S mod1.

Since 3^(e+1) is odd, these phases form one full shifted S-point dyadic
grid. The number of isolated congruence candidates is at least floor(S*w).
Here

    D_max-D_min=[(3/2)^e-1]*(1-2^(e-M))
               > (1/4)(3/2)^e,
    S*w > 2^(8q-1)*3^(242q-1) > 2^(368q-1).

The last inequality follows from 242q-1>=240q and 3^2>2^3. Therefore the
relaxed/native population ratio exceeds 2^(118q-2), uniformly for q>=1.
The exact shifted-grid counts at q=1,2,4 have binary logarithm floors
390,782,1565; the true binomial counts have floors 53,103,205.

The point of this result is specific: an exact endpoint interval cannot be
substituted for the native middle-word predicate while keeping the native
binomial multiplicities. Even a small relative interval can admit vastly
too many source/carry pairs. This does not prohibit a weighted signed
estimate using the actual predicate.

**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
