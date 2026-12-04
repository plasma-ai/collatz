---
name: theory/models_computation/unit_return_trace/L8132_critical_incoming_correction/_refutation
title: "Positive critical incoming correction — refutation"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Positive critical incoming correction — refutation

***

Set s=log_2(3), lambda=3^s/6 and G_c=sum lambda^k h_k, with h_k=P^k 1 for the genuine inverse operator P. Put g_c(y)=G_c(y)/(y+1/3)^s. [[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_index|L8131 proves finiteness]] at every positive odd integer.

Consequently the infinite critical function G_c is a constructed object, not
an open existence premise. It satisfies the exact resolvent identity. Its
incoming drift on all odd predecessors is

    g_c(y)-sum_{Tn=y}g_c(n)
       = [1-(1-(3y/(3y+1))^s)G_c(y)]/y^s.                  (11)

This repair needs the upper bound G_c(y)<1/(1-(3y/(3y+1))^s). That bound is
false in the true integer map.

`wiki/research/models_computation/unit_return_trace/arithmetic_boundary/evidence/util/critical_green.py` computes finite sums of actual first-visit contributions,
with initial integer height cuts 255,1023,4095,16383. These are source-height
cuts, not assertions that targets lie below the same cut. At the first cut
the largest visited odd integer is 4373; target 3077 already violates the bound.
The numerical largest ratios to that bound are respectively 1.813,2.241,2.424,
2.501, all at 3077. The refutation has an exact certificate: sum the words from
odd n<=255 reaching y=3077, replacing each summand (3^s)^k/3^A by the smaller
rational (57/10)^k/3^A. The retained exact sum is greater than 10321, while
2y+1=6155. The inequality 57/10<3^s follows from the checked integer comparisons
2^15849<3^10000 and 3^15849*10^10000>57^10000. No floating-point comparison is a
premise.

The failure survives deletion of multiples of 3 and the finite exception cut
N=1025. All predecessors of y=3077 are at least 2051. Since y==8 mod 9, the
predecessors divisible by 3 have a==3 mod 6; G_c(n)=1 at those n. Their
normalized removed mass is

    E_y=3^s sum_{a=3 mod 6, a>=1}3^(-a)=3^s*27/728 < 1/4.

Here 3^s<6 follows from lambda<1. Also s>3/2 gives, by Bernoulli's inequality,

    1/(1-(3y/(3y+1))^s) < 2y+1.

The exact lower sum exceeds (5/4)(2y+1)=30775/4, so
1+E_y-(1-(3y/(3y+1))^s)G_c(y)<0. The incoming drift is negative even on the
intended unit domain n>=1025. Convergence and nonnegativity imply it is already
negative for a sufficiently large finite ordinary-height cutoff. This last
conclusion is existential; the source-height certificate does not supply the
least such target-graph cutoff.

This refutes the critical-discount incoming-flow correction. It does not assert
that every individual edge reverses g_c or that every nonlinear use of this
function is impossible. Critical finiteness holds on the production-five and
threshold-ten controls by the general convergence theorem. It cannot be used as the
separator.
