---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/quotient_capacity
title: Denominator order and the capacity of legal block states
desc: |
  Legal block orderings satisfy an original-denominator bound from
  their boundary values and 2-adic itineraries. Equal cells permit
  an order selector; varying contracting cells permit a subgroup
  selector, including coprime completed cells. A finite state
  reduction closes specified alphabets; general extraction is open.
tags: []
sources: []
created: 2026-10-20T21:31:19Z
updated: 2026-10-20T21:31:19Z
---

# Denominator order and the capacity of legal block states

**Standing.** Elementary author-recorded argument by Plasma AI.
The hypotheses concern actual positive exponent words. Arbitrary
positive coefficient arrays do not have the deterministic itinerary
used below. This provides a different selector when equal-period
channels cancel in the [overlap construction](overlap_selector.md).
No published valuation theorem or cycle-length floor is used.

## The exact boundary values

Let \(B_0,\ldots,B_{d-1}\) be legal positive words, all of length
\(k\) and sum \(a\). Set

\[
 X=2^a,\quad Y=3^k,\quad F=X-Y,\quad C_i=\rho(B_i),\qquad
 w=B_0\cdots B_{d-1},
\]

\[
 D=|X^d-Y^d|,\quad g=\gcd(D,\rho(w)),\quad q=D/g.
\]

Let \(r\mid d\) be the least cyclic period of the actual block
sequence. Take the rational cyclic orbit supplied by \(w\), and
write its values at block boundaries as \(x_i\). Then

\[
                   Xx_{i+1}=Yx_i+C_i.                       \tag{1}
\]

Every \(x_i\) has reduced denominator \(q\), prime to 6, and
odd reduced numerator. This follows either from the rotated
word numerators or from the one-step relation
\(2^{e_j}\rho_{\mathrm{rot}}=3\rho+\Delta\), since both
2 and 3 are units modulo the original conductor.
The exact denominator is the same one recovered by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|whole-conductor
algebra]]; no torsion component has been dropped.

There are exactly \(r\) distinct boundary values. Indeed,
\(3x+1=2^{e}x'\) with \(x'\) odd in \(\mathbb Q_2\) recovers
the exponent as \(v_2(3x+1)=e\). Two equal boundary values have
identical future exponent sequences, and hence identical future
blocks. An earlier equality would contradict the least period \(r\).
This is the step that uses the legal word itinerary.

Put

\[
 L=\min_i(C_i/F),\quad U=\max_i(C_i/F),\qquad
 W=U-L=\frac{\max C_i-\min C_i}{|F|},
\]

and let \(b\) be the number of distinct blocks used. The geometric
formula for each rotated numerator expresses \(x_i\) as a convex
combination of the numbers \(C_j/F\). Thus all \(r\) distinct
values lie in \([L,U]\). This statement includes \(F<0\).

## Packing one residue class

Write \(x_i=t_i/q\), with \(t_i\) odd integers. Reducing (1)
modulo \(q\) gives

\[
                    t_{i+1}\equiv YX^{-1}t_i\pmod q.
\]

Consequently the fractional parts of the \(x_i\) occupy exactly

\[
 h=\operatorname{ord}_{q}(X/Y)
\]

classes, with \(h\mid r\); set \(h=1\) when \(q=1\).
Each class occurs \(r/h\) times.

Within one class, distinct boundary values differ by nonzero
even integers. They therefore occupy at most
\(\lfloor W/2\rfloor+1\) positions. If two such values also
have the same next block, subtracting (1) shows that their
difference is a multiple of \(2X\): their output difference is
an even integer, and \(X,Y\) are coprime. Thus each of the
\(b\) next-block choices permits at most
\(\lfloor W/(2X)\rfloor+1\) positions. Define

\[
 M=\min\left\{\lfloor W/2\rfloor+1,\
              b\bigl(\lfloor W/(2X)\rfloor+1\bigr)\right\}.
\]

Both counts give the exact necessary inequality

\[
                    \boxed{r\le hM}.                         \tag{2}
\]

The order is used to bound the original rational denominator.
Since \(h\le q\), including \(q=1\), the conversion to the
whole original gcd is

\[
                    \boxed{g\le D\,M/r}.                     \tag{3}
\]

In particular \(r>M\) excludes integrality. Neither a common
channel period nor a narrow coefficient range is required.

## Selecting an original prime power

Choose any positive divisor \(j\mid d\) such that \(r>jM\),
and put \(D_j=|X^j-Y^j|\). Equation (2) implies \(h>j\),
so \(q\nmid D_j\). Since \(q=D/g\), some prime \(p\mid D\)
satisfies, with \(e=v_p(D)\) and \(a_p=v_p(D_j)\),

\[
          v_p(\rho(w))<e-a_p,\qquad e>a_p.                    \tag{4}
\]

Thus \(p^{e-a_p}\) is an omitted prime power of the original
conductor. This confines the search to specified conductor
valuation increases. Exact numerator evaluation at a candidate
prime gives its valuation and its smallest omitted power.
All remaining components are covered by (3).

This is a word-sensitive existence theorem and a testable local
rule. It does not assert that every candidate prime in (4) works.

For an explicit same-cell control, take the legal four-block
alphabet obtained from

\[
 B=(6,2,2,1,1,1,1,1,1,1,1)
\]

by independently raising prefixes 1 and 2 by one, as in the
[overlap construction](overlap_selector.md). Here

\[
 (k,a)=(11,18),\quad X-Y=84997,\quad
 C=9454697,\quad \alpha=1259712,\quad\beta=1679616.
\]

Use 12 blocks, with the first seam raised only at position 0.
Raise the second seam only at position 1, or instead only at
position 3. Both channels have full period 12, so isolating one
against the other leaves no factor in the overlap selector.
Both actual block words have \(r=12\), \(b=3\), and

\[
 W=1679616/84997,\qquad M=3.
\]

Take \(j=3\). The first word has \(g=1\) and selects 5; the
second has \(g=5\), saturates 5, and selects 7. In both cases
the selected numerator valuation is zero and the conductor
valuation is one. The actual orders of \((2,3,X/Y)\) are
\((4,4,4)\) modulo 5 and \((3,6,6)\) modulo 7; neither prime
divides \(D_3\). The whole-gcd conclusion is \(g\le D/4\).
The full four-block coefficient range is greater than \(X+Y\),
so the earlier coefficient-width exclusions do not cover it.

## A finite state reduction, with a closed example

For integral boundary values, the preceding proof also gives a
finite exact test without a word-length cutoff. All states are
odd integers in \([L,U]\). A block with coefficient \(C\) can
start only at

\[
               x\equiv (X-C)Y^{-1}\pmod {2X},                \tag{5}
\]

because its output is odd. For each such integer, check the
actual exponent itinerary and retain the edge
\(x\longmapsto(Yx+C)/X\) only if its output is also in the
finite state set. Every integral block cycle must give a
directed cycle in this graph. Conversely a directed cycle of
checked legal edges supplies precisely the stated block word.
The interval and congruence prove the finite reduction.

For example, allow **all 35** positive blocks in cell \((5,8)\),
in an arbitrary ordering of arbitrary length. Here

\[
 X=256,\quad Y=243,\quad
 \min C=211,\quad\max C=1121,\qquad
 [L,U]=[211/13,1121/13].
\]

Enumerating the 35 positive compositions and (5) leaves just
one possible block entrance: \(x=73\), with \(C=437\) and
output 71. The value 71 is not an eligible entrance for any
block in the alphabet. Hence there is no directed cycle, and
every word over this entire alphabet is excluded. The
[evidence](evidence/_index.md) reruns all compositions, the
integer interval, congruence and actual itineraries. This is a
load-bearing finite calculation after an exact reduction.

For the four wide blocks above, (5) gives residues
485397, 349461, 252373 and 116437 modulo 524288, all outside
\([9454697/84997,12394025/84997]\). Thus the same finite
state test actually excludes every ordering of that alphabet.
The denominator bound (3) and prime-power rule (4) give
additional quantitative information on its rational words.

## Varying cells with a retained interval

There is also a variable-cell version. Let \(\mathcal B\) be
a finite set of legal positive blocks with possibly different
cells, but assume every block contracts the real affine map:

\[
 X_B=2^{a_B}>Y_B=3^{k_B},\qquad
 c_B=\rho(B)/(X_B-Y_B).
\]

Let the completed exponent word be primitive and consist of
\(r\) such blocks. Here \(r\) counts blocks; primitivity refers
to the full exponent word, not to the chosen block labels.
Put \(L=\min c_B\), \(U=\max c_B\), and \(W=U-L\).
The boundary values lie in \([L,U]\): at their maximum, the
contracting block equation bounds that maximum by \(U\), and
at their minimum it bounds the minimum by \(L\).

All \(r\) boundary values are distinct by the deterministic
itinerary of the primitive word. They still have the common
original denominator \(q=D/g\). Their fractional parts now
lie in a coset of the subgroup

\[
 \mathcal H_q
   =\langle Y_BX_B^{-1}:B\in\mathcal B\rangle
       \ \subseteq(\mathbb Z/q\mathbb Z)^\times,
\]

with the trivial group when \(q=1\). They need not fill that
coset or have equal multiplicities. The same spacing argument
for each residue class gives

\[
 M=\min\left\{\lfloor W/2\rfloor+1,\
       \sum_{B\in\mathcal B}\bigl(\lfloor W/(2X_B)\rfloor+1\bigr)\right\},
\]

\[
                 r\le|\mathcal H_q|M\le qM,\qquad
                 \boxed{g\le DM/r}.                           \tag{6}
\]

Thus \(r>M\) supplies the missing original prime power without
an equal-cell grouping, a literal-run hypothesis, or a nontrivial
\(\gcd(K,A)\).

For a localized selection, take \(C\mid D\). If
\(r>M|\mathcal H_C|\), then \(q\nmid C\), because reduction
would otherwise map \(\mathcal H_C\) onto \(\mathcal H_q\).
Some original prime therefore satisfies

\[
             v_p(\rho)<v_p(D)-v_p(C),                         \tag{7}
\]

selecting \(p^{v_p(D)-v_p(C)}\). One always available choice is

\[
                 C=\gcd\bigl(D,\{X_B-Y_B:B\in\mathcal B\}\bigr),
\]

for which \(\mathcal H_C\) is trivial. The bounds concern the
original \(g=D/q\); no group relation modulo \(q\) is being
substituted for a relation modulo \(g\).

As a coprime-cell control, take \(U=(1,2,2)\),
\(V=(1,1,1,1,4)\), and the arbitrary ordering
\(UVUUVUV\). It has \((K,A)=(27,44)\), \(r=7\), \(M=2\), and

\[
 D=9966588559429=601\cdot119617\cdot138637,\qquad
 \rho=70181871889495,\qquad g=1.
\]

Here \(C=1\). The selected prime 601 has conductor valuation
one and numerator valuation zero. The orders of
\((2,3,X_U/Y_U,X_V/Y_V)\) modulo 601 are
\((25,75,25,75)\). The whole-gcd estimate is \(g\le2D/7\).
The seven blocks are not two literal runs.

The finite state reduction extends in exactly the same way,
using each block's own modulus \(2X_B\). For example, allow
all six positive blocks in cell \((3,5)\) and all 35 in
\((5,8)\). The common interval is
\([19/5,1121/13]\). The complete eligible-edge list is

\[
 19\mapsto17,\quad33\mapsto29,\quad43\mapsto37,\quad
 55\mapsto47,\quad57\mapsto49,\quad61\mapsto53,\quad
 73\mapsto71,\quad83\mapsto71.
\]

No output is an eligible entrance. The exact finite computation
therefore excludes **every** word over these 41 blocks, in
arbitrary order and of arbitrary length. This conclusion uses
the proved finite state reduction, not a sampled word-length sieve.

## Where the method stops

The deterministic itinerary cannot be replaced by an abstract
positive coefficient condition. For \(X=4,Y=3\), take the
nine coefficients

\[
                      (7,7,7,7,7,7,7,15,1).
\]

They have period 9 and the integer cyclic boundary values
\((7,7,7,7,7,7,7,7,9)\). Here \(q=h=1\), \(W=14\), \(b=3\)
and \(M=6\), so (2) fails. These coefficients are not legal
blocks in cell \((1,2)\). Repeated states may choose different
next coefficients in the relaxed model; the word map permits
no such choice.

In the variable-cell version, primitivity of the exponent word
is essential. The labels \(U,V,U\), with \(U=(2)\), \(V=(2,2)\),
have no proper label period, but every boundary value is 1.
They do not satisfy the distinct-state count with \(r=3\).

Likewise, positive completed conductor does not make every
block contracting. For blocks \((1)\) and \((2)\), the
individual fixed points are \(-1\) and 1, but the primitive
positive word \((1,2,2)\) has boundary values
\(23/5,37/5,29/5\), outside that interval. Thus the interval
argument cannot simply include expanding blocks.

The remaining extraction requirement is a grouping whose
number of distinct boundaries exceeds its proved legal-state
capacity, or a finite legal state graph whose cyclic core can
be excluded. Coprime cells are now allowed, but arbitrary
words need not decompose into a controlled contracting
alphabet. The one-block grouping has \(r=M=1\) and gives no
saving. Allowing large prototype blocks can also make the
interval capacity too large. Expanding pieces require an
additional interval or return-map estimate. The
[two long literal runs](long_two_runs.md) supply a different
operation that permits expanding prototypes, under its own
literal-repetition hypothesis.

There is an exact cell-level reason not to seek a contracting
partition alone. Put \(\alpha=\log_2 3\). If
\(A-\alpha K>0\) is smaller than every positive excess
\(a-\alpha k\) with \(1\le k<K\), then \((K,A)\) cannot be
the sum of two positive-conductor cells. Their positive
excesses would sum to \(A-\alpha K\), so each would be smaller,
contradicting the hypothesis. Any partition into two or more
contracting blocks is therefore impossible in such a cell,
independently of its word. In particular, at \((K,A)=(17,27)\)
the exact finite inequalities

\[
 \left\lceil k\log_2 3\right\rceil+
 \left\lceil(17-k)\log_2 3\right\rceil>27
 \qquad(1\le k<17)
\]

exclude every two-part contracting partition. The evidence
checks these by integer bit lengths of powers of 3. The
retained unequal-block controls in this cell accordingly use
one contracting and one expanding prototype. This is a
structural obstruction to that partition strategy, not an
integral survivor or an exclusion of all words in the cell.
