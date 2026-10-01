---
name: research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/proof_audit
title: Candidate derivation of the band form (tier-0 lead record)
desc: |
  Four-step candidate derivation of the band form; the only
  non-word import is L581's existing L326(iii)/L325(c) bridge.
  Tier-0 lead record.
tags: []
sources: []
created: 2026-07-29T20:30:01Z
updated: 2026-07-29T20:30:01Z
---

# Candidate derivation of the band form (tier-0 lead record)

***

Fix a positive shortcut orbit tail and \(W\). Write
\(A(N)=3^{O(N)}/2^N\), \(T_W=\{N\ge1:A(N)\le2^W\}\), and
\[
J=\{j\ge0:w_j=1,\ A(j)\le2^W\}.
\]
Assume the orbit is divergent and \(T_W\) is infinite.

1. **\(J\) is infinite.** A positive integer orbit has infinitely many odd
   steps: an eventually all-even positive orbit would decrease forever in
   the positive integers. From any \(N\in T_W\), all steps before the next
   odd time \(j\ge N\) are even, so \(A(j)\le A(N)\le2^W\). If \(J\) were
   finite, no sufficiently late tame time could have such a next odd time.

2. **\(\limsup_N A(N)=\infty\).** Divergence makes the orbit
   non-eventually-periodic and hence its positive values pairwise distinct.
   L326(iii), transported by the exact L325(c) factorization as in L581's
   own proof, makes the odd-point ratio unbounded. The tail multiplier
   \(A\) is that ratio up to one fixed positive initial factor.

3. **The increment band is infinite.** Suppose
   \(T_{W+1}\setminus T_W=\{N:2^W<A(N)\le2^{W+1}\}\) were finite. By step 2
   there are arbitrarily late times above \(2^{W+1}\), and by the
   infinitude of \(T_W\) there is a later time at or below \(2^W\). At the
   first downward exit from above \(2^{W+1}\), the step cannot be odd
   (an odd step multiplies \(A\) by \(3/2\)); it is even and halves \(A\).
   Its landing therefore lies in \((2^W,2^{W+1}]\), a late band time,
   contradiction.

4. **Full-limit escape on the band.** At any band time \(N\), every
   \(j\in J\cap[0,N)\) obeys \(A(j)\le2^W<A(N)\), so it is counted by
   \(\nu(N)\). Since \(J\) is infinite,
   \[
   \nu(N)\ge |J\cap[0,N)|\longrightarrow\infty
   \]
   as \(N\to\infty\) through the band. Each corresponding summand of
   \(S(N)\) is \(A(N)/(3A(j))>1/3\), hence
   \(S(N)>\nu(N)/3\to\infty\).

The only non-word input is exactly the one used by L581: step 2's
L326(iii)/L325(c) value-growth bridge. The periodic \((10)^\infty\) control
in `probe.py` shows that deleting it is invalid.
