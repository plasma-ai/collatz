---
name: theory/models_computation/fixed_source_rigidity/L11311_cheap_source_reading_precision/_proof
title: "L11311: the exact precision of a cheap source reading — proof"
desc: "Complete author argument, with the original-source and finite-scope limitations retained."
tags: []
sources: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11311: the exact precision of a cheap source reading — proof

***

For a finite binary word, expansion of the recurrence gives

    alpha=sum_j lambda_j p^j q^(R-j),
    gamma=(p-q)sum_j lambda_j sum_(i<j)e_i p^(j-1-i)q^(R-j+i).

Since p is a unit modulo M, exactly one source residue modulo M
realizes every endpoint through R+k. Evaluating the contacts at that
residue gives

    s_* alpha+gamma=0 modulo M.

The strict real upper bound in
[[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_index|L11310]]
applies to each nonzero row and every real 0<s<=S, independently of
integrality of individual formal states. Under the stated cheapness it
makes |Phi^(s)|<q^k.

If alpha=0 on the whole selected collection, each gamma/q^R is an
integer multiple of q^k by the congruence. Apply the strict bound at
s=1 to conclude gamma=0 for each row. The zero row causes no exception.

Otherwise choose a row attaining a0. The slope bound gives

    2^a0<=|alpha|<=p^R||lambda||_1<=M/(S+1).

Thus M0 is integral and M0>=S+1>S. If an integer s in [1,S]
annihilates every row, subtract its equality from the congruence for
the chosen row and cancel its power of two. The remaining slope is
odd, giving s=s_* modulo M0 and hence s=s0.

Conversely, if 1<=s0<=S, every slope in the collection has valuation
at least a0. Thus M divides (s0-s_*)alpha and s0 alpha+gamma for
every row. Its formal value is an integer multiple of q^k and has
absolute value strictly below q^k, so it is zero. This proves both
directions without assuming that the formal path at s0 is integral.

## Loss of one bit is possible for an entire cheap kernel

Take p=3,q=2,R=17,k=16. Starting at y0=1 generate the integral
binary recurrence with e_i=y_i modulo2 through digit32, and then flip
only digit32. The complete 18-by-16 matrix has a rank-three integer
kernel with a saturated basis of norms10,10,12. All lie below
2^32/3^17, the source-1 cheapness threshold. The original early states
are unchanged and every kernel row reads source1, but the modified final
endpoint at source1 is not integral. The complete prefix residue is
2^32+1 modulo2^33, whereas the gcd of its kernel slopes is2.

Consequently M0=2^32 and s0=1, exactly as the proposition predicts.
This is a positive integral common zero of all cheap rows, not an
empty-budget example. It refutes removal of the odd-slope hypothesis
from a claim that cheap rows read the entire prefix. The retained basis
is checked against the saturated HNF kernel, with all endpoints and the
final failed integrality test reconstructed.

For native use, one must additionally intersect the resulting singleton
with the actual chart congruence and positive-original domain. The
proposition gives no bound for the source heights of successive finite
lifts, and no assertion about their common ordinary-integer intersection.
