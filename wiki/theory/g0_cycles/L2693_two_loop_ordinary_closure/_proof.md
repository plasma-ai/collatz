---
name: theory/g0_cycles/L2693_two_loop_ordinary_closure/_proof
desc: "Two physical loop insertions, exact S-conductor elimination, and a logarithmic bound with a finite remainder."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2693_two_loop_ordinary_closure/_proof

***

## The physical words and signed lattice path

Use these blocks, concatenating the entries down each column:

| Block | First physical word e | Second physical word v |
| --- | --- | --- |
| Prefix | (2,1,2,1,1,1,1,1,2,1,1,4,3,2) | (1,1,1,2,2,1,1,1,1,1,1,1,1,2) |
| Expanding loop, n copies | (1,2) | (1,2) |
| Middle | (1,1,1,2,1,3) | (1,2,1,1,1,9) |
| Contracting loop, m copies | (1,3) | (1,3) |
| Suffix | (1,3,7) | (1,1,3) |

They have length t=23+2n+2m, sums a+3 and a-3, where
a=40+3n+4m. Hence a<2t, and the concatenated positive word has
totals (2t,2a). For D>0 its affine fixed point is positive, as are
all cyclic phases.

The half-height starts at h=3, and the paired normalized difference
starts at U=1. For an edge with physical exponents e,v set

```text
h_next=h+v-e,
alpha=e-max(-h_next,0)+max(-h,0),
2^alpha U_next=3U+2^max(-h,0)-2^max(h,0).
```

The prefix gives the following successive (h,U) states:

```text
(3,1), (2,-1), (2,-3), (1,-3), (2,-5), (3,-9),
(3,-17), (3,-29), (3,-47), (2,-37), (2,-57), (2,-87),
(-1,-33), (-3,-49), (-3,-35).
```

The expanding loop is (-3,-35)->(-3,-49)->(-3,-35). The
middle continues through

```text
(-3,-49), (-2,-35), (-2,-51), (-3,-75), (-3,-109), (3,-5).
```

The contracting loop is (3,-5)->(3,-11)->(3,-5). The suffix
ends through (3,-11),(1,-5),(-3,-1). Each listed edge satisfies
the displayed integer recurrence. All alpha are positive. The endpoint
is the negative of the initial pair; extend the second half by negation.
The physical half-height has these values because the first-half sum is
a+3 and its increments are v-e. The antiperiodic difference recurrence
has a unique solution, since its half multiplier is 3^t/2^a and
2^a+3^t is nonzero. Therefore this listed integer U is the U of
the actual rational fixed point. There is exactly one sign crossing in
each half and no zero U, and H changes between one, two and three.

The word is primitive. If it were a repetition an even number of times,
its half would be periodic and h would vanish. If it were a repetition
an odd number k>1 of times, the full h,U sequence would repeat k times
too, whereas its total of two U sign crossings cannot be divisible by
k. These two alternatives exhaust nonprimitive repetition factors.

Counting transitions from exponent one to an exponent greater than one
in the two concatenated halves gives 11+2n+2m. For every n a sufficiently
large m makes D positive, because the ratio 2^a/3^t increases by 16/9
when m increases. The circuit count is therefore unbounded, although
the height and number of sign crossings stay fixed.

## Eliminating one loop parameter from ordinary closure

Write the initial physical pair as (X,Y)=(8Y+1,Y), which is U_0=1
at h_0=3. Let rho denote the positive affine numerator of a physical
word. The second half must send Y to X=8Y+1, so

```text
D*Y = rho(v)-2^(a-3)
    = [1044006455709*9^(n+m)
       -647202078720*8^n*9^m
       +188978561024*8^n*16^m]/7.
```

These coefficients follow by composing the three fixed blocks and the
two common loops. On the second physical coordinate the expanding loop
sends Y+5 to (9/8)(Y+5); the contracting loop sends Y-5/7 to
(9/16)(Y-5/7). Composing these two affine expressions with the fixed
prefix, middle and suffix gives the displayed identity for every n,m,
not just the checked examples. Multiplying by 3720087 and eliminating
the 9^(n+m) term with D gives

```text
D*(3720087*Y+5893447) = 2^(3n+22)*E_m,
E_m=1568876376064*16^m-82004003505*9^m > 0.            (1)
```

The family has full integer U, so
[[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691's denominator split]]
puts its reduced physical denominator in D. Also 3720087=7*3^12 and
gcd(D,3720087)=1. To check seven,
divide D modulo seven by the unit 2^(3n+4m): the result is
2-5*2^n, nonzero for n modulo three. Thus (1) proves the exact
ordinary-closure test

```text
Y is an integer  iff  D divides E_m.                 (2)
```

For the forward implication use that D is odd; for the reverse use that
the denominator of Y divides D and is coprime to 3720087. If Y is
integral, the common-denominator property of a closed rational cycle
makes every phase integral. This is an ordinary source gate, not merely
an inequality or one phase of a local lift.

## Excluding every nonnegative pair

For n=0, write D=2^40*16^m-3^23*9^m. Direct subtraction, with
0<(9/16)^m<=1, gives D<E_m<2D. More explicitly, E_m-D has
two positive coefficients, and

```text
2^41-1568876376064 > 2*3^23-82004003505 > 0
```

proves 2D-E_m>0. Hence (2) cannot hold.

Now let n>=1 and suppose D>0 divides E_m. Set delta=D/2^a.
Since E_m>0, D<=E_m, and

```text
0<delta<3/(2*8^n)<=3/16,
Lambda=a ln 2-t ln 3=-ln(1-delta)<2delta<3/8^n<ln 2.
```

Here 1568876376064<3*2^39 gives the first strict bound, and
-ln(1-delta)<2delta for delta<1/2 follows by integrating
1/(1-u)<2. As 3^5<2^8, it follows that

```text
a<(8/5)t+1,
t<(5/2)(n+7),  a<4n+29,  4m<n-11.                  (3)
```

Use [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's
published all-height logarithmic inequality]] with coefficients
(u_0,u_1,u_2)=(0,a,-t). Its height is a>=2 because D>0 implies a>t.
It gives Lambda>=a^(-13.3)>(4n+29)^(-13.3). This contradicts
Lambda<3/8^n for every n>=40. The entirely integer checks

```text
3^10*189^133 < 8^400,
193^133 < 8^10*189^133
```

give the base case n=40 and the induction ratio, which only decreases
as n grows. This consumes the published exponent 13.3 with its stated
height range, not an asymptotic bound with an unspecified threshold.
The library records the source statement as checked and its original
proof as not verified; no verification of that source proof is claimed.

The remaining n=1,...,39 satisfy 4m<n-11, so m<=6. The exact
checker evaluates the whole larger rectangle of 273 pairs. Of these,
227 have D>0, and every one has D>E_m. It independently recomposes
the physical words and verifies (1) for every pair. This contradicts
the necessary D<=E_m and completes the exclusion.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] retains the five signed path blocks and eight
longer local ordinary lifts. Those lifts have nonzero closing defects;
they test the distinction between local ordinary realizability and the
closed S seam. Neither the exclusion nor those examples establish
coverage of arbitrary ordinary U return words.
