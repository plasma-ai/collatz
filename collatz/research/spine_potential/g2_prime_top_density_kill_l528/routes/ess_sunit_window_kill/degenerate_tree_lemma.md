---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/degenerate_tree_lemma
desc: |
  Candidate lemma (tier 0, route-resident): for the route's 5-monomial
  equation (E) under uniform bounds y <= B, |s| <= S, every s = 0 or
  ESS-degenerate solution lies in the explicit prefix K <= g(B,S); all
  ten vanishing pairs close via pair + complementary triple jointly;
  beyond the prefix the normalized equation is a nondegenerate 4-variable
  unit equation in one fixed rank-six subgroup, so L611's A(4,6) applies,
  giving at most 8BS·A(4,6) nondegenerate events.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-07-31T05:30:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/degenerate_tree_lemma

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/_index|..]]

***

# Candidate lemma: the complete ESS degeneracy tree

**Ladder label:** route-resident supporting lemma, tier-0 candidate proof
awaiting adversarial audit.  It depends on
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 0) and
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (tier 0).
It proves the finite-degeneracy implication for any separately supplied
uniform coefficient bounds.  It does not assert the route's refuted
window-to-coefficient implication or the missing L568 inventory.

## Statement

Let \((A_j,K_j)\) be the Stern–Brocot spine of
\(\alpha=\log _2 3\), generated from the bounding vectors
\((1,1),(2,1)\) by repeatedly inserting their sum and replacing the
left or right bound according as \(2^A<3^K\) or \(2^A>3^K\).
Fix consecutive rungs
\[
 (A',K')=(A_{j-1},K_{j-1}),\qquad (A,K)=(A_j,K_j),
\]
and put
\[
 D'=|2^{A'}-3^{K'}|,\quad D=|2^A-3^K|,\quad
 \epsilon'=\operatorname {sgn}(2^{A'}-3^{K'}),\quad
 \epsilon=\operatorname {sgn}(2^A-3^K).
\]
Let \(B,S\geq1\) be integers and put \(C=\max\{B,S\}\).  Suppose
\(\sigma\in\{\pm1\}\), \(b,t\geq0\), \(1\leq y\leq B\), and
\(s\in\mathbb Z\), \(|s|\leq S\), satisfy
\[
 \begin{split}
 M_1+M_2+M_3+M_4+M_5={}&
 (\epsilon'y)2^{A'}-(\epsilon'y)3^{K'}
 -\sigma3^b2^t\\
 &-(\epsilon s)2^A+(\epsilon s)3^K=0. \tag{E}
 \end{split}
\]

For an integer \(Q\geq1\), define the finite, exactly computable integer
\[
 G(Q)=\max\left\{K\geq1:
 3^{10K}<(1440Q)^{10}K^{143}\right\},
\qquad
 g(B,S)=\max\{7,\,2G(\max\{B,S\})\}. \tag{1}
\]
Then:

1. if \(s=0\), then \(K<2G(B)\leq g(B,S)\);
2. if \(s\ne0\) and the solution obtained by dividing (E) by
   \(-M_5\) is degenerate in the exact sense of L611, then
   \(K\leq g(B,S)\);
3. consequently every solution with \(K>g(B,S)\) has \(s\ne0\) and
   gives a nondegenerate solution of a four-variable unit equation in
   one fixed subgroup of \((\mathbb Q^\times)^4\) of rank exactly six;
4. the tuple of four units determines
   \((A',K',t,b,A,K)\) injectively.  Thus L611 applies with
   \[
   A(4,6)=\exp(24^{12}\cdot7).
   \]
   For fixed \(B,S\), there are at most \(8BS\) distinct normalized
   coefficient vectors, hence certainly at most the route’s coarser
   \(32BS\).  In particular the number of nondegenerate events is at
   most \(8BS\,A(4,6)\).

For fixed \(B,S\), the degenerate prefix itself contains only finitely
many events: at each of its finitely many rungs and for each fixed
\((\sigma,y,s)\), equation \(yD'-sD=\sigma3^b2^t\) determines the
integer on the right, and unique factorization determines at most one
pair \((b,t)\).

## Proof

### 1. Effective conductor prefix

L328 (tier 0) states, for all \(A,K\geq1\),
\[
 \left|\alpha-\frac AK\right|>
 \frac1{360K^{143/10}}.
\]
Set \(u=|A\log2-K\log3|\).  Since \(\log2>1/2\),
\[
 u>\frac1{720K^{133/10}}. \tag{2}
\]
If \(2^A>3^K\), then
\[
 \frac D{3^K}=e^u-1>u.
\]
If \(2^A<3^K\), then
\[
 \frac D{3^K}=1-e^{-u}\geq\min\{u/2,1/2\}.
\]
(For \(0<u\leq1\), \(1-e^{-u}\geq u/2\); for \(u\geq1\), use
\(1-e^{-1}>1/2\).)  In either case,
\[
 D>\frac{3^K}{1440K^{143/10}}. \tag{3}
\]
Thus \(D\leq C\) implies the tenth-power integer inequality defining
\(G(C)\), and hence \(K\leq G(C)\).  The maximum in (1) is finite:
from \(K=13\) onward
\[
 3^{10}K^{143}>(K+1)^{143},
\]
so the ratio \(3^{10K}/K^{143}\) is strictly increasing and eventually
exceeds every fixed \((1440C)^{10}\).

For two consecutive generated rungs, the new vector is the preceding
rung plus the other, older boundary vector.  Denominators strictly
increase, so the older denominator is \(<K'\); therefore
\[
 K<2K'. \tag{4}
\]
Consequently \(D'\leq C\) implies \(K<2G(C)\).

Every \(D\) and \(D'\) is coprime to \(6\): it is odd, and reduction
modulo \(3\) leaves a nonzero power of \(2\).
Consecutive rungs also have \(\gcd(D,D')=1\).  Their exponent vectors
have determinant \(\pm1\); a prime dividing both conductors would give
\(2^{AK'-A'K}\equiv1\pmod p\), hence \(2\equiv1\pmod p\), impossible.
Thus every canonical inverse used in the route corollary exists.

### 2. Why ten pairs are exhaustive

Assume \(s\ne0\), so all five \(M_i\) are nonzero.  L611 degeneracy
after division by \(-M_5\) means that a nonempty subsum among
\(M_1,\dots,M_4\) vanishes.  A singleton cannot vanish.  A
three-element vanishing subsum has a vanishing two-element complement
among all five terms.  A four-element vanishing subsum would force
\(M_5=0\).  Hence every degenerate solution has a vanishing pair, and
the complete tree is exactly the \(\binom52=10\) pairs below.

The two impossible pairs are
\[
 M_1+M_2=yD'>0,\qquad M_4+M_5=-sD\ne0. \tag{5}
\]

For the other pairs, use the complementary triple as well as the
pair.  The four direct divisibility branches are:

| vanishing pair | complementary equation | consequence |
|---|---|---|
| \(M_1+M_3\) | \(-\epsilon'y3^{K'}-sD=0\) | \(D\mid y\), so \(D\leq B\) |
| \(M_2+M_3\) | \(\epsilon'y2^{A'}-sD=0\) | \(D\mid y\), so \(D\leq B\) |
| \(M_3+M_4\) | \(yD'+\epsilon s3^K=0\) | \(D'\mid s\), so \(D'\leq S\) |
| \(M_3+M_5\) | \(yD'-\epsilon s2^A=0\) | \(D'\mid s\), so \(D'\leq S\) |

The coprimality with \(6\) just proved justifies every cancellation.
By (3)–(4), these branches have \(K\leq G(B)\) or
\(K<2G(S)\), and hence \(K\leq g(B,S)\).  The pair \(M_1+M_3\) is
realizable at every rung (\(y=1\), \(b=0\), \(t=A'\), \(\sigma=\epsilon'\)),
so the pair equation alone closes nothing there; the bound comes from
the complementary triple, which is why the tree's honest form is
pair + complementary triple used jointly.

Two more pairs give immediate exponent bounds:
\[
 \begin{array}{ll}
 M_1+M_5=0:& y2^{A'}=|s|3^K,\quad 3^K\mid y,\quad
 K\leq\lfloor\log_3 B\rfloor;\\[2mm]
 M_2+M_4=0:& y3^{K'}=|s|2^A,\quad 2^A\mid y,\quad
 K<A\leq\lfloor\log_2 B\rfloor.
 \end{array} \tag{6}
\]
For the first branch, \(3^K\leq B\leq C\), so \(K\) itself belongs
to the defining set for \(G(C)\).  For the second, put
\(q=\lceil K/2\rceil\).  Since \(A\geq K+1\),
\[
3^q\leq3^{(K+1)/2}<2^{K+1}\leq2^A\leq B\leq C,
\]
so \(q\leq G(C)\) and \(K\leq2G(C)\).

It remains to treat \(M_1+M_4\) and \(M_2+M_5\).  Put
\(d=A-A'>0\) and \(k=K-K'>0\).  In the first case the pair equation
gives \(y=2^dz\), \(|s|=z\), with the corresponding signs equal.
The complementary triple then gives
\[
 z3^{K'}(3^k-2^d)=\pm2^t3^b.
\]
In the second case, \(y=3^kz\), \(|s|=z\), and the complementary
triple gives
\[
 z2^{A'}(3^k-2^d)=\pm2^t3^b.
\]
The integer \(3^k-2^d\) is coprime to \(6\); since the right side has
no other prime factor,
\[
 |3^k-2^d|=1. \tag{7}
\]

Equation (7) has exactly
\[
 (d,k)\in\{(1,1),(2,1),(3,2)\}. \tag{8}
\]
Indeed, if \(3^k-2^d=1\), the cases \(d=1,2\) are immediate; for
\(d\geq3\), reduction modulo \(8\) makes \(k\) even, and
\((3^{k/2}-1)(3^{k/2}+1)=2^d\) forces the two factors to be \(2,4\).
This gives \((d,k)=(3,2)\).  If \(2^d-3^k=1\), reduction modulo \(3\)
makes \(d\) even, and
\((2^{d/2}-1)(2^{d/2}+1)=3^k\) forces the factors to be \(1,3\),
giving \((d,k)=(2,1)\).

For completeness, these small gaps can occur only at the beginning of
the stated spine.  The first transitions are
\[
 (3,2)\to(5,3)\to(8,5)\to(11,7),
\]
with differences \((2,1),(3,2),(3,2)\).  After \((11,7)\), the two
active boundary vectors are \((11,7)\) and \((8,5)\), both
componentwise larger than every vector in (8); all later boundary
updates replace a boundary by a sum.  No vector in (8) can recur.
Thus these two branches have current denominator \(K\leq7\).

Finally, if \(s=0\), (E) is simply
\[
 yD'=\sigma3^b2^t.
\]
Positivity forces \(\sigma=1\).  Since \(\gcd(D',6)=1\), while the
right side has no prime factors other than \(2\) and \(3\), the
equality forces \(D'=1\).  In particular \(D'\leq B\), and (4) gives
\(K<2G(B)\).
This proves the prefix assertion.

### 3. Fixed rank-six group and injection

For \(s\ne0\), divide (E) by \(-M_5\).  The four unknown units may be
taken as
\[
 x_1=2^{A'}3^{-K},\quad
 x_2=3^{K'-K},\quad
 x_3=2^t3^{b-K},\quad
 x_4=2^A3^{-K}. \tag{9}
\]
As \((A',K',t,b,A,K)\) vary, these tuples lie in the subgroup generated
by the six exponent vectors
\[
\begin{pmatrix}
1&0&0&0&0&0&0&0\\
0&0&0&1&0&0&0&0\\
0&0&0&0&1&0&0&0\\
0&0&0&0&0&1&0&0\\
0&0&0&0&0&0&1&0\\
0&-1&0&-1&0&-1&0&-1
\end{pmatrix}, \tag{10}
\]
where columns are the \(2\)- and \(3\)-valuations of
\((x_1,x_2,x_3,x_4)\).  The first five rows have private pivot
coordinates and the last has a private second coordinate, so the rank
is exactly six.

The tuple is injective: \(v_2(x_1)=A'\), \(v_3(x_1)=-K\);
\(v_3(x_2)=K'-K\); \(v_2(x_3)=t\),
\(v_3(x_3)=b-K\); and \(v_2(x_4)=A\).
Unique factorization therefore recovers all six indices.

The normalized equation is
\[
 -\frac{\epsilon'y}{\epsilon s}x_1+
 \frac{\epsilon'y}{\epsilon s}x_2+
 \frac{\sigma}{\epsilon s}x_3+x_4=1. \tag{11}
\]
Its coefficient vector is determined by
\(\epsilon'y\in\{\pm1,\dots,\pm B\}\),
\(\epsilon s\in\{\pm1,\dots,\pm S\}\), and
\(\sigma\in\{\pm1\}\), hence there are at most \(8BS\) vectors.
L611’s displayed formula gives
\[
 A(4,6)=\exp((6\cdot4)^{12}(6+1))
       =\exp(24^{12}\cdot7).
\]
The preceding tree shows that every event beyond \(g(B,S)\) is in
L611’s nondegenerate locus, completing the proof.

## Exact machine leg and its limits

The leg lives at
`evidence/degenerate_tree/main.py` under this route.  It generates all
ten pairs rather than iterating a hand-selected list, checks the
rung-dependent certificate inputs at every consecutive route pair
through \(K\leq200000\) (coprimality to 6, pairwise conductor
coprimality, \(K<2K'\) with the multiplier taken from the fixture, the
unit-gap escape), verifies the conductor bound (3) in exact tenth
powers at every one of those rungs, performs exact rank elimination on
(10), instantiates the L611 constant, scans (7) for
\(1\leq d,k\leq256\), and exhausts all window events inside the
computed prefix for the recorded grid
\[
(B,c)=(1,0),(2,0),(4,1),(8,2),(16,3)
\]
at the route's repaired coefficient bound \(S=B(1+2^c)\), applying each
branch conclusion to every degenerate event found.  The grid's honest
coverage limit: only \(M_1+M_4\), \(M_2+M_5\) and \(s=0\) admit events
in the scanned prefix, so only those certificates are exercised on
witnesses — the other eight branch closures are proof-only and live in
this page.  The infinite exhaustion of (7) is the factorization
argument above, not the finite scan.

`evidence/degenerate_tree/mutation_audit.py` carries two distinct kinds
of tooth, reported separately: fixture teeth (a pre-registration tamper
detector — every certificate row and scalar seam corrupted separately
must force nonzero exit; this detects artifact corruption, not
mathematical error) and code content teeth (load-bearing constants
corrupted in a scratch copy of the leg's own source must be refused by
the content checks: the conductor constant by its derivation from the
L328 citation pin, the prefix multiplier by every actual transition,
the ESS multiplier by the computed \((6n)^{3n}(r+1)\) instantiation,
the rank by the exact elimination, the unit-gap cap by the recomputed
spine cap, the \(s=0\) conductor by the actual \(s=0\) events).  The
L328 citation pin itself (360, exponent 143/10) is out of tooth scope
by design and is checked by the reader against L328's statement.

Re-run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/degenerate_tree/main.py
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/degenerate_tree/mutation_audit.py
```

## Separate route-level coefficient-bound defect

The lemma deliberately takes a separate bound \(|s|\leq S\) as a
hypothesis, because the tempting direct implication
\[
y\leq B,\qquad 3^b2^t\leq2^cBD
\qquad\Longrightarrow\qquad |s|\leq B+2^c
\]
is false.  The exact event
\[
(A',K')=(5,3),\ (A,K)=(8,5),\ B=2,\ c=2,\ 
\sigma=1,\ b=1,\ t=5,\ y=1
\]
has \(D'=5,D=13\), \(3^b2^t=96\leq104=2^cBD\), but
\[
s=(1\cdot5-96)/13=-7,\qquad |s|=7>B+2^c=6.
\]
This is an exact arithmetic counterexample to the *stated bound*, not
to the finite-coefficient mechanism.  The companion author-grade
candidate proof
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/conductor_monotonicity_lemma|conductor_monotonicity_lemma]]
establishes \(D'<D\) on the full chronological route spine, using L328
plus an exact rational-interval finite certificate.  Conditional on
that candidate surviving independent audit, the triangle inequality
gives the repaired uniform bound
\[
|s|\leq B+2^cB=B(1+2^c),
\]
and the entire proof above works verbatim with that value of \(S\).
Thus the wide window \(3^b2^t\leq2^cBD\) stands with the repaired
constant.  The narrower window \(3^b2^t\leq2^cD\) would
recover \(S=B+2^c\), but that route too consumes the companion's
\(D'\leq D\) — the honest triangle bound is
\(|s|\leq yD'/D+2^c\), and without conductor growth the \(D'/D\)
factor is unbounded a priori.  Neither window shape escapes the
conductor-growth dependency, and the false bound \(B+2^c\) must never
be paired with the wide window.

## Candidate route corollary

Combining this lemma with the companion conductor-growth candidate
gives the route's abstract arithmetic conclusion.  For every fixed
\(B\ge1,c\ge0\), only finitely many chronological rungs admit a sign
\(\sigma\), indices \(b,t\ge0\), and canonical representative
\[
 1\le y=[\sigma3^b2^t(D')^{-1}]_D\le B,\qquad
 3^b2^t\le2^cBD.
\]
Indeed (M1) of the companion lemma supplies
\(S=B(1+2^c)\).  The nondegenerate events number at most
\[
 8B^2(1+2^c)\exp(24^{12}\cdot7),
\]
and all degenerate events lie in the explicit finite prefix
\(K\le g(B,B(1+2^c))\).  Thus the minimum canonical representative
over the full initial-anchor joint window tends to infinity along the
route spine.  This corollary is still author-grade, inherits L611's
tier-0 import standing, and says nothing about which of these abstract
windows are realized by a fixed divergent orbit; that is the item-5
inventory wall.  Its scope bar is sharper still: the route page's
anchor-barrier section records that at *translated* windows (anchor
\(t_0\) unbounded) the conclusion itself fails, so the corollary is a
statement about initial-anchor windows and about nothing else.
