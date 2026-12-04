---
name: theory/models_computation/unit_return_trace/L8143_heavy_proper_descents/_proof
title: "Heavy proper integer first descents \u2014 proof"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Heavy proper integer first descents — proof

***

Put A_j=floor(j log_2 3) for 0<=j<r and A_r=ceil(r log_2 3).
The differences a_j=A_(j+1)-A_j are positive. The word map has positive
intercept and contracting slope alpha=3^r/2^A_r, with a positive rational
fixed point x=C/(2^A_r-3^r). Its numerator and denominator are odd.
All proper prefixes have slope 3^j/2^A_j>1 and positive intercept.

The inverse odd-endpoint recursion shows that x realizes this rational word
with exactly its stated valuations. Any integer in its residue class modulo
2^(A_r+1) does so too. Choose a positive representative n>x. Every proper
intermediate value is then above n, while the endpoint x+alpha(n-x) is below n.
Since A_r-r log_2 3<1 and u^r>2,

    (6^r/3^A_r)/rho^r=(u^r*3^r/2^A_r)^s>1.

Arbitrarily large r satisfy the hypothesis. The proof uses a different actual
integer start for each word, so it does not give a long return from one fixed
small input or contradict a source-height restricted bound.
