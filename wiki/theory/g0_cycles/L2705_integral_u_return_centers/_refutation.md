---
name: theory/g0_cycles/L2705_integral_u_return_centers/_refutation
desc: "The return words (1,3,1) and (1,1,3) have centers 31/5 and 19/5 inside a primitive full-U source of minimum above one."
tags: []
sources: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:50:10Z
---

# theory/g0_cycles/L2705_integral_u_return_centers/_refutation

***

Use the exponent word

```text
e=(1,1,1,1,1,1,1,3,1,1,1,1,1,1,1,1,1,1,
   2,1,5,2,2,1,1,1,3,1,1,2,1,1,4,1,2,7).
```

It has half totals t=18, a=29 and D=149450423=137*1090879.
For any nonempty word W define

```text
rho(W)=sum_(j=0)^(|W|-1) 3^(|W|-1-j)*2^(sum_(k<j)W_k).
```

The phases defined by x_0=rho(e)/(2^58-3^36) and
x_(i+1)=(3x_i+1)/2^e_i are positive, distinct and close after 36
steps. Exact reconstruction gives reduced denominator 1090879 and
minimum 1490369/1090879>1. Every U_i is integral and H is nonconstant.
The shared evidence verifies these facts at every phase, rather than
using only the one signed return.

At indices i=6 and j=9 one has

```text
(h_i,U_i)=(h_j,U_j)=(-2,21),
A=e[6:9]=(1,3,1), B=e[24:27]=(1,1,3),
l=3, c=5, 2^c-3^l=5,
rho(A)=31, rho(B)=19.
```

The two centers are therefore 31/5 and 19/5. They satisfy the entire
signed-state relation 4*(31/5)-19/5=21 without either being integral.
The actual reduced forcing is congruent to four modulo five, so the
centers 1090879*31/5 and 1090879*19/5 remain nonintegral after the
source has been made ordinary at its own forcing.

## What a signed return does imply

In general, equality of the endpoint heights forces the two physical
return totals to agree: c_A=c_B=c. Write ell=max(-h_i,0), r=max(h_i,0).
Subtracting the two affine return equations at the equal signed state
gives

```text
(2^c-3^l)U_i=2^ell*rho(A)-2^r*rho(B).
```

For d=2^c-3^l!=0 the centers c_A=rho(A)/d, c_B=rho(B)/d therefore obey
2^ell*c_A-2^r*c_B=U_i. This is one integral relation, not two
divisibility statements. If both centers were positive ordinary phases
of nonfixed shorter cycles, global leastness could exclude the return.
Neither center integrality nor nonfixedness follows from the return
state: the displayed source refutes the first, while return word (2)
has the allowed fixed center one. Ordinary unit membership and leastness
of the entire source have not been supplied by this counterexample.
