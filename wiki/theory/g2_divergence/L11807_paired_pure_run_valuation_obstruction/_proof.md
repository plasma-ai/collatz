---
name: theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/_proof
title: Proof of pure-run source valuation bounds
desc: Integrality bounds the run length, then the source valuation obstructs every affordable
  pivot.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: '2026-10-29T07:10:42Z'
---

# Proof of pure-run source valuation bounds

***


For a pivot word with exactly $O$ odd steps, the slope is $2^g$ with
$g=L-t$. The constant is dyadic. Since the pivot is integral on the binary
source cylinder, its ternary condition contains zero. The finite boundary
part of [[theory/g2_divergence/L11806_paired_ternary_zero_boundary/_index|L11806]]
excludes a slope below one before length $t$, and its proof keeps constants
nonnegative thereafter. Hence $g\ge0$ and $\delta\ge0$; at $L\ge t$ the
constant is an integer. The carry identity and $O>0$ give
$$
\delta=2^g h-\frac{c(w)}{3^O}<2^g h.
$$
All pivots are covered by stopping at the first $O$ odd inverses and then
including every possible even extension. Stopping the pivot enumeration at
its first 3-adic unit would omit these extensions.

The exact consecutive-odd formula is
$$
m=\frac{2^j(y+1)}{3^j}-1.
$$
Its integrality is equivalent to $3^j\mid y+1$, and this single condition
makes all intermediate odd inverses integral. Since $y+1>0$, the integral
quotient is at least one, so $m\ge2^j-1$. Thus $m<n$ forces $2^j\le n$,
or $j\le J=\lfloor\log_2 n\rfloor$.

The original slope and offset are
$$
\lambda=\frac{2^{g+j}}{3^j},\qquad
m-\lambda n=(2/3)^j(\delta+1)-1>-1.
$$
If $\lambda\ge1$, integrality implies $m\ge n$. Consequently
$2^g<(3/2)^j\le(3/2)^J$, giving the stated $g\le G$ bound. These two
bounds cover every paid pure run; they are not search parameters.

Let $v=v_3(n)$. If $j\le v$, a valid final congruence contains ternary zero,
and L11806 excludes payment. If $j>v$, divisibility of
$2^g n+\delta+1$ by $3^j$ implies $3^v\mid\delta+1$. Positivity and the
strict carry bound then force
$$
3^v\le\delta+1\le\lceil2^g h\rceil\le\lceil2^G h\rceil.
$$
This contradicts the claimed obstruction inequality.

For $n=3^v$ with $v=19+32k$, the identities
$3^{32}\equiv1\pmod{128}$ and $3^{19}\equiv91\pmod{128}$ give the actual
first word $1101110$. Here $h=287/243<4/3$. Since $3^v<4^v$, $J<2v$,
and therefore
$$
2^G h<(4/3)(9/4)^v<3^v-1\qquad(v\ge2).
$$
For the last inequality the difference before subtracting one is
$3^v[1-(4/3)(3/4)^v]\ge3^v/4\ge9/4$. Taking a ceiling supplies the
obstruction for every $k\ge0$, without any assertion about the complete
future of these ordinary sources.

The finite derived-bound computation covers these additional actual sources:

| $n$ | First word | $J$ | $G$ | Complete pivots | Paid pure runs |
|---|---|---:|---:|---:|---:|
| 10459 | 1101110 | 13 | 7 | 48 | 0 |
| 60507 | 1101110 | 15 | 8 | 70 | 0 |
| 92583 | 1110110 | 16 | 9 | 104 | 0 |
| 247131 | 1101110 | 17 | 9 | 102 | 0 |

The evidence enumerates all whole-cylinder inverses to the first unit
coefficient, including all even extensions up to $G$, then all available odd
runs. A branch is pruned only if taking every remaining whole-cylinder odd
inverse immediately would still exceed the slope ceiling; even steps can
only increase that lower bound. The bounds above show completeness for the
specified family. For 60507, 92583 and 247131 the valuation test also applies:
the bounds on $\delta+1$ are respectively 303, 529 and 605, below
$3^6,3^6,3^7$.

These statements concern a fixed return and a specified subfamily. A mixed
word can succeed, and a later return can add a different pivot. No hypothetical
divergent minimum is constructed or ruled out here.
