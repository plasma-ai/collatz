---
name: theory/g0_cycles/L2638_source_rotation_supplier/_proof
desc: "A two-level profile between a source and its own rotation supplies an integral smaller-maximum target when its residual order is proper, including full prime powers. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2638_source_rotation_supplier/_proof

***

The source and its rotation are two phases of the same ordinary integer
trajectory for mx+b. Their words have the same totals. For any real
0<s<1, consider v(s)=(1-s)e+s f. At a fixed phase, its carry is a sum
of positive constants times two raised to affine prefix sums in s.
At least one proper prefix varies, since e and f are distinct with the
same total. Thus the sum is strictly convex. Multiplication by b/D>0
preserves this inequality. If f is the k-th rotation, then

```text
y_i(s) < (1-s)x_i + s*x_(i+k) <= max_j x_j.
```

This proves positive rational maximum descent whenever the interpolated
exponent word is integral. The same argument applies to a convex
combination of distinct rotations with positive weights: a proper prefix
varies among its members at every phase. It does not establish integer
values of the resulting cycle.

For the two-level profile, every difference f_i-e_i is zero or plus or
minus H. Replacing H by an integer h between zero and H therefore gives
a positive integer exponent word. Prefix telescoping gives

```text
rho_f = 2^r_0 [rho_e - (1-2^(-H)) W].
rho_v = 2^((h/H)*r_0) [rho_e - (1-2^(-h)) W].
```

The leading factors are integer powers of two because r_0 is zero or H.
They are units modulo E. Both endpoint carries vanish modulo E from
the actual source integrality, so

```text
E | (2^H-1) W.                                            (S)
```

Using E|rho_e, the middle target vanishes modulo E exactly when

```text
E | (2^h-1) W.                                            (T)
```

Let g0=gcd(E,2^H-1). Equation (S) gives E/g0|W. Hence g0|2^h-1
is a sufficient condition for (T), with every prime-power valuation
included. Relative to the scalar premise (S) alone this sufficient
condition is sharp: W=E/g0 satisfies (S), and satisfies (T) exactly
when g0|2^h-1. This scalar witness need not arise from a cycle.

For the actual source, (T) is equivalent to Q|2^h-1, where
Q=E/gcd(E,W). Equation (S) gives Q|2^H-1. The multiplicative order
of two modulo Q divides H, and there is an intermediate admissible h
exactly when that order is less than H. For Q=1 use order one.

Once (T) holds, D|b*rho_v. Rotation transport propagates this to every
phase; every target is a positive odd integer and its rows have exact
exponents v_i. Its primitive period divides K, and its maximum is
strictly smaller. For ordinary 3x+1, A<2K makes a fixed target 1
impossible. In that case E=D is coprime to three. If H=2, then
gcd(D,2^H-1)=1, so h=1 always works. Thus a least ordinary countercycle
cannot have this profile. In particular a least source with alphabet
{1,3} has this profile for its one-place rotation. This is not an
independent exclusion of every cycle with that alphabet: the smaller
target may have a different alphabet.

## Controls and exact failure of broader implications

For 5x+1, e=(1,1,5) and its appropriate rotation have H=4,E=3.
The sufficient law admits h=2 and produces (1,3,3), with literal
states (17,43,27), below the source maximum 83. For 181x+1,
e=(3,12), H=9,E=7, and h=3 produces (6,9), with states (35,99),
below maximum 611. These are coprime-count sources with nonunit E.
Conversely the 5x+1 cycle through 17 has Q=3,H=2 and order two;
the 181x+1 cycle through 35 has Q=7,H=3 and order three. Neither
has an integral intermediate target. The required 3x-1 sources have
no interior lattice word on a rotation segment, as do their negative
ordinary mirrors. The law therefore does not exclude these controls.

Coprime totals do not make the sufficient-law factor a unit. For
e=(31,31,1^75), K=77,A=137 and gcd(K,A)=1. Exact carry evaluation gives

```text
D = 174219097462431073073865721849131754513709,
gcd(D,rho_e) = 331,
b = D/331 = 526341684176528921673310337912784756839.
```

This is an actual positive integer changed-forcing source, not an
ordinary source. Its 2204 interior rotation lattice words all fail
integrality; its two-level profiles retain order 30. The finite
calculation is supplied by the linked executable evidence, which
reconstructs the source and every candidate from this word.

Full prime powers matter even at the scalar inference: E=49,H=21,W=1
satisfies (S), whereas h=3 passes modulo seven and fails modulo 49.
This is an arithmetic control, not an asserted cycle.

There is also an exact geometric limit. If e uses only adjacent
letters a,a+1, subtracting a turns every rotation into a binary vector.
A convex combination of binary vectors can be an integer vector only
when all positively weighted vectors agree at every coordinate. Thus
the integer points in that rotation convex hull are just the rotations
themselves. A general convex-combination repair cannot supply a new
word for this class. Height moves outside that convex hull and
density-changing proper windows remain separate possibilities.
