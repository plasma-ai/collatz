---
name: theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_proof
desc: A finite tripling transfer gives a positive mean reward in disjoint leading-bit tiles, and irrational rotation repeats those tiles at each fixed bank.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_proof

***

Put W=24 and T=16. At block j let a_j=T*j,
L_j=floor(log2(3^(a_j)M)), and x_j=3^(a_j)M/2^(L_j), in [1,2).
Consider the W bit positions L_j-W+1,...,L_j at each of the T phases
a_j+r, 0<=r<T. Eventually all these positions are above bit zero.
Since 3^a M is odd, subtraction of one changes only bit zero.

Only choose a run bounded by zero bits on both sides inside this tile.
The chosen maximal interval therefore lies strictly inside its bit window.
Because 3^T>2^W, consecutive windows are spatially disjoint. Choosing
at most one run in each time block also gives strictly increasing phases.

## Recognizing a primitive run from the tile

At a phase a>=1 the integer n=3^a M is divisible by three. For a run
ending at bit K-1, the next bit K is zero. Its least exact offset is

```text
c=(floor(n/2^K)+1)*2^K-n.
```

It is prime to three precisely when floor(n/2^K) is not 2 modulo three.
Thus the required test uses the tile bits and the upper quotient modulo
three, not a numerical approximation to its canonical offset.

Work on the circle [0,6), partitioned into N=3*2^W equal cells, of
width 2^(-(W-1)). At phase r the cell label is

```text
z=floor((3^r*x modulo 6)*2^(W-1)).
```

Its low W bits are the tile bits. For an end k with b+1<=k<W,
there is an internal maximal primitive run of length at least b
ending there exactly when

```text
bit k of z is zero;
bits k-b,...,k-1 are all ones;
the low k bits of z are not all ones;
floor(z/2^k) is not 2 modulo three.
```

The third condition supplies a zero below the run inside the tile.
The congruence is unchanged by adding N to z. Let H_b be the union
of cells satisfying these conditions for at least one k.

## The exact finite transfer

Start with ordinary uniform measure on x in [1,2). Its cell-count
array is one on labels 2^(W-1),...,2^W-1 and zero elsewhere.
To test whether some r<T hits H_b, kill its cells at each observation.
Between observations, tripling sends cell z over cells
3z,3z+1,3z+2 modulo N. Each gets one third of its density.

Integer count arrays implement this exactly: repeat every entry three
times and add the three consecutive length-N pieces. After the final
observation the denominator is 2^(W-1)*3^(T-1). There are no rounded
probabilities. Every entry is at most 3^(T-1), and the total fits the
unsigned integer widths used in the evidence.

Let f(x) be the smaller of five and the greatest primitive internal
run excess above eight seen in this tile during its T observations.
The tail-sum formula gives its mean as at least the sum of the five
hit probabilities for b=9,...,13. The exact retained calculation is

```text
integral_(1..2) f(x) dx = 889670848183/3761479876608.       (1)
```

Equality holds because f is capped at five and these are exactly its
five level sets. The checker independently tests the transfer on small
partitions by enumerating a common refined interval grid, then recomputes
(1) on the stated full partition. Its finite arithmetic is part of this
proof, not a claim about a sampled distribution.

## Repetition at one fixed integer

The fractional parts of T*j*log2(3)+log2 M are uniformly distributed.
Indeed log2(3) is irrational, since an equation 3^u=2^v with positive
integers u,v is impossible. Every nonconstant integer Fourier mode has
a geometric-series average tending to zero. Trigonometric approximation
of continuous functions, followed by upper and lower approximation of
interval indicators, gives uniform distribution. This also applies to
the bounded piecewise-constant function f(2^theta), whose finite
discontinuity set comes from the finite transfer above.

The actual average tile reward therefore tends to

```text
integral_(1..2) f(x)/(x*ln 2) dx
 > (5/7)*integral_(1..2)f(x) dx.
```

Here x<=2 and ln 2<7/10. The latter follows, for example, by summing
the first five nonnegative terms of exp(7/10), which already exceed two.
At each positive-reward tile choose a maximal run attaining at least f.
The tiles supply an admissible packing, and the omitted initial tiles
have fixed total cost. Dividing by T phases per tile yields

```text
liminf Q_A(M)/A
 >= (5/(7*16))*(889670848183/3761479876608)
  = 4448354240915/421285746180096
  > 1/100.
```

Partial final blocks change neither the limit inferior nor the endpoint
price conclusion. The integer M has remained fixed throughout.

This is a static multiplication construction, with no orbit toll or
present-domination hypothesis. It applies to the admissible bank seven
as well as one. Its role is to refute the specified shared-price packing
source; it provides no orbit-exclusion argument for 3x+1, 3x-1 or 5x+1.
