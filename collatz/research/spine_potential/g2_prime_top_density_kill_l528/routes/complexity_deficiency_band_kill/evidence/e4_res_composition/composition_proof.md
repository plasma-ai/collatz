---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/composition_proof
title: Exact composition obstruction
desc: |
  Candidate proof, awaiting adversarial audit: the recovered (RES)
  sawtooth generator's rho profile grows on the order of sqrt(N), so
  it never satisfies Lane A's log-bounded-rho hypothesis — the
  proposed composition with the band kill is dead by profile
  mismatch, independently of the schedule's measured factor
  complexity.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# Exact composition obstruction

***

**Ladder label: candidate proof awaiting adversarial audit.**

Let \(O\) be the number of `1` symbols and \(N\) the total number of
symbols in the exact infinite generator implemented by
`lane_a_probe.py`.  Write

\[
A=3^O/2^N=2^\rho,\qquad \lambda=\log_2(3/2).
\]

If \(E=N-O\), then
\(\rho=(\log_2 3-1)O-E\), exactly the route coordinate written in
odd/even-step clocks.  If \(j\) is the block index, then \(j\le E\).
Consequently Lane A's required bound
\(\rho_j\le c\log_2(j+2)+K\) would imply the weaker bound
\(\rho\le c\log_2(E+2)+K\).  It is therefore enough to refute the latter.

In a climb, one chunk `1^u 0` changes \(\rho\) by
\(u\lambda-1\).  The generator has \(u\ge2\), hence every chunk raises
\(\rho\) by at least
\[
\delta=2\lambda-1=\log_2(9/8)>0.
\]

Consider a cycle with real target \(T\) and put \(t=\lfloor T\rfloor\).
Before the final climb chunk, \(\rho\le t\).  Its cap is

\[
u=\max\{2,\operatorname{bitlength}(\lfloor27A\rfloor)-1\}\le t+4,
\]

because \(A\le2^t\) there and
\(27A<27\cdot2^t<2^{t+5}\).  The cycle starts just after a tame trough
and the reset `10`, where \(3/2<A\le3\), so its starting \(\rho\) is
bounded absolutely.  Since each chunk raises \(\rho\) by at least
\(\delta\), there are \(O(t)\) chunks; each has at most \(t+5\)
symbols.  Thus the climb has \(O((T+1)^2)\) symbols.  The final
overshoot satisfies

\[
t<\rho_{\rm peak}\le t+(t+4)\lambda-1<2t+3,
\]

so the descent and reset cost only \(O(T+1)\).  A whole cycle therefore
has length \(O((T+1)^2)\), with an absolute constant.

The target update is
\(T_{r+1}\ge(5/4)T_r\).  Hence
\(T_j\le(4/5)^{r-j}T_r\), and at the \(r\)-th peak

\[
N_r=O\!\left(\sum_{j\le r}(T_j+1)^2\right)=O(T_r^2),
\qquad
\rho_r>\lfloor T_r\rfloor\ge T_r-1.
\]

Since \(E_r\le N_r\),

\[
\frac{\rho_r}{\log_2(E_r+2)}
\ge \frac{T_r-1}{O(\log T_r)}\longrightarrow\infty.
\]

Therefore no constants \(c,K\) give the eventual log-bounded-\(\rho\)
profile required by Lane A.  This theorem kills the proposed
composition with the recovered sawtooth irrespective of the sawtooth's
factor complexity.  It does **not** kill the sawtooth as a word-level
`(RES)` countermodel and does not alter Lane A on its actual
log-bounded target class.

The `+1` sign-site of Lane A is unchanged: its route argument uses the
plus-lane FLOOR bank to turn a fixed realizer into a value pin.  The
present obstruction occurs earlier—the recovered word does not satisfy
the profile hypothesis to which that sign-sensitive implication applies.
