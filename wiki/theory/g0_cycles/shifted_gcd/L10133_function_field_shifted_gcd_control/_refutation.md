---
name: theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/_refutation
title: "A Frobenius control for the function-field shifted-gcd bound"
desc: "Explicit primitive polynomial cycles in characteristics two and three violate the proposed shifted-gcd degree bound; separability and integer transfer remain open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A Frobenius control for the function-field shifted-gcd bound

***

The substitution must first preserve the equation. For division base B and
multiplier A, the shifted recurrence uses

    z=((A-B)x+1)/B,
    B^e z_next=A*z+B^(e-1)-1.

Keeping the literal shift x+1 requires A=B+1. But for nonconstant polynomial
B, this gives deg A=deg B. If every rational phase has positive degree,
the constant one cannot cancel A*x, and telescoping degrees gives
sum e_i=m. Since e_i>=1, all e_i=1, whose only cyclic value is x=-1.
Thus this literal version has no positive-degree cycle for a simple degree
reason, at every degree, including bases of degree at most six. It loses
the real expanding/contracting balance of the integer problem.

Allowing independent coprime A,B restores that balance but gives actual
counterexamples to the proposed degree bound. For p=2 or 3 put

    B=t^p, A=t^(p+1)+1, m=p^2,
    e=(1,...,1,p+1) with m-1 initial ones, H=p.

All base degrees are at most four. The word is primitive, gcd(A,B)=1,
and E=p^2+p. Frobenius gives

    B^E-A^m=-1.

The closed cycle is therefore polynomial at every phase, with common
denominator one. Its minimum degree is 9 for p=2 and 32 for p=3. The
exact shifted gcds for ((A-B)n_i+q) are

    p=2: t^6+t^2, degree 6 > deg B=2;
    p=3: t^12-t^3, degree 12 > deg B=3.

Even the uncorrected literal shifts n_i+q have gcd degrees 3 and 4,
respectively, larger than deg B. Adjacent rows and the closing row are
checked exactly in F_p[t]. These are counterexamples to the analogue,
not positive-rational counterexamples to the actual WIN. Finite fields
have no real positivity order; positive degree is the explicitly tested
replacement. Exhausting further degree-six pairs cannot rescue a statement
already refuted by these degree-three and degree-four inputs.

The best immediate repair removes the Frobenius case: require a nonzero
derivative of D and a period prime to the characteristic. Its first test
exhausts the following monic coprime pairs after that filter:

    F_2, deg B=3, deg A=5, word (1,1,3): 128 pairs,
        two positive-at-infinity cycles, no bound violation;
    F_3, deg B=2, deg A=3, word (1,1,1,3): 144 pairs,
        no positive-at-infinity cycles.

No universal separable analogue is proved. More importantly, no implication
from such an analogue back to the fixed integers 2 and 3 is supplied.
Degree counting alone cannot give that transfer. This route is OPEN at
both the separable theorem and its integer transfer, with the unrestricted
supplier FALSE. There is no reason here to pursue a larger blind census.
