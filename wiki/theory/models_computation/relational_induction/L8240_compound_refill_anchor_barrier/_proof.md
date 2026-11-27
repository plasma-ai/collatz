---
name: theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_proof
desc: "Author proof of L8240, including its exact arithmetic scope."
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T21:58:31Z
---

# theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_proof

***

The full affine map of B is (Ax+C)/D, with

    A=150094635296999121,    D=144115188075855872,
    d0=5979447221143249,     C=1052249959640429666.

Here d0 is positive and odd. Define

    lambda=A/D>1,     alpha=C/d0,
    beta=alpha-17=950599356880994433/5979447221143249>0.

For M(x)=d0*x+C, direct substitution gives
M(T_B(x))=(A/D)M(x). Its rational fixed point is -alpha, a 2-adic
integer because d0 is odd. It has native periodic word B: its affine
B-image equals itself, so every intermediate letter is integral. The
unique parity cylinder of the first L letters of B repeated forever is
therefore x=-alpha mod 2^L. Equivalently, M(x)=0 mod 2^L.
The first defect at bit L gives v2(M(x))=L. The word EOE is the
first three letters of the next B block with its third letter flipped,
so P_q has precisely v2(M)=57q+2 as its guard.

For a positive ordinary x, M(x)>0 and v2(M(x)) is finite. Each
whole B block lowers it by 57. This proves termination of this maximal
run only; it gives no decreasing measure when the block changes.

The original coefficient and carry at the endpoint are

    T_(B^q)(z)=3^K lambda^q w-a_q,
    a_q=alpha-beta lambda^q,
    y=T_(P_q)(z)=C_y w-a_y,
    C_y=3^(K+1)lambda^q/8,       a_y=(3a_q-2)/8.     (1)

Let gamma_r=3^K/2^(11r+3)=(3/8)(2187/2048)^r. Exact arithmetic
gives gamma_15>1, so

    z=3gamma_r*n+(47gamma_r-17)>3gamma_r*n.

All forward carries are nonnegative. Every prefix multiplier of B is
at least 1/2: E has multiplier1/2, EO has 3/4, and every prefix
multiplier of V is at least 1. Each whole B has multiplier lambda>1.
The smallest prefix multiplier of EOE is 3/8. It follows that the
B-prefixes exceed (3/2)gamma_r*n and the final three prefixes exceed
(9/8)gamma_r*lambda^q*n>n. This proves the uniform physical
non-descent claim, not merely its finite calibrations.

## Incoming nonpositive anchors, with no clock bound

Write any incoming affine word as T_Q(x)=u*x+v, where
u=3^k/2^L and v=c_Q/2^L. Both formal maps E and O preserve
[-1,infinity), so T_Q(-1)>=-1 and

    v>=u-1.                                        (2)

The unique coefficients expressing its head in the original w obey
C_h=C_y/u and a_y=u*a_h-v. If a_h<=0, then

    a_y<=-v,       1-a_y>=1+v>=u,
    C_h>=C_y/(1-a_y).                              (3)

If a_y>0, such an a_h is impossible: the signed maps preserve
(-infinity,0]. Otherwise (1) gives

    C_y/(1-a_y)
      =3^(K+1)lambda^q/(10-3alpha+3beta lambda^q)
      >3^K/beta,

because 10-3alpha<0. The exact threshold comparison is

    3gamma_75<beta<3gamma_76.

Hence for r>=76, C_h>C_n=2^(11r+3)/3. Since a_h<=0 and w>0,
h>=C_h*w>C_n*w>n. This argument allows arbitrary odd and even
work, every ternary refinement, and rational rather than integer anchors.
Its restriction is the sign of the original-w head anchor, not a word budget.

For q=1,2 the endpoint anchor a_y is greater than 1. The signed maps
preserve (-infinity,1], so every incoming anchor then exceeds 1.
At q=3 it is negative and thereafter decreases, since lambda>1 and
beta>0. A negative endpoint anchor does not imply an available smaller
head; the bound above demonstrates one exact obstruction to that inference.

The evidence recomputes the constants and threshold, checks the word/carry
inequality on all words through length 12 as a calibration, and replays
eighteen positive CRT sources. The all-clock result rests on (2)--(3),
not on the bounded word test.
