---
name: theory/g0_cycles/L8663_periodic_shift_obstruction/_proof
desc: A same-residue expanding edge and a locally realizable contracting residue cycle force contradictory shifts.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L8663_periodic_shift_obstruction/_proof

***

Suppose the shift in
[[theory/g0_cycles/L8663_periodic_shift_obstruction/_index|L8663]]
exists. On a literal edge 3n+1=2^e m, exponentiating its inequality
and using positive logarithm arguments gives exactly

$$
3\alpha_{n\bmod M}-2^e\alpha_{m\bmod M}\geq1.
$$

The edge 12M-1 to 18M-1 has e=1 and both residues -1 modulo M.
Both values are odd, prime to three and at least five. Replacing M in
these two expressions by tM gives arbitrarily large such edges. Thus
alpha_(-1)>=1.

Write M=2^b q with q odd, and let q_0 be q with its factors of three
removed. With phi(1)=1, choose

$$
K\geq\max(1,b),\quad K\equiv1\pmod{\varphi(q_0)},\qquad
E\geq2K,\quad E\equiv K\pmod{\varphi(q)}.
$$

Consider the word consisting of K-1 ones followed by E-K+1. Its unit
affine coefficients are C=3^K-2^K and D=2^E-3^K>0. Euler's theorem
gives D=-1 modulo q_0, while D is prime to three and odd. Hence
gcd(D,M)=1. Also C+D=2^E-2^K is divisible by q and by 2^b, so the
rational fixed point xi_0=C/D has residue -1 modulo M. Its rotated
values xi_i have odd numerators and denominators dividing D.

Each individual rational edge can be realized by an integer edge with
the same two residues and exact exponent. Choose n congruent to xi_i
modulo 2^(e_i+1) M, interpreting the rational residue using its invertible
denominator, and put m=(3n+1)/2^e_i. Then m is an odd integer and
m=xi_(i+1) modulo M. Take n arbitrarily large. If three divides M,
the residue already makes n prime to three, because every rotated
unit row is nonzero modulo three. Otherwise select a lift avoiding
zero modulo three. The successor m is automatically prime to three.
Both endpoints can exceed any fixed cutoff.

These are individually realized integer edges, not an integer cycle.
Nevertheless the assumed inequality applies to every edge and supplies
the cyclic system

$$
2^{e_i}\alpha_{r_{i+1}}\leq3\alpha_{r_i}-1,
\qquad r_i=\xi_i\pmod M.
$$

Composition gives D alpha_(-1)<=-C, which contradicts alpha_(-1)>=1.
This proves the assertion for every positive M.

For the small explicit instance M=18, 35 to 53 has e=1 and
1493 to 35 has e=7. Every endpoint is 17 modulo 18, giving
alpha_17>=1 and alpha_17<=-1/125 directly. All edges use full forcing
one and actual positive integers. The obstruction does not distinguish
the existence of cycles in other maps, and claims no such exclusion.
