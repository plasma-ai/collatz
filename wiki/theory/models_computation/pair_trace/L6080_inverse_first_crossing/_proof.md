---
name: theory/models_computation/pair_trace/L6080_inverse_first_crossing/_proof
desc: "First crossings form a prefix-free family whose clock-weighted validity masses sum to at most one."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/pair_trace/L6080_inverse_first_crossing/_proof

***

An inverse even step sends y to 2y; an inverse odd step sends y to
(2y-sign)/d when integral. A word with k odd letters is valid in exactly
one endpoint class modulo d^k. This follows inductively: multiplication
by two is a unit, and each odd inverse consumes one base-d digit and
maps the licensed class bijectively to the next quotient. Hence its
validity probability modulo d^m is d^-k for k<=m.

Take the first prefix at which H=d^k/2^ell reaches K. These words form a
prefix-free family S. Every successful path contains one such prefix.
For d=3 give even and odd letters masses 1/4 and 3/4. Then

```text
mu(w)=3^k/4^ell=3^-k H(w)^2,
Pr(hit)<=sum_(w in S) 3^-k
       <=K^-2 sum_(w in S) mu(w)<=K^-2.
```

The last inequality is the disjointness of prefix cylinders. Restricting
to k<=m keeps a prefix-free subfamily. Such crossing lengths obey
ell<=m log_2(d)-log_2(K), so the family is finite for finite m.

For d=5 use masses 1/2 and 1/2: mu(w)=2^-ell=5^-k H(w), giving K^-1.
Increasing m gives the Haar statement by continuity from below. The
argument works for both signs and imposes no positivity. Additional
positive-state guards only shrink the event. In particular no conclusion
about a prescribed exceptional integer follows from this upper bound.
