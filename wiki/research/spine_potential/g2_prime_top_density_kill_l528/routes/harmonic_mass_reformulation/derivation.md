---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/harmonic_mass_reformulation/derivation
title: The bridge derivation tested by the harness
desc: |
  The four-line proof that a divergent tail with distinct selected odd
  points of divergent reciprocal sum places those points, past a finite
  prefix, in S_B for every B, so every S_B has divergent reciprocal sum
  -- no estimate of B, no uniform stopping time, no H2 input -- plus a
  synthetic lower-mechanical model of hypotheses 1 and 3 (dip
  distinctness, hypothesis 2, not argued).
tags: []
sources: []
created: 2026-07-30T10:25:06Z
updated: 2026-10-07T22:35:39Z
---

# The bridge derivation tested by the harness

***

This is tier-0 lead evidence, not a claim of record.

Let \((x_k)_{k\ge0}\) be one forward tail of the shortcut map.  Assume:

1. \(x_k\to\infty\);
2. the selected odd tail points are pairwise distinct;
3. their reciprocal sum diverges.

Fix \(B\).  By (1), the set of indices \(k\) for which \(x_k<B\) is finite.
Choose \(K\) after its last member.  If \(k\ge K\), the forward orbit of
\(x_k\) is exactly \((x_{k+t})_{t\ge0}\), and all those values are at least
\(B\).  Hence \(x_k\in S_B\).  The selected odd points after \(K\) are
distinct members of \(S_B\); deleting the finite prefix does not change
divergence, so

\[
\sum_{n\in S_B}\frac1n
\;\ge\;
\sum_{\substack{k\ge K\\x_k\ {\rm selected\ odd}}}\frac1{x_k}
=\infty.
\]

No estimate of \(B\), no uniform stopping time, and no H2 hypothesis is used.
The input carrying real content is assumption (3), supplied in the intended
composition by L325(e) (proved, tier 1) only for a divergent orbit with
infinitely many \(W\)-tame times (the FaceDIV CT conjunct).  L683 (proved,
tier 0) makes the odd-point reciprocal sum converge on every divergent orbit,
so no divergent orbit satisfies (3) and the bridge holds vacuously (the
route's standing records this).  The all-odd mutation control of the evidence
(`evidence/main.py`) shows that growth and eventual \(S_B\)-membership alone
do not imply (3).

For the synthetic lower-mechanical harness, write
\(A_N=3^{O_N}/2^N\) and use the exact \(U=x+1\) recurrence.  For each shift,
\(1/3<A_N<3\).  If the monotone even-carry product \(Q_N\) were bounded,
\(U_N=U_0A_NQ_N\) would be bounded, whereas infinitely many zero letters
would multiply \(Q\) by a fixed factor greater than one.  Thus \(Q_N\to
\infty\), and the lower bound on \(A_N\) gives \(x_N\to\infty\).  On each
completed zero block ending at dip \(v\), the block's pre-step values are
\(U=2^jv+1\) for \(j=1,\dots,L\), with \(L\) the block's length, so
\(\log q_{\rm block}<\sum_j 1/(2^jv)\le 1/v\le 2/v\); the harness checks
\(q_{\rm block}-1\le 2/v\) exactly on every completed block of its
templates.  Therefore
\(\log Q\to\infty\) forces divergence of the reciprocal sum over these dips,
which are selected one-letters.  This supplies a synthetic model of
hypothesis 1 and of a divergent reciprocal sum over dip occurrences, without
claiming that it is an integer orbit.  Pairwise distinctness of the dips
(hypothesis 2), which would make that sum hypothesis 3, is not argued here
and the harness does not check it.
