---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/native_languages
title: "Native restricted languages and the missing integer clock"
desc: "Exact 9/8 and 2187/2048 dictionaries, one-way fractional-window implications, a finite balancedness counterexample and the redundant endpoint congruence."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T03:10:46Z
---

# Native restricted languages and the missing integer clock

***

These are further necessary tests of the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|whole original-bank sketch]]. Their exclusions are open,
and no implication from a solution of the binary 243/128 language to
either exclusion has been established. All affine identities below are
exact. They concern one actual positive integer along each entire path.

## The two dictionaries

For the shortcut map T(n)=(3n+1)/2 on odd n and n/2 on even n,
the listed parity blocks have these maps:

| P,Q | Parity block | Q n_next=P n+C | Coordinate and digit |
| --- | --- | --- | --- |
| 9,8 | 110 | C=5 | n=2g-5, epsilon=0 |
| 9,8 | 101 | C=7 | n=2g-5, epsilon=1 |
| 2187,2048 | 11110111000 | C=2363 | n=128g-17, epsilon=0 |
| 2187,2048 | 11110110100 | C=2491 | n=128g-17, epsilon=1 |

Substitution in each row gives Qg_next=Pg+epsilon. The coefficient of
epsilon in the second coordinate is **1**, not P-Q=139. Integrality
selects residues g=0,7 modulo 8 in the first language and g=0,221
modulo 2048 in the second. Conversely these residues give exactly the
listed literal parity blocks. A positive g permitting a first step is
at least 7 or 221 respectively, so both native n coordinates are positive.
The recurrences strictly increase g; an infinite path gives a positive
odd Collatz orbit with no terminal block. Thus termination implies both
[[theory/models_computation/L9577_native_nine_eighths_exclusion/_index|native 9/8 exclusion]] and
[[theory/models_computation/L9578_native_2187_2048_exclusion/_index|native 2187/2048 exclusion]]. Neither is assigned
a strict-keystone classification, and neither converse to C is claimed.

For either fixed block length and number of odd edges, let C_max be the
larger block constant. With original scale x=(Q/P)^h, concatenation gives
S<m+C_max/(P-Q). Partial blocks have corresponding finite multiplicative
bounds. This controls mass but leaves the cost of 2h or 7h odd steps
unpaid. A bounded normalized mass is not an integer clock.

## A one-way real-window implication

For either P,Q let lambda=P/Q<2. If some xi>0 obeys
0<=frac(xi lambda^i)<1/Q for every i>=0, put g_i=floor(xi lambda^i)
and r_i=frac(xi lambda^i). Then

```text
Q g_(i+1)-P g_i = P r_i-Q r_(i+1) lies in (-1,P/Q).
```

The left side is an integer, hence 0 or 1. Eventually g_i is positive,
so this is one native positive-integer path after a finite shift.
Consequently either native exclusion implies nonexistence of this real
window object for its ratio. This is only a one-way reduction. A native
path has not been shown to produce errors in that narrow window.
In particular no converse or external literature theorem is used as a
premise of either open claim.

For the 9/8 recurrence the natural infinite backward error, if the digit
stream is supplied, is
r_i=(1/9)sum_(j>=0)epsilon_(i+j)(8/9)^j in [0,1]. On the branch
epsilon_i=0 it lies in [0,8/9], and on branch 1 it lies in [1/9,1].
Put xi=g0+r0. The recurrence gives xi(9/8)^i=g_i+r_i. For xi/8,
the residue g_i=0 modulo 8 on digit 0 gives fractional values in
[0,1/9]; the residue 7 on digit 1 gives [8/9,1], with 1 identified
with 0 on the circle. These two arcs are not automatically the single
interval [0,1/8). No unsupported window equivalence is used.

## Exact nearest-integer reformulation

[[theory/models_computation/annular_gluing/L9327_native_nearest_integer_equivalence/_index|L9327 proves an equivalence for a different, restricted nearest-integer window]]:
an infinite positive native path exists exactly when there is xi>0 with
||xi(P/Q)^n||<1/P at every n, nearest integer m0>=1, and the required
native coset for y0=Qm0-e0. The digit e0 is the sign of the initial
nearest-integer error. This retains positivity and the exact native
coordinate; it does not reverse the broader floor-window implication
above or invoke any outside exclusion theorem. All three native
exclusions remain open.

## Finite balancedness is insufficient

The digit word 1 followed by 18 zeros, then 1 followed by 20 zeros,
has length 40. Its one native source is
g0=1021819624732824585384635319797445063. Let g_i be its 41 exact
integer states. The evidence checks that

```text
max_i g_i (8/9)^i < min_i (g_i+1/8)(8/9)^i.
```

The midpoint xi of this interval gives strict errors
0<xi(9/8)^i-g_i<1/8 at every one of these states. Yet both factors
0 v 0 and 1 v 1 with v=0^18 occur. Thus this finite native window
condition does not force balancedness. It is not an infinite window
counterexample. For the two factors 0v0 and 1v1 of length h, subtract
their error recurrences to obtain
delta_h=lambda^h delta_0-(lambda^(h-1)+1)/8. If both error segments
lie in [0,w], then -w<=delta_h and delta_0<=w, forcing
(lambda^(h-1)+1)/8<=w(lambda^h+1). A contradiction therefore requires
width smaller than (lambda^(h-1)+1)/(8(lambda^h+1)); this threshold
lies strictly between 1/9 and 1/8. A proof at width 1/9 therefore does
not extend by the same inequality to width 1/8.

There are also infinite real error streams with arbitrary ones separated
by gaps of at least 19. The above backward sum is at most
1/(9(1-(8/9)^19))<1/8. This does not choose a single positive integer
g0 for all times. The global integrality requirement is precisely the
missing input; an arbitrary symbolic or rational shadow cannot supply it.

## Endpoint congruence does not improve the least original

Fix an actual finite valuation word with M=2^A, P=3^t and affine
constant C. Let r be its least positive odd source, defined by
Pr+C=M modulo 2M, and z0=(Pr+C)/M. Every positive odd source and
endpoint pair is exactly

```text
m=r+2M k,  n=z0+2P k,  k an integer at least 0.
```

The endpoint's positivity, oddness and residue C M^(-1) modulo P are
already automatic. Intersecting those two congruence descriptions cannot
increase the source lower bound. If one also requires no descent, n>=m
gives m<=C/(M-P) when M>P; when P>=M it supplies no upper bound.
Every partial binary 243/128 block has P>M, so this particular order
test does not prune that language. A stronger order-sensitive inequality
remains a possible new input, not a result of the two congruences alone.

## Ceiling form and finite repeat clocks

All three native ratios have1<P/Q<2. On a legal residue y=Qa the
native successor is Pa=ceil(Py/Q); on y=Qa-1 it is Pa-1=ceil(Py/Q).
Each native exclusion is therefore exactly the assertion that no positive
integer in its specified initial class has every iterate of ceil(Py/Q)
in the residue set{0,-1} modulo Q. For9/8 the map is also
y -> y+ceil(y/8), and the excluded condition says that its lowest three
binary digits stay all equal forever. This is an exact restricted ceiling
iteration statement; it supplies no converse from the exclusion to C.

[[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_index|The native repeat clock]] excludes every infinite
positive path with liminf p(h)/h<log Q/log(P/Q). Its finite form funds
[[theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment/_index|the stated low-complexity binary stopped body]].
Neither theorem forces low complexity on an arbitrary path. Actual finite
native paths can contain both0u0 and1u1 with the same inner word of
length13; the exact words and one-original checks are in the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/controls|arithmetic comparison controls]].

The sign-error recurrence also locates the finite balance failure
algebraically. Put lambda=P/Q. For any non-eventually-constant binary
stream, tau_i=(R/P)sum_(j>=0)e_(i+j)(Q/P)^j lies strictly between0 and1.
Then delta_i=(tau_(i+1)-e_i)/P lies in(0,1/P) for digit0 and(-1/P,0)
for digit1, and P delta_i-Q delta_(i+1)=e_(i+1)-e_i. These real tails
exist without providing an ordinary integer source.

For occurrences0u0 and1u1, with |u|=h-1 and h>=1, subtract their
errors in the order second minus first. The endpoint difference satisfies

```text
Delta_h = lambda^h Delta_0 + (lambda^(h-1)-1)/Q.
```

The necessary endpoint constraints Delta_0,Delta_h in(-2/P,0) admit
an interval of Delta_0 of width2/(P lambda^h), with upper endpoint
-(1/P)(1-lambda^(1-h)). For1<lambda<2 that whole interval lies in
(-2/P,0). Thus this endpoint subtraction does not prohibit the two
factors. This is a failure of that real balance inference, not an
impossibility theorem for a stronger same-integer replacement.

The [[../library/dubickas_2009_powers_small_interval/_index|rational-power interval theorem]]
is a reference comparison only. Its stated width1/P is smaller than the
native nearest-integer arc of width2/P, and its proof is not a premise
here. The repeated-factor divisibility argument is proved independently
in L12832; no external exclusion is imported from that resemblance.

For any binary digit word define z=-(R/P)sum e_i(Q/P)^i in Z_2 and
r_N=z modQ^N in[0,Q^N). Then r_N=r_(N-1)+a Q^(N-1), 0<=a<Q.
Thus r_N is nondecreasing, and each change reaches at least Q^(N-1).
Either it is eventually one nonnegative integer, or these changes occur
infinitely often. This is a least-source identity, not a quantitative
clock for one actual original. [[theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness/_index|Arithmetic comparison completeness]]
gives an exact certificate alternative: unbounded guarded/pair prices
occur precisely when z is outside the allowed positive integer class.
The assertion that this happens for every word remains the native exclusion.

## Controls

The native cycles for 3n-1 through 5 and 17 have odd lap lengths 2,7
and affine D values 4,2224. Those for 5n+1 through 13 and 17 have
lengths 3,3 and D=-36,-48. Repeated laps exhaust the candidate K_SR
at odd times 98,111,80,88 respectively. The evidence computes each cost
exactly. Nonzero D and finite normalized mass do not pay unbounded time,
and no skip-free assumption is made about 5n+1.
