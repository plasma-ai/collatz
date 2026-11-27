---
name: research/models_computation/constructive_cycle_residuals/selection_failures
desc: "Exact guard and escape obstructions, their repairs, and the scope left open by conditional residual completeness."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# research/models_computation/constructive_cycle_residuals/selection_failures

These failures concern steps of the
[[research/models_computation/constructive_cycle_residuals/_index|residual-supplier sketch]],
not counterexamples to cycle exclusion. None is a universal prohibition
on a stronger construction with additional structure.

## A guard does not imply a small value

For distinct rotations of a primitive word, let their forward exponent
words first differ after \(n\) common letters. Their difference has
exact valuation

\[
v_2(x_p-x_q)=\sum_{j<n}e_{p+j}
 +\min(e_{p+n},e_{q+n}).
\]

At the unequal letters, \(3(x_p-x_q)\) is a difference of terms
with unequal 2-valuations, so its valuation is their minimum. Each
common preceding letter adds its exponent. Primitivity ensures that
the first unequal letter exists.

If \(d_0\) has exact 2-level \(a\), and every \(d_i\) has
level greater than \(a\), then
\(d_0+\sum_i c_i d_i\) retains level \(a\) for all integer
coefficients. For pair differences this costs at most
\(2(1+\sum_i|c_i|)\) in coefficient mass. Nonvanishing is held;
small real size is not supplied. Unrestricted coordinate-span
completeness does not imply completeness of a fixed anchor coset
with only higher-level corrections. That restricted assertion is open.

A monotone real descent can also stall at a literal unit. On a local
\((1,2)\) segment,

\[
3x_i+x_{i+1}-4x_{i+2}=-2.
\]

From \(z=2^a\), a single higher-level correction \(c\) can
strictly decrease \(|z|\) only if its appropriately signed magnitude
lies strictly between zero and \(2^{a+1}\). Such a correction already
has \(H(c)=|c||c|_2|c|_3<1\), because its 2-level is at least
\(a+1\) and its full denominator is prime to three. Thus additional
monotone iterations do not escape this state in a pool without a
certificate. This observation motivates division steps that need not
decrease the real value at every move.

## Finite failures of geometric pool restrictions

The [evidence](evidence/_index.md) retains two exact primitive word
inputs of length 190537 and weight 301994. For the positive-composition
input, select the 600 smallest rotations, order their indices by
\(j\log_2(3)-\sum_{i<j}e_i\), and keep consecutive pairs.
The ordering is checked with exact power comparisons. A *guarded quad*
is the sum or difference of two pair differences having unequal
2-valuations. All guarded quads from these 599 walk-neighbor pairs
fail. A specified greedy repair also fails: try every anchor, and for
at most 32 steps take the nearest integer multiple of an existing
higher-level pair that best decreases the current real magnitude.
The pool is fixed throughout.

Nevertheless the unrestricted witness

\[
x_{140904}-x_{140341}-x_{140071}+x_{140864}
\]

has \(H<1\). The failed premise is sufficiency of that geometric
restriction, not impossibility of a residual on the full list.

On the same input, the cyclic shift of length 79335 has 699 windows
of exponent sum 125743, but none has both endpoints in the selected
bottom 600. An arithmetically near-identity return therefore does not
by itself supply two small endpoints. A joint return/height estimate
is an additional unproved requirement.

For the rising input, select the 200 smallest entries of the full
rotation/block list; 37 are block quotients. Every pair difference
and every guarded quad on this list fails. This finite assertion
does not quantify over arbitrary coefficients, all coordinates, or
unbounded correction ladders. L5530's explicit larger-coefficient
vector on this very word succeeds.

The quad rejection uses a finite complete modulus range for its
stated class. At the anchor's exact 2-level \(a\), a successful
quad \(z\) has some least \(b\ge0\) with
\(3^b>|z|/2^a\) and \(b\le v_3(z)\). Since
\(|z|\le4x_{\max}\), it suffices to include \(b=0\) and
powers at most \(12x_{\max}\). Matching residues and comparing
real values then decides the candidates. The code uses fixed-point
floors with a two-unit error allowance, enumerates the entire allowed
interval, and verifies every remaining candidate on full numerators.

## Coprime corrections do not force escape

For \(D>0\) odd and prime to three, write an odd state as \(n/D\)
and an even correction as \(c/D\), with \(3\nmid c\). There
is a unique \(\epsilon\in\{-1,0,1\}\) for which

\[
T_c(n)=\frac{n+\epsilon c}{3}
\]

is an integer. It remains odd. On an integer cycle these permitted
divisions preserve integrality, since the full conductor is prime to
three. Entering \(|n|<D\) would therefore certify nonintegrality.

Even two corrections generating the full even ideal need not allow
that escape. For \(D=5\), \(c\in\{26,28\}\), start at
\(n=5\). The complete reachable set is

\[
\{-13,-11,-7,-5,5,7,11,13\}.
\]

It is closed under both corrections and misses \((-5,5)\), although
\(\gcd(26,28)=2\). With correction 26 alone the orbit is
\(5\to-7\to-11\to5\). The [evidence](evidence/_index.md)
exhausts the small graph exactly. This is a rational correction graph,
not an asserted Collatz cycle word.

## Constant-two reset repairs the graph, conditionally

Seed once from \(1\) using \(c/D\), then use the literal
correction 2 at every subsequent division.
[[theory/models_computation/L5532_seeded_ternary_reset/_index|L5532 proves a finite stopping bound and escape exactly when the seed is nonintegral]].
The states have
\(3^t n_t=\alpha_tD+\epsilon c\), so on an integral seed they
stay on the integer side of the boundary.

A time bound depending only on real seed size is false. The family
\(D=3^L+2\), \(c=4\cdot3^L+4\) has \(2<c/D<4\)
and first escapes at depth \(L+1\). The missing bound must account
for arithmetic depth or the full numerator. Clearing the displayed
division gives an S-integer norm certificate, not automatically a small
real residual with literal coefficients.

[[theory/models_computation/L5530_literal_rounding_residual/_index|L5530 repairs the literal coefficient interface]]
by a backward recurrence and a centered modular inverse. Its cost is
explicit. However, the zero outcome is exactly the integer-word case,
so the repair moves the task to a noncollision theorem rather than
settling it. The [carry potential tests](carries.md) attack that remaining
condition and fail in their precisely stated classes.
