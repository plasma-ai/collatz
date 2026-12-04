---
name: theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_proof
desc: "Complete argument and precise scope for L7844."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_proof

***

Extend the parity-defined map to all integers for an upper count. Let
F_d(p) count the integral inverse paths of exactly d steps to p.
Dropping positivity can only increase the positive-source count.
With F_0=1 the exact recurrence is

    F_d(p)=F_(d-1)(2p)+1_(p=2 mod 3) F_(d-1)((2p-1)/3).

Induction shows period 3^d: shifting p by 3^d changes the first
argument by a multiple of 3^(d-1), and the second, when allowed,
by 2*3^(d-1). Each inverse path retains its integral congruences.
Two inverse words of fixed length cannot end at the same source,
because its deterministic forward parities would then agree.

The finite integer recurrence over all residues gives:

| d | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| max F_d | 1 | 2 | 3 | 5 | 7 | 10 | 14 | 20 | 26 | 36 | 48 | 64 | 84 |

The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|complete finite certificate]]
recomputes all 531441 depth-12 classes. It additionally checks
sum F_d=4^d and independently constructs positive inverse trees for
every class through depth seven. Thus the table, rather than a sampled
residue estimate, is the finite premise of the following argument.

If M_d=max F_d, concatenation gives M_(u+v)<=M_u M_v. Write
t=12j+r, 0<=r<12. Since M_r<=64 and

    84^5=4182119424 < 4294967296=2^32,

one obtains M_t<=64*84^j<=64*2^(8t/15).
The inverse table is a growth bound, not an operator contraction.

For the horizon count the union bound gives
max_p A_p<=64(h+1)N^(8/15). Counting visits of the N original
sources gives sum_(p in W_N) A_p<=N(h+1). Multiply the latter by
(max A)^(q-1) to prove the q-moment. Counting all visits only enlarges
the bound, so periodic endpoints cause no exception.

Under x -> -x the formal three-minus table has the same maxima.
The five-map first five maxima are 2,3,4,5,7. The certificate retains
the ordinary minus and five cycles and recomputes the five squared
Haar diagonal 1/4+(25/4)/5=3/2. No five-map divergence follows.
The bound by itself does not control arbitrarily long passages.
