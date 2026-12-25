---
name: theory/g1_tower/L15006_free_ramp_constant_windows/evidence
desc: |
  Exact checks for L15006: the closed form of L12060 at m = 0, the
  exact valuation of the shortened ladder on starts built to follow
  it, with a control below the window condition, the free-ramp bounds
  on least followers, the sign of the quadratic of clause (3), and
  the constants c* and R_0.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/L15006_free_ramp_constant_windows/evidence

[[theory/g1_tower/L15006_free_ramp_constant_windows/_index|..]]

[[theory/g1_tower/L15006_free_ramp_constant_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15006_free_ramp_constant_windows/evidence/main.py

Both runs take a few seconds; `--quick` runs the same checks on
smaller grids. The program
uses the standard library and the repository's checker. All
arithmetic is exact: Python integers and fractions, with
$\alpha=\log_23$ held in the rational enclosure
$1.5849625007<\alpha<1.5849625008$, which the program proves from
series bounds on $\ln2$ and $\ln3$. A quantity of the form
$p+q\alpha$ is compared at both ends of the enclosure.

**What is checked.**

- The closed form: $V-H_{up}-1$ of
  [[theory/g1_tower/L12060_finite_ladder_source_height/_index|L12060]]
  at $m=0$ equals $\Phi(d,\kappa,n)$ as an exact pair (constant,
  coefficient of $\alpha$) for $3\le d\le30$, $1\le\kappa\le4$,
  $1\le n\le30$; on the same grid $J=2n+2$ exceeds the window
  condition by $1+\kappa n(n+1)/2$, and the least admissible
  $J\ge1$ is at least $n+2$.

- The core of clause (2). For $3\le d\le8$, $1\le\kappa\le3$,
  $1\le n\le5$ and $J$ the least admissible window or $2n+2$, starts
  $X$ are built that follow the ladder for exactly $J$ runs and then
  three random runs: the least such start and two larger members of
  its class modulo $2^L$. For each, the integers $\beta_k$ have the
  stated binary and ternary valuations and norm, and the number
  $N=3^d(B(X+1)+A)$ is a nonzero integer with $v_2(N)=V$, with
  $|N|\le2^n3^{d+nA_0}(X+2)$ and $2^{V-n-1}\le3^{d+nA_0}(X+1)$.
  Both modes require a test with $J<2n+2$. For example,
  $(d,\kappa,n)=(3,1,5)$ gives $J=11$ instead of $12$.

- A control: with $J=n+2$, below the window condition, the first
  run after the ladder is set off the ladder, and $v_2(N)\ne V$ in
  almost every case (the program requires at least one). The
  condition of clause (2) is therefore used.

- Clauses (1) and (3) on the free ramp. For $0\le D\le6$,
  $1\le s\le5$ with $D+s\ge3$, every choice of the bits before the
  window and both constants on $\{s,\dots,3s+1\}$, the least positive
  follower of $a_0,\dots,a_{3s+1}$, confirmed by iterating $T$,
  satisfies the transport, the ladder bound at $x_s$ and the
  quadratic of clause (3), each as an exact integer inequality. The
  quadratic is also checked as an exact pair identity against the
  ladder bound minus the paid prefix.

- The sign of the quadratic of clause (3): it is positive for every
  $s\ge1$ when $0\le D\le18$, by its coefficients or its
  discriminant, and for each $D$ from 19 to 200 it is not positive at
  some $s$. The set of such $s$ is exactly $13,\dots,19$ at $D=19$,
  $10,\dots,27$ at $D=20$ and $3,\dots,394$ at $D=100$.

- The constants: $c^*\in(0.854013,0.854014)$, $R_0\in(2.5698,2.5699)$,
  $4-\tfrac52\alpha\in(0.03759,0.03760)$, and the quadratic of
  [[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438]]
  is $-4Q$.

- The leading order of clause (4), read off by exact second
  differences; an illustration at $R=2.6$, $c=0.86$, $0\le D\le5$,
  where the window condition and a positive margin hold for every
  $s$ from 200 to 3000; and a control at $R=2.55$, below $R_0$, where
  no $n$ meets both at $s=4000$ and $8000$.

**What is not checked.** The limit in clause (4) and the count in
clause (5) are proved on the proof page, not computed. No instance of
clause (4) can be tested: no positive integer is known to follow a
free ramp. The free-ramp checks are weak, since the least follower of
a word of $L$ letters is close to $2^L$; the valuation check of
clause (2) tests the step of the proof that carries the result.
