---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/mixed_return_capacity
title: Mixed expansion, repeated factors, and the extraction gap
desc: |
  First contracting returns can collapse to a single whole-word
  block. An exact expansion envelope instead combines with repeated
  factors to bound the original gcd. Polynomial expansion and low
  factor complexity give a qualified exclusion; neither primitivity
  nor growth control alone supplies that complexity condition.
tags: []
sources: []
created: 2026-10-20T22:51:34Z
updated: 2026-10-20T22:51:34Z
---

# Mixed expansion, repeated factors, and the extraction gap

**Standing.** Author-recorded work by Plasma AI. The elementary
return diagnostics and expansion identities retain the original
denominator. The logarithmic-length consequence uses qualified
L328 width; its all-cycle consequence additionally uses the
published period floor with the qualifications stated on the
[repeated-factor selector](repeated_factor_selector.md).
The unrestricted integral complement remains unresolved.

## Why first contracting returns do not supply a uniform partition

For a positive-conductor word, let \(\tau(i)\) be the first
\(1\le\ell\le K\) for which the actual cyclic factor at
\(i\) has \(2^{a(i,\ell)}>3^\ell\). The completed word
ensures existence. The map \(i\mapsto i+\tau(i)\pmod K\)
has directed cycles; their edges are literal contracting blocks.
Their boundary states still have denominator
\(q=D/\gcd(D,\rho_0)\). When the original exponent word is
primitive, distinct boundary positions carry distinct states,
and the [contracting capacity proof](quotient_capacity.md) applies
with that original denominator. Otherwise one must count distinct
states, not merely positions. This construction does not assert
that a useful proper cycle exists.

The two retained \((17,27)\) words \(UUV\), with
\(U=(1,1,1,1,4)\) and the two \(V\) choices on the selector
page, both have just the return cycle \(\{10\}\). The return
block is the entire rotated word. Its boundary values are,
respectively,

\[
 \frac{337213763}{5077565},\qquad
 \frac{72733543}{1015513}.
\]

Each interval is a singleton and each capacity is \(r=M=1\).
Neither gives a deficit. The existing cell-level argument also
rules out every proper partition into contracting blocks at
\((17,27)\). Following more first-return edges does not change
this obstruction.

For comparison, the primitive switching word \(VUVUVU^7\), with
\(U=(1,2,1,2,2)\), \(V=(1,2,1,2,1,2,2)\), lies at
\((66,105)\). Its return cycle is
\((0,41,46,51,56,61)\), with block lengths \((41,5,5,5,5,5)\).
The fixed-point interval has width

\[
 W=\frac{4605988581243629080704}{5466393013228118777},
 \qquad r=6,\quad M=3.
\]

This case supplies \(g\le D/2\), while keeping its actual
\(g=7\). The two outcomes decide the next step: retain the
return construction when it works, but do not use it as an
all-word extractor. The replacement below retains the transient
mixed-sign pieces through their exact affine expansion.

## An interval bound that allows expanding pieces

Let \(w\) be any positive exponent word with \(\Delta>0\).
Define its maximum linear expansion by

\[
 \Lambda(w)=\max\left\{1,
       \frac{3^\ell}{2^{a(i,\ell)}}:
       0\le i<K,\ 1\le\ell\le K\right\},
 \qquad B=\frac{2^A}{\Delta}.
\]

This depends on the actual cyclic subwords. It includes expanding
and contracting pieces, and requires no contracting partition.
For every original rational state,

\[
                 0<x_i\le\frac{K B\Lambda(w)}3.          \tag{1}
\]

Indeed, if \(E_{i,j}\) is the prefix sum of length \(j\)
in the rotation at \(i\), then

\[
 x_i=\frac B3\sum_{j=0}^{K-1}
                 \frac{3^{K-j}}{2^{A-E_{i,j}}}.
\]

Each summand is the expansion of the complementary nonempty
cyclic factor, so is at most \(\Lambda(w)\). A certified upper
envelope \(\Gamma\ge\Lambda(w)\) can replace it everywhere.
One exact envelope is obtained from
\(h_j=3^j/2^{E_j}\), \(0\le j\le K\):

\[
              \Gamma=\frac{\max_j h_j}{\min_j h_j}.       \tag{2}
\]

A factor that does not cross the chosen cut has ratio
\(h_v/h_u\); a factor that crosses it has ratio
\(h_Kh_v/h_u\), and \(h_K<1\). This proves (2).
It is an envelope, not necessarily the exact maximum.

Suppose the word is primitive and has two equal cyclic factors
of length \(n\). The selector's nonzero integer satisfies

\[
 \frac g\Delta\le\frac{|T|}\Delta
   =\frac{|x_{i+n}-x_{j+n}|}{2\,3^n}
   <\frac{KB\Lambda(w)}{2\,3^{n+1}}.
\]

On the qualified width input \(B<1024K^{14}\), therefore,

\[
       \boxed{\frac g\Delta
              <\frac{512K^{15}\Lambda(w)}{3^{n+1}}.}     \tag{3}
\]

Whenever the right side is at most one, an original prime power
is omitted. The local valuation formula on the selector page
identifies its numerator valuation without losing a nonunit
multiplier. Every other component remains bounded by (3) and
the exact divisor \(g\mid T\).

## A logarithmic factor-complexity consequence

Write \(p_w(n)\) for the number of distinct cyclic factors of
length \(n\), counting the \(K\) possible starting positions.
Assume \(\Lambda(w)\le K\), set

\[
       h=\lceil\log_2K\rceil,\qquad n=11h+6,
\]

and suppose \(n<K\). Since \(3^{11}>2^{17}\) and
\(3^7>512\),

\[
                      3^{n+1}>512K^{16}.                 \tag{4}
\]

Thus any repeated length-\(n\) factor excludes integrality on
L328. Equivalently, an integral survivor with this expansion
bound must satisfy \(p_w(n)=K\). This is a necessary complexity
condition, not a claim that every word has a repeated factor.

In particular, \(p_w(n)\le4n\) gives a uniform qualified
exclusion for \(K\ge512\). Here \(4n<K\): at \(K=512\)
the two sides are 420 and 512; for \(h\ge10\),
\(2^{h-1}>44h+24\), starting with \(512>464\) and
continuing by induction. The qualified all-cycle period floor
closes the smaller actual-cycle range. Removing that floor leaves
the explicit small range unresolved by this argument.

The exponent 15 in (3) comes from the stated width estimate and
the \(K\) summands. It is not an assertion about the printed
two-logarithm p-adic bounds. Bugeaud--Laurent and Chim are not
premises of this construction.

There are same-cell controls beyond the two-fifths repetition
criterion. For \((K,A)=(1004,1592)\), let
\(r_i=113i\pmod {1004}\), and put \(e_i=2\) on either of
the following unions of integer residue intervals, and 1 elsewhere:

\[
 [0,109)\cup[354,833),\qquad
 [0,110)\cup[355,833).
\]

Both actual words are primitive. Take \(n=116\). The first
has \(\Gamma<35\), \(p_w(n)=427\), longest repeated factor
length 370, and \(g=1\). Positions 555 and 786 select 5; the
orders of \((2,3,2^c/3^s,2^b/3^n)\) modulo 5 are
\((4,4,4,2)\). The second has \(\Gamma<23\),
\(p_w(n)=370\), longest repeated factor length 348, and
\(g=5\). Positions 346 and 577 select 13, with orders
\((12,3,2,12)\). It saturates 5. Both selected numerator
valuations are zero and conductor valuations one. The elementary
cell-wide envelope on the selector page is larger than \(D\)
for these 116-letter factors; the expansion information supplies
the strict comparison. The exact evidence retains the defining
intervals, positions, valuations, and order checks.

## Growth control does not force the repetition

A proposed shortcut would infer \(p_w(n)<K\) from primitivity,
positive conductor and \(\Lambda(w)\le K\). It is false on
the broader rational-word domain, even with uniformly bounded
expansion.

Take a cyclic binary de Bruijn word of order \(m\), so every
binary factor of length \(m\) occurs exactly once. Such a word
exists: the directed graph on binary words of length \(m-1\),
with one edge for each length-\(m\) word, is strongly connected
and has equal indegree and outdegree at every vertex. Following
and splicing closed trails gives an Euler tour. Its successive
edge labels give the required word of length \(2^m\).

Replace its two symbols by

\[
             U=(1,1,1,1,4),\qquad V=(1,1,1,2,3).
\]

The resulting exponent word has
\(K=5\cdot2^m\), \(A=8\cdot2^m\), and positive conductor.
Its letters greater than 2 occur exactly at block ends, so a
period must preserve that phase; binary factor uniqueness then
proves primitivity. Every complete block contracts, with ratio
\(243/256\). Any cyclic factor consists of complete blocks
and at most two proper end pieces, each of length at most four.
Consequently

\[
                \Lambda(w)\le(3/2)^8=6561/256<26.        \tag{5}
\]

Two equal exponent factors of length at least \(5(m+1)\)
have the same block phase and contain \(m\) common complete
blocks. The de Bruijn property forces their starting positions
to coincide. Therefore \(p_w(n)=K\) throughout that length
range below \(K\). For \(m\ge5\), the logarithmic choice is
\(n=11m+39\), and it lies in this range. The inference fails
for an unbounded family, not merely for a finite sample.

These are rational controls, not integral survivors. In fact the
earlier legal-state capacity method excludes every nonconstant
ordering of these two contracting blocks: their fixed points
are \(211/13\) and \(227/13\), giving capacity one.
Thus the failure does not invalidate (3), or show that the
original integral complement contains a high-complexity word.
It shows that an extraction theorem must use more than the
relaxed word and growth hypotheses.

The useful choice is to retain both mechanisms: capacity for a
controlled contracting alphabet, and the repeated-factor divisor
for words with useful coincidences, including mixed-sign returns
that collapse to the whole word. What remains missing is an
operation on unrestricted original integral words that supplies
one of these hypotheses, or a different small nonzero mismatch.
More short-factor counting alone cannot fill that gap. The
[exact evidence](evidence/_index.md) checks the named controls
and the finite implementations of these formulas; the infinite
de Bruijn obstruction is proved above.
