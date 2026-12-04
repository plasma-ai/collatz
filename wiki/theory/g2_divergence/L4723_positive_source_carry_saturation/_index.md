---
name: theory/g2_divergence/L4723_positive_source_carry_saturation
title: Positive F sources force eventual carry saturation at specified caps
desc: Unique forward relative-carry maps and complete graphs at caps three through seventeen exclude nonperiodic unresolved paths.
tags: []
sources: []
id: L4723
statement: >-
  Use the reverse F carry banks U_S, T_w and B_w of L4715.
   For each integer S with 3<=S<=17, every hypothetical positive integer
   F-infinite orbit has a finite block prefix w such that
   B_w=T_w(U_S). Once true this equality persists after every further
   prefix. No common prefix length or assertion for S>17 is made.
status: proved
tier: 0
depends_on: [L4715]
created: 2026-10-28T07:18:17Z
updated: 2026-12-04T02:12:50Z
---

# Positive F sources force eventual carry saturation at specified caps

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument and exact finite checks,
tier 0. No independent verification or solution of L528 is claimed.

## Forward preimages

The [[theory/g2_divergence/L4715_word_carry_saturation/_index|finite bank theorem]]
defines U_S and its whole-block bound K<5*2^s. Reverse an edge by
matching odd states y=2^s x+K. If their forward odd exponents are a,e,
then s'=s+a-e and K'=(3K-2^s+1)/2^e. Put N=3K-2^s+1.
Among nonnegative-excess transitions parity forces the unique candidate
e=min(v2(N),s+a). If N=0 take e=s+a. Discard negative K', e<1,
and invalid oddness: K' is odd when s'>0 and even when s'=0.
At a whole block retain only s'=0,K'=0 or s'>0,0<K'<5*2^s'.
Apply a=1 repeated d-1 times, then a=2, to obtain the partial map D_d.
It is the unique preimage under the reverse relation T_d. Intermediate
excesses also obey the cap: they do not increase on a=1 and can only
increase at the last step. This formula is checked against every
reverse edge at caps through fourteen.

For target set A, its remaining targets after forward word w are
A_w=T_w^(-1)(A). Appending block d applies D_d to every remaining
state, discarding undefined transitions. The bank B_w meets A precisely
when zero belongs to A_w. Undefined continuation remains undefined;
a path reaching zero stays zero under further D maps.

## Finite certificate and infinite implication

The portable evidence exhausts U_S and the full D2,D3 graph for every
3<=S<=17. Every recurrent nonzero component is a simple directed cycle.
At cap seventeen there are 227049 states and eight cyclic components,
the largest of size twelve. The proof uses complete graph closure,
not a sampled word horizon. The generated graphs are reproducible from
the displayed integer recurrences and have no cached input certificate.

For any target in U_S, an unresolved infinite preimage path would
remain nonzero in this finite graph, and eventually follow one of
its simple cycles. Thus the original F word would be eventually
periodic. A nonempty F period has affine data (3^O,B,2^L) with
3^O>2^L and B>0. If its h repeats start at a fixed positive integer x,
then integrality implies

$$2^{Lh}\mid(3^O-2^L)x+B.$$

Indeed the iterated formula for (3^O-2^L)x_h+B has odd numerator
3^(Oh) times the displayed constant. The positive fixed constant
cannot be divisible by arbitrarily high powers of two. Therefore
every target reaches zero or becomes undefined. There are finitely
many targets, so all resolve by one finite prefix. This is exactly
B_w=T_w(U_S). The persistence clause is supplied by L4715.

## Integrality and controls

One fixed positive integer rules out periodic F tails; a negative
or 2-adic periodic source does not satisfy that argument. The signed
cycle survives. The ternary graph certificate is not transferred to
5x+1. Saturation itself does not force an improving target to occur.

## Roadmap

The specified finite-cap implication is complete at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/occurrence|occurrence construction]] keeps the remaining
source phases and gives a finite adaptive cover. All-cap classification
and actual useful acceptance along divergent-H2 returns remain open.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/evidence/_index|portable source-phase driver]]
recomputes the declared finite checks and controls. Its owning page gives
the command and exact domains. These checks do not extend the scope of
the proof to an unproved infinite supplier.
