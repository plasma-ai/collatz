---
name: theory/g2_divergence/L4975_p5_packet_character_resonance/_proof
title: "Coherent characters in mixed exchange packets - proof"
desc: |
  Mixed current and next-depth differences do not give a universal square-root bound for every character of exchange packets.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-10-27T22:10:00Z
---

# Coherent characters in mixed exchange packets - proof

***

This proves [[theory/g2_divergence/L4975_p5_packet_character_resonance/_index|L4975 at its stated scope]].

Fix prefix233, a frozen terminal two, and t disjoint adjacent free
pairs, each either23 or32. Fixed depth-two letters may be inserted between
free pairs. With the notation of L4974, let the first free pair immediately
follow the prefix and let P(xi) be the mixed current-row8/12 and next-depth2/3
polynomial. It is

```text
P(xi)=(chi_xi(beta_8)-chi_xi(beta_12))
       (1-chi_xi(delta_0)) product_(i>0)(1+chi_xi(delta_i)).
```

Write delta_i/M=u_i/2^k_i in lowest terms. Each u_i is odd, k_i strictly
increases with the pair position, and consecutive free pairs have exponent
gap7. Inserting fixed letters makes these gaps arbitrarily large.

Choose an odd frequency xi modulo2^k_0 so u_0 xi is congruent to
2^(k_0-2)+1. Its first centered phase epsilon_0 is strictly between1/4
and1/2. Given xi at precision2^k_(i-1), the residues u_i xi at precision
2^k_i can range over all lifts of their residue modulo2^k_(i-1).
Choose the representative nearest zero and invert the odd u_i. This preserves
every earlier phase and gives |epsilon_i|<=2^(k_(i-1)-k_i-1).
Choose gaps with 2^(k_i-k_(i-1))>=128t. Then |epsilon_i|<=1/(256t).

The row difference has magnitude sqrt(2), since its phase shift is an odd
quarter turn. Using |sin(pi x)|>=2|x| on |x|<=1/2 and
cos(pi x)>=1-5x^2 on the small later phases, and multiplying the latter
positive bounds, gives

```text
|P(xi)|/2^t >= 2|epsilon_0|(1-5 sum_(i>0)epsilon_i^2)
             > (1/2)(1-5/(65536t)) > 1/4.
```

This proves a family with |P(xi)|>2^(t-2) for every t>=1. Consequently no
constant C bounds every such mixed polynomial by C sqrt(2^t) at every
character. All words within each packet have the same full counts, frozen
terminal and first-crossing condition; a suitable band is obtained by taking
b=floor(log2(3^K))-1, which has K_b=K.

The assertion concerns formal character sums before the actual interval
window is applied. It does not refute an interval-weighted estimate, a
full-type bound after summing other packets, or the selected-count supplier.
Both signs and the quinary odd units admit the same character construction;
no exclusion of their ordinary orbits follows. Literal phase occupancy is
still governed by L4971's interval and terminal mask.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
