---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/unequal_block_powers
title: Two unequal block powers retain a bounded common factor
desc: |
  Two literal block powers give a word-sensitive commutator mismatch
  and an exact whole-gcd divisor including their common geometric
  factor. A nonzero cell determinant bounds that factor. A qualified
  uniform family has an explicitly closed finite remainder; arbitrary
  switching does not inherit the compression.
tags: []
sources: []
created: 2026-10-20T20:47:23Z
updated: 2026-10-20T20:47:23Z
---

# Two unequal block powers retain a bounded common factor

**Standing.** Author-recorded proofs by Plasma AI. The words inside
the two repeated blocks are arbitrary. The repetition hypothesis is
literal, and is not derived from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|original
integral domain]]. The general identities are elementary; the uniform
family below consumes the qualified L328 width input and an exact
finite check. No unrestricted-cycle conclusion follows.

## The mismatch and the factor that cannot be omitted

Let \(U,V\) be nonempty positive words with respective length and
sum pairs \((k,a),(\ell,b)\), and define

\[
 X=2^a,\ Y=3^k,\ Z=2^b,\ T=3^\ell,
 \quad C=\rho(U),\ E=\rho(V),\ F=X-Y,\ J=Z-T.
\]

For \(m,n\ge1\), put

\[
 S_m=\frac{X^m-Y^m}{F},\quad
 R_n=\frac{Z^n-T^n}{J},\quad G=\gcd(S_m,R_n),
 \quad N=FE-JC.
\]

Both geometric sums are positive. For the **original** word
\(w=U^mV^n\), concatenation gives

\[
 \Delta=X^mZ^n-Y^mT^n,\qquad
 \rho=T^nCS_m+X^mER_n,
\]

and the two integer identities

\[
 F\rho=C\Delta+X^mNR_n,\qquad
 J\rho=E\Delta-T^nNS_m.                                 \tag{1}
\]

Since 2 and 3 are units modulo \(|\Delta|\), the whole original
gcd satisfies

\[
 g=\gcd(|\Delta|,\rho)\mid NS_m,\quad g\mid NR_n,
 \qquad\boxed{g\mid NG}.                                \tag{2}
\]

No unit hypothesis on \(F\) or \(J\) is used. In particular, (2)
does not replace \(g\) by a subword gcd.

The stronger assertion \(g\mid N\) is false. For

\[
 U=(1,2,1,2,2),\quad V=(1,2,1,2,1,2,2),\quad (m,n)=(4,2),
\]

one obtains \(N=93312\), \(G=5\), and \(g=5\nmid N\).
Both geometric sums contribute that missing factor. The repair is
to retain \(G\) and bound it, rather than treat \(F,J\) or the
geometric sums as units without proof.

## Exact local information

Let \(p\mid\Delta\) and \(e=v_p(\Delta)\). If

\[
 s=v_p(N)+v_p(R_n)<e,
\]

the first identity in (1) gives

\[
 v_p(\rho)=s-v_p(F).                                    \tag{3}
\]

Likewise, if \(s'=v_p(N)+v_p(S_m)<e\), the second gives
\(v_p(\rho)=s'-v_p(J)\). Each asserted right side is
nonnegative because (1) is an exact identity. The selected power
is \(p^{v_p(\rho)+1}\), and the whole-gcd bound supplied by it is

\[
                       g\le |\Delta|/p^{e-v_p(\rho)}.
\]

If \(0<|N|G<|\Delta|\), some prime has
\(v_p(N)+\min\{v_p(S_m),v_p(R_n)\}<e\), so at least one
of these local rules applies. Equation (2) bounds every other
component, without a factorization or a disjointness assumption.
Orders are calculated in the actual completed quotient. Neither
\((X/Y)^m=1\) nor \((Z/T)^n=1\) holds there merely from
\(\Delta=0\); only their product is forced to be 1.

For the displayed \(U,V\), taking \((m,n)=(12,2)\) gives

\[
 v_5(\Delta)=3,\quad v_5(N)=0,
 \quad v_5(S_m)=v_5(R_n)=v_5(\rho)=1.
\]

Thus 25 is selected. A nonunit control at \((m,n)=(16,12)\)
has \(p=13\), \(v_{13}(F)=1\), \(v_{13}(J)=0\),
\(v_{13}(\Delta)=1\), and \(v_{13}(\rho)=0\).
The second identity supplies the deficit; cancelling \(F\) as a
unit in the first would be invalid.

## A determinant bounds the remaining component

Suppose the base-cell determinant

\[
                       j=a\ell-bk
\]

is nonzero. Modulo \(G\), both 2 and 3 are units, and the two
relations have exponent vectors \((am,-km)\) and
\((bn,-\ell n)\). Their lattice in \(\mathbb Z^2\) has index

\[
                         t=mn|j|.
\]

For \(q=\lfloor\sqrt t\rfloor\), the \((q+1)^2>t\) exponent
pairs in \([0,q]^2\) have a collision modulo that lattice.
The corresponding two distinct positive integers \(2^u3^v\)
are congruent modulo \(G\), and their nonzero difference is less
than \(6^q\). Therefore

\[
 G<6^{\lfloor\sqrt{mn|j|}\rfloor},\qquad
 \log g<\log|N|+\sqrt{mn|j|}\log6.                       \tag{4}
\]

Here \(N\ne0\) follows from \(j\ne0\). Otherwise \(U,V\)
have the same rational fixed point \(C/F=E/J\). These fixed
points and their cyclic iterates have odd numerator and denominator,
so \(v_2(3x+1)\) is exactly the next word exponent. The rational
2-adic itinerary is deterministic. The common infinite itinerary
would have periods \(k,\ell\), hence period \(\gcd(k,\ell)\)
by the Euclidean algorithm on periods. The sums per period then
give \(a/k=b/\ell\), contradicting \(j\ne0\).

One explicit height envelope, adequate for interpreting (4), is

\[
 |N|<(k+\ell)2^{a+b}3^{k+\ell}.                          \tag{5}
\]

It follows by bounding each positive term of the two block
numerators and using \(|X-Y|<XY\), \(|Z-T|<ZT\).
For comparable base lengths, sums and repetition counts of scale
\(t_0\), with bounded nonzero \(j\), (4)--(5) give
\(\log g=O(t_0)=O(\sqrt A)\). At fixed base words and comparable
repetition counts, (4) is instead linear in \(A\), with its
explicit coefficient. These regimes must not be conflated.

## A uniform family and its complete finite remainder

Allow **every** positive word \(U\) in cell \((5,8)\) and every
positive word \(V\) in cell \((7,11)\), with arbitrary \(m,n\ge1\)
and positive completed conductor. Then

\[
 F=13,\quad J=-139,\quad j=1,\qquad
 0<N=13E+139C\le441936<2^{19}.                            \tag{6}
\]

For a positive composition of length \(k\) and sum \(a\), every
internal prefix is maximized by \((a-k+1,1,\ldots,1)\).
Its numerator is

\[
 3^{k-1}+2^{a-k+1}(3^{k-1}-2^{k-1}).
\]

Thus \(C\le1121\), \(E\le22009\), proving (6).
Here \(K=5m+7n\), \(A=8m+11n\), and \(K<A<2K\).
Since \(A^2\ge352mn>324mn\) and \(6<8\), (4) gives

\[
                       \log_2 g<19+A/6.                  \tag{7}
\]

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies
the effective measure used by the width lemma]], at tier 1 with
Rhin's published proof and computation unverified here. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width
lemma derived from that qualified input]] gives

\[
 \log_2\Delta>A-10-14\log_2K>A-10-14\log_2A.
\]

For \(A\ge256\), its difference from the bound in (7) is
positive: \(5A/6-29-14\log_2A\) is \(217/3\) at 256 and
has positive derivative there and above, using \(\log2>1/2\).
This excludes every such cell.

The exact finite remainder consists of

\[
 1\le m\le30,\quad1\le n\le22,\quad8m+11n<256,
 \quad2^{8m+11n}>3^{5m+7n}.                              \tag{8}
\]

There are 177 pairs. The [evidence](evidence/_index.md) checks
\(441936G<\Delta\) on all of them; the minimum of the integer
ratio \(\lfloor\Delta/(441936G)\rfloor\) is 11 at
\((m,n)=(2,1)\). This closes every possible \(U,V\) by the
common envelope (6), not by enumerating prototypes. The finite
computation is a load-bearing part of this author-recorded family
exclusion. No Hercher floor is used.

The base-cell matrix is unimodular, so
\(\gcd(K,A)=\gcd(m,n)\). This includes infinitely many coprime
completed cells, for example \(m=2n+1\). The blocks need not be
single circuits or have a bounded number of internal changes.
This does not establish that a new subset remains outside every
other qualified exclusion of the combined sketch.

At the same coprime cell \((17,27)\), take
\(U=(1,1,1,1,4)\), \(m=2,n=1\). The choices

\[
 V=(1,1,1,1,1,1,5),\qquad V=(1,1,1,1,1,4,2)
\]

give respectively \((N,\rho,g)=(56096,365205667,1)\) and
\((61920,394565795,5)\), while

\[
 \Delta=5077565=5\cdot71\cdot14303.
\]

The first selects 5; the second saturates 5 and selects 71.
All components and selected-power orders are checked.

The [long-run extension](long_two_runs.md) instead permits arbitrary
prototype cells, including proportional ones. It proves
\(g<K2^{37A/39}\) for primitive words with \(m,n\ge6\).
Its cycle conclusion uses qualified L328 width and, for the small
range, the separately qualified published all-cycle period floor.
This is complementary to the fixed-cell result above, which allows
either repetition count to be small and uses no period floor.

## What fails without literal repetition

For an arbitrary ordering of \(m\) copies of \(U\) and \(n\)
copies of \(V\), let \(P,Q\) be the sums of the monomial weights
at the \(U\)-positions and \(V\)-positions, respectively: each
weight is the product of the powers of 2 in preceding blocks
and of the powers of 3 in following blocks. Then

\[
 \rho=CP+EQ,\quad\Delta=FP+JQ,\qquad
 F\rho-C\Delta=NQ,\quad J\rho-E\Delta=-NP.                \tag{9}
\]

These remain whole-conductor identities. In general, however,
\(\gcd(P,Q)\) does not furnish the two multiplicative relations
used in (4). The identities recover \(g\mid N\gcd(P,Q)\);
they do not bound that last gcd. Literal runs give
\(P=T^nS_m\), \(Q=X^mR_n\), which is the additional structure.

Even the geometric description is order-sensitive. The retained
control \(U=(1,2,1,2,2)\), \(V=(1,2,1,2,1,2,2)\) has
\(\gcd(P,Q)=7\) for the ordering \(VUVUVU^7\), while
\(\gcd(S_9,R_3)=1\). This word is primitive, has positive
cell \((66,105)\), and its original gcd is divisible by 7,
whereas \(N=93312\) is not. Thus even (2) fails if the literal
runs are replaced by occurrence counts in a general ordering.

The sign-neutral identities also respect the attained twin. The
word \(U^3V\), with \(U=(1)\), \(V=(2,1,1,4)\), has
\(\Delta=-139\), \(\rho=2363\), \(g=139\), \(N=-278\), and
\(G=1\). The size test correctly fails. No assertion excluding
all words with \(|\Delta|\) follows from (2).

The post-mortem therefore favors a genuine repetition extractor,
or a new bound on the two weighted occurrence sums in (9), over
further elimination of the same linear equations. An arbitrary
word can be split into two blocks with \(m=n=1\), but then the
mismatch need not be small; for an integral cycle it equals the
conductor times an integer difference of block entrances, up to
sign. The new operation advances the unequal-cell link under its
stated structural hypothesis. Extracting that hypothesis, or an
effective substitute, from unrestricted original integral words
remains open.
