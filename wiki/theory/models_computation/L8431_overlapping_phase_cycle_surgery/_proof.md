---
name: theory/models_computation/L8431_overlapping_phase_cycle_surgery/_proof
desc: "Carry identities and convex combinations of separated actual source rows give complete strict whole-maximum descent."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8431_overlapping_phase_cycle_surgery/_proof

Use the carry notation and closure law of
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|L8432]].
At every supplied boundary the output is the fixed weighted mean of
the two actual source rows. Common letters preserve this identity.
The determinant hypothesis pays integrality and native parity after
the full return. It remains to prove the move identities and strict
caps, including all interior rows.

## Zero moves

Put s=2^j. The input carries of U=10^(2j), V=0^(2j)1 are 1 and s^2;
the output W=0^j10^j has carry s. Thus s*c_U+c_V=(s+1)c_W.
For source entrances x,z, the output starts at y=(sx+z)/(s+1).
Its only possible new interior peak is after j halvings and an odd
step. Let P be the U-track row after its first letter and R the
V-track row after its last letter. Directly,

    P=(3x+q)/2, R=(3z/s^2+q)/2,
    F_(0^j1)(y) = (P+sR)/(s+1).

Every other interior row is a halving of a boundary or of this peak.
The two boundary source phases differ by d; the two peak source
phases differ by d+2j. By the hypotheses neither difference vanishes
modulo the primitive period. A deterministic primitive cycle cannot
have equal values at distinct phases, so every such positive convex
mean is strictly below M. The sums of weights at j=1 and 3 are 3
and 9, respectively, and are coprime to the source determinant.

## Odd-run moves

Put a=3^j, b=2^j, L=a+b. For U=1^(2j)0, V=01^(2j) and W=1^j01^j,

    c_U=a^2-b^2, c_V=2(a^2-b^2), c_W=(a+2b)(a-b).

Consequently a*c_U+b*c_V=L*c_W. If P is the actual U-track row after
its 2j odd letters, and z the V-track entrance, the output row after
its first j odd letters is

    F_(1^j)((ax+bz)/L) = (bP+az)/L.

The preceding positive odd run increases toward this peak; after
the next halving the remaining odd run increases to the exit mean.
Thus these and the boundaries bound every interior row. Boundary
pairs differ by d, and the displayed peak pair differs by d-2j;
the phase exclusions make all bounds strict. In particular j=1
gives the exact paid peak (2P+3z)/5 for 110/011 ->101. A separate
pointwise bound on z is unnecessary. The factor-five closing guard
remains real, as the q=11 counterexample in L8432 shows. At one
source winding, 5 divides 2^N-3^K exactly when N+K is 0 modulo 4,
since 3=2^3 modulo 5. This type case is not excluded by the
unit hypotheses used here.

## Literal unit nonterminality and scope

A nonterminal positive unit cycle contains neither 1 nor 2, since
either forces the terminal cycle. Its integer minimum is therefore
at least 3. Every output boundary is at least that minimum, so the
output cannot be terminal. No denominator clearing is used.

At q=5 the source (19,31,49,76,38), word 11100, has family A with
j=1, d=1, and output (23,37,58,29,46). Its whole maximum drops
from 76 to 58. At q=247, source word 11000000 and j=3,d=1 give
output word 10001000 and maxima 320 to 152. A phase exclusion is
necessary: at q=5, source (1,4,2), word 100, has j=1,d=1=-2
modulo 3 and produces the same cycle at a different phase, with
maximum still 4. These controls are integer cycles of their stated
offsets, not nonterminal ordinary unit cycles.
