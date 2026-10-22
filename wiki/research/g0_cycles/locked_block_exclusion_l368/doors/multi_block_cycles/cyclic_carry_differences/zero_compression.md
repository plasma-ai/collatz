---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/zero_compression
title: "What deleting zero-carry arrows costs"
desc: |
  Inducing on nonzero carries removes the support obstruction only by
  replacing the one-step alphabet with labelled affine arrows.
  Their nonsmooth coefficients remain, can have unboundedly many
  distinct prime-to-six parts, and require a new arithmetic estimate.
tags: []
sources: []
created: 2026-10-20T11:37:31Z
updated: 2026-10-20T11:37:31Z
---

# What deleting zero-carry arrows costs

**Standing.** Author-recorded identities and a scoped failure test by
Plasma AI. This is a test of a repair to
[positive cyclic subtraction](_index.md), not a lower bound for all
additive carry representations or an exclusion of integral cycles.

## Exact induction on the nonzero carries

Consider a cyclic affine system
\(2^{f_i}z_{i+1}=3z_i+c_i\), with \(c_i\ge0\), not all zero.
Keep the vertices whose outgoing carry is positive. If a retained
arrow has carry \(c\), and its next \(\ell\) arrows have zero carry,
composition to the next retained vertex gives

\[
 z'=\frac{3^{\ell+1}z+3^\ell c}{2^a},
 \qquad a=\text{sum of the }\ell+1\text{ exponents}.             \tag{1}
\]

Thus arrow count decreases, but the new slope is \(3^{\ell+1}/2^a\),
and its translation is \(3^\ell c/2^a\). Summing all length and
exponent labels still gives the original \(K,A\); composing the
induced arrows still gives the same whole numerator at a retained cut.
No gcd estimate follows from merely drawing fewer arrows.

In the first difference of the ordinary carry vector,
\(c_i=2^{d_i}-1\). Formula (1) therefore retains translations

\[
 3^{\ell_i}(2^{d_i}-1),\qquad d_i>0.                           \tag{2}
\]

They are not all 2–3 monomials. Their nonsmooth factors must remain
part of the arithmetic data.

## The next alignment question

A cyclic comparison of variable-slope arrows has to align both powers
of 2 and powers of 3. For arrows
\((3^{k_i}z+c_i)/2^{a_i}\), comparing a shift \(h\) requires
positive alignment factors \(t_i\) with

\[
 \frac{t_{i+1}}{t_i}
   =2^{a_i-a_{i+h}}3^{k_{i+h}-k_i}.
                                                                  \tag{3}
\]

The resulting carry is

\[
 c'_i=t_i3^{k_{i+h}-k_i}c_i-c_{i+h}.                           \tag{4}
\]

The product of (3) around the cycle is 1, so the ratios are
consistent. This does not supply an initial factor that makes (4)
nonnegative, creates a zero, and controls coefficient size.

If the factors used to cancel two nonzero coefficients are restricted
to rational 2–3 monomials, exact cancellation is possible precisely
when the coefficients have the same positive prime-to-six part.
For a positive integer \(n\), define that part by

\[
 n^\circ=n/(2^{v_2(n)}3^{v_3(n)}).
\]

Equality \(2^a3^b c=2^{a'}3^{b'}d\) implies
\(c^\circ=d^\circ\), and the converse follows by matching their
2-adic and 3-adic valuations. Clearing powers of 2 and 3 is harmless
for a whole conductor prime to 6. Clearing a coefficient with other
prime factors is a different operation; its gcd and inverse integer
conditions have to be proved.

## An unbounded coefficient test

Let \(p_1<\cdots<p_s\) be distinct primes at least 5 and put
\(H=p_s+2\). Use the final letters

\[
 H-p_1,\ldots,H-p_s,H,
\]

all at least 2, with unique maximum \(H\). Write

\[
 B=(H-1)+\sum_{i=1}^s(H-p_i-1),\quad
 \beta=\log_2 3-1,\quad K=\lfloor B/\beta\rfloor,\quad A=K+B.
\]

Prepend \(K-s-1\) letters 1. This number is nonnegative: already
\(B\ge H-1+s>s+1\), and \(0<\beta<1\).
The word is primitive because its largest letter is unique. Since
\(\beta\) is irrational,

\[
 0<A-K\log_2 3=B-\beta K<\beta<1,
 \qquad K<A<2K
\]

for all sufficiently large \(s\). Its proper-prefix height is at
most zero: it decreases along the initial 1-run, then increases
along the final letters, and just before the last letter it is
less than \(\beta-H+\log_2 3<0\).

The word has exactly \(s+1\) circuits. They are distinct: the first
has a nonempty long 1-run, and the others have first parameter 1
and distinct second parameters. Thus its minimum exceptional count
is \(s\), unbounded with \(s\).

The \(j=1\) difference assigns depth \(p_i\) to the letter
\(H-p_i\), hence assigns the coefficient \(2^{p_i}-1\) there.
These numbers are pairwise coprime: the elementary Euclidean identity

\[
 \gcd(2^a-1,2^b-1)=2^{\gcd(a,b)}-1
\]

follows by reducing the larger exponent modulo the smaller one.
Each \(p_i\) is odd, so \(3\nmid2^{p_i}-1\), and these coefficients
are odd and greater than 1. They therefore have \(s\) distinct
prime-to-six parts. Compression (1) multiplies them only by powers
of 3 and preserves these parts.

This proves that the first induced representation has no uniform
bound on the number of these coefficient classes over this
positive-corridor word family. It also prevents direct cancellation
between two different displayed classes by smooth rescaling alone.
It does **not** prevent later additive identities, signed combinations,
or a restriction imposed by actual integer solutionhood. No member
of this family is asserted to be an integral survivor.

## Post-mortem

Deleting zero arrows is a valid way to restore positive coefficients
at every retained arrow. It does not restore the original one-step
alphabet, and it does not turn the new carries into smooth units.
The attempted repair therefore replaces the support problem with an
uncontrolled coefficient problem. Allowing arbitrary rational ratios
to force cancellations introduces precisely the extra divisors that
the whole-conductor transfer must track.

The next useful question is whether a specific additive or signed
identity on these variable-slope labels controls both the coefficient
parts and the conductor recovery conditions on the **remaining
integral domain**. None is constructed here. The examples are
failure tests for the stated smooth-alignment repair, not grounds
to conclude that every carry-merging method is impossible.
