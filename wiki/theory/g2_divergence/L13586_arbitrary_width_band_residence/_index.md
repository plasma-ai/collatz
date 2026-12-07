---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence
desc: |
  Arbitrary fixed-width generalization of L13569 (a) to every real band width
  W > 1 with m = ceil(log_(3/2) W): 2N <= 5(m+1) D_in + 2 D_out + 3 log2(X+1) +
  5 K_m + 5m - 6, forcing logarithmic residence under H1 in any fixed-width
  band system. Unconditional and effective.
tags: []
sources: []
id: L13586
statement: |
  T is the shortcut map on positive integers (T(x) = x/2 for even x,
  (3x + 1)/2 for odd x); for odd z >= 1 put e(z) = v2(3z + 1) and
  O(z) = (3z + 1)/2^(e(z)). Put d(x) = v2(x + 1) and
  G(x) = max_(j >= 0) (3 d(T^j(x)) - 2j) (an attained maximum); x is
  present-dominated (pd) when G(x) = 3 d(x). An orbit of T satisfies H1
  when for every integer V >= 0 only finitely many pd times t have
  d(T^t(n)) <= V. For real W > 1, a band system of width W below X is a
  nonempty finite list of reals 1 <= L_1 < ... < L_J with L_(j+1) >= 2 W L_j
  and W L_J <= X; its bands are [L_j, W L_j) and U is their union. Let
  m = ceil(log_(3/2) W) >= 1 be the least integer with (3/2)^m >= W.
  (a) For every real W > 1, every orbit of O, every band system of width W
  below X, and every stretch of N >= 0 consecutive odd values z_1, ..., z_N:
  let D_in be the number of values outside U strictly between the first and
  last values of the stretch in U (0 if none lies in U), D_out the number
  outside U before the first or after the last value in U (N if none lies in
  U), D_0 = D_in + D_out, and K_m the number of values in the stretch that
  are pd with depth d(z) <= m. Then
  2N <= 5(m + 1) D_in + 2 D_out + 3 log2(X + 1) + 5 K_m + 5m - 6
     <= 5(m + 1) D_0 + 3 log2(X + 1) + 5 K_m + 5m - 6.
  (b) Fix W > 1 and eps in (0, 2). On any orbit of T satisfying H1, letting
  K_0(m) be the finite number of odd pd times with depth at most m, every
  X > 1, every band system of width W below X, and every stretch of N
  consecutive odd values with D_0 <= ((2 - eps) / (5(m + 1))) N satisfies
  N <= (3 / eps) log2(X + 1) + (5 K_0(m) + 5m - 6) / eps.
  [map: shortcut T and odd-point Syracuse map O]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:00:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13586_arbitrary_width_band_residence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_proof|_proof]]: Self-contained proof of L13586: run and envelope lemmas, band confinement
of rising odd transitions, telescoping envelope count for arbitrary real
width W > 1, and H1 logarithmic-residence corollary.

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/_index|evidence/]]: Pure-Python exact checks for L13586: m = ceil(log_(3/2) W) for ten widths,
W = 8 match with L13569, run and envelope identities, boundary cases, and
14,430 random orbit stretches across W in {2, 3, 4, 5, 8, 12, 16, 32, 64, 100}.

***

**No orbit satisfying `H1` can spend more than $O(\log X)$ consecutive
odd steps almost wholly inside a separated band system of any fixed
real width $W>1$.**

## Statement

Let $T(x)=x/2$ for even $x\ge1$ and $T(x)=(3x+1)/2$ for odd $x\ge1$.
For odd $z\ge1$, put $e(z)=v_2(3z+1)$ and $O(z)=(3z+1)/2^{e(z)}$. Put
$d(x)=v_2(x+1)$ and $G(x)=\max_{j\ge0}(3d(T^j(x))-2j)$, which is an
attained maximum. A value $x$ is **present-dominated (pd)** when
$G(x)=3d(x)$. An orbit of $T$ satisfies **`H1`** when for every integer
$V\ge0$, only finitely many pd times $t$ have $d(T^t(n))\le V$.

For any real $W>1$, a **band system of width $W$ below $X$** is a
nonempty finite sequence of reals $1\le L_1<\cdots<L_J$ ($J\ge1$) with
$L_{j+1}\ge 2WL_j$ for $1\le j<J$ and $WL_J\le X$. Its bands are the
pairwise disjoint intervals $[L_j,WL_j)$, and
$U=\bigcup_{j=1}^J[L_j,WL_j)$. Let $m=\lceil\log_{3/2}W\rceil\ge1$ be
the least integer with $(3/2)^m\ge W$.

**Claim.**

- **(a) Arbitrary-width band inequality.** For every real $W>1$, every
  orbit of $O$, every band system of width $W$ below $X$, and every
  stretch of $N\ge0$ consecutive odd values $z_1,\dots,z_N$: let
  $D_{\mathrm{in}}$ be the number of values outside $U$ strictly
  between the first and last values of the stretch in $U$ ($0$ if none
  lies in $U$), $D_{\mathrm{out}}$ the number outside $U$ before the
  first or after the last value in $U$ ($N$ if none lies in $U$),
  $D_0=D_{\mathrm{in}}+D_{\mathrm{out}}$, and $K_m$ the number of
  values in the stretch that are pd with depth $d(z)\le m$. Then

  $$
  2N\le 5(m+1)D_{\mathrm{in}}+2D_{\mathrm{out}}+3\log_2(X+1)+5K_m+5m-6
  \le 5(m+1)D_0+3\log_2(X+1)+5K_m+5m-6.
  $$

- **(b) Logarithmic residence under `H1`.** Fix $W>1$ and
  $\varepsilon\in(0,2)$, and let $m=\lceil\log_{3/2}W\rceil$. On any
  orbit of $T$ satisfying `H1`, let $K_0(m)$ be the finite number of
  odd pd times of the orbit with depth at most $m$. Then for every
  $X>1$, every band system of width $W$ below $X$, and every stretch of
  $N$ consecutive odd values with
  $D_0\le\frac{2-\varepsilon}{5(m+1)}N$,

  $$
  N\le\frac{3}{\varepsilon}\log_2(X+1)+\frac{5K_0(m)+5m-6}{\varepsilon}.
  $$

## What it says

**Extends `L13569 (a)` to every fixed width $W>1$ with sharp constants.**
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (a) (tier 0)]]
treated width $W=8$ ($m=6$) with $2N\le 35 D_0+3\log_2(X+1)+5K_6+27$.
Clause (a) generalizes the exact telescoping argument to every real
$W>1$ with $m=\lceil\log_{3/2}W\rceil$, keeping $D_{\mathrm{in}}$ and
$D_{\mathrm{out}}$ separated and tightening the additive constant at
$W=8$ from $27$ to $5\cdot 6-6=24$.

**Why rising runs force escapes.** Any odd value of depth $d\ge m+1$
takes $m$ consecutive $e=1$ steps, multiplying its size by strictly more
than $(3/2)^m\ge W$. Because band gaps satisfy $L_{j+1}\ge 2WL_j$,
rising steps inside $U$ cannot jump from one band to a higher band, so
every odd value of depth at least $m+1$ in the interior must escape $U$
within $m$ odd steps (or fall within $m-1$ odd steps of the right
endpoint). Under `H1`, shallow pd times ($d\le m$) are finite in
number, collapsing long band-confined stretches to $O(\log X)$.

## What it does not give

- **No control of growing-width bands ($W\to\infty$ with $X$).** The
  permitted outside share $(2-\varepsilon)/(5(m+1))$ shrinks like
  $1/\log W$, and $K_0(m)$ grows with $W$ in a way that depends
  ineffectively on the `H1` orbit.
- **No exclusion of cycles without `H1`.** Clause (a) holds on every
  positive-integer orbit (and analogously on $3x-1$ with
  $d_-(x)=v_2(x-1)$), where cycles satisfy it with $K_m\propto N$;
  clause (b) relies on `H1`, which fails on every cycle.
- **No direct progress on `L527` or square-root residence in a full
  dyadic box $[1,X]$.** A full box $[1,X]$ has width $X$, not fixed
  width $W$.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (a) (tier 0)]]
  proved the $W=8$ case ($m=6$, additive constant $27$ in the statement,
  $24$ inside section 2 of its proof).
- **New here:** the unified explicit inequality for every real width
  $W>1$ separating $D_{\mathrm{in}}$ and $D_{\mathrm{out}}$ with
  additive term $5m-6$, and the general `H1` logarithmic-residence
  bound for every fixed width $W>1$ and $\varepsilon\in(0,2)$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`, and
`wiki/research/g2_divergence/band_residence/` for `5(m+1)`, `5m - 6`,
`ceil(log_(3/2) W)`, and arbitrary-width `H1` band residence. Only the
$W=8$ instance of `L13569 (a)` was filed.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof line by line on 2026-12-07 and checked
boundary cases (`m = 1`, `N = 0`, single visit, `3x - 1` control) and
14,430 random stretches (`refutation-failed`).

**Dependency roles.** None; the proof is completely self-contained and
effective.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (zero dependencies).
- [ ] Investigate whether slowly growing widths $W=W(X)$ can be coupled
  with explicit `H1` depth rates.
