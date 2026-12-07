---
name: theory/g2_divergence/L13590_width8_separate_moment_lp_wall
desc: |
  Independent exact verification of all five finite width-8 certificates
  (121 length-120 cells, E_6 mod 729, E_3 at length 24, inequalities, and
  all 10 small-case pass rows), plus the unconditional universal
  separate-moment L^p wall B >= 2^(-133(2m+1)) Y^(delta_8/(2 - delta_8))
  above Y^(0.53761050) > Y^(1/2) for all m >= 2, p_j >= 2, and c >= 1.
tags: []
sources: []
id: L13590
statement: |
  Put alpha = log2 3. At width 8, for a phase phi in [0, 1) and length m,
  the phase advances are a_i = floor(phi + (i + 1) alpha) - floor(phi + i alpha)
  (0 <= i < m), with A_i = a_0 + ... + a_(i-1); legal labels in {0, 1, 2}
  obey b_(i+1) < b_i + a_i (i.e. e_i = a_i + b_i - b_(i+1) >= 1). An
  L13504 word of length m has m labels (b_0, ..., b_(m-1)) obeying m - 1
  edges; a tied bridge of length m has m + 1 labels (b_0, ..., b_m) with
  b_0 = b_m = 1 obeying m edges.
  (a) Exact finite width-8 certificates:
  (a1) Over the 121 phase cells of length 120: the maximum number of L13504
  words (120 sites, 119 edges) is 61220948552381401735666091593080771546435
  < 2^136 (cell 48), while unconstrained 121-site / 120-edge label strings
  reach 150419736365798555372543499204484753628919 > 2^136 (cell 98); the
  minimum number of tied bridges (b_0 = b_120 = 1, 120 edges) is
  12527248470280220602622019860835545288547 > 2^133 (cell 47).
  (a2) At phase 0 on length 6 (advances (1, 2, 1, 2, 1, 2)), the 117 legal
  label strings ending at b_6 = 1 produce 85 distinct chart residues modulo
  729 with maximum circular gap 36.
  (a3) Over the 25 phase cells of length 24, the maximum additive energy E_3
  of length-24 word charts modulo 3^24 is 26847530972192675755981 < 2^75
  (cell 19).
  (a4) 2^361 * 100^300 < 3^300 * 7^21 * 93^279, and the width-8 constants
  satisfy gamma_1 in (0.49504546, 0.49504547), g in (2.06075585, 2.06075586),
  gamma_2 in (0.49749655, 0.49749656), delta_8 = 133/(120 alpha) in
  (0.69928047, 0.69928048), and 130/(120 alpha) in (0.68350723, 0.68350724).
  (a5) All 10 small-case pass and relaxed-pass rows for n in
  {6, 8, 9, 10, 12, 15} and 2^phi in {1, 3/2} match exact enumeration.
  (b) Universal separate-moment L^p wall at width 8: put h = 133/120 and
  delta_8 = h / alpha. Fix any integer m >= 2 and any real Holder exponents
  p_1, ..., p_m >= 2 with sum_(j=1)^m 1/p_j = 1. For any integers n >= 1,
  k >= n (Y = 3^n, c = k/n >= 1, H_0 = 3^(k - n)), any phase clean record
  of length k at width 8, any m disjoint pieces I_1, ..., I_m subset [0, k)
  of lengths r_1, ..., r_m (sum r_j <= k), tied label sets W_j on I_j
  (W_j = |W_j| >= 2^(h r_j - 133)), compatible completions Ex outside
  union I_j (Ex >= 2^(h (k - sum r_j) - 133(m + 1))), any real frequencies
  theta_1, ..., theta_m, and phi_j(xi) = W_j^(-1) sum_(u in W_j) e(xi theta_j C(u)),
  the separate-moment Holder bound
  B = Ex * (prod W_j) * prod ((1/H_0) sum_(|xi| < H_0) |phi_j(xi)|^(p_j))^(1/p_j)
  satisfies:
  (b1) B >= (Ex * prod W_j) / H_0 >= 2^(-133(2m + 1)) Y^(1 - c(1 - delta_8))
  (valid for all p_j > 0 with sum 1/p_j = 1);
  (b2) B >= Ex * prod W_j^(1/2) >= 2^(-133(3m/2 + 1)) Y^(c delta_8 / 2)
  (for all p_j >= 2);
  (b3) universally over all clocks c >= 1,
  B >= 2^(-133(2m + 1)) Y^(delta_8 / (2 - delta_8)), where
  delta_8 / (2 - delta_8) = 133 / (240 alpha - 133) lies in
  (0.53761050, 0.53761051) > 1/2 (uniquely attained in the exponent at
  c* = 2 / (2 - delta_8) in (1.53761050, 1.53761051)), with > 1/2
  equivalent to the exact integer inequality 2^133 > 3^80;
  (b4) if m = p >= 2 pieces cover [0, k) with r_j <= k - n + o(n)
  (forcing c >= p / (p - 1) - o(1)), the exponent floor over c >= p/(p - 1)
  is delta_8 / (2 - delta_8) for every p >= 3 and delta_8 for p = 2
  (and at minimal clock c = p / (p - 1) recovers (p delta_8 - 1)/(p - 1)
  and p delta_8 / (2(p - 1)), above 0.59904 at p = 4).
  [map: width-8 Syracuse band charts]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:20:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13590_width8_separate_moment_lp_wall

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_proof|_proof]]: Unconditional proof of L13590: exact finite verification of the five
width-8 certificates and the universal separate-moment L^p wall for all
m >= 2, p_1, ..., p_m >= 2, and clocks c = k/n >= 1 via bridge chaining,
Fejer probability-weight Jensen, and 2^133 > 3^80.

[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence/_index|evidence/]]: Pure-Python exact recomputation of all five finite width-8 certificates
(121 length-120 cells, E_6 mod 729, E_3 carry DP with brute-force check
at length 5, inequalities, and 10 small-case rows) plus 2^133 > 3^80,
Fejer weights, and 100-digit Decimal enclosures.

***

**Independently certifies all five finite width-8 computations in exact
arithmetic and proves unconditionally that every separate-moment Hölder
bound across any piece count $m\ge2$, any exponents $p_1,\dots,p_m\ge2$,
and any clock $c=k/n\ge1$ stalls above $Y^{\delta_8/(2-\delta_8)-o(1)}$
(exponent above $0.53761050>1/2$), with exact integer witness
$2^{133}>3^{80}$.**

## Statement

Put $\alpha=\log_2 3$. At width $8$, for a phase $\phi\in[0,1)$ and
length $m\ge1$, the **phase advances** are
$a_i=\lfloor\phi+(i+1)\alpha\rfloor-\lfloor\phi+i\alpha\rfloor\in\{1,2\}$
($0\le i<m$), with partial sums $A_i=\sum_{j<i}a_j$. Legal labels
$b_j\in\{0,1,2\}$ satisfy $b_{i+1}<b_i+a_i$ (equivalently
$e_i:=a_i+b_i-b_{i+1}\ge1$). Following
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|L13504's proof]],
an **$L13504$ word** of length $m$ consists of $m$ labels
$(b_0,\dots,b_{m-1})$ obeying the $m-1$ internal edges, whereas a **tied
bridge** of length $m$ consists of $m+1$ labels $(b_0,\dots,b_m)$ with
$b_0=b_m=1$ obeying all $m$ edges. The **chart** of labels on $m$ sites
is $C=\sum_{i=0}^{m-1} 3^{m-1-i} 2^{A_i+2-b_i}$.

**Claim.**

- **(a) Exact finite width-8 certificates.**

  1. *(121 phase cells of length 120):* The maximum number of `L13504`
     words (120 sites, 119 edges) is exactly
     `61220948552381401735666091593080771546435` ($<2^{136}$, cell 48),
     whereas unconstrained 121-site / 120-edge label strings attain
     `150419736365798555372543499204484753628919` ($>2^{136}$, cell 98).
     The minimum number of tied bridges ($b_0=b_{120}=1$, 120 edges) is
     exactly `12527248470280220602622019860835545288547` ($>2^{133}$,
     cell 47).
  2. *(Phase-0 chart residues mod 729):* On the first 6 phase-0 advances
     $(1,2,1,2,1,2)$, the 117 legal label strings ending at $b_6=1$ give
     exactly $85$ distinct chart residues modulo $729$ with maximum
     circular gap $36$.
  3. *(Additive energy $E_3$ at length 24):* Over the 25 phase cells of
     length 24, the maximum additive energy $E_3$ of length-24 `L13504`
     word charts modulo $3^{24}$ is exactly `26847530972192675755981`
     ($<2^{75}$, cell 19).
  4. *(Integer and decimal inequalities):*
     $2^{361}\cdot 100^{300} < 3^{300}\cdot 7^{21}\cdot 93^{279}$, and
     the width-8 exponents satisfy:
     - $\gamma_1=(136/120+H_2(7/100)+7/100)/(2\alpha)\in(0.49504546,0.49504547)$,
     - $g=(2\alpha-3)\log_2 6+(2-\alpha)\log_2 15\in(2.06075585,2.06075586)$,
     - $\gamma_2=(3g+75/24)/(12\alpha)+(H_2(1/1000)+3/2000)/\alpha\in(0.49749655,0.49749656)$,
     - $\delta_8=133/(120\alpha)\in(0.69928047,0.69928048)$,
     - $130/(120\alpha)\in(0.68350723,0.68350724)$.
  5. *(Small-case pass table):* Exact enumeration reproduces all 10
     small-case rows ($K$, relaxed-pass differences where applicable,
     pass differences, and pass midpoints) for $n\in\{6,8,9,10,12,15\}$
     and $2^\phi\in\{1,3/2\}$ in
     [[research/g2_divergence/band_residence/count_of_centers|the count-of-centers report]].

- **(b) Universal separate-moment $L^p$ wall at width 8.** Put
  $h=133/120$ and $\delta_8=h/\alpha\in(0.69928047,0.69928048)$. Fix
  any integer $m\ge2$ and any real Hölder exponents $p_1,\dots,p_m\ge2$
  with $\sum_{j=1}^m 1/p_j=1$. Let $n\ge1$, $Y=3^n$, let $k\ge n$ be an
  integer clock with $c=k/n\ge1$ and $H_0=3^{k-n}$, and consider the
  clean record of length $k$ of any phase at width $8$, with $m$
  disjoint pieces $I_1,\dots,I_m\subset[0,k)$ of lengths
  $r_1,\dots,r_m$ ($\sum_{j=1}^m r_j\le k$). Let $\mathcal W_j$ be the
  set of tied label strings on $I_j$ (end labels $1$, so
  $W_j:=|\mathcal W_j|\ge 2^{h r_j-133}$), let $\mathrm{Ex}$ be the
  number of compatible label completions outside $\bigcup_{j=1}^m I_j$
  (so $\mathrm{Ex}\ge 2^{h(k-\sum r_j)-133(m+1)}$), and for any real
  frequencies $\theta_1,\dots,\theta_m$ put
  $\phi_j(\xi)=W_j^{-1}\sum_{u\in\mathcal W_j}e(\xi\theta_j C(u))$. For
  the separate-moment Hölder bound

  $$
  \mathcal B := \mathrm{Ex}\cdot\left(\prod_{j=1}^m W_j\right)
  \cdot\prod_{j=1}^m\left(\frac{1}{H_0}\sum_{|\xi|<H_0}
  |\phi_j(\xi)|^{p_j}\right)^{1/p_j},
  $$

  the following hold unconditionally:

  1. *(Zero-frequency main-term floor, valid for all $p_j>0$ with
     $\sum 1/p_j=1$):*

     $$
     \mathcal B \ge \frac{\mathrm{Ex}\cdot\prod_{j=1}^m W_j}{H_0}
     \ge 2^{-133(2m+1)} Y^{1-c(1-\delta_8)}.
     $$

  2. *(Fejér-Parseval floor, valid for all $p_j\ge2$):*

     $$
     \mathcal B \ge \mathrm{Ex}\cdot\prod_{j=1}^m W_j^{1/2}
     \ge 2^{-133(3m/2+1)} Y^{c\delta_8/2}.
     $$

  3. *(Universal clock-free barrier):* Minimizing
     $\max(1-c(1-\delta_8),\,c\delta_8/2)$ over all $c\ge1$ yields

     $$
     \mathcal B \ge 2^{-133(2m+1)} Y^{\frac{\delta_8}{2-\delta_8}}, \qquad
     \frac{\delta_8}{2-\delta_8} = \frac{133}{240\alpha - 133}
     \in (0.53761050, 0.53761051) > \frac{1}{2},
     $$

     uniquely attained in the exponent at
     $c^*=2/(2-\delta_8)\in(1.53761050,1.53761051)$. The strict
     inequality $\delta_8/(2-\delta_8)>1/2$ is equivalent to
     $\delta_8>2/3$ and certified by the exact integer inequality
     $2^{133}>3^{80}$.

  4. *(Specialization under separation condition `(L)`):* If $m=p\ge2$
     pieces cover $[0,k)$ ($\sum_{j=1}^p r_j=k$) and satisfy
     $r_j\le k-n+o(n)$, then $c\ge p/(p-1)-o(1)$. At the minimal clock
     $c=p/(p-1)$, bounds (1) and (2) evaluate to $(p\delta_8-1)/(p-1)$
     and $p\delta_8/(2(p-1))$ (recovering above $0.59904$ at $p=4$ and
     $\delta_8$ at $p=2$). Minimizing over all $c\ge p/(p-1)$ yields
     $\delta_8/(2-\delta_8)$ for every $p\ge3$ and $\delta_8$ for $p=2$.

## What it says

**Certifies the previously un-rerun width-8 computations.** The five
finite computations cited in
[[research/g2_divergence/band_residence/count_of_centers|the count-of-centers report]]
had no reproduction program in the repository. Clause (a) recomputes
every figure from scratch in exact arithmetic, matches all reported
digits verbatim, and documents the exact distinction between 120-site
`L13504` words ($<2^{136}$) and unconstrained 121-site strings ($>2^{136}$)
in certificate 1a.

**Closes the entire separate-moment Hölder architecture at width 8.**
[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|The width-8 count report]]
showed that 4-piece separate-moment Hölder at the minimal clock
$c=4/3$ stalls above $0.59904$. Clause (b) proves that no choice of
piece count $m\ge2$, Hölder exponents $p_j\ge2$, piece lengths $r_j$,
frequencies $\theta_j$, or clock $c\ge1$ can break $Y^{0.53761050}>Y^{1/2}$:
increasing $c$ kills the zero-frequency term $Y^{1-c(1-\delta_8)}$ only
by inflating the Parseval diagonal $Y^{c\delta_8/2}$. Any proof breaking
$Y^{1/2}$ at width 8 must therefore avoid separate-moment Hölder (for
example via coupled multi-congruence geometry or joint two-half
cancellation as in `L13588`).

## What it does not give

- **Does not rule out $1<p_j<2$ for arbitrary sparse measures.** The
  universal Jensen step $L^{p_j}\ge L^2$ requires $p_j\ge2$. On flat
  spectra (where typical Fourier coefficients have size $W^{-1/2}$),
  even the unseparated $L^1$ norm stalls at the same $Y^{c\delta_8/2}$
  barrier, though proving flatness is separate.
- **Does not prove or refute Statement 6 of `count_of_centers`.** That
  statement asks for a coupled four-congruence bound without passing
  through separate-moment Hölder.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|the width-8 count report]]
  proved the 4-piece $0.59904\dots$ floor under condition `(L)`, and
  [[research/g2_divergence/band_residence/count_of_centers|the count-of-centers report]]
  listed the five finite figures without an in-repo program.
- **New here:** exact in-repo pure-Python certification of all five
  finite width-8 certificates (including the word-vs-string distinction
  in Cert 1a and brute-force cross-check of the carry DP), and the
  unconditional universal separate-moment $L^p$ wall
  $\delta_8/(2-\delta_8)\in(0.53761050,0.53761051)$ across all $m\ge2$,
  $p_j\ge2$, and $c\ge1$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`, and
`wiki/research/g2_divergence/band_residence/` for `0.53761050`,
`240 alpha - 133`, `2^133 > 3^80`, and `150419736365798555372543499204484753628919`.
Only the 4-piece $0.59904\dots$ case and un-rerun report figures were on
file.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof and independently reproduced all five
finite certificates in exact arithmetic on 2026-12-07
(`refutation-failed`).

**Dependency roles.** None; the proof is completely self-contained,
unconditional, and effective.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (zero dependencies).
- [ ] Apply Cert 1a in `L13591` to exclude shifted-agreement passes across
  all shifts $|t|\le\lfloor 0.54 n\rfloor$.
