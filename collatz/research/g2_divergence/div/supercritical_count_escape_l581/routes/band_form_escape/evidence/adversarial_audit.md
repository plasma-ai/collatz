---
name: research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/adversarial_audit
title: Adversarial audit of the band-form sharpening
desc: |
  Adversarial re-derivation of the band form from live L325(a) and
  L326(iii): tail shift, arbitrary-M quantifier, band endpoints,
  strictness, empty-count edge. No gap found; author-side pass only.
tags: []
sources: []
created: 2026-07-29T20:30:01Z
updated: 2026-07-29T20:30:01Z
---

# Adversarial audit of the band-form sharpening

***

Tier-0 candidate proof only.  The imported rows and their live tiers are
L325(a), tier 1, and L326(iii), tier 0.  No claim tier is changed here.

## Exact candidate statement

Fix a tail of a positive shortcut orbit and a real (in particular integer)
\(W\).  Put
\[
A(N)=3^{O(N)}/2^N,\quad
T_W=\{N\ge1:A(N)\le2^W\},
\]
\[
J=\{j\ge0:w_j=1,\ A(j)\le2^W\}.
\]
If the orbit is not eventually periodic and \(T_W\) is infinite, then
\[
B_W:=T_{W+1}\setminus T_W
=\{N:2^W<A(N)\le2^{W+1}\}
\]
is infinite and, in the full limit \(N\to\infty\) through \(B_W\),
\[
\nu(N)\ge |J\cap[0,N)|\longrightarrow\infty,\qquad
S(N)>\nu(N)/3\longrightarrow\infty
\]
once \(\nu(N)>0\).  The last qualification only excludes the vacuous early
case \(S=\nu=0\); it has no effect on the limit.

## Short dependency chain

1. **Odd tame indices are infinite.**  A positive integer orbit cannot have
   an all-even tail, since that would be a strictly decreasing infinite
   sequence of positive integers.  Given \(N\in T_W\), let \(j\ge N\) be
   the next odd-step index.  All intervening steps are even, so
   \(A(j)\le A(N)\le2^W\), hence \(j\in J\).  If \(J\) were finite, choosing
   \(N\in T_W\) beyond its maximum would contradict this construction.

2. **The multiplier is unbounded above.**  Non-eventual-periodicity gives
   pairwise distinct positive orbit values by L325(a).  Start at the first
   odd point \(t_0\) of the tail.  At its \(p\)-th later odd point, the
   multiplier from \(t_0\) is exactly
   \[
   R_p=3^p/2^{e_p}.
   \]
   L326(iii) gives an unbounded subsequence of these \(R_p\).  Passing from
   \(t_0\) back to the original tail origin multiplies all of them by the
   single fixed positive number \(A(t_0)\).  Hence
   \(\limsup_N A(N)=\infty\).

3. **Every arbitrarily late high-to-tame passage lands in the band.**  Given
   any time bound \(M\), step 2 supplies \(N_1>M\) with
   \(A(N_1)>2^{W+1}\), and the infinitude of \(T_W\) supplies
   \(N_2>N_1\) with \(A(N_2)\le2^W\).  At the last time \(t<N_2\) above
   \(2^{W+1}\), the next step cannot be odd, since an odd step multiplies
   \(A\) by \(3/2\).  It is even, so
   \[
   2^W<A(t+1)=A(t)/2\le2^{W+1}.
   \]
   Thus \(t+1\in B_W\) and \(t+1>M\).  Since \(M\) was arbitrary, \(B_W\)
   is infinite.

4. **Every band endpoint reads the whole tame prefix.**  If \(N\in B_W\)
   and \(j\in J\cap[0,N)\), then
   \(A(j)\le2^W<A(N)\), so \(j\) is counted by \(\nu(N)\).  Therefore
   \[
   \nu(N)\ge|J\cap[0,N)|.
   \]
   The right side tends to infinity for *every* \(N\to\infty\), since \(J\)
   is infinite, proving the full-limit claim on \(B_W\).  Each of the
   \(\nu(N)\) strict supercritical summands in \(S(N)\) is
   \(A(N)/(3A(j))>1/3\), giving the mass conclusion.

## Refutation-first checks

- **Quantifier order:** the construction in step 3 works after every \(M\);
  it proves an infinite/unbounded band, not merely one crossing.
- **Tail normalization:** the first-odd-time shift contributes one fixed
  positive multiplier, so it preserves unboundedness.  No equality between
  differently based multipliers is silently asserted.
- **Boundary strictness:** the landing is strictly above \(2^W\) because
  its predecessor is strictly above \(2^{W+1}\), and is at most
  \(2^{W+1}\) by lastness.  These are exactly the set-difference
  boundaries.
- **Jump size:** the factor-two width is load-bearing.  The exhaustive
  mutation in `probe.py` finds the legal half-bit jump
  \(3/2\mapsto3/4\), which skips a narrower proposed landing band.
- **Orbit input:** removing non-eventual-periodicity is invalid.  The
  periodic \((10)^\infty\) control has \(T_0\) infinite but only finitely
  many \(B_0\)-times.
- **Empty-count edge:** \(S>\nu/3\) is used only after
  \(|J\cap[0,N)|\ge1\); the full-limit conclusion guarantees this
  eventually.

No unsupported inference was found.  The candidate is a strict strengthening
of L581's filed limsup conclusion and a substantial simplification of its
three-case proof, but it does not provide the open H2 cap and hence does not
close the DIV face.
