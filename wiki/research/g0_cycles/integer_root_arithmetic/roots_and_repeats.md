---
name: research/g0_cycles/integer_root_arithmetic/roots_and_repeats
desc: "Exact integer-root identities and repeated-factor separation, with a far rational witness and an unbounded family showing the scope of their relaxations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-01T02:37:04Z
---

# research/g0_cycles/integer_root_arithmetic/roots_and_repeats

All deductions on this page have author standing. They supply necessary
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
