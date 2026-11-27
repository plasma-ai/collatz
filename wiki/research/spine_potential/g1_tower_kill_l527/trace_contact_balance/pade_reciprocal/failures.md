---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/failures
desc: "Exact failure points of binary, compressed-determinant, dual and reciprocal repairs."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/failures

***

Read this log before treating a structural identity as a size estimate.
All statements concern the complete pair metric unless explicitly qualified.

| Link | Missing input and standing | Repair still allowed |
|---|---|---|
| Top parity for arbitrary source or every grade | False without odd coefficients, and false at grade T: (X^T,0) has top(1,0) | Restrict to odd coefficients and n<T |
| Every primitive trace generator has binary diagonal normality | False at k=4, alpha=x^7 over modulus0x11d; rank 126 of 129 | Specified-source rational normality or unequal-grade coordinates |
| Full circulant singular values control diagonal compression | False in general: a unitary matrix can have singular principal compression | A selected-compression determinant or inverse-column estimate |
| Binary nonsingularity pays the full determinant | Unproved; it supplies a two-valuation, not the necessary odd absolute size | Bound the actual determinant rather than its valuation |
| Reversed dual pencil without endpoints | False: it misses index d^2 and, for N_b, parity scaling | Include the two endpoints and every prime power |
| Unit resultant and cyclic shift code imply balance | False for g=(1,X), whose last minimum is d | Use trace-source arithmetic beyond these code invariants |
| Complete character orthogonality proves the dual minimum | Unproved; it just identifies the dual recurrence | A source-specific incomplete-sum or recurrence estimate excluding all short dual points |
| Literal n(w)/m(w) is always defined modulo d | False at k=5,a=3: m(w) has common factor 3 with d | Use a unit chart; a general CRT change still needs a height bound |
| A reduced CF inequality can omit the axial case | False for nonunit residue r: (d/gcd(r,d),0) belongs to its modular line | Keep the reduced denominator and the axial branch |
| Integral reciprocal construction always gives a transverse pair | False: a minimal-basis seed has zero centred class | Existential cheap-input selection |
| Fixed-class norm lower bound survives arbitrary full content | False as an inference; content changes the projective scalar | Use the exact content formula and unit-scalar or divisor strata |
| Primitive-class description applies to every seed | False: a zero class has representatives dW for every primitive contact W | Retain the divisor strata and a quantitative selected-output rule |
| Growing fixed-scalar reciprocal degree supplies a new averaging gain | The exact signed decomposition reduces the problem to K_(c+2), up to its paid distortion | Variable scalars, direct full-dual balance, or the weak-anchor estimate |
| Large scalar relation proves large primitive output | Unproved and not asserted | Estimate the directly reconstructed and completely reduced output |
| No projective matches in a short pool excludes all cheap pairs | False inference: the pool is not an exhaustive norm ball | A structural selection estimate or certified larger domain with a mathematical purpose |

For the low-degree projective clock test, let m_e=B m_0+A m_1 and
n_e=B n_0+A n_1 modulo d. They are jointly primitive, but at a composite
modulus neither need individually be a unit. In a valid unit chart let
r be the residue, g=gcd(r,d), d_0=d/g. For nonzero r, if a_max is the
maximum regular partial quotient of the reduced fraction(r/g)/d_0,

    lambda_infinity{(x,y):y=r x mod d}
       >=min(d_0,sqrt(d/(a_max+2))).

If0<|x|<d_0, write y=gz and use the elementary rational approximation
bound |x z|>=d_0/(a_max+2). For |x|>=d_0 the axial bound applies,
while x=0 forces |y|>=d. For r=0 use its axial vector directly.
This two-dimensional image bound does not control every full dual
direction or a norm-bounded contact lift.

A concrete sufficient compression estimate for GAP A is

    log2|det A_c| >= (c/2)log2(c+2)-o(kT).

The c rows of A_(c+1) have length sqrt(c+2); Hadamard bounds their
wedge volume by(c+2)^(c/2). The Plücker formula in L11755 and the
polynomial norm loss from adjoining the R component then give A.
This determinant lower bound is OPEN. Jacobi complementary minors
replace it by a selected complementary compression, without supplying
a lower bound. Cofinal fixed-source normality alone would not suffice.

The best remaining tests aim at a source-specific estimate in the
complete dual recurrence, or variable-scalar primitive outputs with
actual norms paid. All named mechanisms have finite first tests; more
sample orders by themselves would not settle the missing estimates.
