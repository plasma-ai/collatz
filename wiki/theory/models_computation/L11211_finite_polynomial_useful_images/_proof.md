---
name: theory/models_computation/L11211_finite_polynomial_useful_images/_proof
title: "Proof: Finite polynomial useful classes and complete image forms"
desc: "Six saturated coefficient modules retain exact local useful thresholds and fully priced source pairs at unchanged polynomial degrees."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: Finite polynomial useful classes and complete image forms

***

The shared assets/polynomial_manifest.json names exactly the six parameter
cases in the statement. Each module input retains the integer coefficients
of a complete basis; each witness input retains two integral polynomial
tuples, their actual primitive integer vectors and complete primitive pairs.
These are mathematical inputs, not cached success output.

Reconstruct every coefficient equation of K*P=0, clearing whole row
denominators and row gcds. Let A be that integer matrix and B the retained
coefficient basis. The checker verifies A*B^T=0,
rank A+rows(B)=columns(B), and every nonzero Smith factor of B is one.
Consequently B spans the full saturated integral coefficient kernel, not a
proper finite-index sublattice.

Evaluate every tuple with the stated common multiplier. The free columns
n,...,d determine binary divisibility of all columns by L13280's integral
local Cramer basis. If Y is their image, the checker forms an HNF basis of

```text
row_Z(Y)+2^(s+1) Z^(d+1-n).
```

It tests every vector 2^s(1,b_1,...,b_(d-n)) with b_i in {0,1} by exact
rational inversion. There is one at the reported s and none at s-1.
An earlier useful vector could be doubled into grade s-1, proving that s
is least. With H_s a basis after adjoining 2^s times the coordinate vectors,

```text
log2[M_D:M_D(s)]=s(d+1-n)-log2 |det H_s|.
```

This follows from the image isomorphism modulo 2^s. It proves each reported
index independently of the discovery reductions. All inputs have initial
common binary valuation zero.

HNF with transformation on Y gives all zero-evaluation basis directions.
There are respectively 0,10,15,20,40 and 14, totalling 99. The checker
reconstructs each polynomial tuple, divides each coordinate by 6561Q-1024,
and verifies integrality and every lower-degree coefficient equation.
This is a finite check of the exact quotient, not its universal proof.

For every retained form the checker separately verifies the formal equations,
evaluates the tuple, clears its entire vector denominator and gcd, checks
lambda_n odd, and checks every original cancellation row. It computes both
complete heads and original coefficients, then the entire pair denominator
and individual gcd. It compares the resulting primitive pair with the retained
one, including its exact coefficient height and |a|>1 integer-root guard.

Finally it recomputes xi directly from the original complete deposits modulo
2^(K+2). Their exact increasing binary valuations bound every omitted term,
so observing valuation K certifies the infinite-source value. The complete
pair identity and all prices are verified without an LLL search. The five
d=8 image witnesses give the same primitive source pair up to sign.
The auxiliary nonunit formal-order control in the research page is also
reconstructed, separately from the complete source.
