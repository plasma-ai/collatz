---
name: research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/README
title: 'Independent fresh-context pass: L581 `band_form_escape`'
desc: Independent conditional-statement verification; the band-form escape proof audit and the rerun recipe for verify_band_form.py kept beside it.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-09-05T00:54:50Z
---

# Independent fresh-context pass: L581 `band_form_escape`

***

## Result

No refuting defect was found in the frozen route candidate.  The four-step
argument is complete after making one boundary convention explicit:
\(S(N)>\nu(N)/3\) holds whenever \(\nu(N)>0\), hence at every sufficiently
late increment-band time.  At an early band time with \(\nu(N)=0\), both
sides are zero; the route's phrase “along it—in full limit” does not require
strictness at that vacuous finite prefix.

This is a verifier product only.  It mints no claim and changes no corpus
standing.

## Exact statement audited

Fix a tail origin \(r\) of a positive shortcut-\(T\) orbit and a fixed
\(W\) in the route's tail-window frame.  With

\[
A(N)=\frac{3^{O(N)}}{2^N},\qquad
T_W=\{N\geq1:A(N)\leq2^W\},
\]

put

\[
B_W=T_{W+1}\setminus T_W
   =\{N\geq1:2^W<A(N)\leq2^{W+1}\},
\quad
J=\{j\geq0:w_j=1,\ A(j)\leq2^W\}.
\]

If the orbit is not eventually periodic and \(T_W\) is infinite, then
\(B_W\) is infinite and, as \(N\to\infty\) through \(B_W\),

\[
\nu(N)\geq |J\cap[0,N)|\longrightarrow\infty,\qquad
S(N)>\frac{\nu(N)}3\longrightarrow\infty.
\]

The argument uses only the positive threshold \(2^W\); the harness tests the
integer widths used by the corpus.

## Independent derivation

1. **The imported ratio really is unbounded.**  By L325(a), a
   non-eventually-periodic positive orbit has pairwise distinct values, so
   L326(iii) applies to its odd points.  For each \(p\geq2\), it supplies
   some \(q_p<p\) with

   \[
   R_{q_p}\geq
   \frac{3p-5}
        {x_0(10/9)e^{1/3}(3p-2)^{1/9}}.
   \]

   For \(p\geq2\), \(3p-5\geq p/2\) and \(3p-2\leq3p\).  Thus the right
   side is at least a fixed positive constant times \(p^{8/9}\), and is
   unbounded.  This inference needs neither an optimizer limit nor a
   monotonic choice of \(q_p\).

2. **Tail transport has no off-by-one loss.**  Let \(t_0\geq r\) be the
   first odd-step time at or after the chosen tail origin, and put
   \(d=t_0-r\).  If \(e_p\) shortcut steps carry the odd point at \(t_0\)
   to its \(p\)-th successor odd point, exactly \(p\) of those steps are
   odd.  Multiplicativity of the linear coefficient gives

   \[
   A_r(d+e_p)
      =A_r(d)\frac{3^p}{2^{e_p}}
      =A_r(d)R_p.
   \]

   The fixed factor \(A_r(d)>0\), so Step 1 implies
   \(\limsup_N A_r(N)=\infty\).  This is exactly the L325(c)/L326(iii)
   bridge named by the route, not a new orbit theorem.

3. **\(J\) is infinite.**  A positive integer orbit cannot have an all-even
   tail: repeated halving would give an infinite strictly decreasing
   sequence of positive integers.  For \(N\in T_W\), let \(j\geq N\) be
   the next odd-step index.  All steps \(N,\ldots,j-1\) are even, hence
   \(A(j)\leq A(N)\leq2^W\) and \(j\in J\).  If \(J\) were finite, an
   element of the infinite (therefore unbounded) set \(T_W\) beyond
   \(\max J\) would contradict this construction.

4. **Arbitrarily late passages land in the factor-two band.**  Given any
   time bound \(M\), Step 2 gives \(N_1>M\) with
   \(A(N_1)>2^{W+1}\).  Since \(T_W\) is infinite, choose
   \(N_2>N_1\) with \(A(N_2)\leq2^W\).  Let \(t<N_2\) be the last index
   with \(A(t)>2^{W+1}\).  Then \(A(t+1)\leq2^{W+1}\).  The step at \(t\)
   cannot be odd, because that would multiply \(A(t)\) by \(3/2\) and
   remain above the upper endpoint.  It is even, so

   \[
   2^W< A(t)/2=A(t+1)\leq2^{W+1}.
   \]

   Consequently \(t+1\in B_W\) and \(t+1>M\).  The arbitrary-\(M\)
   formulation avoids any hidden claim that separately chosen crossings
   are disjoint and proves \(B_W\) infinite directly.

5. **The escape is a full limit.**  At every \(N\in B_W\) and every
   \(j\in J\cap[0,N)\),

   \[
   A(j)\leq2^W<A(N),
   \]

   so \(j\) is counted by \(\nu(N)\).  Because \(J\) is infinite, its
   monotone prefix count tends to infinity along every unbounded sequence
   of band times.  Hence

   \[
   \nu(N)\geq|J\cap[0,N)|\to\infty.
   \]

   Each of the \(\nu(N)\) summands defining \(S(N)\) is
   \(A(N)/(3A(j))>1/3\).  Therefore \(S(N)>\nu(N)/3\) once
   \(\nu(N)>0\), which holds on a cofinite subset of \(B_W\).

## Refutation attacks

- **Tail-shift/off-by-one attack:** discharged by the exact
  \(A_r(d+e_p)=A_r(d)R_p\) identity above and independently recomputed by
  the harness using Syracuse valuations.
- **Quantifier attack on “infinitely many crossings”:** discharged with
  the arbitrary-\(M\) construction in Step 4; no choice of disjoint
  passages is assumed.
- **Endpoint attack:** the upper endpoint is closed because the last high
  step may land exactly at \(2^{W+1}\); the lower endpoint is open because
  halving a value strictly above \(2^{W+1}\) stays strictly above \(2^W\).
- **Empty-count/strictness attack:** this finds the only necessary
  qualification.  If \(\nu=0\), then \(S=0\), not \(S>0\).  Since
  \(|J\cap[0,N)|\to\infty\), it affects only a finite initial part and not
  the candidate's full-limit assertion.
- **Hypothesis deletion attacks:** the exact periodic control
  \((10)^\infty\) has \(T_0\) cofinite but \(B_0=\{1,3\}\); hence
  non-eventual-periodicity is load-bearing.  Replacing the factor-two band
  by a half-bit band is refuted by the exact transition
  \(3/2\mapsto3/4\), which jumps \((1,\sqrt2]\).
- **Finite counterexample search:** no failure occurred in the bounded
  direct-orbit domain stated below.  This is corroboration, not the proof
  of the global hypothesis.

## Dependency and frozen-input check

The verdict-time live ledger snapshot used for Subject 2 records L325 and L326
as proved and without stale markers.  The verifier harness reads their frozen
cards, the L581 card, and the route card from a `git archive` extraction of
commit `dc7eab8c759a9aad567565a1301e03056373abae`, compares each with its
bytes at that commit through `git show`, and checks their load-bearing
carrier sentences.  L325(a) and L326(iii) are the only imported mathematical
results in the independent derivation; L325(c) supplies the named
factorization bridge.

## Harness

The normal run uses actual integer orbits, not the author's all-word
bit-mask enumeration.  It checks seeds \(1\) through \(1023\), tail offsets
\(0\) through \(8\), 112 audited steps plus 128 lookahead steps, and
integer \(W\in[-4,4]\).  Every load-bearing comparison uses Python
integers or `fractions.Fraction`; there are no floats or random samples.

From the repository root, use `<frozen-input-tree>` for a `git archive`
extraction of commit `dc7eab8c759a9aad567565a1301e03056373abae` (the
frozen cards sit under `math/` at that commit):

```sh
python3 \
  collatz/research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/verify_band_form.py \
  --root <frozen-input-tree> \
  --max-seed 1023 --steps 112 --max-tail 8 --lookahead 128 \
  --W-min -4 --W-max 4
```

Negative control:

```sh
python3 \
  collatz/research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/verify_band_form.py \
  --root <frozen-input-tree> \
  --max-seed 1 --steps 8 --max-tail 0 --lookahead 16 \
  --W-min 0 --W-max 0 --negative-control
```
