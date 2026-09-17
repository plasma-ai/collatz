---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/conductor_monotonicity_lemma
desc: |
  Candidate lemma (tier 0, route-resident, computer-assisted): the
  conductors D_j = |2^A_j - 3^K_j| strictly increase along the
  chronological Stern-Brocot spine of log2(3); consequently the route's
  window hypotheses imply the repaired uniform coefficient bound
  |s| < B(1+2^c), replacing the refuted B+2^c.  Finite half: 649 rungs
  by exact rational-interval certificates; infinite tail: L328 plus an
  exact base inequality and ratio induction.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-07-31T05:30:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/conductor_monotonicity_lemma

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/_index|..]]

***

# Candidate lemma: strict conductor growth on the route spine

**Ladder label:** route-resident supporting lemma, tier-0
computer-assisted candidate proof awaiting independent adversarial audit.  It
consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1).

## Statement

On the chronological Stern--Brocot spine of
\(\alpha=\log_2 3\) generated from the active bounds \((1,1),(2,1)\),
put
\[
 D_j=|2^{A_j}-3^{K_j}|.
\]
Then \(D_j>D_{j-1}\) for every pair of consecutive generated rungs.
Consequently the ESS route's window hypotheses
\[
 1\le y\le B,\qquad 3^b2^t\le 2^cBD
\]
imply the valid uniform coefficient bound
\[
 |s|=\frac{|yD'-\sigma3^b2^t|}{D}
 <B+2^cB=B(1+2^c). \tag{M1}
\]
The bare bound \(B+2^c\) is false for this window (see the
degenerate-tree lemma's counterexample); \(S=B(1+2^c)\) replaces it
without narrowing the window.

## Analytic criterion

Write \(P=(A',K')\) for the preceding rung and \(R=(d,q)\) for the
other, older active boundary.  The next rung is \(P+R=(A,K)\), so
\[
 K=K'+q,\qquad 0<q<K'. \tag{M2}
\]
For a vector \(V=(a,k)\), put
\(u(V)=a\log2-k\log3\).  The active boundaries bracket \(\alpha\)
and have determinant one.  Hence their rational distance is the
reciprocal product of their denominators, and every active boundary in
this comparison satisfies
\[
 |u(V)|<\log2<1. \tag{M3}
\]
Moreover
\[
 |2^a-3^k|=3^k|e^{u(V)}-1|.
\]
For \(|v|<\log2\), elementary integration of \(e^x\) gives
\[
 \frac{|v|}{2}<|e^v-1|<2|v|. \tag{M4}
\]
L328 gives, at the current rung,
\[
 |u(A,K)|=K\log2\left|\frac AK-\alpha\right|
 >\frac1{720K^{133/10}}. \tag{M5}
\]
Combining (M3)--(M5) yields the sufficient condition
\[
 \frac D{D'}>
 3^q\frac{|u(A,K)|}{4|u(A',K')|}
 >\frac{3^q}{2880K^{133/10}}>1. \tag{M6}
\]
If \(n=\operatorname{bitlength}(K)\), then
\[
 10q>120+133n \tag{C}
\]
implies the last inequality: \(3^{10q}>2^{10q}\),
\(2880^{10}<2^{120}\), and \(K^{133}<2^{133n}\).

## Why criterion (C) holds on the infinite tail

Apply L328 also to the older active boundary \(R=(d,q)\).  Since
\(\alpha\) lies strictly between \(R\) and \(P\),
\[
 \frac1{360q^{143/10}}
 <\left|\alpha-\frac dq\right|
 <\frac1{qK'}.
\]
Therefore \(K'<360q^{133/10}\), and (M2) gives
\[
 K<720q^{133/10}. \tag{M7}
\]
For every \(n\ge201\), the exact integer inequality
\[
 720^{10}(120+133n)^{133}
 <10^{133}2^{10(n-1)} \tag{M8}
\]
holds.  At \(n=201\) this is a direct integer comparison in the
certificate.  It persists from \(n\) to \(n+1\): the left-side ratio
is less than
\((201/200)^{133}<3\), while the right-side ratio is \(2^{10}=1024\).
If \(K\) has bit length \(n\), then \(K\ge2^{n-1}\).  Combining (M7)
and (M8) forces \(q>(120+133n)/10\), which is (C).  Thus (M6) proves
strict conductor growth at every rung with \(K\ge2^{200}\).

## Exact finite certificate

It remains to certify the finite spine prefix ending at its first rung
with \(K\ge2^{200}\).  The leg at
`evidence/conductor_monotonicity/main.py` under this route does this
without floating point:

1. It encloses \(\log2=2\operatorname{atanh}(1/3)\) and
   \(\log3=2\operatorname{atanh}(1/2)\) by positive rational series.
   Each of 2,200 terms is rounded outward at scale \(10^{1000}\), and
   the omitted tail is bounded by the exact geometric majorant
   \[
   \frac{2d^2}{(2N+1)(d^2-1)d^{2N+1}},\qquad d=3,2.
   \]
2. Those intervals decide every sign of
   \(A\log2-K\log3\), hence certify all 649 chronological rungs through
   the first 201-bit denominator.  Any interval meeting zero makes the
   driver fail.
3. Of the 648 transitions, 634 satisfy (C) by integer arithmetic.
   The remaining 14 are initial transitions, all with \(K\leq359\), so
   the direct comparison of \(|2^A-3^K|\) as arbitrary-precision
   integers is genuinely affordable at every one of them — the
   certificate's direct branch never reaches its own containment guard.
4. Every criterion transition inside the exact-integer prefix
   \(K\leq200000\) (thirty transitions) is redundantly cross-checked by
   the same direct integer comparison, so the two certification modes
   are verified against each other on their overlap.
5. The driver checks (M8) at \(n=201\) and the exact ratio inequalities
   that propagate it to every \(n>201\).
6. Every criterion constant is re-derived at run time from the single
   L328 citation pin (360, exponent 143/10): \(720=2\cdot360\) with
   \(\log2>1/2\) certified from the run's own enclosure, the exponent
   absorption \(133=143-10\), and the exact covering inequality
   \(2^{120}>2880^{10}\).

The output therefore certifies the finite half of the proof; the
preceding analytic argument proves the infinite tail.

`evidence/conductor_monotonicity/mutation_audit.py` carries two
distinct kinds of tooth, reported separately: fixture teeth (a
pre-registration tamper detector — every precision, threshold,
criterion, count, and tail-entry seam corrupted separately in the
fixture must force nonzero exit; this detects artifact corruption, not
mathematical error) and code content teeth (each derived constant
corrupted in a scratch copy of the leg's own source must be refused by
the derivation checks: \(720\to72\) asserts an L328 ten times stronger
than the cited row, \(120\to12\) breaks the covering inequality,
\(133\to13\) breaks the exponent absorption, \(10\to1\) breaks the
tenth-power scale).  The L328 citation pin itself (360, 143/10) is out
of tooth scope by design and is checked by the reader against L328's
statement.

As a structurally different finite-prefix check,
`evidence/conductor_monotonicity/crosscheck.py` reconstructs \(\log3\)
from
\[
\log3=2\operatorname{atanh}(1/3)+2\operatorname{atanh}(1/5)
\]
rather than the primary leg's \(2\operatorname{atanh}(1/2)\).
At a different scale and truncation it reproduces all 648 transition
records; the SHA-256 of the compact JSON serialization of the computed
records is
`8ab253d3b55a8767568b7948c9f2cc6f87148054beb406781c15e0adb897b471`.

Re-run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/conductor_monotonicity/main.py
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/conductor_monotonicity/mutation_audit.py
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/conductor_monotonicity/crosscheck.py
```

## Scope and audit risk

This is an author-grade computer-assisted proof, not an independently
verified theorem.  Its highest-risk steps are the fixed-point logarithm
interval construction, the passage from the determinant-one bracket to
(M3) and (M7), and the exponent bookkeeping in (C)/(M8).  No claim about
conductor growth outside this particular chronological spine is made,
and no novelty claim is attached to the lemma; strict conductor growth
of this kind is the sort of statement that follows routinely from any
effective irrationality measure, and a source check is owed at any
promotion past tier 0.
