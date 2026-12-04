---
name: theory/g0_cycles/L2706_sum_spacing_half_target_relaxation/_refutation
desc: "S-context spacing and full integer U do not replace ordinary S in the unit half-target supplier."
tags: []
sources: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:19:42Z
---

# theory/g0_cycles/L2706_sum_spacing_half_target_relaxation/_refutation

***

Take

```text
e=(2,1,2,1,2,1,4,2,1,3, 1,1,1,1,1,1,1,2,3,1),
(t,a)=(10,16), D=f=6487, M=124585,
min(x)=54185/6487,
alpha=(2,1,2,1,2,1,1,2,3,1),
H=(3,2,2,1,1,0,0,3,3,1),
U=(1,-1,-3,-3,-5,-4,-6,-9,-5,-1),
6487*S=(873447,669681,1020739,773663,1170225,
        882534,1330288,2001919,1516035,575811).
```

The source is reconstructed from x_i=rho(rot_i(e))/(D*M).
Its reduced forcing is f, and its 20 forcing-f odd phases are distinct;
the evidence verifies closure and every exact valuation. Thus it is a
primitive positive rational unit source, with full integer U and min(x)>1.

For each nonzero S difference, examine its maximal common (alpha,H)
context. Extending a context increases 2^c, so the maximal one gives the
smallest quotient for that pair. The complete minimum is 699/499>1,
attained at (0,5) with empty context. Equal complete forcing words have
equal S fixed points and contribute no nonzero difference.

There are binomial(15,9)=5005 positive ten-letter exponent words of total
16. The complete check finds rho(v) nonzero modulo 6487 for every one.
For a legal q, v_i=alpha_i+q_(i+1)-q_i has those totals and
N(q)=2^q_0*rho(v). Since D is odd, D|N(q) would give D|rho(v),
contradicting that finite enumeration. This excludes the whole half cell,
not just the strip boundaries.

The source lacks ordinary unit S and global leastness. It refutes the
spacing relaxation only. In particular the complete ordinary-source
half-target implication is not refuted. A stronger S test succeeds here:
S_4-S_1=500544/6487 has mixed core 869/6487<1. Supplying such a
strict core on every admitted ordinary source remains open.

**Verification standing:** author-recorded argument and exact finite checks.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|retained checker]] uses corpus inputs only;
its successful execution is not independent review.
