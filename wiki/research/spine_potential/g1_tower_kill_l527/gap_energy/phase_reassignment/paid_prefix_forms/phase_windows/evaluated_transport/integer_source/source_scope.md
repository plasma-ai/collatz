---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_scope
desc: Source-class evaluation with original-source costs and exact endpoint eligibility.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:00:53Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_scope

***

These evaluation and endpoint statements are author-recorded. They refine
the use of [[theory/g1_tower/L3878_prefix_class_price/_index|L3878's
positive-source-class bounds]] without extending those bounds to an
unconverted bank coefficient norm or to a smaller eligible source class.
The [evidence](evidence/_index.md) retains every counterexample below.

## The actual evaluation lemma: proved

Let rho be the least positive member of the stated prefix class, and assume
all its canonical banks are nonnegative. For an integer polynomial L in the
source and banks, whose evaluations are nonzero integers divisible by `2^V`
on that entire class, evaluation at rho gives

```text
2^V <= |L(rho,r_1,...,r_N)| <= |L|_(coeff)(rho,r_1,...,r_N).
```

For `u=rho+2^K t`, all bank changes are
`q^P_i 2^(K-K_i) t>=0`. Thus the absolute-coefficient majorant is
nondecreasing. Zero canonical banks cause no problem; strict positivity can be weakened to nonnegativity. Negative canonical banks would
invalidate this monotonicity argument and require a different domain or
majorant. The hypothesis cannot simply be suppressed for arbitrary signed
row lists.

For a polynomial **in the original source alone**, degree d and coefficient
height M give

```text
2^V <= M sum_(j=0..d) rho^j <= M(rho+1)^d.
```

Consequently `V-log2 M<=d log2(rho+1)`. Taking powers of L3878's linear
certificate gives the linear lower gain multiplied by d, with loss at most d:
each coefficient is bounded by `2^d M_1^d`. Primitivity of the power follows
by reducing modulo each prime: a nonzero linear polynomial over a field has
a nonzero d-th power. This proves the displayed evaluation and power statements under their explicit hypotheses.

## An unconverted bank norm is not the original-source norm: false

Any phrases extending the source-only per-degree price to "every degree,
bank and phase" require the conversion cost. There is an actual-orbit
counterexample to omitting it. Put

```text
d=1+2^m, m>=2, x_0=2^d-1, u_0=1.
```

The first row is `3^d u+1=4 u_1`. Take any actual prefix with `K>=m+2`;
its canonical residue is 1. On this entire positive prefix class,

```text
L(u,u_1)=u_1-1=(3^d u-3)/4
```

is positive and divisible by `2^m`. At u=1 its valuation is exactly m,
since `v2(3^(2^m)-1)=m+2`. The coefficient height in variables `(u,u_1)`
is 1, so the unconverted degree-one gain is m, exceeding
`log2(rho+1)=1`.

There is no violation of the source-only coefficient bound: L is not a source-only polynomial. Full
conversion gives primitive numerator `3^(d-1)u-1`, valuation `m+2` and
height `3^(d-1)`. Its paid gain is `m+2-(d-1)log2(3)`, which respects
the original-source bound. Exact actual prefixes for m=2,...,6 are retained
in the executable evidence. This repair preserves the original fixed bank; it restarts none.

## Sign and rational-function repairs: no free gain, no universal no-go

The absolute value itself need not be monotone. On `u=1+8t`, the form `8-u`
has absolute values 7,1,9 at t=0,1,2. Thus majorant monotonicity cannot be used to rule out a
more accurate sign estimate. A sign estimate valid on the whole class is,
however, also valid at its least member; the necessary integer-size comparison
still applies there. No sign-sensitive cofinal bound was obtained.

For an integer-valued rational certificate `F=P/Q` with integral P,Q and no
pole or zero on the class, clearing Q is mandatory. At rho,
`2^V<=|P(rho)|/|Q(rho)|<=|P(rho)|`, and the numerator's original-source
coefficient height gives the same degree bound. If F is only 2-adically
integral, the first integer comparison is unavailable until its ordinary
denominator is paid. This is exactly why the native E and R are retained as
rationals until the final integral source form is normalized. This calculation
does not exclude a future estimate that jointly controls those denominators.

## H1-restricted nonvanishing really lies outside E's class-wide scope

A claim that every weaker infinite-word input must itself exclude all
positive realizers is too broad. For example, H1 excludes the known source u=1 when d_0=1, since
x_0=1 is periodic. On N constant-depth-one rows,

```text
3u_i+1=4u_(i+1), K=2N, rho_N=1.
```

The primitive form `u-1` has valuation at least K on the whole prefix class,
and is nonzero on `Cl_N \ {1}`. Its gain is K, although rho_N is 1.
The appropriate least *eligible* source is now `1+2^K`, so the correct
evaluation ceiling is not violated. The evidence tests N=1,2,4,8. These
prefixes can precede a formal H1 tail; the finite prefix alone does not have
that tail property.

This restricted-eligibility construction, even with finitely many exceptions,
does not close the target. If a fixed finite set E of roots has independently
been excluded from H1, its extra price vanishes once rho_N exceeds max E.
A coherent H1 word cannot stabilize at a member of E; it may still stabilize
at an unexcluded positive integer. An unbounded, arithmetically controlled
exception exclusion or another H1-conditioned nonvanishing theorem is still
missing. No such theorem was obtained here.

## The characterization is not a method-impossibility theorem

The inference "finite positive realizers exist, therefore finite-prefix
identity manipulations cannot prove their escape" is false. On the
constant-depth-three unit-gap grammar,

```text
27u_i+1=16u_(i+1),
11rho_N+1=0 mod 2^(4N),
rho_N >= (2^(4N)-1)/11.
```

Each prefix has positive integer realizers, yet the same fully paid linear
identity proves their cofinal escape. This is already a family in L3878,
and the evidence recomputes its first seven residues. It does
not satisfy H1, so it proves nothing about L527. It does refute the enlarged
logical no-go. H1 could in principle supply a different uniform construction
forcing escape. What is missing is such a construction, not logical permission
to look for it. "A moving-bank proof is never easier" is also not a theorem;
it is replaced by the exact paid conversion and its still-missing estimate.

## Canonical digits and exact endpoint fences

Use the relaxed class
`Cl_N={u>0: u=rho_N mod 2^K_N}`, with odd rho_N. It prescribes the
complete letters through the listed d_N odd steps, but does not require the
following exit to be even. In particular the terminal bank parity is free.
If a *maximal* terminal run is part of the prescribed word, its odd bank
requires the additional bit modulo `2^(K_N+1)`.

The difference matters on actual positive words. For seed 25 the first row
is `3u+1=8u_1`. The relaxed minimum is rho=5, with terminal bank 2. The
minimum giving the specified maximal terminal depth is 13, with terminal bank
5. For the negative-toll row `3u-3=8u_1`, the relaxed rho=1 has terminal bank
0; the first odd positive terminal bank is at u=9, with bank 3. Thus the
unqualified statement that rho is always the least exact endpoint realizer is
false. The relaxed-class formulation, already fenced in L3878, survives.

For q=5 one must also require `2^d_0 u=1 mod 3`. On seed 7's first row the
binary minimum is rho=3 modulo 8 and the chart-compatible minimum is 11.
The parity and chart conditions are retained together when both are needed;
one cannot evaluate a physically conditioned certificate at an inadmissible
binary representative. These corrections do not affect the eventual
conclusion for one fixed source on an actual orbit.

For the relaxed dyadic classes, set
`r_i=(q^P_i rho_i+C_i)/2^K_i`. Then, for i>=1,

```text
rho_(i+1)=rho_i+2^K_i beta_i, 0<=beta_i<2^k_i,
beta_i=-(q^D_i r_i+A_i) (q^P_(i+1))^(-1) mod 2^k_i,
r_(i+1)=[q^D_i(r_i+q^P_i beta_i)+A_i]/2^k_i.
```

These are exact substitution and the inverse of an odd number. Beta=0 iff the
next row congruence is already met. That congruence forces the current bank
odd, so the next row supplies the previous endpoint bit. If i* is the last
nonzero beta before N, then
`2^K_i* <=rho_N<2^K_(i*+1)`; this includes i*=N-1. With no nonzero beta,
rho_N=rho_1. The base rho_1 is positive odd, not zero.

For an infinite genuine q=3 positive word, these nested congruences specify
the whole parity word: positivity follows from the positive branches, and
each endpoint oddness follows from the next row. Thus bounded rho is
equivalent to stabilization at a single positive integer source. On an actual
source u_0, rho_N=u_0 once `2^K_N>u_0`. For a positional H1 word, excluding
such stabilization is exactly the unresolved L527 issue. The recurrence is
a useful exact reformulation; it has not produced an additional restriction
on the actual toll/clock sequences.
