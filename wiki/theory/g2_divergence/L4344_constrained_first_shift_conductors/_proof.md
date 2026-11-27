---
name: theory/g2_divergence/L4344_constrained_first_shift_conductors/_proof
title: Complete first-shift conductors and support divisibility — proof
desc: |
  Complete argument with original coefficient prices, full content and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Complete first-shift conductors and support divisibility — proof

***

Use the positive shifted shortcut map E(y)=3y/2 at even y and
C(y)=(y+1)/2 at odd y. Its complete prefix P_t=(a_t,E_t) starts at
(1,0), is multiplied by three at an E branch, and receives (0,2^t)
at a C branch. Thus P_t(z)=2^t z_t for the one fixed integer seed z.

## The object that the unrestricted span omits

Fix one ordinary positive ternary orbit, shifted seed z>=2, and prefixes
P_t=(a_t,E_t), P_t(z)=2^t z_t. At an anchor T and support S put

    y_t=z_(T+t), rho_t=2^(S-t),
    K_S={v in Z^(S+1): sum_t v_t y_t=0},
    A(v)=sum_t rho_t v_t a_(T+t+1),
    e(v)=sum_t v_t y_(t+1), L=T+S+1.

The first shifted complete row is

    F_1(v)=(A(v), 2^L e(v)-z A(v)).

Write J_S for the image of K_S under (A,e). Thus the complete original
image has index 2^L [Z^2:J_S] when J_S has rank two. Original price is
sum rho_t |v_t|. Genuineness requires A odd; first failure requires e!=0.
Neither condition nor price is discarded when consuming an image statement.

For n delayed zero rows replace K_S by the kernel of (y_(t+j)) for 0<=j<n
and replace a_(T+t+1), y_(t+1) by a_(T+t+n), y_(t+n). Everything through
the divisor-chain statement below applies with that change. The later explicit
formulas are for n=1 only.

## Increasing support gives a divisor chain, not an effective time bound

Embedding v as (v,0) when S increases to S+1 preserves all the zero
constraints and sends (A,e) to (2A,e). Consequently the odd part of the next
rank-two image index divides the odd part of the previous one. Since every
leading coordinate is a multiple of a_(T+n), the odd relative indices after
division by a_(T+n) also form a divisor chain. Once rank two occurs this chain
stabilizes. There is no bound here on its stabilization position, its terminal
value, a Bezout representation, or an original coefficient price.

Exact examples from the complete saturated kernels are:

    z=28,T=6,n=2: S=3,4,5,6 -> relative odd index 215,215,5,1.
    z=704,T=24,n=2: S=3,4,5,6 -> 1785299285,24395,5,1.
    z=63728128,T=233,n=3: S=5..9 ->
       32305359722213457397543,155656737059,155656737059,155656737059,1.

These are actual one-source finite calculations. Their rapid drops are not a
cofinal theorem.

## Exact first-shift conductor from consecutive C columns

Let R=Z[1/6], and put alpha_t=a_(T+t)/2^t, a unit of R. Dividing the A
row by the unit 2^(S+1), the augmented columns determining J_S over R are

    (y_t, alpha_(t+1), y_(t+1)).

Suppose both b and b+1 are C positions in 0,...,S. The determinant of their
first two coordinates is -alpha_(b+1)/2, a unit of R. Hence these two columns
give an R-basis for the first two coordinates. Set

    d=(y_b-1)/alpha_b,
    h_t=y_(t+1)-y_t+d alpha_(t+1).

The row h vanishes on those two pivot columns. Integral column elimination
over R shows that the cokernel of the augmented matrix is R/(h_0,...,h_S).
The first coordinate map y is surjective over R (already witnessed by the
pivot determinant). Therefore the same ideal is the cokernel ideal of the
image on its kernel. In particular, if the image has rank two, the part of
[Z^2:J_S] coprime to 6 is exactly

    c_perp = gcd_t |2^(t+1)*a_(T+b)*(y_(t+1)-y_t) + 2^b*(y_b-1)*a_(T+t+1)|_perp,

where |_perp removes all factors 2 and 3. The displayed integer multipliers
are units in R, so no other prime is altered. If all residuals vanish the
image has rank below two, rather than a positive finite index.

This computes an image index, not the coordinate gcd of a selected row.
The selected row must still be divided by its entire numerical content.

### Complete-run consequences, with no theorem from outside the corpus

Modulo c_perp all residuals vanish. At E and C positions respectively this
says

    y_t+3d alpha_t=0,       1-y_t+d alpha_t=0.

At a C-to-E boundary the next E state has y=3/4 and d alpha=-1/4 modulo
c_perp. At an E-to-C boundary the C state has the same two values. These
identities require only that 2 and 3 are units, which they are. Every complete
E run of length r bracketed by C positions therefore forces

    c_perp | 3^r-2^r.

Every complete C run of length k bracketed by E positions forces

    c_perp | 2^k-1.

Only complete runs count; the beginning and end of the chosen support must
not be mistaken for branch changes. If g_E and g_C are the gcds of any
nonempty respective collections of complete run lengths, the ordinary
Euclidean identities for coprime bases give

    c_perp | gcd(3^g_E-2^g_E, 2^g_C-1).

In particular, a window containing CC and ECE has c_perp=1. This is an exact
finite-word result, not a claim that every H2 history supplies those patterns
in an affordable window.

## A second exact pivot: a singleton C run

If a window contains ECE at positions b,b+1,b+2, take the E columns b and
b+2. The determinant of their first two coordinates (y,alpha_next) is
-3 alpha_b/4, also a unit in R. Both pivot columns satisfy
y_next=(3/2)y. After eliminating them the third row is

    h_t=y_(t+1)-(3/2)y_t,

zero at E positions and (1-2y_t)/2 at C positions. Thus the exact conductor
coprime to 6 is

    c_perp = gcd_{t a C position} |2 y_t-1|_perp.             (C1)

If CC also occurs, the two adjacent values are 2y-1 and y, whose gcd is one.
This agrees with the preceding formula.

For every complete E run of length r in such a window, the C states at its
ends are 1/2 modulo c_perp and the initial E state is 3/4. Consequently

    c_perp | 3^(r+1)-2^(r+1).                              (C2)

This shifted exponent is essential: it is r+1, unlike the CC formula.
The z=2 positive cycle has conductor 5, consistent with r=1 and 3^2-2^2=5.
It is not a counterexample to either formula.


## Scope and controls

No claim is made that these patterns occur within a uniformly affordable
window on every DIV+H2 history. The divisor chain gives no bound on
stabilization time, terminal conductor, or lift price.

For the signed ternary map C(y)=(y-1)/2 the CC residual uses
d=(y_b+1)/alpha_b. For the quinary shift z=3x+1, replace the expanding
multiplier by five, retain z=1 mod 3, and localize at 2 and 5. The same
pivot argument gives its residual ideal. For general odd multiplier m
and contracting deposit beta, the transition phase is
y=m*beta/(2*(m-1)), d*alpha=-(m-2)*beta/(2*(m-1)).
The ternary complete-run formulas cannot be transferred unchanged to five.
At the signed fixed point z=0 the prefix form X vanishes; it supplies no
nonzero integer certificate. These algebraic calculations alone exclude
none of the control maps' cycles.
