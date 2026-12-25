---
name: theory/g1_tower/L15006_free_ramp_constant_windows
desc: |
  Suppose a positive integer follows the free ramp of run
  lengths D + j + eps_j. For each fixed R > R_0 = 2.5698...,
  only finitely many windows [s, R s] have constant eps.
  The same R_0 occurs for the slope-four ramp in L3438.
  Shortening the ladder of L12060 at m = 0 gives an explicit
  bound near ratio 3. The general free ramp remains open.
tags: []
sources: []
id: L15006
statement: |
  T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for
  odd x; alpha = log2 3. The parity word of a positive integer x has
  infinitely many letters 0, so it is written uniquely as
  1^(r_0) 0 1^(r_1) 0 1^(r_2) 0 ... with run lengths r_l >= 0; x_s is
  the state at the start of run s, so x_0 = x and the run lengths of
  x_s are r_s, r_(s+1), .... For integers d >= 3, kappa >= 1 and
  n >= 1 put V = (d + kappa (n+1) + 1) n + (n+1) + (n+2) d
  + kappa (n+1)(n+2)/2 and
  Phi(d, kappa, n) = (n+1)[(2 - alpha) d + kappa (1 - (alpha - 3/2) n) + 1] - 1.
  (1) If s >= 0 and r_(s+i) = d + kappa i for 0 <= i <= 2n+1, then
  Phi(d, kappa, n) <= log2(x_s + 1)
  <= log2(x + 1) + (alpha - 1)(r_0 + ... + r_(s-1)).
  (2) The same conclusion holds when r_(s+i) = d + kappa i is known
  only for 0 <= i < J, where J >= 1 is an integer with
  J + J d + kappa J (J-1)/2 > V; the earlier and the later run
  lengths are arbitrary. Every such J is at least n + 2, and
  J = 2n + 2 is one.
  (3) Free ramp. Let D >= 0 be an integer, eps_j in {0, 1} for
  j >= 0, and a_j = D + j + eps_j. If s >= 1, D + s >= 3,
  r_j = a_j for 0 <= j <= 3s + 1, and eps is constant on
  {s, ..., 3s + 1}, then
  log2(x + 1) >= (4 - 5 alpha/2) s^2 + (6 - 5 alpha/2 - (2 alpha - 3) D) s
  + (2 - alpha) D + 1, where 4 - 5 alpha/2 = 0.0375... > 0.
  (4) Let c* = 0.8540... be the smaller root of
  (alpha - 3/2) c^2 - (2 - alpha) c + (alpha - 1)/2 = 0 and
  R_0 = sqrt((1 + c*)(1 + 3 c*)) = 2.5698.... If r_j = a_j for
  every j >= 0, then for every real R > R_0 only finitely many
  integers s >= 1 have eps constant on the integers j with
  s <= j <= R s.
  (5) Hence, for such an x and each R > R_0, there is a constant C
  with #{1 <= j < N : eps_j != eps_(j-1)} >= log N / log R - C for
  every integer N >= 2. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/L15006_free_ramp_constant_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15006_free_ramp_constant_windows/_proof|_proof]]: The state at the start of a run is bounded above by the start and
the prefix, at alpha - 1 bits per odd step. One nonzero integer of
binary valuation V, built on a ladder of run lengths, bounds it
below and reads only the runs whose terms reach V. The ladder of
2n + 2 runs is a case. On the free ramp the two bounds meet on
windows of ratio above sqrt((1 + c*)(1 + 3c*)).

[[theory/g1_tower/L15006_free_ramp_constant_windows/evidence/_index|evidence/]]: Exact checks for L15006: the closed form of L12060 at m = 0, the
exact valuation of the shortened ladder on starts built to follow
it, with a control below the window condition, the free-ramp bounds
on least followers, the sign of the quadratic of clause (3), and
the constants c* and R_0.

***

**A positive integer whose run lengths follow the free ramp
$D+j+\varepsilon_j$ cannot have constant bits on windows
$[s,Rs]$ for infinitely many $s$ when $R>2.5698...$: the
slope-one form of the constant-window exclusion that L3438 proves
on the slope-four ramp.**

## Statement

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, and
$\alpha=\log_23$. The parity word of a positive integer $x$ has
infinitely many letters 0, so it is written uniquely as
$1^{r_0}0\,1^{r_1}0\,1^{r_2}0\cdots$ with run lengths $r_l\ge0$:
each run is followed by one even letter, and a run of length 0
stands for a further even letter. $x_s$ is the state at the start
of run $s$; $x_0=x$, and the run lengths of $x_s$ are
$r_s,r_{s+1},\dots$. For integers $d\ge3$, $\kappa\ge1$ and $n\ge1$
put

$$
V=(d+\kappa(n+1)+1)\,n+(n+1)+(n+2)\,d+\frac{\kappa(n+1)(n+2)}2,
$$

$$
\Phi(d,\kappa,n)=(n+1)\Bigl[(2-\alpha)\,d
+\kappa\bigl(1-(\alpha-\tfrac32)\,n\bigr)+1\Bigr]-1 .
$$

- **(1) A ladder after any prefix.** If $s\ge0$ and
  $r_{s+i}=d+\kappa i$ for $0\le i\le2n+1$, then
  $\Phi(d,\kappa,n)\le\log_2(x_s+1)$ and
  $\log_2(x_s+1)\le\log_2(x+1)+(\alpha-1)(r_0+\dots+r_{s-1})$.

- **(2) A shortened ladder.** The same conclusion holds when
  $r_{s+i}=d+\kappa i$ is known only for $0\le i<J$, where $J\ge1$
  is an integer with $J+Jd+\kappa J(J-1)/2>V$. The earlier and the
  later run lengths are arbitrary. Every such $J$ is at least
  $n+2$, and $J=2n+2$ is one, so (1) is a case of (2).

- **(3) The free ramp on a window of ratio about 3.** Let $D\ge0$
  be an integer, $\varepsilon_j\in\{0,1\}$ and
  $a_j=D+j+\varepsilon_j$. If $s\ge1$, $D+s\ge3$, $r_j=a_j$ for
  $0\le j\le3s+1$ and $\varepsilon$ is constant on
  $\{s,\dots,3s+1\}$, then
  $\log_2(x+1)\ge(4-\tfrac52\alpha)s^2+\lambda s+(2-\alpha)D+1$, where
  $\lambda=6-\tfrac52\alpha-(2\alpha-3)D$ and
  $4-\tfrac52\alpha=0.0375...>0$.

- **(4) Windows of ratio above $R_0$.** Let $c^*=0.8540...$ be the
  smaller root of $(\alpha-\tfrac32)c^2-(2-\alpha)c+\tfrac12(\alpha-1)=0$
  and $R_0=\sqrt{(1+c^*)(1+3c^*)}=2.5698...$. If $r_j=a_j$ for every
  $j\ge0$, then for every real $R>R_0$ only finitely many integers
  $s\ge1$ have $\varepsilon$ constant on the integers of $[s,Rs]$.

- **(5) The bits change often.** For such an $x$ and each $R>R_0$
  there is a constant $C$ with
  $\#\{1\le j<N:\varepsilon_j\ne\varepsilon_{j-1}\}\ge\log N/\log R-C$
  for every integer $N\ge2$.

## What it says

A follower of the free ramp has run lengths that grow by one per run,
with a free bit on top. Clause (1) bounds the state at the start of
any arithmetic stretch of $2n+2$ runs from below by $\Phi$, which
for slope one and $d$ close to $s$ grows like
$0.4150...\,ns-0.0849...\,n^2$, and bounds the same state from
above by the start and the prefix, at $0.5849...$ bits per odd
step. On the free ramp the prefix costs about $0.2924...\,s^2$
bits, and the stretch pays for it when $n/s$ lies between the two
roots of the quadratic of clause (4). Clause (3) is the case
$n=s$, where the margin is $0.0375...\,s^2$.

Clause (2) is the step that lowers the ratio. The proof reads the
starting integer through one nonzero integer whose binary valuation
is exactly $V$. Runs beyond the first $J$ change that integer only
by terms of valuation at least $J+Jd+\kappa J(J-1)/2$, so they are
free once this exceeds $V$. At slope one the shortest admissible
window is about $1.5698...\,s$ runs long instead of $2n+2$, and the
windows of clause (4) have ratio just above $R_0$. The ratio does
not depend on the slope: for run lengths $D+\kappa j+\varepsilon_j$
every term of the margin and of the window condition scales by
$\kappa$ at leading order, though only slope one is stated here.

Clause (5) follows from (4). For every $R>R_0$ a
follower changes its bit at least $\ln N/\ln R-C$ times before
index $N$, and $1/\ln R_0=1.0594...$.

## What it does not give

- **No exclusion of the free ramp.** A tape whose bits change at
  least once in every interval $(s,2.5s]$ satisfies clause (5) and
  is not reached. In particular no tape whose constant stretches
  have bounded length is reached. Among these, the alternating bits
  are excluded by
  [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539(e) (tier 0), through a mixed-grid determinant]],
  and
  [[research/g2_divergence/growth_ceiling_l984/surviving_class|the page on the surviving class lists the Thue–Morse bits as open]].
  Whether any positive integer follows a free ramp with arbitrary
  bits remains open, and the free ramp is only one family inside the
  tower question of
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

- **No window shorter than ratio $R_0$.** For $R<R_0$ the leading
  terms in $s$ leave no choice of $n=cs$ in this construction at
  $m=0$: the window condition needs $(1+c)(1+3c)<R^2$, so $c<c^*$,
  where the margin is negative. The evidence confirms that no $n$
  meets both at $R=2.55$, $D=0$ and $s=4000,8000$. Taking $m>0$ in
  L12060 adds a ternary denominator $3^{\sigma_m}$ and is not used
  here.

- **No rational starts.** The proof uses the size of a positive
  integer; it says nothing about a rational start or about the
  2-adic integer of the tape, which L3438 handles on its ramp.

- **No period other than one.** Windows on which the bits are
  periodic with period two or more are not treated.

- **The quadratic of clause (3) is small.** Its leading coefficient
  is $0.0375...$, and the linear coefficient is negative once
  $D\ge12$. The bound stays positive for every $s\ge1$ up to $D=18$.
  From $D=19$ on it is not positive on a middle range of $s$ whose
  upper end grows linearly in $D$: $s=13,\dots,19$ at $D=19$,
  $s=10,\dots,27$ at $D=20$ and $s=3,\dots,394$ at $D=100$.

## What was on file and what is new

**On file.**

- [[theory/g1_tower/L12060_finite_ladder_source_height/_index|L12060 (tier 0) bounds the start of an arithmetic ladder of run lengths $d+\kappa l$ by $V-H_{up}-1$, whatever the later runs]].
  The lower bound of clause (1) is its case $m=0$ applied at the
  state $x_s$; clause (1) adds the transport bound that pays the
  prefix.
- [[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438 (tier 0) proves the same exclusion, with the same constant $R_0$, on the slope-four ramp $4j+5+b_j$]],
  for the 2-adic bank of the tape and hence for rational starts. Its
  quadratic $G(v)=2-2\alpha+(8-4\alpha)v+(6-4\alpha)v^2$ is $-4$
  times the quadratic of clause (4), so its smaller root is $c^*$.
  [[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_index|L3433 (tier 0)]]
  is the ratio $21/8$ for runs of zero bits on that ramp, and
  [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0)]]
  tabulates these windows beside periodic ones there.
- [[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 (tier 0) excludes eventually affine depths with a fixed gap]],
  which on the free ramp is the case of eventually constant bits.
- [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539(e) (tier 0) excludes the run lengths $cj+d+(j\bmod2)$ for all integers $c,d\ge1$]].
  At $c=1$ this is the free ramp of slope one with alternating bits,
  and it excludes every positive integer whose bits alternate from
  some index on.
  [[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|L14515 (tier 0) excludes the blocks $1^{a+Dj}0^G1^{b+Dj}0^H$ after any finite prefix]],
  which at $D=2$, $G=H=1$ and $b=a+2$ or $b=a$ is the same tape in
  its two phases, and
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|the page on two-phase schedules excludes it from a printed theorem]].
- [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748(b) (tier 0) bounds a height from below on the pieces $1^{D+hi}0^{G+ji}W$ after an arbitrary history]].
  At $h=1$, $j=0$, $G=1$ and empty $W$ these are constant windows of
  the free ramp of slope one, with the quadratic constant
  $\Gamma=\tfrac12(8-5\alpha)=4-\tfrac52\alpha$ of clause (3). It is
  stated for windows of $3m$ pieces whose first run length is
  $o(m)$, so it excludes the tapes that are constant on windows
  $[s_i,R_is_i]$ with $R_i\to\infty$. It states no fixed ratio.
- [[theory/g1_tower/L3280_automatic_tail_hankel_valuation/_index|L3280 (tier 0)]]
  and
  [[theory/g1_tower/L3327_affine_grid_residual/_index|L3327 (tier 0)]]
  compute exact valuations of determinants on free ramps of slope one
  with Thue–Morse bits; neither states an exclusion.
- [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 (tier 0) bounds the odd part of the start of an arithmetic ramp $d+ri$ of $k+1\ge13t+2$ runs by $\tfrac45t^2+\tfrac{98}5t-1$ bits]].
  Read at slope one with the prefix paid as here, that stated bound
  pays, at leading order, only on windows of ratio above $8.86...$.
  [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964 (tier 0) gives certificates on the first $3n+2$ blocks of a ramp $1^{d_0+hk}0^g$]],
  whose leading coefficient at $h=1$ is again $4-\tfrac52\alpha$,
  with constants for a fixed $d_0$; it states no window ratio.
- [[theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate/_index|L4468 (tier 0) excludes the ramp $m_j=j+1+\epsilon_j$ with constant windows of length about $s/16$]],
  but for the exponents $(3m+4,2m+3)$ of the accelerated blocks of
  the source of
  [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467]],
  not for runs of $T$.
  [[theory/models_computation/sparse_transport/L5177_sparse_affine_defects/_index|L5177 (tier 0)]]
  counts defects of a guarded closed-return code at
  $\log N/\log6-O(1)$, the shape of clause (5) for another code.
- [[research/kills_and_linear_floor/open_leads|The page of open leads reports, in its lead 7, that a follower of the free ramp has bits of no period 1 through 7 on any late interval $[s,40s)$]],
  from a working text not examined by a second reader.
  [[research/kills_and_linear_floor/tower_and_cycle_ties|The page on towers and cycles lists the free ramp as open]].

**New here.** The free ramp of slope one with constant windows of
any fixed ratio above $R_0$ and arbitrary bits elsewhere, proved for
positive integers; the shortened ladder of clause (2), which extends
L12060 at $m=0$ to ladders known only on the runs that its valuation
reads; and the explicit quadratic of clause (3). The method and the
constant are those of L3438, so this is a transfer of a known
exclusion to another ramp, not a new principle. Relative to the
reported lead 7 it treats only period one, on a window of any fixed
ratio above $2.5698...$ in place of $40$, with a proof.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, `wiki/theory` and `wiki/research`, and the
library's cards, for the strings "free ramp", "free-ramp", "j mod 2",
"i mod 2", "c j + d", "a+Dj", "D + h i", "alternating", "jitter",
"arithmetic ramp", "constant bits", "D+j+eps_j", "j+eps_j",
"j + eps_j", "D+s+eps", "constant window", "constant on [s",
"d+kappa*l", "L12060", "2.5698", "2.569",
"0.854", "1+3v", "1+3c", "slope one", "slope 1" and "unit slope".
The statements of L3280, L3327, L3432, L3433, L3438, L4467, L4468,
L5177, L3964, L10444, L12060, L13539, L13541, L13544, L13560, L13748 and
L14515 were read in full, and the pages of open leads, of towers and
cycles, of two-phase schedules, of the surviving class at odd density
one and of the common wall where they name the free ramp or its bits. On
the free ramp of slope one the cards exclude eventually constant bits
(L3432), eventually alternating bits (L13539(e), L14515) and bits
constant on windows of unbounded ratio (L13748(b)); no card treats
arbitrary bits with constant windows of a stated fixed ratio. No
literature search was made.

## Standing

Proved at tier 0. The statement and the shortened window were
proposed in a working text. A second reader rederived the closed
form and tested the valuation of clause (2) by exact computation at
small parameters; that reading is not a filed review. The card's
author derived the whole argument on the
[[theory/g1_tower/L15006_free_ramp_constant_windows/_proof|proof page]].
No review under `docs/verification.md`
is filed.

**Dependency roles.** No claim and no printed theorem is a premise.
[[theory/g1_tower/L12060_finite_ladder_source_height/_index|L12060 (tier 0) is the source of the construction]]:
the proof page writes it out in full at $m=0$ for the shortened
ladder and proves clause (2) from it, and clause (1) is the case
$J=2n+2$ of clause (2). So no clause depends on L12060 being correct.
The other claims named above give context.

## How to verify

Read the [proof page](_proof.md): section 1 for the transport and
the 2-adic identity, section 2 for the closed form $\Phi$, section 3
for clauses (1) and (2), sections 4 to 6 for clauses (3) to (5). Then
run the [evidence](evidence/_index.md) from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15006_free_ramp_constant_windows/evidence/main.py

It checks the closed form, the exact valuation of clause (2) on
starts built to follow a shortened ladder, the free-ramp bounds on
least followers, the sign of the quadratic of clause (3) for
$D\le200$, and the constants. The limit in clause (4) and the
count in clause (5) are proved on paper.

## Roadmap

No gap is known in the stated clauses. Toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] the free
ramp itself is the next target. Windows of ratio below $R_0$ would
need a construction other than the single ladder at $m=0$. For
windows of period two one is on file: the mixed-grid determinant of
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539(e)]],
which
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541(e) uses on alternating windows of ratio $3.9$ on the ramp of slope four, whatever the bits before the window]].
Its transfer to alternating windows at slope one is not carried out.
