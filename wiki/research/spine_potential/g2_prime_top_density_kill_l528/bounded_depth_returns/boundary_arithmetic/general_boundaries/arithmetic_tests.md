---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/arithmetic_tests
title: Primitive height, signed switches and exact failure points
desc: |
  A raw affine height obstruction and nonvacuous signed tests retain the original seed and all preceding time without claiming an asymptotic exclusion.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Primitive height, signed switches and exact failure points

***

The missing link is the full future bound in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/_index|the general-boundary sketch]].
The following arithmetic is author-recorded. The
[evidence entry point](evidence/main.py) recomputes the finite tests;
its success does not prove the missing uniform estimate.

## The raw affine form has no height gain

For any nonempty complete P5 word of time N and odd count M, write

```text
2^N y=3^M rho+E,
E=2^(N-1) mod 3,
gcd(3^M,E)=1,
3^M>2^N.
```

The congruence follows from the last update
`E'=3^d E+2^(J+d)`. Hence the raw form is already primitive.
Its coefficient-sum height is at least 3^M; at terminal depth e,
its exact valuation is N+e. With
`eta_minus=(2log_2(3)-3)/3`, every block gives

```text
(N+e)-log_2(3^M+E) <= e-eta_minus N.
```

Thus the raw surplus becomes negative with N. Splitting the full
segment at the boundary and taking this same unsigned form cannot
remove the height. All 2046 words of one through ten blocks are
checked, but the displayed recurrence proves the all-length fact.
A repair needs additional signed content or another relation; no
uniform supplier is proved here.

## A single-target counting obstruction, at its exact scope

At fixed shortcut time T and terminal depth, distinct formal P5 words
give disjoint dyadic balls for the exponential parameter of Z_a.
The number of words grows on the order of theta^T, where
`theta^4=theta+1`, by the recurrence for compositions with parts
three and four. At most `4 exp(2H)` rationals have numerator and
denominator of magnitude at most exp(H). Hence all but a vanishing
fraction of these balls lack a rational target of logarithmic height
below `((log theta)/2-epsilon)T`.

This obstructs assigning one uniformly small-height rational target
to every formal cylinder. It does not exclude signed combinations,
higher-degree forms, or an actual-orbit supplier selecting a special
subset. It is not a general impossibility theorem for cumulative
precision gain. No external S-unit result or effective all-switch
consequence of Corvaja–Zannier is used.

## A complete four-switch seed

For `a=40806`, the integer `Z_a=7(3^(3a+2)-1)/22` has 194030
bits. Its accepted future word is 3232, time 14, and the next block
exits. The signed power-target changes at the four switches are

```text
-128/21, +1024/189, -16384/5103, +131072/45927;
signed sum=-6784/6561;
total variation=115328/6561;
E/3^O=50456/59049.
```

For a prefix with affine data (T,O,E), the fixed-depth target on
the original seed is

```text
alpha_d=-(c_d E+2^(T+d))/(c_d*3^O),
c_d=3^d-2^(d+1),
power target=1+(22/7)alpha_d.
```

The terminal term E/3^O is positive and retains its complete
power-of-three denominator. For each reduced alpha, form the
primitive pair `(A,B)=(denominator(alpha),-numerator(alpha))`.
After the successive switches, the original-seed pairs are:

| pair (A,B) | exact v_2(AZ_a+B) | coefficient-sum height |
|---|---:|---:|
| (3,8) | 9 | 11 |
| (297,280) | 13 | 577 |
| (729,1432) | 16 | 2161 |
| (72171,76232) | 18 | 148403 |

Pull the last pair through the entire greedy past to
`R_a=(28*16^a-8)/11`. That past has time 163227 and odd count
122420. The pulled-back form has odd content one, exact precision
163245 and coefficient-sum height with 194049 bits. The root has
163226 bits. Thus real signed cancellation does occur, but this
fixture supplies no useful primitive-height gain after its full past
cost is included. A uniform height estimate does not follow from a
bound on real signed variation. The finite example does not refute
every possible asymptotic signed supplier.

## Three residual occurrences with modular-only evaluation

Each occurrence begins after the actual prefix 23, with
`t=7,o=5,E_t=172`. For a residual word with data (T,O,E), set
`D=3^O-2^T`. Pullback gives raw pair
`(D*3^o,D*E_t+2^t*E)` before removing its full gcd.

| a | residual word | primitive pair | gcd | height | exact precision |
|---:|---|---|---:|---:|---:|
| 27494725446316 | 2323332223 | (7068946705,10234588132) | 27945 | 17303534837 | 47 |
| 322381802156 | 23223233 | (8674795,13498764) | 90153 | 22173559 | 39 |
| 305227296673196 | 32332222322 | (21517907067,29344696268) | 27153 | 50862603335 | 46 |

The exact seed residue and every departure depth are recomputed,
consuming the full prior shortcut time on each division. A nonzero
residue below the retained precision certifies each exact valuation.
**Full integer evaluation remains null** for these three rows, and
no exit is claimed. Their seed-bit lower bounds are respectively
82484176338949, 967145406469 and 915681890019589. Positive local
surplus is not a bound overcoming those original-seed costs. The
parameter changes between rows; they are not unbounded prefixes of
one fixed seed.

The nine additional ordinary-integer control fixtures use their own
maps and correct shifted coordinates `z=(q-2)x+c`. Their twelve
residual occurrences have full integer evaluations. They remain
separate controls, not members of a Z_a parameter census.

## A finite automatic-word first test

For the Thue–Morse depth word `d_i=2+parity(popcount(i))`, 160
blocks determine more than 512 bits of the formal 2-adic root.
There is no nonzero polynomial of degree at most two, with integer
coefficients of magnitude at most 64, vanishing on that residue
modulo 2^512. The evidence exhausts the coefficient box, checking
the constant coefficient by its unique possible small representative.
This proves neither irrationality nor transcendence and supplies
no positive integer realizer or all-history coverage.

A functional equation or a height estimate for these automatic
words would be a distinct mechanism; the finite relation search
alone supplies neither. Likewise a signed multi-relation construction
must prove actual primitive-height gain, not only real cancellation.
