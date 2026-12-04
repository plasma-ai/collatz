---
name: research/g0_cycles/integer_root_arithmetic/roots_and_repeats
desc: "Exact integer-root identities and repeated-factor separation, with a far rational witness and an unbounded family showing the scope of their relaxations. A last section reports tests for a cycle word, on four phases and on small prime powers, that saturated words with denominator above one pass."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-04T06:52:07Z
---

# research/g0_cycles/integer_root_arithmetic/roots_and_repeats

All deductions on this page have author standing, except in the last
section, which holds reports with their own standing. They supply necessary
conditions and exact counterexamples to specified relaxations, not a uniform
cycle exclusion. The [whole sketch](_index.md) states the remaining gap.

## Polynomial closure and mixed differences

For one least positive integer cycle \(C\), write \(N=|C|\), let \(K\)
be its odd count, and set

\[
 E(X)=\prod_{e\in C,\ e\text{ even}}(X-e),\qquad
 O(X)=\prod_{o\in C,\ o\text{ odd}}(X-o).
\]

Permutation of the roots under the actual branches gives

\[
 2^N E(X)O(X)=E(2X)3^K O((2X-1)/3).                \tag{1}
\]

Conversely, simple disjoint literal positive integer roots of the indicated
parities satisfying (1) form a finite invariant set, hence a union of cycles.
An individual component must be selected before claiming a least cycle or
primitive word. The scalar identities derived from (1) do not have this
converse.

Put

\[
 R=\prod_{e,o}(e-o),\qquad B=\prod_{e,o}(e-3o-1).
\]

A Vandermonde product ordered first on even, then on odd roots transforms
each even pair by \(1/2\), each odd pair by \(3/2\), and each mixed pair
into \((e-3o-1)/2\). The cycle permutation has sign \((-1)^{N-1}\), so

\[
 3^{K(K-1)/2}B=(-1)^{N-1}2^{N(N-1)/2}R.             \tag{2}
\]

For a union of \(s\) cycles the sign is instead \((-1)^{N-s}\).
On integer roots \(R\) is a nonzero odd integer. Thus

\[
 v_2(B)=N(N-1)/2,\qquad v_3(R)\ge K(K-1)/2,
 \qquad v_p(B)=v_p(R)\quad(p\ge5).
\]

Let \(u=\min C\). It is odd, since an even minimum has a smaller
successor. Its predecessor is \(2u\): an odd predecessor would be
\((2u-1)/3<u\). Therefore one mixed difference is \(u\), and the
integer \(u\) divides the integer \(R\). No state is divisible by
3: such a state can only have even predecessors, forcing the entire cycle
to be even, which is impossible. In particular

\[
 |R|=1\quad\Longleftrightarrow\quad u=1
       \quad\Longleftrightarrow\quad C=\{1,2\}.     \tag{3}
\]

This is a valid use of integer roots. It does not bound \(|R|\) above
or construct a decreasing prime-factor process. Proving the unit condition
in (3) would still settle the target.

Two useful anchors, for the map with odd branch \((3x+c)/2\), are

\[
 \prod_o(3o+c)=2^N\prod_o o,\qquad
 2^N\prod_e(e+c)=3^K\prod_e(e+2c).                 \tag{4}
\]

They follow from the root identity at 0 and at \(-c\), cancelling
nonzero factors when those points are not roots. The actual controls below
satisfy that hypothesis. Also
\(\gcd(e-o,e-3o-1)=\gcd(e-o,2o+1)\) on integer roots.
No combination of these relations yielding a global descent is supplied.

## The precise local relaxation that fails

The positive rational cycles
\((19,31,49,76,38)/5\) and \((23,37,58,29,46)/5\) have respectively

\[
 R=-20264013/3125,\qquad R=15001497/3125.
\]

At \(p=19\), respectively \(p=23\), they are \(p\)-integral and
2-adically integral, satisfy the branch equations and their congruences,
and have a minimum divisible by \(p\) in \(\mathbb Z_{(p)}\).
Those hypotheses alone cannot exclude the displayed prime divisor of a
minimum. Global integrality at the conductor prime 5 is missing. This
counterexample does not refute an argument retaining global integer roots
or a new relation between different primes.

## Exact repeated-factor separation

Suppose two distinct phases agree for \(L\) forward letters containing
\(a\) ones. Subtracting their affine recurrences gives

\[
 D_L=3^aD_0/2^L.
\]

On integer states, \(D_0/2^L\) is a nonzero integer, since
\(2^L\mid3^aD_0\) and 2 is coprime to 3. Thus

\[
 |D_0|\ge2^L,\qquad |D_L|\ge3^a,
 \qquad x_{\max}\ge1+3^a.                         \tag{5}
\]

The normalized identity
\( |D_L|/3^a=|D_0|/2^L \) shows that the two real inequalities
retain the same pair-spacing information. They are not independent
constraints. For common odd denominator \(D\), the corresponding lattice
is \(D^{-1}\mathbb Z\), so the lower bound becomes \(1/D\).
This is the exact place literal integer roots matter.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 records the separation as a claim, for a cycle of least period and its common denominator]].

If the same two phases also agree backwards through letters containing
\(b\) ones, then \(3^b\mid D_0\). Together with the forward
divisibility this gives \(|D_0|\ge2^L3^b\) for integer states.

The exact primitive word

```text
1101110011000111100010101111101111111010111001111100001110101101001101110
```

has \((N,K)=(73,46)\), positive conductor
\(d=581794846086789331463\), and starting point
\(231059512426128012955133/d\) in lowest terms. All 73 states are
distinct, positive and nonintegral. For all 2628 distinct pairs it satisfies
even the stronger combined inequality, with exact minimum

\[
 \min_{i<j}\frac{|x_i-x_j|}{2^{L_{ij}}3^{b_{ij}}}
   =\frac{667536653470799287211}{581794846086789331463}>1.
\]

Its longest forward agreement has length 9 and at most 6 ones. The
[evidence](evidence/_index.md) retains the word and reconstructs every pair;
no external artifact is needed. This refutes sufficiency of the stated
real-spacing relaxation on positive primitive words. A single witness does
not refute an unspecified eventual threshold or a global lattice argument.

## An unbounded light-repeat rational family

Take a binary de Bruijn cycle of order \(r\), of length \(2^r\),
and substitute \(0\mapsto10\), \(1\mapsto110\). Such cycles exist
as Euler circuits of the binary overlap graph on words of length \(r-1\).
Each symbol occurs \(t=2^{r-1}\) times, so the substituted word has
\(N=5t\), \(K=3t\), and \(d=32^t-27^t>0\).

Zeros synchronize the code boundaries. A rotational period of the coded
word would induce a nontrivial rotational period of the original de Bruijn
cycle, contradicting uniqueness of its length-\(r\) factors. Thus the
coded word is primitive. For two distinct agreeing phases, after the first
common zero at most \(r-1\) complete common codewords follow: \(r\)
would identify the original phase and hence the coded phase. Initial and
terminal partial codewords contribute at most four ones. Therefore every
agreement has at most \(2r+2\) ones.

For \(r\ge5\), \(2r+2<2^{r-1}=K/3\), while
\(K/3<K\ln(3/2)/\ln3\). Thus these words satisfy the
[repeated-factor necessary bound](calibration.md) at arbitrarily large
lengths. They are nonintegral without assuming the cycle conjecture:
an integer cycle of this slope with minimum \(u\ge7\) would obey

\[
 2^N=\prod_{o\text{ odd}}(3+1/o)\le(22/7)^K,
\]

contradicting \(N/K=5/3\), since \(32\cdot7^3>22^3\).
If \(u\le5\), the possible odd minima 1, 3 and 5 all reach \(1,2\),
inconsistent with this primitive length. This family is far from the
near-critical integer regime; it does not refute an integer-specific
repeat theorem restricted to that regime. Finite checks of orders 1 through
7 test the construction, not its unbounded proof.

## What a proof at saturation must use

This section holds reports: arguments written outside the corpus and
restated here in this page's notation, each with its standing. None is
derived by the corpus, and none excludes a cycle. They say which tests
for a cycle word are passed by words that are not cycle words.

Two readers have read them, both separate sessions of the same model
family as the writer, charged to break the arguments. The **second
reader** below is the later one. Its verdicts govern, and the three
statements are given as it left them: it repaired the statements of
parts (a) and (c), and judged that part (b) stands. An **earlier
reader** had read parts (a) and (b).

### Setting and the tests

A binary word \(w=w_0\cdots w_{N-1}\) has \(K\) ones, at the positions
\(j_0<\cdots<j_{K-1}\), and \(d=2^N-3^K>0\). Write \(\theta=\log_23\),
let \(\operatorname{rot}_iw\) be \(w\) rotated to begin at its letter
\(i\), and put

\[
 \rho(w)=\sum_{r<K}3^{K-1-r}2^{j_r},\qquad
 x_i=\frac{\rho(\operatorname{rot}_iw)}d,\qquad
 q=\frac d{\gcd(d,\rho(w))}.
\]

The \(x_i\) are the states of the rational cycle on which \(w\) names the
branch at each step: \(x_{i+1}=x_i/2\) at a letter 0 and
\(x_{i+1}=(3x_i+1)/2\) at a letter 1. They are positive, and they have
one denominator in lowest terms, \(q\), which is odd and prime to 3. The
integers \(X_i=qx_i\) are the scaled states.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 proves these facts for a word of least period \(N\)]].
A cycle in the positive integers is the case \(q=1\). This \(q\) is the
common odd denominator \(D\) of the separation section above, taken in
lowest terms. It is not a carry \(q_i\) of the [folder index](_index.md).
A pair \((N,K)\) is called a cell.

Three identities are used throughout.

- **Factors.** If the \(m\) letters before the phase \(i\) form the word
  \(u\), with \(b\) ones, then \(2^mx_i=3^bx_{i-m}+\rho(u)\), where
  \(\rho(u)\) is formed from the letters of \(u\) alone. At a letter 1
  also \(x_{i+1}+1=\tfrac32(x_i+1)\).
- **Rotation.** \(2\rho(\operatorname{rot}_1w)=3^{w_0}\rho(w)+w_0d\). So
  a divisor of \(d\) divides \(\rho\) at every cut or at none.
- **Product.** A step multiplies the state by \(\tfrac12\) at a letter 0
  and by \(\tfrac32(1+1/(3x_i))\) at a letter 1, so the product of
  \(1+1/(3x_i)\) over the letters 1 is \(2^N/3^K\).
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 has this product for cycles in the integers]].

The fourth tool is the height. Put \(\gamma=N-K\theta\) and
\(\varepsilon=2^\gamma-1\), so that \(d=3^K\varepsilon\), and let \(F(i)\)
be \(\theta\) times the number of ones among \(w_0,\dots,w_{i-1}\), minus
\(i\), extended by \(F(i+N)=F(i)-\gamma\). A one raises \(F\) by
\(\theta-1\) and a zero lowers it by 1. Dividing the definition of
\(\rho(\operatorname{rot}_sw)\) by \(d=3^K\varepsilon\) gives, at every
cut \(s\),

\[
 x_s=\frac{2^{F(s)}}{3\varepsilon}
     \sum_{s\le i<s+N,\ w_i=1}2^{-F(i)}.                    \tag{6}
\]

By the product identity, \(x_i\) lies between \(2^{F(i)}x_0\) and
\(2^{F(i)+\gamma}x_0\) for \(0\le i<N\).

The word is **primitive** when no rotation by \(0<s<N\) fixes it, and
**in the window** when \(0<\gamma<1/4\). Let \(\ell_{\rm rep}\) be the
greatest \(L\) for which two distinct phases agree on their next \(L\)
letters. The word is **saturated** when
\(\ell_{\rm rep}\le\log_2x_{\max}\).
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 states its claim with these three definitions]].
In the window \(2^N/3^K<2^{1/4}<4/3\), so each factor of the product is
below \(4/3\), and \(x_i>1\) at every letter 1.

[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 shows that the word of a cycle in the positive integers is saturated]].
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 records as open whether \(q\ge2\) on every primitive saturated word in the window]],
and says that a proof would exclude the cycles whose words lie in the
window. Such a proof has to use a property that the saturated words with
\(q>1\) do not share with cycle words.

In this section a **test** is a computation on a word whose success
proves \(q>1\). A word **passes** a test when the computation does not
succeed on it. A cycle word passes every test. If a word with \(q>1\)
passes a test, then passing that test is not a sufficient condition for
a cycle word. Four tests are in question.

1. **Two phases.** The test succeeds when two distinct phases agree for
   \(L\) forward letters and \(|x_i-x_j|<2^L\); this is (5) above and
   the claim L13519. The **combined pair test** also counts the \(b\)
   ones in the longest common past of the two phases, and succeeds when
   \(|x_i-x_j|<2^L3^b\) for some pair. A word that passes either form is
   saturated. Words with \(q>1\) that pass are on file. The word of 73
   letters above passes the combined pair test and has \(q=d\).
   [[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 builds, for every \(c>0\), a primitive saturated word in the window with \(q>1\) and \(\log_2q<cN\)]].
   [[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057, refuted, has a word of the cell \((485,306)\) on which no weighted pair of states has product norm below one]].

2. **Four phases.** A determinant of two differences of states, divided
   by its known powers of 2 and 3. Part (a) below.

3. **One place.** The test fixes one prime power \(P\) dividing \(d\),
   the same for every word of the cell, and succeeds when
   \(P\nmid\rho(w)\). Two related facts are on file in this folder. The
   section "The precise local relaxation that fails" above shows that
   conditions at one prime and at 2 do not exclude that prime as a
   divisor of the minimum. The
   [census of the cell \((27,17)\)](residue_tests.md) finds that
   \(d=5077565\) divides no \(\rho(w)\) there. Neither says which words
   a single prime power of \(d\) misses. The two readers report this
   for the same cell, where \(d=5\cdot71\cdot14303\). The second reader
   gives a saturated word for each of the three primes. The prime 5
   divides \(\rho\) on `011111011010110011010111001`, where
   \(q=1015513\). The prime 71 divides \(\rho\) on
   `011111101100111001010100111`, where \(q=71515\). The prime 14303
   divides \(\rho\) on `101101011110010101100111011`, where \(q=355\).
   So no single prime power of \(d\) is missing from \(\rho\) on every
   saturated word of the cell. The earlier reader counted the cell. Of
   the 312455 primitive necklaces, 271739 are saturated. The least
   prime power of \(d\) that does not divide \(\rho\) is 5 on 217629 of
   them, 71 on 53371 and 14303 on 739. Among the saturated necklaces
   that pass the combined pair test the three counts are 5860, 1502 and
   17, and the four-phase test succeeds on all 17. The corpus holds no
   program for these words and counts.

4. **Small prime powers.** The test succeeds when some prime power
   \(P\mid d\) below a stated bound has \(P\nmid\rho(w)\), with \(P\)
   chosen after the word. Part (b) below.

Part (c) reports words that pass tests 1 and 4 together, with a larger
bound in test 4, and that have polynomial height and few factors.

A fifth test was reported with these, on the two states at the ends of
a run of ones, together with a family of words that pass it. The
second reader of this section was given neither a definition of the
boxes of words that its statement speaks of nor a proof, and withheld
the statement.
[[research/g0_cycles/integer_root_arithmetic/run_boundary_test|Another page has that test and that family: a second reader who had the working text judged that the statement stands]].

### (a) Four phases

**The test.** Take two pairs of distinct phases, \((i,j)\) and
\((s,t)\), and integers \(m,L\ge0\), such that the two phases of each
pair agree on their next \(L\) letters, and the four words of \(m\)
letters that end just before \(i\), \(j\), \(s\) and \(t\) have the same
number \(b\) of ones. Call these four words the pasts
\(u_i,u_j,u_s,u_t\). The two pairs may share a phase, and their common
futures may differ. Put

\[
 \delta=\rho(u_i)-\rho(u_j),\quad
 \delta'=\rho(u_s)-\rho(u_t),\quad
 z=\frac{x_i-x_j}{2^L},\quad
 z'=\frac{x_s-x_t}{2^L},\qquad
 A=\frac{\delta z'-\delta'z}{3^b}.
\]

Then \(qA\) is an integer. So one choice with \(0<|A|<1\) proves
\(q>1\), and the test succeeds when such a choice exists.

*Argument.* Write \(y=X_i-X_j\), \(y'=X_s-X_t\),
\(h=X_{i-m}-X_{j-m}\) and \(h'=X_{s-m}-X_{t-m}\). The factor identity
for \(i\) and for \(j\), subtracted and multiplied by \(q\), gives
\(q\delta=2^my-3^bh\). Likewise \(q\delta'=2^my'-3^bh'\). Substituting,

\[
 A=\frac{yh'-y'h}{q^2\,2^L},\qquad
 qA=\frac{\delta y'-\delta'y}{2^L3^b}.                      \tag{7}
\]

The forward agreement gives \(2^L\mid y\) and \(2^L\mid y'\), by the
subtraction of the separation section applied to the integers \(X_i\).
Modulo \(3^b\), \(q\delta\equiv2^my\) and \(q\delta'\equiv2^my'\), so
\(q(\delta y'-\delta'y)\equiv0\), and \(q\) is prime to 3. Hence
\(2^L3^b\) divides \(\delta y'-\delta'y\).

**What is claimed.** The statement of part (a) is one of existence.
*There are primitive saturated words in the window, with coprime counts
and \(q>1\), on which every \(A\) is zero or has \(|A|\ge1\).* The words
are given below. The same does not hold on every such word. The second
reader gives the word `111110101111110010101101000`. It has
\((N,K,q)=(27,17,355)\), its longest repeat has 6 letters,
\(x_{\max}=471308/355\), and it passes the combined pair test. At
\((m,b,L)=(3,2,1)\) the pairs \((6,9)\) and \((10,23)\) give \(qA=-1\).
So the four-phase test succeeds on a saturated word with coprime
counts that the two-phase test passes.

**The choices that matter.** By (7), \(2^LA\) is the determinant of the
chords \(p_i-p_j\) and \(p_s-p_t\) of the points \(p_i=(x_i,x_{i-m})\)
in the plane. With a shared phase it is a determinant on three phases,
a lag minor of the kind treated, in the odd-step presentation, in
[[research/g0_cycles/cyclic_lag_minors/_index|the research folder on cyclic lag minors, which has finite height and divisibility certificates from selected minors and no uniform one]].
Replacing \(m\) by \(m+N\) changes nothing in (7), so \(0\le m<N\)
suffices. For a nonzero determinant, \(|A|\) is least at the greatest
admissible \(L\), the smaller of the two common-future lengths.
Exchanging the two phases of a pair changes the sign only. So the least
nonzero \(|A|\) of a word is found by a finite enumeration: for each
\(m<N\), group the phases by the number of ones in their pasts and run
over the pairs of pairs in each group.

**Words with one run of ones.** On \(1^K0^{N-K}\) every \(A\) is zero.
Fix \(m<N\) and \(b\). If the pasts are constant words, one affine map
sends \(x_{i-m}\) to \(x_i\) for every phase in question, and the points
\(p_i\) are collinear. If the pasts hold all the ones, or all the zeros,
then the complementary factor of \(N-m\) letters, which leads from \(i\)
back to \(i-m\), is constant, and again the points are collinear. In
every other case a past holds some and not all of each letter. On the
circle it then crosses exactly one of the two boundaries between the
ones and the zeros, and its counts fix its place. So at most two phases
are in question, and there is one chord at most. In each case every
determinant in (7) vanishes.

The word `11100` is of this kind. It has \((N,K)=(5,3)\), \(d=q=5\),
scaled states \((19,31,49,76,38)\), \(\ell_{\rm rep}=2\) and
\(2^2<76/5\). It is primitive, in the window
(\(3^{12}<2^{20}<2\cdot3^{12}\)) and saturated, and the four-phase test
does not succeed on it. The two-phase test does: by the displayed
states, the phases 0 and 1 agree for two letters and differ by
\(12/5<2^2\). The second reader counts three pairs of phases at which
the combined pair test succeeds on this word.

Two further arguments of the text are not restated here. One is the
converse: when the empty future \(L=0\) is allowed, a primitive word
with both letters on which every \(A\) vanishes has one run of ones.
The other lists the saturated words of the window with one run of
ones: they are those with \((N,K,q)\) equal to \((5,3,5)\),
\((8,5,13)\) and \((16,10,6487)\).

**Two words of eight letters.** Both have \((N,K)=(8,5)\), \(d=q=13\)
and \(3^{20}<2^{32}<2\cdot3^{20}\). They are primitive because 8 and 5
are coprime.

| Word | Scaled states \(X_0,\dots,X_7\) | \(\ell_{\rm rep}\) |
| --- | --- | --- |
| `00111101` | 908, 454, 227, 347, 527, 797, 1202, 601 | 3 |
| `00101111` | 1364, 682, 341, 518, 259, 395, 599, 905 | 3 |

Each greatest state exceeds \(2^3\), so both words are saturated. Both
pass the combined pair test. The enumeration gives the following least
nonzero values of \(13|A|\) at each \(m\). A dash means that every
\(A\) at that \(m\) is zero.

| Word | \(m=0\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `00111101` | - | - | 49 | 187 | 187 | 187 | 49 | - |
| `00101111` | - | - | 25 | 141 | 141 | 141 | 41 | - |

So the least nonzero \(|A|\) is \(49/13\) on the first word and
\(25/13\) on the second, where the pairs \((1,3)\) and \((4,5)\) attain
it at \((m,b,L)=(2,1,2)\). The test does not succeed on either word.

A stronger test credits every factor 2 and 3. For a nonzero rational
\(A\) let \(J(A)\) be \(|A|\) with all powers of 2 and 3 removed from
its numerator and denominator; this is the product of the real, 2-adic
and 3-adic absolute values, the norm of the folder on cyclic lag
minors. If \(q=1\) then \(A\) is a nonzero integer and \(J(A)\ge1\). The
least values of \(13J(A)\) at \(m=2,\dots,6\) are 23, 187, 187, 187, 23
on the first word and 25, 47, 47, 47, 25 on the second. So this test
does not succeed either.

**Words of 485 letters.** A circuit is a run of ones with the zeros
that follow it.
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's published theorem excludes cycles with at most 91 circuits]],
and
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 excludes cycles with 92 to 98 circuits conditionally on two published statements]].
The text gives three words with 92 or 93 runs of ones in the cell
\((485,306)\), which has coprime counts and lies in the window. The
earlier reader built two more, the fourth and fifth below. In the table
\(U\) is the least nonzero \(|A|\) over all choices, and the pairs are
those that attain it. The second reader recomputed the first three rows
over every \(m\) from 1 to 484 and every future length, and found them
as the text states them.

| Word | Runs of ones | \(\gcd(d,\rho)\) | \(\ell_{\rm rep}\) | \(\lfloor\log_2x_{\min}\rfloor\) | \(\lfloor\log_2x_{\max}\rfloor\) | \(U\) | \((m,b,L)\) and pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| first | 92 | 1 | 87 | 10 | 98 | exactly 1 | \((6,4,0)\); \((151,159)\), \((156,153)\) |
| second | 93 | 1 | 82 | 10 | 93 | between 10 and 11 | \((469,291,14)\); \((24,0)\), \((57,56)\) |
| third | 92 | 929 | 82 | 10 | 93 | between 10 and 11 | \((469,291,14)\); \((24,0)\), \((57,56)\) |
| fourth | 92 | 929 | 66 | 10 | 78 | 15.1001... | \((10,7,2)\); \((33,41)\), \((12,15)\) |
| fifth | 93 | 1 | 68 | 10 | 79 | 6.4677... | \((469,293,2)\); \((23,26)\), \((13,20)\) |

All five are saturated, have \(q>1\) and pass the combined pair test at
all 117370 pairs of phases, and the four-phase test does not succeed on
any of them. On the third and fourth the prime 929 of \(d\) divides
\(\rho\). The first and second words, cut at their first letter:

```text
11101111011111011111101111111011111111011111111101111111111011011011110110111101110101111011110111011110111111011111101101111011111011011101111011010110101111011111101011110111011111010111101110110111110110111011101110111011011110111011111101010111101011101011101110111010111011101101110111010101110111101111011101101110111011011101111101111110110110111101110111101101111110111110111011101111011010000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
11111101111111110011111111111101111111111111111000111111111111111111111011111111111111111111111111100110110101011101101011011101101111011111011110110110110110111011101101010101110111101011101110110101111011011011110101110111011101110110111101110111110101011110101010111011011101011101011011101110101011101110111101110110111011101101101111011111101101101101110111101101110111110110111011011010111011011100000000000000000000000000000000000000000000000000000000000000000000000000000000000
```

The third word is the second with the two letters exchanged at each of
the positions 118, 121, 139, 144, 147, 153 and 160, counted from zero.
The fourth and fifth words are the 485 binary digits, most significant
first, of these two hexadecimal integers:

```text
1e3fbfcfbf8ffbfeffcfe377ddefaef6b6ebd7b7bcc96baeeb79ef6ef9b8ddeeee67df75ef77b59bbb6f5ebb7b6fbdf3c7bdbefed80000000000000000
1efef3f7cff3fe3feffcef79fddadb6edcedaaefbbd9d9bbfaee4fb6fb76dd3eeeed9eede7a76faeeef7ef3bb7bfddb77db3bb6f600000000000000000
```

**A word on which every \(A\) lies on one lattice.** Take
\(w=0^51^30^51^{14}\). Then \((N,K)=(27,17)\), \(d=q=5077565\),
\(\ell_{\rm rep}=13\), and the greatest scaled state is 41955909472,
which exceeds \(2^{13}q\). The word is primitive, in the window
(\(3^{68}<2^{108}<2\cdot3^{68}\)) and saturated. Put

\[
 M=(2^5-1)(3^{11}-2^{11})=5428069,
\]

which is prime to \(6q\). *Every \(A\) of this word is an integer
multiple of \(M/q\), and the combinations of the \(A\) with integer
coefficients are exactly the multiples of \(M/q\).* So a nonzero
combination with integer coefficients has absolute value at least
\(M/q=5428069/5077565>1\), whatever the number of terms. The first
half is proved below. For the second half, both readers computed the
greatest common divisor of all the integers \(qA\) and found \(M\).

With coefficients in \(\mathbb Z[1/6]\) the combinations are the
numbers \((M/q)c\) with \(c\) in \(\mathbb Z[1/6]\). A nonzero one has
\(J\ge M/q\), and equality occurs. Its absolute value has no lower
bound. At \((m,b,L)=(2,1,0)\) the pairs \((1,6)\) and \((1,14)\) give
\(|A|=108M/q\), and \(1/216\) of it is \(M/(2q)\), which lies between 0
and 1 and is not a multiple of \(M/q\). So the statement is a lower
bound for combinations with integer coefficients and for \(J\), and
for nothing else. The combined pair test does succeed on this word:
both readers counted 60 pairs of phases with \(|x_i-x_j|<2^L3^b\).

*Argument.* The states have the denominator \(q\), prime to \(M\), so
congruences modulo \(M\) between them make sense. Write \(\alpha=3/2\).

*Step 1.* For a cut \(1^a0^c1^{a'}0^c\) the definition gives
\(\rho=3^{a+a'}+(2^c-1)2^a3^{a'}-2^{a+a'+c}\). Here \(c=5\) and
\(\{a,a'\}=\{3,14\}\). So the states \(V_3\) and \(V_{14}\) at the
starts of the two runs of ones satisfy

\[
 d(V_3-V_{14})=(2^5-1)(2^33^{14}-2^{14}3^3)=6^3M.
\]

Hence \(V_3\equiv V_{14}\); call this residue \(V\). The state at the
start of each run of zeros is \(2^5\) times the state five steps later,
so both are congruent to \(P=2^5V\). A run \(1^u\) leads from a state
congruent to \(V\) to one congruent to \(P\), so
\(P+1\equiv\alpha^u(V+1)\) for \(u=3\) and for \(u=14\).

*Step 2.* Fix \(m<N\) and \(b\). All chords of the points
\((x_{i-m},x_i)\), over the phases whose past has \(b\) ones, have
determinant congruent to 0. Let \(z=m-b\) be the number of zeros of a
past. Passing from the pasts to the complementary factors of \(N-m\)
letters exchanges the two coordinates and replaces \(z\) by \(10-z\).
So take \(z\le5\). A constant past gives one affine map and collinear
points. Two cases remain.

- \(0<z<5\). A past holds no whole run of zeros. If \(b\) is neither 3
  nor 14, it holds no whole run of ones either, so it is \(0^z1^b\) or
  \(1^b0^z\). The first gives the point \((2^zV,\alpha^b(V+1)-1)\) and
  the second the point \((\alpha^{-b}(P+1)-1,2^{-z}P)\). So there are at
  most two points modulo \(M\). If \(b\) is 3 or 14, every past is
  \(0^{z-t}1^b0^t\) with \(0\le t\le z\), and its point is
  \(2^{-t}(2^zV,P)\). For \(t=0\) and for \(t=z\) this uses
  \(P+1\equiv\alpha^b(V+1)\), also when the three ones are part of the
  longer run. These points are multiples of one vector.

- \(z=5\). A past is \(1^{b-u}0^51^u\), or it is \(0^{5-t}1^b0^t\) with
  \(0<t<5\) and \(b\) equal to 3 or 14. The first kind gives the point
  \(\alpha^u(\alpha^{-b}(P+1),V+1)-(1,1)\). If \(b\) is neither 3 nor
  14, only this kind occurs, and the points lie on one line. If \(b\)
  is 3 or 14, then \(\alpha^{-b}(P+1)\equiv V+1\), so these points lie
  on the diagonal. The second kind gives \(2^{-t}(2^5V,P)\), which is
  \(2^{-t}P\,(1,1)\), on the diagonal too.

Over a commutative ring, a set of at most two points, or a set on one
line \(B+tU\), has all its chord determinants zero.

*Step 3.* By (7), \(A\) is \(2^{-L}\) times such a determinant, and 2
is a unit modulo \(M\). So \(A\equiv0\). Since \(qA\) is an integer and
\(q\) is prime to \(M\), the integer \(qA\) is a multiple of \(M\).

*Step 4.* If \(C=(M/q)c\) with \(c\) nonzero in \(\mathbb Z[1/6]\), then
\(J(C)=(M/q)J(c)\ge M/q\), because \(M/q\) has no factor 2 or 3 and
\(J(c)\) is a positive integer. For equality take \((m,b,L)=(2,1,0)\)
and the two chords from one phase that follows `10` to the two phases
that follow `01`. Then \(\delta=\delta'=\rho(01)-\rho(10)=1\), and
\(A=(z'-z)/3=\pm(V_3-V_{14})/2=\pm108M/q\), with \(J(A)=M/q\).

**On the words of L13520 the test succeeds.** The words of
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520, which are saturated with \(q>1\)]],
are cut into \(G\) blocks of \(5S\) letters with \(k\) ones each. A
block has five packets of \(S\) letters. Each packet begins with a
label of \(\tau\) letters, and in the first packet of a block the
letters after the label are all ones. Let \(s_t\) be the phase just
after the first label of block \(t\). Take the pairs \((s_2,s_2+1)\)
and \((s_4,s_4+1)\). Each pair agrees on its next \(L=S-\tau-1\)
letters, all ones. In both pairs the three letters before the two
phases are `100` and `001`, so \(m=3\), \(b=1\) and
\(\delta=\delta'=\rho(100)-\rho(001)=-3\). At a letter 1,
\(x_s-x_{s+1}=-(x_s+1)/2\). So

\[
 A=\frac{x_{s_4}-x_{s_2}}{2^{S-\tau}},
\]

and \(A\ne0\) because the states of a primitive word are distinct. The
text then shows \(|x_{s_4}-x_{s_2}|<2^{S-\tau}\), in four steps, of
which the first is compressed here.

- Each block numerator \(f_t=\rho(\text{block }t)\) has
  \(0<f_t/3^k\le5S\cdot2^{5\tau+10}\). The sum for \(f_t/3^k\) has at
  most \(5S\) terms, and each is below \(2^{5\tau+10}\): without its
  labels a block is ones followed by zeros, and the letters of the
  labels, with the nine further letters that the family inserts, number
  at most \(5\tau+9\).
- The states \(y_t\) at the block starts satisfy
  \(y_{t+1}=\lambda y_t+f_t/2^{5S}\) with \(\lambda=3^k/2^{5S}<1\). On
  the periodic solution \((1-\lambda)y_t\) is a weighted mean of the
  numbers \(f_t/2^{5S}\), so \(|y_{t+1}-y_t|\) is at most their range,
  and two block starts differ by less than \(G\cdot5S\cdot2^{5\tau+10}\).
- A label is an affine map of slope below 1 with a positive constant
  below \(2^\tau\). So
  \(|x_{s_4}-x_{s_2}|<G\cdot5S\cdot2^{5\tau+10}+2^\tau\).
- This is below \(2^{S-\tau}\) when \(G\le2^{\tau/2}\), \(S\ge8\tau\),
  \(\tau\ge37\) and \(5S<2^{S/8}\), which hold for the word of clause
  (a) of L13520 and for every word of the family of its clause (b).

So \(0<|A|<1\) on all these words. The second reader composed four of
them letter by letter and found \(A\) negative with
\(2^e<|A|<2^{e+1}\), as follows. The first row is the word of clause
(a) of L13520. The other three are members of the family with 105
blocks.

| Blocks | \((5S,k)\) | Letters | \(L\) | \(e\) |
| --- | --- | --- | --- | --- |
| 420 | (16295, 10281) | 6843900 | 3217 | -3223 |
| 105 | (5755, 3631) | 604275 | 1113 | -1119 |
| 105 | (48400, 30537) | 5082000 | 9642 | -9648 |
| 105 | (75235, 47468) | 7899675 | 15009 | -15015 |

The first two rows are the sizes that the text gives.

**What part (a) does not give.** The words of this part are examples,
and nothing is said of other words. The lattice statement is about one
word, and that word does not pass the combined pair test.
The same text states, in a later passage, that the lattice statement
has no analogue on long words of polynomial height with large \(q\).
For every exponent \(E>0\) there is a bound \(B_E\) such that, on every
sufficiently long primitive saturated word of the window with
\(x_{\max}\le N^E\), the integers \(qA\) at \((m,b,L)=(2,1,0)\) have a
positive greatest common divisor at most \(B_E\). So when \(q>B_E\)
some combination of these \(A\) with integer coefficients lies in
\((0,1)\). That argument is not restated here. It gives no bound for
\(q\) on a word that passes the tests on single \(A\). The second
reader read the passage and reproduced two of its figures, the divisor
195410484 on the two-run word and the divisor 1 on the first three
words of 485 letters. It gives no separate verdict on it.

*Report, not derived here.* A second reader repaired the statement as
given here. The statement it was given made two assertions that it
judged false. The first was that every \(A\) is zero or at least 1 in
size on all primitive saturated words of the window with coprime
counts and \(q>1\); the word with \(q=355\) above refutes it. The
second was that every combination of the \(A\) of the two-run word
with coefficients in \(\mathbb Z[1/6]\) is a multiple of \(M/q\); the
number \(M/(2q)\) above refutes it. The repair is the statement of
existence and the lattice statement of this part. The second reader
judged the argument of the text correct at each step: the identity (7)
and the integrality of \(qA\); the vanishing on words with one run, its
converse, and the list of saturated words with one run, which it
checked up to \(K=1024\); the two tables of the words of eight
letters; the rows of the first three words of 485 letters; the four
steps of the lattice argument; and the bound on the words of L13520.

An earlier reader had judged the same argument correct with one line
unverified, the one that gives the exact sizes of \(A\) on the words
of L13520. It also had not reproduced the three values of \(U\) of the
first three words of 485 letters, because it was not given their
letters. The second reader settles both points: it recomputed those
sizes and those three rows. The fourth and fifth words of 485 letters
are the earlier reader's, and only that reader computed their rows.
Neither reader takes part (a) to give a condition that excludes a
cycle. The corpus holds no program for any figure of part (a).

### (b) Small prime powers

**The test.** Find a prime power \(P\mid d\) with \(P\nmid\rho(w)\).
With no bound on \(P\) this is the statement \(q>1\) itself. The test
with bound \(Y\) allows only \(P\le Y\).

**Statement.** Put \(y(K)=\lfloor K/(4096\log_2(2K))\rfloor\). *In every
cell \((N,K)\) of the window with \(K\ge1024\) there is a primitive
saturated word with \(q>1\), with at least
\(\lceil\lfloor K/24\rfloor/2\rceil\) runs of ones, such that every
prime power \(P\mid d\) with \(P\le y(K)\) divides \(\rho(w)\).* So the
test with bound \(y(K)\) does not succeed on that word, even with \(P\)
chosen after the word. This covers every cell of the window with
coprime counts and \(K\ge1024\).

More generally, let \(M\ge1\) be prime to 6, let \(\lambda\ge1\) be an
integer with \(4^\lambda\ge M\), and put \(t=\lfloor K/24\rfloor\).
*If*

\[
 t\ge\min\{M-1,\ 32(\lambda+1)\lceil\log_2(16\lambda)\rceil\},      \tag{8}
\]

*then for every residue \(c\) modulo \(M\) there is such a word, with
all the properties of the first statement except the divisibility, and
with \(\rho(w)\equiv c\pmod M\).* The first statement is the case of
the residue 0 and of the modulus
\(M=\gcd(d,\operatorname{lcm}(1,\dots,y(K)))\). The words of the
argument below realize the residue at the cut displayed in (9).

**The words.** Choose positive integers \(a_1,a_2,a_3\) that differ by
at most one and sum to \(K-t-1\), and put \(Z=N-K-t-7\). The words are

\[
 1\,C_0C_1\cdots C_{t-1}\,1^{a_1}0^3\,1^{a_2}0^4\,1^{a_3}0^Z,
 \qquad C_j\in\{01,10\},                                    \tag{9}
\]

with the \(t\) slots \(C_j\) free. Each has \(N\) letters and \(K\)
ones. Since \(\theta>3/2\), \(Z>11K/24-7\). A run of ones holds at most
two ones of the slots, so at least \(\lceil t/2\rceil\) runs of ones
meet the slots.

*Primitive, with \(\ell_{\rm rep}=Z-1\).* The zero-runs of the slots
have at most two letters, so \(0^Z\) is the only run of its length and
the word is primitive. Each of the factors \(10^31\), \(10^41\),
\(10^5\) and \(0^51\) occurs once on the circle, so a repeated factor
contains none of them. A repeated factor inside \(0^Z\) has at most
\(Z-1\) letters, and \(0^{Z-1}\) occurs twice. A repeated factor that
contains a one lies in one of three pieces. The first is at most four
zeros, the leading one, the slots, \(1^{a_1}\) and \(0^3\). The second
is \(0^3\), \(1^{a_2}\) and \(0^4\). The third is \(0^4\), \(1^{a_3}\)
and at most four zeros. Their lengths are at most \(a_1+2t+8\),
\(a_2+7\) and \(a_3+8\), and these are at most \(5K/12+9<Z-1\) for
\(K\ge1024\).

*Saturated.* The first letter is a one, so \(x_0>1\). The state at the
start of \(0^Z\) is \(2^Zx_0>2^Z\). So \(\log_2x_{\max}>Z>\ell_{\rm rep}\).

*\(q>1\), by the two-phase test.* At the displayed cut, \(x_0\) is the
sum of the \(K\) terms \(2^{j_r}/3^{r+1}\), divided by \(2^N/3^K-1\).
At most \(t+7\) zeros precede the last one, so
\(2^{j_r}/3^r\le2^{t+7}\).
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b) gives \(N\ln2-K\ln3>2^{-53}K^{-25/6}\) whenever the left side is positive]],
so \(2^N/3^K-1>2^{-53}K^{-25/6}\) and \(x_0+1<2^{t+61}K^{31/6}\). Let
\(s\) be the phase at which \(1^{a_1}\) begins. Before it stand \(t+1\)
ones, each of which multiplies \(x+1\) by \(3/2\), and zeros, which
decrease \(x+1\). So

\[
 x_s+1<2^{2t+62}K^{31/6}<2^{a_1}.
\]

The last step uses \(a_1\ge K/4\), \(2t\le K/12\) and
\(K/6>62+\tfrac{31}6\log_2K\) for \(K\ge1024\). The phases \(s\) and
\(s+1\) agree on their next \(a_1-1\) letters, and
\(x_{s+1}-x_s=(x_s+1)/2<2^{a_1-1}\). By (5), \(q>1\). So the two-phase
test succeeds on every word (9). What part (b) shows is that the small
prime powers of \(d\) do not see this.

*Every residue.* Changing the slot \(j\) from `10` to `01` adds
\(u_j=2^{1+2j}3^{K-2-j}\) to \(\rho\) and changes no other term. The
\(u_j\) are units modulo \(M\), and \(3u_{j+1}=4u_j\).

For the first bound in (8): if \(S\) is a nonempty proper subset of the
residues modulo \(M\) and \(u\) is a unit, then \(S\cup(S+u)\) is
larger than \(S\). So the residues reached with the first \(n\) slots
number at least \(n+1\), and \(M-1\) slots reach every residue.

For the second bound, choose the slots independently and uniformly. At
a frequency \(k\) the Fourier coefficient of the law of the sum has
absolute value \(\prod_j|\cos(\pi ku_j/M)|\). Take \(\lambda+1\)
consecutive slots, and let \(r_0,\dots,r_\lambda\) be the
representatives of the \(ku_j\) of least absolute value. Then
\(4r_j-3r_{j+1}=h_jM\) with integers \(|h_j|\le3\).

- The vector \((h_j)\) determines \(k\). For two frequencies with the
  same vector the differences \(s_j\) of their representatives satisfy
  \(4s_j=3s_{j+1}\). So \(4^\lambda\) divides \(s_\lambda\), while
  \(|s_\lambda|<M\le4^\lambda\). Hence \(s_\lambda=0\), and \(u_\lambda\)
  is a unit. The zero vector belongs to \(k=0\) only.
- If \(h_j\ne0\) then \(|r_j|\ge M/8\) or \(|r_{j+1}|\ge M/8\), because
  \(4\cdot\tfrac M8+3\cdot\tfrac M8<M\). So a frequency with \(n\)
  nonzero \(h_j\) has at least \(n/2\) factors that are at most
  \(\cos(\pi/8)<15/16\). There are at most \(\binom\lambda n6^n\) such
  frequencies.

Use \(T=32\lceil\log_2(16\lambda)\rceil\) successive groups of
\(\lambda+1\) slots, with products \(f_1,\dots,f_T\). Multiplying \(k\)
by the unit \((4/3)^{\lambda+1}\) carries \(f_s\) to \(f_{s+1}\), so the
sums of \(f_s(k)^T\) over \(k\ne0\) are equal, and Hölder's inequality
gives

\[
 \sum_{k\ne0}\prod_{s\le T}f_s(k)\le\sum_{k\ne0}f_1(k)^T
 \le\bigl(1+6(15/16)^{T/2}\bigr)^\lambda-1<1.
\]

For the last step, \((15/16)^{16}<1/2\) gives
\(6\lambda(15/16)^{T/2}<3/8\), and \((1+v)^\lambda\) is at most the sum
of the powers of \(\lambda v\), which is below 2 when
\(\lambda v<3/8\). By Fourier inversion the probability of each residue
is at least \(1/M\) times one minus the left side, which is positive.
More slots only decrease the products. So
\(32(\lambda+1)\lceil\log_2(16\lambda)\rceil\) slots reach every
residue.

*All small prime powers.* If \(y(K)<2\) there is nothing to prove.
Otherwise let \(y=y(K)\) and
\(M=\gcd(d,\operatorname{lcm}(1,\dots,y))\), which is prime to 6. If
\(M=1\), any word (9) will do. Write
\(H(v)=\operatorname{lcm}(1,\dots,v)\). The quotient \(H(2v)/H(v)\)
divides \(\binom{2v}v<4^v\): a prime power \(p^e\) between \(v\) and
\(2v\) gives one factor \(p\) to the quotient and a term 1 to the
exponent of \(p\) in the binomial coefficient. So
\(H(2^i)<2^{2^{i+1}}\), and rounding \(y\) up to a power of two gives
\(\log_2M<4y\). Take \(\lambda\) least with \(4^\lambda\ge M\). Then
\(\lambda\le2y\), \(\lambda+1\le3y\) and
\(\lceil\log_2(16\lambda)\rceil\le6+\log_2y\le\log_2(2K)\). So the
second bound in (8) is at most \(96y\log_2(2K)\le3K/128\), which is
below \(t\). Hence some word (9) has \(M\mid\rho(w)\). Every prime
power \(P\le y\) that divides \(d\) divides \(M\). By the rotation
identity the divisibility holds at every cut.

**The second reader's own argument.** The second reader was not given
the argument above. It proved the statement with other words: the
\(t\) free pairs, then \(1^a0\,1^b0^c\) with \(a=\lfloor(K-t)/2\rfloor\),
\(b=K-t-a\) and \(c=N-K-t-1\). Its steps are these, and they are not
restated in full here. The long run of zeros has \(c\) or \(c+1\)
letters and is the only one of its length. A repeated factor that
contains a one has at most \(\max(a+1,b)+4\) letters, or at most
\(\max(2t+4,5)\), and both are below \(c-1\) for \(K\ge1024\). The
state before the long run of zeros exceeds 2 to the power of its
length. At the cut before \(1^a\), \(\rho/3^K<4K/3\), so by L13505 (b)
the state there is below \(2^{a-1}\), while an integer that \(a\) odd
steps follow is at least \(2^a-1\). So \(q>1\). The residues are
reached as above, with the frequencies counted by the places of their
large representatives.

**Further statements, read by the earlier reader only.** The same text
goes on to three statements, which the second reader was not given.
They are given here as statements; their arguments are not restated.
Part (c) below proves a statement like the third, for a sequence of
cells and with a larger bound.

- *One fixed prime power.* For every prime \(p\ge5\) and every
  \(e\ge1\) there are cells with coprime counts, \(p^e\mid d\) and
  \(\gamma\to0\), of unbounded size, and in them primitive saturated
  words with \(q>1\) and \(p^e\mid\rho\). Their least states and their
  numbers of runs tend to infinity.
- *With the pair test.* For every such \(p^e\) there are words with the
  same properties, in the cells of such a sequence, that also pass the
  combined pair test.
- *A growing bound with the pair test.* For every \(C_0>0\), in every
  sufficiently large cell of the window with \(\gamma\le C_0/K\) there
  is a primitive saturated word with \(q>1\) that passes the combined
  pair test and on which every prime power \(P\mid d\) with
  \(P\le K/(10^{12}\log_2(2K))\) divides \(\rho\).

The words of the second and third items have a head of indexed packets,
free pairs as in (9), and a final run of zeros.

*Report, not derived here.* A second reader judged that the statement
of part (b) stands. It was not given the argument above. It proved the
statement by the argument of its own that is outlined above, and
checked it by exact computation. With the free pairs of its words,
every residue modulo 65537 is reached with 20 pairs and every residue
modulo 1000003 with 24. In the cell \((110949,70001)\), which has
coprime counts, it built words with \(\rho\) congruent to 0, 12345 and
65536 modulo 65537. In the cell \((3962584,2500112)\), where
\(y(K)=27\) and the modulus is 2975, five exchanges give a word with
\(\rho\) divisible by 5, 25, 7 and 17.

The argument above was read by the earlier reader, who judged it
correct at every step and recomputed its constants. It found 57 bits to
spare at \(K=1024\) in the inequality \(K/6>62+\tfrac{31}6\log_2K\).
It computed the residues reached for every modulus prime to 6 from 5
to 8191: the largest number of slots needed to reach every residue was
31, at the modulus 4825.

The three further statements were read by the earlier reader only. It
judged them correct as statements of existence in sufficiently large
cells, with one clarification of scope in the argument of the second.
That argument bounds the length of a common past and future that
contains a one near the cut. The text applied the bound at every phase
within \(O(\log K)\) steps of the end of the final run of zeros. It
holds, and is needed, at phases inside that run within \(O(\log K)\)
steps before the cut. The text now says so. The earlier reader also
built words of the third statement in two cells, of the lengths 729731
and 17087915. On both the combined pair test succeeds, at the phases
50 and 51. So those cells are not yet large enough, and the statement
has no computed threshold. The earlier reader stressed that each
statement gives one word with \(q>1\) in a cell and says nothing of
the other words of the cell. The corpus holds no program for any
figure of part (b).

### (c) Several conditions at once

**Statement.** *There is an absolute constant \(C\) such that for every
\(N_0\) there is a primitive saturated word in the window, of length
\(N>N_0\), with \(N\) and \(K\) coprime and \(q>1\), that has these four
properties together.*

- Height: \(x_{\max}\le N^6\).
- Factors: for every \(l\ge0\) the number \(p_w(l)\) of distinct cyclic
  factors of \(l\) letters is at most \(C2^{l/3}\).
- Pairs: the word passes the combined pair test.
- Prime powers: \(\gcd(d,\operatorname{lcm}(1,\dots,Y))\) divides
  \(\rho(w)\), where \(Y=\lfloor K^2/(\log_2K)^{140}\rfloor\).

So tests 1 and 4, the latter with the bound \(Y\) in place of \(y(K)\),
do not succeed on these words. Two arguments for this statement are on
record. The first, by the writer of the text, is given in full. The
second, by the second reader, gives \(C=2^{44}\) and is outlined after
it.

*Cells.* Let \(Q_0\) run through the denominators of the convergents of
\(\theta\), put \(\eta=(\log_2Q_0)^{-64}\), and consider the cells with
\(Q_0/4\le K\le Q_0/2\) and \(\eta\le\gamma\le2\eta\).

First, at least \(cQ_0\eta\) of these cells have coprime counts, for a
fixed \(c>0\) and large \(Q_0\). The points
\((K/Q_0,(N-K\theta)/\eta)\), over all pairs of integers, form a
lattice of covolume \(1/(Q_0\eta)\), and the cells are its points in a
fixed rectangle. Take a shortest vector, of length \(t\), and
complete it to a reduced basis. Then \(t^2\) is at most \(2/\sqrt3\)
times the covolume, and the angle of the basis has sine at least
\(\sqrt3/2\). Also \(tQ_0\eta\to\infty\). Otherwise some nonzero pair
would have \(|K|=O(1/\eta)\) and \(|N-K\theta|=O(1/Q_0)\), against the
bound \(|K\theta-N|>1/(360K^{133/10})\) of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the effective irrationality measure of \(\theta\) derived from Rhin's published proposition]].
So both basis vectors tend to 0, and the rectangle contains the image
of a box of coefficient pairs with sides that tend to infinity and with
area of the order of \(Q_0\eta\). Coprime cells are coprime coefficient
pairs. Leave out the pairs whose second coefficient is 0. The
proportion of the other pairs of the box with a common prime factor
has upper limit at most the sum of \(p^{-2}\) over the primes, which is
below 1.

Second, one of these cells has a small modulus. Let \(Y_0\ge1\). Sums
over \(P\) below run over the prime powers \(P=p^e\) prime to 6, each
with the weight \(\log_2p\). So
\(\log_2\gcd(d,\operatorname{lcm}(1,\dots,Y_0))\) is the sum of the
weights of the \(P\le Y_0\) that divide \(d\). Let \(o_P\) be
the least common multiple of the orders of 2 and of 3 modulo \(P\). If
\(P\) divides \(d\) in two distinct coprime cells \((N,K)\) and
\((N',K')\), then \(2^N\equiv3^K\) and \(2^{N'}\equiv3^{K'}\) give
\(2^{NK'-N'K}\equiv3^{NK'-N'K}\equiv1\). So \(o_P\) divides the nonzero
integer \(NK'-N'K\), and the slopes \(N/K\) and \(N'/K'\) differ by at
least \(o_P/Q_0^2\). All the slopes lie in an interval of length
\(8\eta/Q_0\). So \(P\) divides \(d\) in at most \(1+8Q_0\eta/o_P\) of
the cells. The weights of the \(P\le Y_0\) sum to less than \(4Y_0\),
by the bound on the least common multiple in part (b). The weights of
the \(P\) with \(o_P\le T\) sum to at most \(T^2\), because such a
\(P\) divides \(2^j-1\) for \(j=o_P\le T\). Summing over dyadic ranges
of \(o_P\) up to \(\sqrt{Y_0}\), and using the first bound beyond, the
sum of the weights divided by \(o_P\), over \(P\le Y_0\), is
\(O(\sqrt{Y_0})\). Summing over the cells and dividing by their number,
some cell has

\[
 \log_2M=O\bigl(Y_0/(Q_0\eta)+\sqrt{Y_0}\bigr),\qquad
 M=\gcd\bigl(d,\operatorname{lcm}(1,\dots,Y_0)\bigr).
\]

With \(Y_0=\lfloor Q_0^2/(\log_2Q_0)^{140}\rfloor\) this is
\(O(Q_0/(\log Q_0)^{70})\), and \(Y_0\ge Y\) for large \(Q_0\), so
\(\gcd(d,\operatorname{lcm}(1,\dots,Y))\) divides \(M\). Fix such a
cell. Its margin \(\gamma\) lies between \(\eta\) and \(2\eta\), and

\[
 |u\theta-m|>\frac1{2Q_0}\qquad(1\le u\le K,\ m\in\mathbb Z),      \tag{10}
\]

because \(u<Q_0\): for such \(u\) the distance from \(u\theta\) to the
integers is at least its value at the denominator of the convergent
before \(Q_0\), and that value exceeds \(1/(2Q_0)\).

*The word.* Let \(\beta=\lceil2\log_2\log_2N\rceil\). The word has
three parts.

- A head of \(J\) packets. A packet is \(1\,0^5\,1\) and then an index
  of \(\beta\) bits, different in each packet, with the bit 0 written
  `1110` and the bit 1 written `1101`. It has \(4\beta+7\) letters and
  \(3\beta+2\) ones, and raises \(F\) by
  \(g=(3\beta+2)\theta-(4\beta+7)\), which is positive for large \(N\).
  Take \(J=\lfloor\tfrac{23}4\log_2K/g\rfloor\). Then \(J<2^\beta\), the
  head has \(O(\log K)\) letters, and it raises \(F\) by
  \(G=\tfrac{23}4\log_2K+O(\log\log K)\).
- A body of \(H\) blocks of 96 letters. A block is, in order,
  \(100001\); then `0001` or `1001`; then 28 triples, each `101` or
  `110`; then one free pair, `01` or `10`. It has 60 or 61 ones. The
  first \(n\) blocks hold \(\lfloor nE/H\rfloor\) blocks of 61 ones,
  where \(E\) is the number needed for \(K\) ones in all. The 28
  triples of a block spell a symbol of 28 bits, and the symbols of the
  blocks are the first \(H\) symbols of a de Bruijn cycle of order
  \(r=\lceil(\log_2H)/28\rceil\) on \(2^{28}\) symbols. The \(H\) free
  pairs are the switches.
- A tail \(0^Z\), with \(Z\) within 96 of \(G\), chosen so that the
  length is \(N\).

Then \(H\) is of the order of \(K\), and \(E/H\) tends to
\(96/\theta-60\), which lies between 0 and 1. The body raises \(F\) by
\(Z-\gamma-G=O(1)\) in all, and its blocks of 61 ones are spread
evenly. So \(F\) stays within a constant of \(G\) throughout the body.

*Factors.* A factor of \(l\) letters inside the body is fixed by its
offset in a block, by the places of the blocks of 61 ones among the at
most \(l/96+2\) blocks that it meets, and by at most 29 free bits in
each of these blocks. There are 96 offsets, and at most \(l/96+3\)
patterns of places, because the blocks of 61 ones are spread evenly. A
factor inside the head is fixed by the place of a marker and by at
most \(l/4+2\) index bits. The factors across a boundary between two
parts number at most \(l\) for each boundary. Since \(29/96<1/3\), this
gives \(p_w(l)\le C2^{l/3}\) with one constant \(C\). The details of
this count are not restated here.

*Primitive, and the repeats.* Runs of five zeros occur only in the
head and runs of four zeros only in the body. The other runs of zeros
have at most three letters, except the tail, which has \(Z\) letters,
or \(Z+1\) with the last free pair. So the tail is the only run of its
length, and the word is primitive. A repeated factor that contains a
one holds at most five zeros of the tail at either end, no whole packet
of the head, and no \(r\) whole consecutive blocks of the body. So it
has at most \(\tfrac{24}7\log_2K+O(\log\log K)\) letters. For two
phases with \(L\) common future letters and \(b\) ones in their common
past, the same bound holds for \(\log_2(2^L3^b)\) when the common past
and future contain a one: on every interval of the body, \(\theta\)
times the number of ones differs from the length by \(O(1)\).

*Height.* By (6) at the cut 0, \(x_0\) is \(1/(3\varepsilon)\) times
the sum of \(2^{-F(i)}\) over the ones. The sum is at least its first
term, 1, and at most a constant: in the head \(F(i)\ge ci-O(1)\) for a
fixed \(c>0\), and the body gives \(O(K2^{-G})\). So \(x_0\) is of the
order of \(1/\gamma\), that is, of \((\log K)^{64}\). Every state lies
between \(2^{F(i)}x_0\) and \(2^{F(i)+\gamma}x_0\). So every state is
at least a constant times \((\log K)^{64}\), the states of the body are
\(K^{23/4+o(1)}\), and \(x_{\max}<N^6\) for large \(N\). The state at
the start of the tail is \(2^{Z'}x_0\), with \(Z'\) the length of the
tail. It exceeds \(2^{Z'-1}\) and \(K^{24/7+o(1)}\). So the word is
saturated.

*The combined pair test.* Along an arc of \(m\) letters with \(u\)
ones, the product of the steps gives
\(\log_2(x_{\rm end}/x_{\rm start})=u\theta-m+\epsilon_0\), with
\(0\le\epsilon_0\le u/(3\ln2\cdot x_{\rm low})\), where \(x_{\rm low}\)
is the least state on the arc. Let \(x<x'\) be the states of two
distinct phases. There are five cases.

- Both phases are in the tail, \(u>v\ge1\) steps before the cut. The
  states are \(2^ux_0\) and \(2^vx_0\), \(L=v\) and \(b=0\), and
  \(x'-x\ge2^vx_0>2^v\).
- Not both are in the tail, and the common past and future hold no
  one. Then \(b=0\) and \(L\le5\), and the cases below give
  \(x'-x>2^5\).
- \(x\le K^{9/2}\) and \(x'>2K^{9/2}\). The difference exceeds
  \(K^{9/2}\), and \(2^L3^b\le K^{24/7+o(1)}\).
- \(x>K^{9/2}\). Join the phases by the arc that does not cross the
  cut. Every state on it is at least a constant times \(x\), so
  \(\epsilon_0=O(K^{-7/2})\). By (10), or by \(m\ge1\) when \(u=0\),
  the logarithm above is more than \(c/K\) in absolute value. So
  \(x'-x>c'K^{7/2}\), which exceeds \(K^{24/7+o(1)}\) because
  \(7/2>24/7\).
- \(x'\le2K^{9/2}\). Both phases are in the head or in the tail, more
  than \(c\log K\) steps from the body. A common past and future
  through such a phase that holds a one meets at most two packets of
  the head and five zeros of the tail, so \(2^L3^b\) is at most
  \((\log K)^{16\theta+o(1)}\). Join the phases by the arc that avoids
  the body. It has \(O(\log K)\) letters, and its states are at least a
  constant times \((\log K)^{64}\). By L328 the absolute value of
  \(u\theta-m\) is at least a constant times \((\log K)^{-133/10}\),
  and \(\epsilon_0=O((\log K)^{-63})\). So \(x'-x\) is at least a
  constant times \((\log K)^{64-133/10}\), which exceeds
  \((\log K)^{16\theta+o(1)}\).

These hold for every setting of the switches.

*The residues.* Let the switch of the block \(i\) stand at the
positions \(j\) and \(j+1\), with \(b\) ones before it, and put
\(\omega_i=2^j3^{K-1-b}\). Exchanging its two letters moves one term of
\(\rho\) and changes \(\rho\) by \(\omega_i\), up to sign, whatever the
other switches are. The
\(\omega_i\) are units modulo \(M\), and \(\omega_{i+1}/\omega_i\) is
\(2^{96}/3^{60}\) or \(2^{96}/3^{61}\), by the number of ones of the
block \(i+1\). The second argument of part (b) applies with 4 and 3
replaced by \(2^{96}\) and by \(3^{60}\) or \(3^{61}\). Put
\(\lambda=\lceil\log_2M/96\rceil\) and \(R=2^{96}+3^{61}\). The integers
\(h_i=(2^{96}r_i-3^{60\ \text{or}\ 61}r_{i+1})/M\) of \(\lambda+1\)
consecutive switches determine the frequency. A nonzero \(h_i\) forces
\(|r_i|\ge M/R\) or \(|r_{i+1}|\ge M/R\). At most
\(\binom\lambda n(2R)^n\) frequencies have \(n\) nonzero \(h_i\). With
\(\kappa=\cos(\pi/R)\) and \(T\) a large enough multiple of
\(\log(2\lambda)\), the multiple depending on \(R\) only,
\((1+2R\kappa^{T/2})^\lambda-1<1\), whatever the places of the blocks
of 61 ones. Hölder's inequality over \(T\) groups of \(\lambda+1\)
switches and Fourier inversion then give every residue modulo \(M\).
The number of switches used is \(O(\log M\log(2+\log M))\), which is
\(o(K)\). So one switch can be kept free.

*\(q>1\).* For each of the two settings of the free switch, set the
others so that \(M\mid\rho\). The two words differ, so their \(\rho\)
differ: the first site at which they differ gives the least power of 2.
By (6) the states \(x_0\) of all the settings lie in an interval of
length \(O(K2^{-G}/\varepsilon)\), which tends to 0. So at most one of
the two words has an integer \(x_0\), and the other has \(q>1\).

**The second reader's own argument.** The second reader was not given
the argument above. It proved the statement with other cells and other
words. Its steps are these, and they are not restated in full here.

- Cells. Take reduced fractions \(p/Q_0\) with
  \(|\theta-p/Q_0|<Q_0^{-2}\), put \(N_1=\lfloor Q_0/2\rfloor\) and
  \(\eta=(\log_2N_1)^{-20}\), and use the cells with \(N_1/2\le K\le N_1\)
  and \(\eta\le\gamma\le2\eta\). Then (10) holds for \(u\le N_1\), by
  comparison with \(up/Q_0\). The cells with coprime counts are counted
  from the spread of the numbers \(K\theta\) modulo 1, with L328. The
  modulus is averaged as above, with the order of 2 in place of \(o_P\).
- Word. From the cut, runs \(1^r0\) with \(r=6,7,\dots\), stopped when
  3 to the number of ones over 2 to the number of letters reaches
  \(2^{-12}N^{11/2}\). Then blocks of 64 letters with 40 or 41 ones:
  \(0000001\), then 17 pairs `01` or `10` with fixed ones between
  them, and one letter that sets the number of ones. Sixteen of the
  pairs spell a symbol of a de Bruijn cycle and one is free. Then a
  run of zeros.
- Height and repeats. Here \(x_0\) is of the order of \(1/\eta\) and
  \(x_{\max}=N^{11/2+o(1)}\). A repeated factor that contains a one has
  at most \(4\log_2N+O(\sqrt{\log N})\) letters.
- Factors. There are at most \(64\cdot2^{18(l/64+2)}\) in the blocks,
  \(20(l+16)^2\) in the first runs, \(3l\) across the joins and one of
  zeros. This gives \(C=2^{44}\).
- Pairs. It is enough to prove \(|x_i-x_j|\ge2^L\) for every pair.
  Going back over a common past of \(p\) letters with \(b\) ones
  multiplies the difference by \(2^p/3^b\) and gives a pair with at
  least \(p+L\) common future letters. The cases are then like those
  above.
- \(q>1\). After the residue is set, half of the free pairs are still
  free. That gives more words than there are integers that \(x_0\)
  could be, because \(x_0=O(1/\eta)\) and an integer \(x_0\) fixes its
  word.

It checked one word of this kind exactly, in the cell
\((22619,14271)\). Its longest repeat has 71 letters, its states lie
between \(2^{13}\) and \(2^{86}\), its denominator has 22601 binary
digits, every pair comparison passes, and the least \(C\) that fits its
factor counts is 19. At this size \(Y=0\). With the bound 503 in place
of \(Y\) the divisor is 43, and it divides \(\rho\).

**What part (c) does not give.** The text says that its argument gives
neither the four-phase test on these words, whose least \(|A|\) is not
estimated, nor the bound \(K^2\) in place of \(Y\): there the term
\(Y_0/(Q_0\eta)\) is too large for the residues. It also states, with
an argument that is not restated here and that the second reader was
not given, that the same words can be taken with \(\rho\) divisible by
every \(p^e\mid d\) with \(e\ge2\) and \(p^e\le K^2\), and by every
prime \(p\le K^2\) of \(d\) with \(o_p\le K^{4/3}/(\log_2K)^{60}\).

*Report, not derived here.* A second reader repaired the statement as
given here. The statement it was given asked for the four properties
on the words of the report on the ends of a run of ones, which is not
filed here. The repair states the four properties on their own: they
hold together on one word, and nothing is claimed about that other
report or about a height of the order of \(N^3\). The second reader
proved the repaired statement by its own argument, outlined above, and
was not given the first argument. No reader has read the first
argument. Neither argument has a computed threshold. The corpus holds
no program for any figure of part (c).

### What the three parts leave

- **No word with \(q=1\), and no exclusion.** Every word above has
  \(q>1\). The reports show that four tests are not sufficient
  conditions for a cycle word. They do not bear on whether \(q\ge2\)
  holds on every primitive saturated word in the window.
- **Not one family for all the tests.** The words differ from part to
  part. The word `11100`, the two-run word of part (a) and the words
  (9) of part (b) do not pass the combined pair test, and the
  four-phase test succeeds on the word with \(q=355\) of part (a). The
  second reader withholds any statement that one unbounded family of
  words passes all the tests.
- **No thresholds.** No statement "for large \(N\)" above has a
  computed bound.
- **What stays undecided.** The reports leave undecided whether every
  sufficiently long primitive saturated word in the window, of
  polynomial height and with few factors, that passes the combined pair
  test and the four-phase test has a prime power \(P\le K^2\) of \(d\)
  that does not divide \(\rho\). They say nothing of a test that is not
  one of the four, nor of a prime power of \(d\) chosen with the word
  above the bounds of parts (b) and (c).

[[research/g0_cycles/integer_root_arithmetic/denominator_floor|The page on the denominator floor reports a lower bound for \(\log_2q\), with a division by \(\gcd(N,K)\), that L13520 does not refute and that would exclude the cycles, and an exclusion of balanced words with few seams moved that rests on the separation above]].
