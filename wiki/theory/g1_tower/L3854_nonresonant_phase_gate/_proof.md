---
name: theory/g1_tower/L3854_nonresonant_phase_gate/_proof
desc: Proof and exact scope of L3854.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3854_nonresonant_phase_gate/_proof

***

This is the author proof of [[theory/g1_tower/L3854_nonresonant_phase_gate/_index|L3854]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

## The paid phase-change carry gate and its exact exception

Write a local integer quotient as

    P/t = 3^d u,       k=v_2(3^d u+1),       out(u)=u,

and take 1<=h<d. Put M=3^(d-h)u. Then

    3^h(M+1) = (3^d u+1)+(3^h-1),
    3^h(M-1) = (3^d u+1)-(3^h+1).                            (PG)

Whenever the two valuations on the right differ, the valuation of their
sum is their minimum. Define

    e_+(h)=v_2(3^h-1),      e_-(h)=v_2(3^h+1).

If k>max(e_+,e_-), the two paid split norms are exactly

    R[-M,M+1] = 2^e_+/u,
    R[M,1-M] = 2^e_- M/[u(M-1)].                            (PSP)

Here M+1 and M-1 are prime to three. Elementary factorization gives
e_+=1 for odd h, e_+=2+v_2(h) for even h; and e_-=2 for odd h,
e_-=1 for even h. Therefore

    R[-M,M+1] <= 4h/u,      R[M,1-M] <= 6/u.                 (PB)

These are bounds on fully paid split comparisons, not a claim that a
changed phase is forbidden. For r nonresonant uses with sum h_i=O(N),
r=o(N), and bounded reuse of original phase gaps, the sum of their new
positive functionals is at most

    sum_i log2(24h_i) <= r log2(24 sum h_i/r) = o(N).          (PA)

The heights only decrease Phi-epsilon log H. The bounded reuse and phase
budget hypotheses are necessary; they are not inferred from an arbitrary
signed matrix. The scaled original comparisons and the eventual residual
network are not included in this bound. They remain to be paid.

The resonance exception is real. If k>=3, enhanced carry in M+1 can occur
only at e_+(h)=k, hence h=2^(k-2) times an odd integer. For any such k,h,
choose r>=1 with K=2*3^(r-1)>k, and put

    u=(2^K-1)/3^r,       d=h+r.

Then u is prime to six, v_2(3^d u+1)=k, but M=3^r u=2^K-1 and
v_2(M+1)=K. The split has

    Phi=log2(2^K/u) ~ r log2(3),       log H=K.

This is an explicit counterexample to dropping the nonresonance condition.
It varies u and hence the source; it is not an H1 orbit. Its functional
grows only logarithmically in its comparison height. In particular the
family supplies no cofinal linear-height upper consumer.

Applying the gate to an actual row requires its binary and ternary clocks
to satisfy the stated inequalities. A normalized packet does not inherit
a literal unit-letter clock identity without proof; L3857 states the
needed valuation hypothesis and gives a counterexample when it is omitted.

**Standing:** (PG)--(PA) and the resonance family are proved at author standing. The
nonresonant transport stage cannot by itself provide the extensive new
functional required by (G). A proof still needs correlated residual
recombination or a priced resonant construction on the same source.
