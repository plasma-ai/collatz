---
name: theory/models_computation/L7965_balanced_gap_annular_reduction/_proof
desc: |
  Ordered balanced cycles and two exact annular first-return constructions with all arithmetic guards.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7965_balanced_gap_annular_reduction/_proof

***

## Balanced-word classification

Let v be primitive and circularly balanced, with length p and b B's. If gcd(b,p)>1, windows of length
p/gcd(b,p) have an integer average number of B's; balance forces all
their counts equal. Adjacent windows then force a smaller period,
contradicting primitivity. Hence gcd(b,p)=1.

For prefix counts S_i, the integers z_i=pS_i-bi, 0<=i<p, have
different residues modulo p. Balance puts their total range below p,
so they are exactly p consecutive integers. Rotating at their maximum
gives S_i=floor(ib/p): every primitive root is conjugate to the lower
rational mechanical word at slope b/p.

## The order theorem

Let v be a primitive circularly balanced A/B word of length p>1, with
b B's and a=p-b A's. Suppose G_v(d)=d at a positive ordinary integer.
By the preceding classification, gcd(b,p)=1 and v is a conjugate of the rational
mechanical word at slope b/p.

Assign the cycle value D_j to the phase cell [j/p,(j+1)/p), for
j=0,...,p-1. Rotation sends j to j+b modulo p. Its letter is A for
j<a and B for j>=a. Let the jump across the boundary j/p be

    J_j = D_j-D_(j-1),  indices modulo p.

Except at boundaries j=0 and j=a, both adjacent cells have the same
letter. Strict order preservation of that G map gives

    sign J_(j+b) = sign J_j.

Addition by b is a single cycle of the p boundary indices. Removing
the two exceptional edges isolates boundary zero and leaves all other
boundaries on one chain. Thus J_1,...,J_(p-1) have the same sign.
They cannot all vanish: a constant positive cycle value would be a
common fixed point of G_A and G_B, while G_A has no positive fixed
point. Their sign is negative, since the A step from phase cell zero
goes to cell b and strictly decreases a positive integer. Therefore

    D_0 > D_1 > ... > D_(p-1).

In particular, all p values are distinct. Writing them instead in
increasing order x_0<...<x_(p-1), the complete native equations are

    G_B(x_i)=x_(i+a)       for 0<=i<b,
    G_A(x_i)=x_(i-b)       for b<=i<p.                       (A1)

Put m=x_0. The least A input is x_b, and its output is m, so

    x_b=3m/2,   m is even.

The greatest B input is at most 3m/2-1. Its output is the cycle maximum,
so (A1) gives

    x_(p-1) <= floor((4(3m/2-1)+1)/3)=2m-1.                 (A2)

Consequently the whole cycle is an orbit of the single partially
defined map

    F_m(d) = floor((4d+1)/3),  m<=d<3m/2;
             2d/3,           3m/2<=d<2m and 3|d;
             undefined,      otherwise,                    (A3)

where m is even. Its minimum is m and p<=m. This is an author proof;
no cycle-exclusion conclusion has been inserted into it.

The p=1 exceptions are separate: A has no positive fixed point and B
has the unique positive fixed point 1. The familiar p=2 cycle has
m=2 and values 2,3.

## First native inverse compression

Induce on a subset that every cycle must visit.

Let ell=G_B(m)=floor((4m+1)/3) and L_m=[m,ell). The images of the A
branch lie strictly below ell, while those of the B branch lie at or
above ell. Thus F_m is injective and its inverse has a unique branch.
Every cycle visits L_m: B strictly increases all d>=2, so a cycle
contains an A step. All cycle states in L_m are even, because their
predecessor is an A input.

For the native B inverse define

    H(z) = (3z+sigma(z))/4,
    sigma(z)=0,+1,-1 for z=0,1,3 modulo 4 respectively;
    H is undefined at z=2 modulo 4.

Starting at the low even value y=2q, the inverse A step goes to 3q,
which is above the inverse branch cut. Apply H once, giving h=H(3q).
If h<ell, this is the first return to L_m. If h>=ell, apply H once
more. Whenever defined, that second output is below ell: from y<ell,

    h <= (9ell-7)/8,
    H(h) <= (27ell-13)/32 < ell.

Native inverse ranges keep all defined values at least m. A returned
odd value has no further inverse A and cannot lie on a cycle. Therefore
the exact induced partial map on

    Q_m = {q in Z : m/2 <= q < ell/2}

is: set h=H(3q); if necessary replace h by H(h); kill at an undefined
step or an odd return; otherwise output h/2. Every original cycle gives
a cycle of this map, and every induced cycle lifts to one of F_m.
The domain has at most m/6+1 integer states. This is actual first-return
compression, not a projection discarding guards.

The full arithmetic is explicit. On the single-H branch the map is
(9q+c)/8 with the following residue/correction pairs:

    (q mod 8,c) = (0,0), (1,-1), (7,+1).

On the double-H branch it is (27q+c)/32, with pairs

    (q mod 32,c) = (0,0), (5,-7), (7,3), (12,-4), (13,1),
                   (19,-1), (20,4), (25,-3), (27,7).

The true branch test h<ell or h>=ell is still required. These masks
alone do not choose a branch. At m=2 the induced point q=1 is fixed,
preserving the 2,3 cycle. At m=8, q=5 goes to 4 through a three-step
inverse return, and q=4 then dies. All intermediate native guards are retained.

`wiki/research/record_depth_duality/evidence/util/annular_first.py` compares this formula with the complete native
inverse graph for every even m<=1024: 43947 lower-state inputs,
14712 defined returns, all taking two or three inverse steps. It also
checks the complete residue/correction masks. Every comparison passes.

## Inverting the first return

Write B(x)=floor((4x+1)/3), ell=B(m), and let J_m denote the first induced map above on Q_m. For even m>=4 put

    t_m = ceil((9m-2)/16) = floor((9m+13)/16).

Define two partial integer maps, with their divisibility tests included:

    U(z) = B(2z)/3       when 3 divides B(2z);
    V(z) = B(B(2z))/3    when 3 divides B(B(2z)).             (P1)

Then the exact native inverse is

    J_m^(-1)(z) = V(z)  for z<t_m;
                   U(z)  for z>=t_m,                       (P2)

and is undefined when the selected map's guard fails.

Proof: start the forward F_m path at 2z in [m,ell). Its first B
output is at least ell. It reaches the A branch precisely when

    B(2z)>=3m/2  iff  z>=ceil((9m-2)/16).

In that case the next A step, when native, returns to an even point
of [m,ell), giving U(z). Otherwise one more B step is necessary.
That second B output is at least B(B(m))>=(16m-7)/9>=3m/2 for
m>=4, and at most B(3m/2-1)=2m-1. A native A step now returns
to the even lower interval, giving V(z). There was no earlier lower
return. This proves (P2), including the original endpoint range and
the first-return property.

Their affine masks are small and exact:

    U(z)=(8z+c)/9,
    (z mod 9,c) = (0,0), (1,1), (8,-1);

    V(z)=(32z+c)/27,
    (z mod 27,c) = (0,0), (4,7), (6,-3), (10,4), (11,-1),
                   (16,1), (17,-4), (21,3), (23,-7).         (P3)

They follow directly by evaluating B in (P1). In particular these
are residue masks, not permission to use any correction of size at
most one or seven.

## Second native compression

Let

    K_m = {z in Z : m/2<=z<t_m}.

Its cardinality is exactly floor((m+13)/16). Every J_m cycle visits
K_m: on its complement the inverse map is U, and U(z)<z for every
z>=2. Thus a cycle cannot stay in the complement.

The native first-return map R_m of J_m^(-1) to K_m is:

1. Apply V. An undefined value kills the path.
2. Apply U. An undefined value kills the path.
3. If that value is below t_m, return it. Otherwise apply U once
   more, killing at a failed guard, and return the result.

No omitted case requires zero or three U steps. Here is an all-m
bound, with a finite small-case check rather than an extrapolation.
For z>=m/2,

    V(z)>=(16m-7)/27 >= t_m                 for m>=36.

The 24 lower inputs at even 4<=m<36 check the same conclusion
whenever V is defined. Conversely z<t_m implies

    V(z) <= (18m+1)/27,
    U(V(z)) <= (144m+35)/243,
    U(U(V(z))) <= (1152m+523)/2187 < t_m    for m>=12.

The even m=4,6,8,10 cases are included in the same finite check.
Every defined intermediate value stays in Q_m by (P2), so the final
value is at least m/2. These bounds establish the complete return
algorithm, with every native guard still present.

Consequently, for each even m>=4, F_m has a cycle if and only if
R_m has a cycle. Both directions are actual native first returns:
every cycle visits the inducing set, and an induced cycle lifts by
concatenating its finite native paths. The known F_2 cycle 2,3 is
handled separately; K_2 is empty and is not used to exclude it.

The two formulas for R_m are

    U V(z)   = (256z+c)/243,       |c|<=83;
    U^2 V(z) = (2048z+c)/2187,     |c|<=907.                (P4)

There are exactly 27 allowed input residues modulo 243 in the first
formula, and 81 modulo 2187 in the second. Their full correction tables
are generated by (P1) in `wiki/research/record_depth_duality/evidence/util/annular_second.py`. The periods and
completeness do not depend on a search cutoff: V(z+27)=V(z)+32
on its native domain, and U(z+9)=U(z)+8. The first U guard accepts
three of nine lifts of each of V's nine residue classes; the next
U guard again accepts three of nine. This gives 27 and 81 classes
respectively. The branch test U(V(z))<t_m is still required.

On their positive native domains with z>=2, the first formula strictly
increases z and the second strictly decreases z. For z>=7 this follows
from 13z>83 and 139z>907. The values 2,...,6 fail a native guard.
Thus neither branch alone can carry a nontrivial positive cycle, but
switching between them has not been excluded.

The exact comparison with the complete first induced graph for every
even 4<=m<=1024 checks 43,946 inverse inputs and 16,576 second-return
inputs. There are 1,300 defined second returns: 1,012 use one U and
288 use two. Every guard, output and return time agrees. The finite
range is a formula test, not the all-scale acyclicity conclusion.

## The compulsory minimum

A cycle obtained from the order theorem at its own minimum m contains
z=m/2 in K_m. This point must survive R_m. Its first return is always
the increasing U V branch. Indeed, writing a=m/2, for a>=7,

    U(V(a)) <= (256a+83)/243 < (9a-1)/8 <= t_m.

The smaller a=2,...,6 fail a guard. Hence the necessary first-return
test is exactly that a belongs to the 27 native U V residue classes
modulo 243. The first positive possible a>=2 is 16. This is a
parameter-residue condition, not just a count of possible graph edges.
The finite comparison checks it at all 511 parameters in its range;
56 pass this first return. Infinitely many positive a pass it, so it
does not settle the anchored orbit.

The second compression reduces the number of states from m to roughly
m/16, but their values are still of order m. Subtracting the minimum
does not restore the original zero-preserving gap-map family. At m=32,
R_m sends 16 to 17, so the shifted coordinate sends zero to one.
After z=a+r the formulas in (P4) contain the terms 13a and -139a.
These parameter terms and their residues must be carried into any
induction on the shorter interval.

## Standing and controls

The proof is finite and does not consume an infinite-cocycle theorem.
Every state is an ordinary integer and every division has its native
guard. The same coefficient-three difference maps arise for both signs
of the original Collatz map; their control cycles are not discarded.
The analogous single-valued gap construction fails for five. This
coefficient distinction is a backward-family fact, not the missing FAST
exclusion for a fixed positive starting integer.
