---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/separator_limits
title: Exact limitations of boundary separators
desc: Constant-word exclusions, marginal counts, explicit collision failures and surviving target height isolate the extra input needed for scale-dependent separation.
tags: []
sources: []
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:11:14Z
---

# Exact limitations of boundary separators

***

Use D, past, fut, b and K_b from the
[boundary argument](_index.md). Let P_b and F_b be the subsets
of `[2^b,2^(b+1))` in D satisfying the past and future thresholds,
respectively. The mathematical failures below concern proposed
suppliers for their actual intersection. They do not prohibit all
Fourier, transversality or logarithmic-form approaches.

## A constant-word exclusion that does not extend by a finite list

For m depth-two blocks,

```text
f_2^m(z)=9^m(z+4)/8^m-4.
```

If a first-crossing past word is constant two, its band endpoint
satisfies `0<=z<9^m`. The only representative is `z=9^m-4`, which
is odd and outside D. A first-crossing future word of constant two
has `0<=z<8^m`, forcing `z=8^m-4`; its terminal anchor is `9^m-4`,
also outside D. Thus no such word supplies the respective predicate.

For constant depth three the fixed point is -8/11. A past
representative below 27^m satisfies `11z+8=q27^m` with
`1<=q<=10`. Depth two would force q=4 modulo 8, hence q=4;
depth three would force q=0 modulo 16, impossible. The remaining
case requires `27^m=2 mod 11`, but the powers of 27=5 modulo 11
are {1,5,3,4,9}. For a future representative below 16^m, write
`11z+8=q16^m`. Its terminal D condition again forces q=4;
integrality of z would require `16^m=2 mod 11`, the same
contradiction. These are all-length exclusions.

For the one-switch words `2^m 3^n` and `3^n 2^m`, respectively,
exact composition from root r to endpoint z instead gives

```text
8^m[11*16^n z+8*16^n+36*27^n]
    =11*3^(2m+3n)(r+4),
16^n[11*8^m(z+4)-36*9^m]
    =3^(2m+3n)(11r+8).
```

The quotient after dividing by the large power of three is no
longer confined to ten possibilities. The actual first-boundary
state 14756 has greedy word 2223 from root 6140, and fut zero.
More decisively,
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
gives exact one-switch pasts with arbitrarily long finite futures.
It refutes a uniform future cap but leaves a scale-dependent
exclusion outside its scope.

## Marginal sparsity does not give an intersection theorem

Let N(k) count compositions of k into two and three, with
N(0)=1, N(1)=0, N(2)=1 and `N(k)=N(k-2)+N(k-3)`.
A first-crossing inverse word has odd count K_b, K_b+1 or K_b+2.
It determines one residue modulo 3^K, a modulus exceeding the
whole band. Therefore, for b>=2,

```text
|P_b|<=N(K_b)+N(K_b+1)+N(K_b+2)<=3N(K_b+2).
```

With rho the positive root of `rho^3=rho+1`, induction in the
recurrence bounds N(k) by a constant times rho^k. Thus
`|P_b|=O(2^(b log_3 rho))`, where log_3 rho is approximately
0.255959. A first-crossing future word has time between b+1 and
b+4 and determines at most one representative in the band.
Counting compositions into three and four similarly gives
`|F_b|=O(2^(b log_2 theta))`, where `theta^4=theta+1` and
log_2 theta is approximately 0.287761.

Their exponent sum, approximately 0.543720, is less than one.
These are marginal upper bounds, not independent distributions.
Adding a single common point to both sparse sets does not change
either upper bound. The estimates alone cannot exclude a specified
integer intersection.

The unions of these band sets also lack elementary digit-removal
invariance. The past point 1292 gives floor(1292/3)=430 outside D;
the future point 604 gives floor(604/2)=302 outside D. Before
using any base-invariant-set intersection theorem, an invariant
enlargement of suitably controlled size would need construction.
Even an N^epsilon bound for every epsilon>0 would allow one hit
in every dyadic band, as the set of powers of two illustrates.
It would not supply the cofinal-empty-band or sublinear-band-sum
consumer. Background mechanisms, with different invariance
hypotheses, are described in the source digests for
[[../library/glasscock_moreira_richter_2024_additive_geometric_transversality_fractal_sets/_index|Glasscock-Moreira-Richter]]
and [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin]].
No theorem from those papers is a premise of the results here.

## Exact failures of marginal collision conditions

Every P_b point is divisible by four. At modulus M=2^m, m>=2,
its exponential sum at frequency M/4 equals its cardinality.
Unconditioned uniform low-digit equidistribution is therefore false.
Factoring out the compulsory residue class still leaves a joint
arithmetic estimate to prove.

Coarse projection is not the complete future condition. At b=30,

```text
p=1331477672 in P_30,
f=1285610664 in F_30,
p=f=7336 mod 8192,
fut(p)=11<31.
```

The residue collision does not make p a full joint hit. One can
instead use the residues that have a complete future of time at
least T ending in D; block overshoot and terminal depth require
at most T+7 bits. For T<=b+1, exclusion of this shorter event on
P_b would imply full-joint exclusion. No required discrepancy
estimate is supplied by this correct formulation.

Nor does a dyadic collision between past endpoints force a
root-free ternary carry congruence. Two actual boundary states are

```text
z=1109431400, z'=1415537384, z=z'=104 mod 128,
K=K'=20, J=27, J'=28,
C=2493137560, C'=3720301784,
u=42705640, u'=108977320.
```

The expression `2^J' C-2^J C'` is 1681604757 modulo 3^20, not
zero. The complete identities are `2^J z=3^K u+C` and its primed
version, giving

```text
2^(J+J')(z-z')
 =2^J' C-2^J C'+2^J' 3^K u-2^J 3^K' u'.
```

The root terms are essential. After clearing denominators, a
collision modulo 2^m gives this relation modulo 2^(J+J'+m),
not the proposed root-free ternary condition. The evidence
recomputes both greedy histories and the displayed nonzero remainder.
The other boundary distinction is witnessed by z=14240948:
its past surplus is four, so it is in P_23 but cannot satisfy
`0<=s<d-kappa<=3`.

## Why absolute Fourier estimates cannot be below one

For integer residue-count functions A,B on Z/MZ, put
`a=sum A`, `b=sum B`, `E_A=sum A(r)^2`, and `E_B=sum B(r)^2`.
Parseval and Cauchy-Schwarz give

```text
sum_r A(r)B(r)
 <= ab/M+sqrt((M E_A-a^2)(M E_B-b^2))/M.
```

If A and B are nonempty, some translation of B overlaps A,
so `max_t sum_r A(r)B(r+t)>=1`. The triangle bound
`sum_h |Ahat(h)Bhat(h)|/M`, and its marginal Cauchy-Schwarz
upper bound, are unchanged by translating B. They bound every
one of these overlaps and must therefore be at least one.
No refinement confined to the same absolute Fourier magnitudes
can make that upper bound less than one.

This exact obstruction is to translation-insensitive upper bounds.
Relative phase, support separation at the actual translation, or
a mixed moment already containing joint information can escape it.
Such information remains an unproved input here.

## Why the direct completed-word logarithmic target is too large

For a future of Z_a ending at y in D, let its affine data be T,O,E
and k=3a+2. Put `beta_w=1-22E/(7*3^O)`. Then

```text
3^k-beta_w=22*2^T y/(7*3^O),
v_2(3^k-beta_w)=T+1+v_2(y).
```

For every nonempty word, `E=2^(T-1) mod 3`. The numerator
`7*3^O-22E` is therefore coprime to three, so the reduced
denominator of beta_w retains all of 3^O. Its logarithmic height
is at least O log 3. Whenever the pair (3,beta_w) is independent,
the right side of the published two-logarithm inequality used in
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_proof|L1024's proof]]
is at least

```text
48/(log 2)^4 *100*(log 3)*(O log 3)
 >4800 O >=3200 T.
```

The required precision is only T+3 or T+4. This application thus
cannot give a contradiction; increasing permitted height parameters
only weakens it. A dependent pair must be handled separately and
cannot be passed silently to the theorem.

L1024 repairs this particular failure by freezing a rational target
before the next constant-depth run. That target's height omits the
upcoming run length. Its height still includes every previous run,
so iterating the estimate leaves the arbitrary-switch problem open.
This is an exact failure point and a successful local repair, not
a prohibition on all logarithmic-form methods.
