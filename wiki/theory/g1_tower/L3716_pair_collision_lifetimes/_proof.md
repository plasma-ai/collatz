---
name: theory/g1_tower/L3716_pair_collision_lifetimes/_proof
desc: Parity classification proves the exact lifetime and exhibits an actual-source failure of diagonal transfer closure.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3716_pair_collision_lifetimes/_proof

Take positive pairs (x+d,x) and (z+d,z), with d!=0 and x!=z.
Twice the new difference of the first pair, according to the parities of
its base and endpoint, is

    even/even: d,
    odd/odd:   a d,
    even/odd:  (a-1)x+a d+c,
    odd/even:  (1-a)x+d-c.                                (1)

Within either mixed type the expression distinguishes x from z. Between
a homogeneous type and a mixed type equality would require
(a-1)x+c=0 or (a-1)(x+d)+c=0 at a positive endpoint. Both are
impossible for a>=3 and c=+1 or -1. Between opposite mixed types it
would require (a-1)(x+d+z)+2c=0; positivity makes that impossible too.
The homogeneous types disagree because d!=0. Thus the equal differences
survive one step exactly when all four states have the same parity.

Write Delta=z-x. All four parities agree exactly when both d and Delta
are even. On such a step each difference is multiplied by the same odd
number divided by two. Both valuations decrease by one. Hence equality
persists for exactly

    r=min(v2(d),v2(Delta))                                (2)

successive steps, and fails at the following step. The four forward orbits
remain positive for both signs of c, as required by the argument.

For a collision of lag p in one distinct orbit prefix, r cannot be at
least p. Otherwise the two starting states have the same length-p parity
word. Its affine map has slope a^o/2^p!=1. Equal lag differences would
give (a^o/2^p-1)(x-z)=0, contradicting x!=z. Thus r<p.

## Actual-source failure of diagonal closure

Let D(u^y v^x)=u^(y-x), and let each L send a state monomial to its
actual next-state monomial. A universal linear operator A satisfying
D(L_u L_v)=A D cannot exist on the pair terms, even when lag is retained.
In the orbit starting at 27,

    (x_4,x_2)=(47,62),       (x_58,x_56)=(46,61).

Both have lag two and difference -15. The next pairs are (71,31) and
(23,92), of differences 40 and -69. The difference of their two input
monomials lies in the kernel of D, but its paired image does not.
Both pairs and their images are in the same length-60 ordinary prefix.

This is only a failure of that linear closure. A method retaining the
absolute pair states or using nonlinear information from the whole
correlation polynomial is not excluded.

## New collisions and complete chains

The preceding lag-two differences at starts 1 and 55 are -10 and -30.
Their equality is therefore newly born at the next shift; paired transfer
does not merely remove existing collisions. For fixed lag and separation of
starts, a chain begins at such a birth or at the initial boundary. Formula
(2) gives its full remaining length, truncated only by the selected cut.

There are also long surviving chains on the same source: x_0=27,
x_15=155, and x_30=283 give two differences 128 and r=7. The distinct
length-71 prefix has 36 unordered collisions, hence X_N=72 in the
ordered convention. These are checked finite witnesses, not an asymptotic
estimate of collision births.

The proof applies equally to a=3,c=-1 and a=5,c=1. Its use of positive
ordinary integer states makes the valuation and parity argument literal,
but it does not produce a ternary-specific energy gain.
