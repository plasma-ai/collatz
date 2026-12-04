---
name: theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors
desc: "A primitive compressed literal cycle passes all one-coast CRT floors, including a phase below the proposed dyadic size threshold."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors

In the binary alphabet {1,H+1}, a coast g denotes 1^(g-1),(H+1).
At trial denominator d its start value obeys

    V_next=3^g*V/2^(H+g)+d/2^(H+1).

Writing z_i=V_i/2^(g_i-1) gives

    2^(H+g_(i+1))*z_(i+1)=3^g_i*z_i+d.

For an ordinary cycle with d prime to six, z_i is positive odd and
prime to three. The next odd cofactor and the preceding coast impose

    z_i=(2^(H+g_(i+1))-d)*3^(-g_i) mod 2^(H+g_(i+1)+1),
    z_i=d*2^(-(H+g_i)) mod 3^g_(i-1).

Let R_i be the least positive CRT representative. Ordinary integrality
requires z_i>=R_i. The following fully closed nonordinary cycle passes
all of these tests.

## The word and full closure

Take H=2,d=1. Define the balanced coast word B by

    B_i=floor((i+1)*15601/4563)-floor(i*15601/4563), 0<=i<4563.

It has coast lengths three and four. Let Q=(2,2,24,1,2), and use the
complete coast word Q B^322522. Its counts are

    coasts = 1471667891,
    K = 5031665753, E = 7975001535.

The unique coast of length 24 proves primitivity of the physical
word; the exact H is two. Write the maps of B and Q as

    B(v)=lambda*v+b, c=b/(1-lambda), Q(v)=A*v+C.

At the start of Q the complete fixed point is exactly

    v=(c*(1-lambda^t)+lambda^t*C)/(1-A*lambda^t), t=322522.

The certificate proves 0<A*lambda^t<1 and
(A-1)*c+C>0. It bounds lambda^t by repeated squaring with outward
rounding to multiples of 2^-128, so all displayed bounds refer to this
unique complete rational fixed point.

At the start of the long coast, the resulting cofactor and value satisfy

    7.07049 < z < 7.07050,
    59311622 < V < 59311623 < 2^26 = 2^(H+g_max).

The strict noninteger interval proves that trial d=1 is nonordinary.
Since the normalized denominator d0 is odd and prime to three,
d0>=5. This is not a shifted-gcd counterexample.

## Coverage of every phase

The closed B cycle is computed exactly with its complete numerator
and denominator. At every one of its 4563 coast starts, z_i>1150R_i.
The input to every B repetition in the full cycle exceeds this closed
base input. Affine monotonicity therefore transfers its bounds to all
repetitions. The two changed seams are checked separately, each with
a margin exceeding 30000.

The five Q coasts each satisfy z_i>(101/100)R_i. Their small central
residue is explained by four ordinary cofactor transitions through

    92792503, 52195783, 7, 247125844421, 46336095829.

These are four adjacent rows, not a fifth closing row. The base,
insert and two seams cover the entire cyclic word. Along a coast the
phase cofactor of L10136 is constant. Every displayed CRT floor is
positive, so the full word is high and its literal values x=6V-1
have minimum greater than one.

The same certificate retains a separate control in cell (H,d)=(3,5):
use B_i=floor((i+1)*15601/3042)-floor(i*15601/3042). Every coast
length is five or six, the closing denominator is the same positive
2^24727-3^15601, the trial is nonordinary, and every CRT floor passes
with margin greater than 17. These are complete rational controls,
not finite allowed prefixes.

## Adaptive precision rejects the control

At physical phase seven of Q B^322522,

    200176727 < V_7 < 200176728,
    [V_7] modulo 2^30 = 466616320 > V_7.

The future context is 1^20,3,3,1,3, with 24 rows and exponent sum 30.
The modulus exceeds 3V_7, as the reconstruction theorem requires.
Thus this countermodel leaves the all-phase adaptive criterion intact.

Every asserted finite comparison is verified with integers or fractions
by [the local certificate](evidence/_index.md); no enormous expanded
word or saved success output is needed. The exact full cancellation is
also determined in [[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_index|the fixed-defect refinement]].
