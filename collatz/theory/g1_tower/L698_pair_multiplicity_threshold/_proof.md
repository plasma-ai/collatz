---
name: theory/g1_tower/L698_pair_multiplicity_threshold/_proof
desc: |
  Proof of L698: the first-anchor deficit coefficient, the exact
  power threshold, and the bounded seed-series upgrade making the
  single-run ladder super-critical in the full deficit.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-07-31T23:25:09Z
---

# theory/g1_tower/L698_pair_multiplicity_threshold/_proof

[[theory/g1_tower/L698_pair_multiplicity_threshold/_index|..]]

***

Fix integers `D,g,k>=1`, put `d_m=D2^m`, and consider

\[
W^{(k)}_{D,g}=\prod_{m\ge0}(1^{d_m}0^g)^k.
\]

At the first anchor of level `m`, the number of earlier ones and the start
time are

\[
O_m=k(d_m-D),\qquad t_m=k(d_m-D)+kmg.
\]

Therefore the carry-free deficit proxy is

\[
\begin{aligned}
\widehat\delta_m
 &=\lfloor O_m\log_2 3\rfloor-t_m-d_m\\
 &=d_m\{k(\log_2 3-1)-1\}+O_{D,g,k}(m).             \tag{1}
\end{aligned}
\]

The later copies of the same level add, per copy,
`d_m(log_2 3-1)-g` up to the harmless floor error; this is eventually
positive.  A subwindow beginning inside a run is no worse than its maximal
run, by the same `log_2 3>1` floor step.  Hence the sign in (1) classifies
all cofinal one-windows.

Now

\[
k(\log_2 3-1)>1
\quad\Longleftrightarrow\quad
3^k>2^{k+1}.                                         \tag{2}
\]

For `k=1`, (2) is false because `3<4`; for `k=2`, it is true because
`9>8`.  The quotient `3^k/2^(k+1)` is multiplied by `3/2>1` when `k`
increases, so (2) holds exactly for `k>=2`.

If `k>=2`, (1) tends to `+infinity`.  Since the exact deficit satisfies
`delta>=delta_hat` (the carry is nonnegative), every cofinal all-one
window has `delta->+infinity`.  Thus `limsup(-delta)=-infinity`, in
particular the word is sub-critical.

It remains to show that the negative sign for `k=1` is not an artifact of
discarding the carry.  The single-run word has one-density tending to one:
`O_t=t-O(log t)`.  Consequently its real nonnegative seed partial sums

\[
S_t=\sum_{j<t}\omega_j2^j3^{-O_{j+1}}
\]

are bounded.  Indeed the summand is
`(2/3)^{j(1-o(1))}` and is dominated, from some point on, by a fixed
geometric sequence; the finite prefix is harmless.  With

\[
\Lambda_t=3^{O_t}(1+S_t),
\]

the exact deficit obeys

\[
\delta(t,d)
 \le \widehat\delta(t,d)+\log_2(1+S_\infty)+1.       \tag{3}
\]

For `k=1`, (1) tends to `-infinity`, so (3) gives
`delta->-infinity` along the maximal runs.  Therefore
`limsup(-delta)=+infinity`, the exact super-critical condition.

This proves the equivalences and the asserted minimality.  The only role of
the `+1` sign in this geographic statement is the nonnegative carry, or
equivalently the factor `1+S_t` in (3); no digit-forcing conclusion is made.
