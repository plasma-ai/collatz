---
name: theory/models_computation/sparse_transport/L5157_record_charged_transport/_proof
title: "Proof of the record budget and occupation identity"
desc: "Per-label integer record descent pays every correction and yields an absolutely convergent Duhamel identity."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T16:40:00Z
---

# Proof of the record budget and occupation identity

***

Use a separate label for every original x, even after several labels project
to one state. The weight of that label is always a(x). Initially its record
is R_x=H(x)+1. Actual Q steps do not increase this record. Each accepted
reset of charge c replaces it by a positive integer at most (8/9)^c
times its previous value. Therefore the total charge C_x at any time obeys

\[
1\le(8/9)^{C_x}(H(x)+1),\qquad
C_x\le\frac{\log(H(x)+1)}{\log(9/8)}.
\tag{1}
\]

Thus only finitely many resets can be accepted for any one source, without
assuming termination of its orbit. The sum over all labels and all reset
corrections is absolutely convergent in ell1, with bound

\[
\sum_{\text{resets}}a(x)\|k\|_1
\le\frac{8J(a)}{\log(9/8)}.
\tag{2}
\]

The source moment is finite. Enlarging the unit sum to all positive integers,
sum j 2^-j=2, sum 2^-j=1, sum v^-2<=2 and
log(v)<=sqrt(v) give sum (log v)/v^2<=sum_(v>=2)v^-3/2<=2.
Consequently

\[
J(a)\le4\log2+2.
\tag{3}
\]

Let k_(-1) collect the weighted initial reset corrections, and let k_t
collect those following the Q step from time t to t+1. Projecting the
labels and adding their weights gives nonnegative ell1 vectors f_t with

\[
f_0=a-(I-L)k_{-1},\qquad
f_{t+1}=Lf_t-(I-L)k_t.
\tag{4}
\]

Absolute convergence from (2) justifies both identities, even with infinitely
many source labels. Summing their iteration yields the exact vector identity

\[
w_N(a)-\sum_{t<N}f_t
=(I-L^N)k_{-1}
+\sum_{s=0}^{N-2}(I-L^{N-1-s})k_s.
\tag{5}
\]

The killed pushforward L contracts ell1, also on signed vectors. Taking
ell1 norms in (5), then using ||h||_2<=||h||_1, proves the bound in
the statement. No merger term is subtracted from a positive occupation
norm: (5) compares the whole vectors, with every coalesced weight included.

## The three literal rule families

For the W head,
[[theory/models_computation/sparse_transport/L5155_shifted_head_transport/_index|L5155]]
gives correction norm at most eight and height factor A/M. The exact
inequality 9A<8M makes charge one valid. Its record guard can use the
stronger test M(H(p)+1)<=AR.

For the excursion head,
[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_index|L5156]]
gives correction norm d and height factor (8/9)^d. Use charge d and
the guard 9^d(H(p)+1)<=8^d R.

The third rule is elementary. For x in D, t=H(x)+1 and k>=1 such
that 9^k divides t+4, put q=(t+4)/9^k and y=8^k q-5. Since q
is a positive multiple of four, (OOE)^k is literal from y to H(x).
The intermediate odd endpoints are 9^i8^(k-i)q-5. Hence, with p=pi(y),

\[
Q^k p=x,\qquad H(p)+1\le y+1<(8/9)^k t,\qquad
k_x=-\sum_{i<k}L^i\delta_p.
\tag{6}
\]

One has ||k_x||_1=k and p in D: y+1=4(2^(3k-2)q-1), whose
binary valuation is exactly two, and its normalized ternary numerator gives
3^(p_j)p_v=3 mod 4. Charge k and the analogous record guard suffice.
The three families may be selected in any deterministic order; (1)--(5)
hold for every choice satisfying the guards. In particular unbounded word
lengths in the countable grammar do not cause an unbounded correction sum.

## Scope and controls

An accepted reset joins actual positive integer trajectories. A label whose
original orbit does not terminate cannot be killed by a reset. It undergoes
only finitely many resets and thereafter follows an actual nonterminating
Q tail with its original positive weight. Thus sublinear energy for sum f_t
is still an open obligation, equivalent through (5) to the original one.

The abstract record summation also applies to other maps if valid rules are
provided. It cannot eliminate their surviving atoms: the 3x-1 burst cycles
5 and 17,41, and the 5x+1 cycles 13 and 17,27 still force quadratic
energy. The literal 3,+1 rules, not an abstract norm argument, supply the
arithmetic content. An infinite simple ray still forces linear energy.

All deductions are author-recorded; finite occupation checks are not an
independent proof review or an estimate on the remaining positive mass.
