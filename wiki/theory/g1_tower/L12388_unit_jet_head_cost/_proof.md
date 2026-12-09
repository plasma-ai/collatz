---
name: theory/g1_tower/L12388_unit_jet_head_cost/_proof
desc: Two literal contact rows force the old-head norm, while an explicit pair proves unit jet and independent image.
tags: []
sources: []
created: '2026-10-29T19:50:00Z'
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L12388_unit_jet_head_cost/_proof

***

For odd multiplier p, every finite shortcut parity word of length ell
determines a unique starting residue modulo 2^ell. Indeed, if it has o
odd steps and affine intercept b, its terminal identity is
2^ell x_ell=p^o x_0+b, and p^o is invertible modulo 2^ell.
The residue realizes the word: reverse induction through its prescribed
branches, or induction on the initial parity, gives the asserted parity
at each step. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Choosing a positive member of that residue gives a positive
finite orbit for each of the three maps in the statement. For 3x-1,
every positive odd x has (3x-1)/2>=1.

The source coefficient before an odd step preceded by e even steps,
with E earlier even steps, is eta 2^E(2^e-1). The complete word
E O E^r O^d E O therefore gives

    F=eta(1+2(2^r-1)z+2^(r+1)z^(d+1)).

This is the full source at the stated order; no old coefficient is
discarded. Write M=2(2^r-1) and L=2^(r+1). Direct multiplication
shows that

    U=(1-L z^(d+1), eta(1+M z)),
    V=(z, eta(z+M z^2))

both have grade at most d+1 and contact through degree d+1. Their
cross polynomial is -eta L z^(d+2)(1+M z), nonzero at the positive
clock 2/p. Hence their evaluated images are independent. Since U has
Q(0)=1, the full leading ideal is Z. The full coefficient norm of U
is 2+L+M=2^(r+2).

For any integral contact at this grade, its first two remainder rows are

    R(0)=eta Q(0),  [z]R=eta(M Q(0)+[z]Q).

The four distinct coefficient slots alone contribute at least

    2|Q(0)|+|[z]Q|+|M Q(0)+[z]Q|
      >=(M+2)|Q(0)|.

For Q(0)!=0 this is at least 2^(r+1). Dividing by the full polynomial
gcd leaves an integral contact with nonzero constant denominator, so
the same lower bound applies to that primitive pair. This proves the
unbounded head cost at fixed d and grade, without making an optimum
claim for all coefficients.

For 3x+1, putting Y=x+1 on an odd step gives Y'=3Y/2. A maximal run
of d odd steps followed by an even state therefore starts with
v2(x+1)=d. This justifies the ternary depth interpretation. It is not
used for the signed or quinary controls.

The example is a family of separate finite positive integers, not one
integer with an infinite H1 orbit. It rules out a bound using only the
local depth, grade and unit leading ideal. It leaves open estimates
using the entire actual H1 source and its complete mixed-class phase.
