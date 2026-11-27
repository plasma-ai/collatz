---
name: theory/g1_tower/L3871_paid_two_bank_circuit/_proof
desc: Full argument and exact limitations of L3871.
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g1_tower/L3871_paid_two_bank_circuit/_proof

***

All logarithms are base two. For a nonzero integer, out removes all factors of 2 and q from its absolute value. In every zero relation divide the full gcd, let H be the maximum absolute coordinate, and put R=H/product out(coordinate), Phi=log2 R.

On ONE fixed original prefix, choose two checkpoint subtotals X,Z and
retain their entire signed connecting toll T=Z-X. Divide the arc by its
full gcd g, writing x=X/g, t=T/g, z=Z/g; thus gcd(x,t)=1 and x+t=z.
For any integer h outside {0,x,z}, put a=x-h and b=z-h. The three
nondegenerate comparisons are

    (x,-h,-a),       (a,t,-b),       (h,b,-z).                 (P1)

Every internal edge occurs twice with opposite signs. The connecting
toll has not been discarded. For an interior arc, the complete prefix
before X and suffix after Z are also retained as comparisons; their
norms enter the full price. Grouping a toll block is charged by computing
D against the UNGROUPED original-prefix norm.

This has integer original-column ancestry. Choose A,B with Ax+Bt=h.
Before dividing by g, the internal columns are

    gh = A X+B T,
    ga = (1-A)X-BT,
    gb = (1-A)X+(1-B)T.                                     (P2)

Expand X and T in the original source and the appropriate original
toll columns. Those columns keep their binary clocks, q phases and
outside factors. The checker retains A,B, the original rows and phases,
and the full absolute column mass. This is a paid INTEGER NORM
construction. It does not prove disjoint interval supports, ranks, or
a bound for the signed spatial remainder; those requirements remain open.

Let g1=gcd(x,h), g2=gcd(a,t), g3=gcd(h,z). The g_i are pairwise
coprime: any common divisor of two divides both x and t. Hence

    h=g1*g3*r,  a=g1*g2*s,  b=g2*g3*v

for nonzero signed integers r,s,v. Set G=out(g1*g2*g3),
V=out(r*s*v), H0=max(|x|,|t|,|z|), and let Hprod be the product of
the three primitive heights in (P1). Direct outside-factor accounting
gives

    product R_vertex / R_arc = Hprod/(H0*G*V^2),              (P3)
    gain in (Phi-epsilon*log H)
      = (1-epsilon)*log(Hprod/H0)-log G-2log V.               (P4)

Indeed out(h*a*b)=G^2 V, whereas primitive normalization refunds G^3
in the product of the three outside denominators. Thus the circuit's
outside correction is Q=log G+2log V>=0. This specializes L3852;
Q>=0 alone does NOT imply that the weighted price increases.
For epsilon=1/64, improvement is equivalent to the exact integer test

    Hprod^63 > H0^63 * (G*V^2)^64.                           (P5)

All signs and complete maxima are present on both sides. This is an
exact criterion, not the missing H1 upper bound.

Counterexample to universal monotonicity: take x=27,t=1,z=28,h=12.
The primitive vertex triples are (9,-4,-5), (15,1,-16), (3,4,-7).
Their norm product is 144/25, versus R_arc=4; their height product is
1008, versus H0=28. The norm gain is 36/25 and the height ratio is 36,
so the weighted gain is positive at epsilon=1/64. This row occurs on
the positive shortcut orbit of 7: 7,11,17,26,13, with endpoint bank 7.
No infinite H1 realization or global pd assertion is needed for this
counterexample. The finite failures below cannot close signed coupling.

**Verification.** This is an author proof of [[theory/g1_tower/L3871_paid_two_bank_circuit/_index|the stated claim]]. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/_index|exact finite evidence]] tests its formulas and counterexamples; it does not prove an H1 supplier. No external theorem is a premise of the algebraic calculation.
