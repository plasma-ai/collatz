---
name: theory/g1_tower/L3587_affine_deep_block_filters/_proof
desc: Discreteness of powers of two thirds classifies the fixed and bounded-offset word identities.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# theory/g1_tower/L3587_affine_deep_block_filters/_proof

***

All word identities below are algebraic identities, not claims that
every symbolic word is realized by one positive integer. The
[[theory/g1_tower/L3587_affine_deep_block_filters/evidence/_index|finite checks]] calibrate the formulas; the
limiting arguments prove their all-parameter classification.

## One relocated even step


Write y=x+1 and r=2/3. An odd step sends y to 3y/2, and an even
step sends y to (y+1)/2. The input word 1^d 0 has total multiplier
3^d/2^(d+1) and normalized deposit r^d. A word with the same length
and odd count, with its single even after k odd steps, has normalized
deposit r^k, 0<=k<=d.

For a fixed affine map y'=a y+b, a>0, equality of the two affine
word maps is exactly

    r^k = -b+(a+2b)r^d.                              (1)

Suppose (1) holds for an unbounded set of d, allowing k to depend on d.
As d tends to infinity its right side tends to -b. The values r^k
have only zero as an accumulation point.

If b<0, k is eventually a fixed integer k0, r^k0=-b, and two
distinct depths force a+2b=0. Thus

    a=2r^k0,  b=-r^k0,  k=k0.                        (2)

If b=0, (1) gives a=r^(k-d). Hence k=d-j for one fixed integer
j>=0, and

    a=(3/2)^j,  b=0.                                 (3)

If b>0, the right side of (1) is eventually negative, impossible.
These cases exhaust every fixed positive-slope affine filter on an
unbounded depth set, not just consecutive depths.

In x coordinates, (2) is

    z=r^k0(2x+1)-1.

It contracts exactly when k0>=2. Its integrality guard is
3^k0 divides 2x+1. If the guard holds, z is an ordinary positive
integer, its first k0 steps are odd, and

    T^k0(z)=2x,    T^(k0+1)(z)=x.                    (4)

Thus the contraction is a legal predecessor in the same orbit tree.
Case (3) is simply j forward odd steps. Neither case constructs a
new noncoalescing orbit by its affine identity alone.

At a later gap-one anchor x_i after a depth d_(i-1) run,
2x_i+1=3^d_(i-1)m_(i-1). For any fixed k0 the guard is eventually
automatic, but (4) is then exactly the earlier state k0+1 steps
before that anchor. It does not give a smaller original source.
At the original source the guard remains an additional arithmetic
condition. Finite parity constraints determine a residue modulo a
power of two and cannot force this ternary condition: CRT gives finite
realizers with any chosen residue modulo 3^k0.

## Repair by moving both evens in two adjacent deep runs

Let the input be 1^d 0 1^e 0 with both d and e tending to infinity,
S=d+e. An output of the same length and odd count has two even
steps after u and v odd steps, 0<=u<=v<=S. Its normalized deposit
is r^u+2r^v. The fixed affine identity becomes

    r^u+2r^v = -b+a r^d+(2a+4b)r^S.                 (5)

This repair still has only (2) and (3) as eventual possibilities.
Here is a proof that does not extrapolate a finite search.

For b<0, the left side tends to -b>0. Its first exponent u belongs
to a finite set. If v were bounded on an infinite subsequence, a
further subsequence would have both exponents fixed. Their constant
sum would equal -b in the limit, whereas the residual
r^d[a+(2a+4b)r^e] is strictly positive for sufficiently large e.
This is impossible. Hence v tends to infinity and discreteness makes
u=k0 eventually, with b=-r^k0. Subtract the limiting term and divide
by r^d:

    2r^(v-d)=a+(2a+4b)r^e -> a>0.

The exponent v-d is an integer, so it is eventually constant. Thus
2a+4b=0, a=2r^k0 and v=d+k0. This is again (4).

For b=0, divide (5) by r^d. Since v>=u, the first exponent u-d
belongs to a finite set. If v-d stayed bounded on an infinite
subsequence, discreteness would make the left side constant there,
contradicting its positive term 2a r^e. Hence v-d tends to infinity,
u-d=p eventually, a=r^p and v=S+p. The condition v<=S implies
p<=0, giving (3) with j=-p. The case b>0 is again impossible.

An exact finite calibration solves the affine equations at (d,e)=(2,3)
and (3,4), then tests (4,5),(5,7),(7,10),(10,15),(15,21). Its only
contracting survivors are a=8/9,b=-4/9 and a=16/27,b=-8/27 in y
coordinates. The proof above, not that finite list, gives the result
for arbitrary tending pairs.

## Repair by bounded state-dependent rational offsets

Allow a fixed contraction 0<a<1 but let the offset b_i depend on the
block. Assume the offsets are bounded and have a common finite
denominator, so they lie in a finite set. Equality of the affine maps
for input 1^d_i 0 and output with its even after k_i odds gives

    b_(i+1)=(b_i+r^k_i)/(2r^d_i)-a/2.                (6)

Because d_i tends to infinity and b_(i+1) is bounded,
b_i+r^k_i tends to zero. For each nonzero b in the finite offset set,
the values b+r^k are bounded away from zero except at an exact zero:
r^k tends to zero and has only finitely many terms near -b. Thus,
eventually, a nonzero b_i must be -r^k_i exactly, and then
b_(i+1)=-a/2.

Positive offsets cannot occur sufficiently late. A late zero offset
would instead give

    b_(i+1)=r^(k_i-d_i)/2-a/2 >= (1-a)/2>0,

which is impossible at the next late step. All sufficiently late
offsets are therefore nonzero, and (6) forces b_i=-a/2 throughout
the tail. Consequently a=2r^k0 and the filter is once again (2).

This excludes a bounded common-denominator repair, including finite-state
offset selection, at fixed contraction and unchanged word counts. It
does not exclude unbounded offsets, unbounded denominators, variable
word counts, or nonlinear maps. The tested L1545 slopes 17/32 and
23/32, with offsets in [-2,2] of denominator 64, have no surviving
state after depths 20,21. The clock slope 8/9 with denominator 18
retains exactly b=-4/9. These are finite checks of the mechanism;
the displayed discreteness proof is the all-order statement.


The classified contracting maps are legal predecessors when their ternary
guard holds. They do not by themselves put an ancestor below a fixed
original source. The analogous inverse-clock formula for 3x-1 is
z=r^q(2x-1)+1 with its own guard. For 5x+1 the corresponding coordinate
is y=3x+1 and r=2/5. No control cycle is excluded by this algebraic result.
