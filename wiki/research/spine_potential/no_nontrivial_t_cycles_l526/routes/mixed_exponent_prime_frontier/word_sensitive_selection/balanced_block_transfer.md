---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/balanced_block_transfer
title: A fixed commutator for balanced block orderings
desc: |
  Two adjacent mechanical intercepts leave a fixed commutator
  divisible by the original whole gcd. Unimodular prototype cells
  give an exact gcd formula. This treats mixed contracting and
  expanding blocks in balanced order, with a qualified uniform
  family and an explicit finite remainder.
tags: []
sources: []
created: 2026-10-20T22:51:34Z
updated: 2026-10-20T22:51:34Z
---

# A fixed commutator for balanced block orderings

**Standing.** Author-recorded arguments by Plasma AI. The identities
and valuation rule below are elementary. The uniform mixed-cell
family consumes the qualified L328 width bound, with its inherited
source-proof qualification. It needs neither a p-adic logarithm
theorem nor a computational period floor. Balanced order is an
actual-word hypothesis; it is not extracted from every integral word.

## The common prefix and its exact mismatch

Let \(U,V\) be nonempty positive exponent words with cells
\((k,a)\), \((\ell,b)\), and let \(m,n\ge1\) be coprime.
Put \(L=m+n\). The binary mechanical ordering is

\[
 c_h=\left\lfloor\frac{(h+1)n}{L}\right\rfloor
      -\left\lfloor\frac{hn}{L}\right\rfloor,
 \qquad 0\le h<L,
\]

where 0 is replaced by \(U\) and 1 by \(V\). Let the resulting
literal exponent word be \(w\), with

\[
 K=mk+n\ell,\quad A=ma+nb,\quad
 \Delta=2^A-3^K,\quad D=|\Delta|,\quad g=\gcd(D,\rho(w)).
\]

Define the fixed commutator

\[
 C=(2^a-3^k)\rho(V)-(2^b-3^\ell)\rho(U).
\]

Then

\[
                         \boxed{g\mid C/2.}              \tag{1}
\]

Here \(C\) is even; it is the difference
\(\rho(UV)-\rho(VU)\) of two odd numerators. The divisor is
the original whole gcd, and neither prototype needs to contract.

For the proof, include an intercept \(r\in\{0,\ldots,L-1\}\)
in the two floors defining \(c_h\). Because \(\gcd(n,L)=1\),
every such intercept describes a cyclic rotation of the original
block ordering. The intercepts \(r=n-1\) and \(r=n\) agree
until their last two symbols, which are respectively 01 and 10.
Indeed, increasing the intercept by one changes the second floor
only when \(r+hn\equiv L-1\pmod L\); at \(r=n-1\) this
occurs at \(h=L-1\). The first floor changes at \(h=L-2\).

Thus two rotations of the **same original word** are \(RUV\)
and \(RVU\), with a common literal prefix \(R\), possibly empty.
If its exponent sum is \(B\), concatenation gives

\[
              \rho(RUV)-\rho(RVU)=2^B C.
\]

Since \(g\) divides both rotated numerators and is prime to 6,
it divides \(C/2\). For nonempty \(R\), this is exactly the
[repeated-factor integer](repeated_factor_selector.md), \(T=C/2\).
The empty-prefix case follows from the same displayed identity.
If the expanded word is primitive, the two distinct boundary states
cannot coincide, so \(C\ne0\). For a nonprimitive word the
divisibility still holds, but this nonvanishing inference need not.

## An exact gcd formula at unimodular cells

Let \(i,j\) be the starts of the two rotations just constructed.
If the intervening block segment from \(i\) to \(j\) contains
\(u\) copies of \(U\) and \(v\) copies of \(V\), set

\[
 s=uk+v\ell,\quad c=ua+vb,\quad F=2^c-3^s,\qquad
 \delta=a\ell-kb.
\]

The intercept increases by one, so
\(n(u+v)-Lv=1\). Consequently

\[
                  As-Kc=-\delta.                       \tag{2}
\]

The exact gap identity is

\[
 F\rho_i=2^{c+B}C+\Delta\rho(P),                        \tag{3}
\]

where \(P\) is the actual intervening exponent word. With the
original reduced denominator \(q=D/g\), it follows that

\[
             \boxed{\gcd(D,C)=g\gcd(q,F).}              \tag{4}
\]

To verify (4), reduce (3) modulo \(D\), cancel the power of 2,
and write \(\rho_i=gz\), where \(\gcd(z,q)=1\).
This accounts for every conductor component, including a prime
dividing the gap multiplier.

If \(\delta\ne0\), the two relations modulo
\(\gcd(D,F)\) and (2) give

\[
 \gcd(D,F)\mid
 \gcd(2^{|\delta|}-1,\,3^{|\delta|}-1).
\]

In particular, for \(|\delta|=1\), the multiplier is a unit
modulo the **whole** \(D\), and

\[
                  \boxed{g=\gcd(D,C).}                  \tag{5}
\]

For any prime \(p\mid D\), let \(e=v_p(D)\),
\(t=v_p(C)\), and \(f=v_p(F)\). If \(t<e\), (3) gives
\(v_p(\rho(w))=t-f\); the selected power is
\(p^{t-f+1}\). At unimodular cells \(f=0\), and (5) also
determines every truncated numerator valuation, even when
\(t\ge e\). No such unit inference is valid for proportional
prototype cells.

## Mixed cells and a closed finite remainder

Choose **any** positive prototypes in cells \((5,8)\) and
\((7,11)\). The first contracts and the second expands. Here
\(\delta=1\) and

\[
 C=13\rho(V)+139\rho(U)>0.
\]

The exact cell maxima are \(\rho(U)\le1121\) and
\(\rho(V)\le22009\), so \(C\le441936\). For every
coprime \(m,n\ge1\) whose completed conductor is positive,
the resulting balanced block word is not integral.

For the large range, the
[[theory/g1_tower/L328_rhin87_effective_measure/_index|qualified
L328 input]], through its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width
derivation]], yields

\[
 \Delta>2^{A-10}K^{-14}>2^{A-10}A^{-14}.
\]

At \(A=128\) the last expression equals \(2^{20}>441936\).
It increases for \(A\ge128\), since \(\log2>1/2\).
For \(A<128\), the complete positive-conductor domain consists
of 30 coprime pairs with \(8m+11n<128\). The exact evidence
checks all of them; the least conductor is 5077565 at \((2,1)\).
Thus \(D>C\ge g\) throughout. Every choice of the prototypes
is covered by the same envelope, not by sampling their orderings.
The completed cells are coprime because the prototype determinant
is one. No torsion factor of the completed cell is needed.

L328 remains at its recorded tier 1 and source qualifications.
The finite check does not verify Rhin's published proof or its
computational input. If that input is withheld, (1)--(5) and
the explicitly checked finite range remain; the unbounded
mixed-cell comparison is then conditional.

## Word-sensitive and nonunit controls

Take \((m,n)=(10,3)\), \(U=(1,1,1,1,4)\), and either

\[
 V=(1,1,1,1,1,1,5)\quad\hbox{or}\quad
 V=(1,1,1,1,1,4,2).
\]

Both completed cells are \((K,A)=(71,113)\). The common
literal prefix has length 59, starting at positions 27 and 5.
The two commutators are 56096 and 61920; the original gcds are
respectively 1 and 5. The first selects 5, while the second
saturates 5 and selects 19. The selected conductor valuations
are one and numerator valuations zero. The orders of
\((2,3,2^c/3^s,2^B/3^{59})\) are \((4,4,4,4)\)
modulo 5 and \((18,18,18,18)\) modulo 19.

For the proportional-cell control, retain \((m,n)=(10,3)\)
and \(U\), but take \(V=(1,1,1,2,3)\). Then
\((K,A)=(65,104)\), \(C=208\), and

\[
 (v_{13}(D),v_{13}(C),v_{13}(F),v_{13}(\rho))=(2,1,1,0).
\]

The original gcd is 1, whereas \(\gcd(D,C)=13\). Formula
(4), rather than the unimodular simplification, is required.
The selected divisor is 13. The corresponding four orders are
\((12,3,1,1)\) modulo 13 and \((156,39,13,13)\) modulo 169.
The [evidence](evidence/_index.md) retains the original words,
numerators, prime powers and all these exact quantities.

The original \((6,10)\) control is also a balanced ordering:
\(U=(1)\), \(V=(2,1,4)\), \((m,n)=(3,1)\). It gives
\(D=295\), \(\rho=745\), \(C=-130\), \(T=-65\),
retaining \(g=5\) while selecting 59. The attained twin
uses \(V=(2,1,1,4)\) instead: \(\Delta=-139\),
\(\rho=2363\), \(C=-278\), and \(T=-139\).
It attains \(g=D=|T|=139\), so the strict size test correctly
gives no exclusion. The whole-gcd identity is valid for both signs;
the strict mismatch is not automatic.

## Scope of the replacement

For the single-letter prototypes \((1)\) and \((2)\),
\(C=-2\), recovering the existing
[[theory/g0_cycles/L375_c1_kernel/_index|C1 coprimality law]],
at its recorded author standing. This is not a new exclusion of
the Christoffel class. Likewise, sorting a cycle confined to one
dyadic band recovers the ordering mechanism in
[[theory/g0_cycles/L368_locked_block_exclusion/_proof|L368]].
Those observations alone do not advance the unrestricted extractor.

The extension here allows arbitrary legal prototypes, including
mixed signs, and specifies the constant mismatch, exact full-gcd
transfer and necessary nonunit correction. A balanced ordering
can have arbitrarily many switches; it need not consist of two
literal runs. Compared with the
[two-run identity](unequal_block_powers.md), no common geometric
factor is left in (1).

It remains necessary to find such an ordering in the actual word,
or to control the full mismatch when it is absent. The
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation|three-band
rank argument]] has height-dependent coefficients; its normalized
mechanical word is not a balanced morphism of two fixed legal
blocks. Its failed circular-order assertion for general returns
cannot supply this missing hypothesis. A replacement using returns
must retain their actual permutation and complete affine carries.

There is a sharper diagnostic for a count-only replacement. For any
cyclic binary ordering with coprime counts, a segment with the same
unimodular count determinant can still be found. Choose
\(t\in\{1,\ldots,L-1\}\) with \(nt\equiv1\pmod L\).
The counts of 1 in successive length-\(t\) windows differ by at
most one, and their average is \(nt/L\), so some window has
\(v=(nt-1)/L\). This proves (2) for an actual segment. It
does **not** give the common prefix or constant commutator (1).

For example, the primitive word
\((2,2,2,1,2,1,2,1)\) has

\[
 (K,A)=(8,13),\quad D=1631=7\cdot233,\quad
 \rho=29407,\quad g=7.
\]

The single-letter prototypes have \(C=-2\), so (5) would
incorrectly give \(g=1\) without balanced order. The actual
gap from positions 1 to 6 has cell \((5,8)\), multiplier 13
prime to \(D\), and determinant one. Its common one-letter
factor instead gives \(T=-301=-7\cdot43\). The unit multiplier
therefore leaves the actual factor 7 in the mismatch. The
balanced word with the same counts has \(g=1\).

Post-mortem: extracting a unimodular return cell repairs a local
unit hypothesis, but it does not compress the numerator. It
cannot replace the matching-intercept argument. The control is
a positive rational word, not an integral survivor; it refutes
the proposed word-level implication, not an integrality-dependent
repair. Further work must bound the actual carry-weighted
mismatch, rather than use the existence of a unit gap as a
surrogate for that bound.
