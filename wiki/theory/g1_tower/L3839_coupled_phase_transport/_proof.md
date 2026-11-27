---
name: theory/g1_tower/L3839_coupled_phase_transport/_proof
desc: Proof and scope of L3839.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3839_coupled_phase_transport/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

## Original columns and congruence

The original source column is (1,0,0), the selected first toll column
is (a,1-a,0), and the last column is (0,beta,1-beta); every other
middle column is (0,1,0). Thus each column sums to one. The full
endpoint and the fixed original source remain unchanged. Signed output
groups need not be orbit states, and their coefficient supports are
not a certificate of binary interval ranks.

The terminal divisibility tB | Gq^nu C holds because
out_q(tB) divides G D. The source condition is
q^pA Q0 | Gq^(nu+h)w-t0, with Q0=|tA|/q^pA.
Since nu+h>=pA and pA<=vq(t0), division by q^pA gives the stated
congruence. Both a and beta are then obtained by exact integer division;
the middle equality follows by subtraction from the same z.

The integer B is odd and prime to q. The minimum q valuation of
the full normalized relation is zero; its minimum dyadic valuation
is zero. Its outside gcd is gcd(w,E,D)=1. Hence the full gcd of
(Y0,Y1,Y2,-z) is precisely Gq^nu and its outside product is
E D |w B|. The norm formula follows. A and B are odd, whereas C and T are
even. Thus the only possible zero pairs are A+B and C-T; these
are excluded because q divides C but not T. A zero triple would
force its remaining nonzero coordinate to vanish. The full relation
is therefore nondegenerate. This is the elementary input also used by
[[theory/g1_tower/L3838_joint_common_phase_price/_index|the common-phase comparison]].

## Finite coefficient reduction and phase tail

Let d=gcd(G,Q0). Solvability first requires d | t0/q^pA.
After division, q is invertible modulo Q0/d and a single progression
for w results. Impose oddness, rejecting an even forced residue.
Its modulus Q is then even and prime to q. Let F=gcd(E,D).
Admissible points exist exactly when gcd(w_h,Q,F)=1; primes of F
outside Q, together with q, exclude residues but can be avoided by
Chinese remaindering. A finite search must test those exclusions and
fail if its stated skip limit is exhausted.

For fixed h set P=q^h and R=T-C!=0. Apart from the positive constant
1/(ED), the quantity to maximize is

    max(T,|C|,|Pw|,|R-Pw|)/(|w| |R-Pw|).             (2)

Between the two roots 0 and R/P, the constant numerator terms give
multiples of 1/(u(L-u)), where u is the distance from one root and
L=|R|/P; the other two terms give multiples of 1/u and 1/(L-u).
Each is convex on the interval, so their maximum is convex. Outside
the roots all these terms decrease with distance from the nearest root.
The nearest admissible point on each side of each root therefore suffices.
No bound on the gap between coprime points is assumed.

If P>=2max(T,|C|,|R|), then |w|>=1 implies
|R-Pw|>=P|w|/2. If the numerator maximum is |R-Pw|, (2) is at
most one; if it is P|w|, it is at most 2/(P|w|); the remaining
constant cases are also at most two. Thus R_full<=2/(ED).
A finite sweep up to this threshold gives an all-phase upper bound
max(best finite value,2/(ED)). When the finite value is smaller,
the bound need not be attained and does not certify its exact optimum.

## Exact completed-block witness

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|retained evidence]]
regenerates the deep original integer orbit, constructs its complete
terminal block and checks the two strict rational brackets in the
statement. The witness chooses the first middle toll and completion
toll, full endpoint capture G=out_3(z), sigma=-1,
N=10290, b=9771, r=5145, h=11242, and

    w=0xb2fa32b895932a418af14e62c59.

The asset is the parameter record for that direction and phase in
`wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/assets/completed_early.json`.
The original integer source is regenerated rather than chosen anew.
Both transfer coefficients, all three signed coordinates, the endpoint,
full gcd, nondegeneracy and integer H/W are recomputed. No search
summary is used as a certificate. This finite improvement lies outside
L3833's two-output-group class and does not contradict it. It supplies
no cofinal margin proportional to N.
