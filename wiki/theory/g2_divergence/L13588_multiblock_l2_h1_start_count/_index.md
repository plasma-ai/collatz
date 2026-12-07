---
name: theory/g2_divergence/L13588_multiblock_l2_h1_start_count
desc: |
  Multi-block L^2 Fejer-Parseval start count <= 8 |F_B| sqrt(W_max) for
  K-block parity-word profile families using L13587 and Terras injectivity.
  Shatters the 0.56913... separate-moment wall and beats 2^(B/2) down to
  2^((5/7) s* B + o(B)) on macroscopic sawtooth cells. Non-effective.
tags: []
sources: []
id: L13588
statement: |
  Put alpha = log2 3, p = 1/alpha, q = (p - 2/5)/(3/5),
  H2(x) = -x log2 x - (1 - x) log2(1 - x), and s* = (3/5) H2(q).
  For a binary word w = (w_0, ..., w_(L-1)) of length L and a subset
  I subset [0, L), put O_w(I) = sum_(i in I) w_i and
  C_w = sum_(i=0)^(L-1) w_i 2^i 3^(O_w([i+1, L))). A positive integer x has
  parity word w under the shortcut map T (T(x) = x/2 for even x,
  (3x + 1)/2 for odd x) when (T^i(x) mod 2)_(i=0)^(L-1) = w.
  (a) Fix an integer K >= 1 and reals beta in (0, 1),
  eps in (0, (1 - beta)/32). For real B -> infinity put
  L = floor(2B / (1 + beta)) and E = L - B. Let F_B be a finite family of
  profiles of binary words of length L where each profile fixes: at most K
  disjoint free intervals J_1, ..., J_k subset [c_start, c_end) of total
  length F = sum_(m=1)^k |J_m| <= (1 - beta - 16 eps) L with
  c_start >= 4 eps B and L - c_end >= 4 eps B; all binary letters outside
  union J_m (at least beta L fixed positions in at most K + 1 runs); and a
  partition of each J_m into sub-blocks of length r = r_B (r -> infinity,
  r = o(B)) with the one-count fixed on each sub-block (and any incomplete
  end sub-block). Suppose that for every profile, taking a sub-block
  boundary c_mid splitting the free positions into I_1 subset [c_1, d_1)
  (d_1 = c_mid) and I_2 subset [c_2, d_2) (d_2 = c_end) with
  |I_1|_free, |I_2|_free <= F/2 + r, every word w in the profile satisfies:
  (1) R_w(J) := max_(s <= i <= s+h) (alpha O_w([i, s+h)) - (s + h - i))
      <= eps B / (2K) on every free interval J = [s, s + h) of I_1 or I_2;
  (2) for each t in {1, 2} (when I_t has free intervals) and every integer
      i in [s_m, s_m + h_m] of every free interval J_m = [s_m, s_m + h_m)
      of I_t, i - alpha O_w([0, i)) <= c_t - 2 eps B and
      alpha O_w([i, d_t)) - (d_t - i) <= (L - d_t) - 2 eps B.
  Let W_max be the maximum word count in any single profile of F_B.
  Then for all sufficiently large B (not effective), the number of positive
  integers x in [1, 2^B) whose length-L parity word lies in F_B is at most
  8 |F_B| sqrt(W_max).
  (b) Fix any integer M >= 2 and let r = r_B satisfy r -> infinity,
  r = o(B). For the sawtooth family at L = floor(10B/7) and macroscopic
  cell length ell = floor(L/M) (each of M cells starting with
  1^(floor(2 ell/5)) followed by a free interval partitioned into
  length-r sub-blocks of floor(q r) ones, arbitrary letters on the
  L - M ell tail), the number of integer starts x in [1, 2^B) is at most
  2^(((5/7) s* + o(1)) B), where (5/7) s* lies in (0.4120361985, 0.4120361986),
  strictly below 1/2 and below the four-piece separate-moment lower limit
  (4 s* - 3/5)/3 in (0.56913423, 0.56913424).
  (c) For any K-block profile family with |F_B| = 2^(o(B)) meeting (1)-(2)
  at L = floor(2B / (1 + beta)) and W_max <= 2^(h L + o(B)), the starts in
  [1, 2^B) number at most 2^((h / (1 + beta) + o(1)) B). This beats
  2^(B/2) for all beta in (2 s* - 1, 1) under H1 word entropy h = s*
  (2 s* - 1 in (0.1537013559, 0.1537013560)), and for all beta in
  (beta_0, p) without H1 on the complement (h = (1 - beta) H2((p - beta)/(1 - beta)),
  beta_0 in (0.32999539, 0.32999540) < 2/5).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13587]
created: 2026-12-07T09:10:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13588_multiblock_l2_h1_start_count

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_proof|_proof]]: Complete proof of L13588: Terras's bijection, two-half decomposition of
R(w)/2^L, multi-block Subspace separation via L13587, weighted Fejer L^2
Parseval bound 8 |F_B| sqrt(W_max), sawtooth margin verification for every
fixed M >= 2, and fixed-run share thresholds.

[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence/_index|evidence/]]: Pure-Python evidence for L13588: 100-digit Decimal certification of s*,
(5/7) s*, 2 s* - 1, beta_0, and (4 s* - 3/5)/3; exact checks of Terras's
bijection, the R(w)/2^L two-half decomposition, and the Fejer kernel; and
ideal sawtooth Q-margins for M = 2..20.

***

**Pairing multi-block Subspace separation (`L13587`) with Terras's bijection
and weighted Fejér $L^2$ Parseval cuts the start count of any fixed-$K$
macroscopic-run profile family to $8|\mathcal F_B|\sqrt{W_{\max}}$,
shattering the separate-moment wall (`0.56913...`) and beating $2^{B/2}$
down to $2^{(\frac{5}{7}s^*+o(1))B}$ on every macroscopic sawtooth cell
length $\ell=\lfloor L/M\rfloor$.**

## Statement

Let $T(x)=x/2$ for even $x\ge1$ and $T(x)=(3x+1)/2$ for odd $x\ge1$. Put
$\alpha=\log_2 3$, $p=1/\alpha$, $q=(p-2/5)/(3/5)$,
$H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$, and $s^*=\frac{3}{5}H_2(q)$.
For a binary word $w=(w_0,\dots,w_{L-1})$ of length $L$ and a subset
$I\subset[0,L)$, write $O_w(I)=\sum_{i\in I}w_i$ and
$C_w=\sum_{i=0}^{L-1}w_i 2^i 3^{O_w([i+1,L))}$.

**Claim.** Assuming
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]]
(the published finite-place rational Subspace Theorem in dimension at
most $K+1$ at $S=\{\infty,2,3\}$):

- **(a) Multi-block $L^2$ start count.** Fix an integer $K\ge1$ and reals
  $\beta\in(0,1)$, $\varepsilon\in(0,(1-\beta)/32)$. Let $B\to\infty$ and
  put $L=\lfloor 2B/(1+\beta)\rfloor$ and $E=L-B$. Let $\mathcal F_B$ be
  a finite family of profiles of binary words of length $L$, each profile
  fixing:

  - at most $K$ disjoint **free intervals**
    $J_1,\dots,J_k\subset[c_{\mathrm{start}},c_{\mathrm{end}})$ of total
    length $F=\sum_{m=1}^k|J_m|\le(1-\beta-16\varepsilon)L$, with
    $c_{\mathrm{start}}\ge 4\varepsilon B$ and
    $L-c_{\mathrm{end}}\ge 4\varepsilon B$;
  - all binary letters outside $\bigcup_{m=1}^k J_m$ (at least $\beta L$
    fixed positions in at most $K+1$ fixed runs);
  - a partition of each $J_m$ into sub-blocks of length $r=r_B$
    ($r\to\infty$, $r=o(B)$) together with the one-count of every
    sub-block (and any incomplete end sub-block).

  Suppose that for every profile in $\mathcal F_B$, choosing a sub-block
  boundary $c_{\mathrm{mid}}\in[c_{\mathrm{start}},c_{\mathrm{end}}]$
  splitting the free positions into $I_1\subset[c_1,d_1)$ (with
  $d_1=c_{\mathrm{mid}}$ and $c_1\ge c_{\mathrm{start}}$ the left
  endpoint of the first free interval in $I_1$, if any) and
  $I_2\subset[c_2,d_2)$ (with $d_2=c_{\mathrm{end}}$ and
  $c_2\ge c_{\mathrm{mid}}$ the left endpoint of the first free interval
  in $I_2$, if any) satisfying
  $|I_1|_{\mathrm{free}},|I_2|_{\mathrm{free}}\le F/2+r$, every word $w$
  of the profile obeys:

  1. *(Internal rise bound):* For every free interval $J=[s,s+h)$ in
     $I_1$ or $I_2$ (after splitting at $c_{\mathrm{mid}}$),

     $$
     R_w(J):=\max_{s\le i\le s+h}\bigl(\alpha O_w([i,s+h))-(s+h-i)\bigr)
     \le\frac{\varepsilon B}{2K}.
     $$

  2. *(Height-envelope margins for $P_3$ and $Q$):* For each $t\in\{1,2\}$
     (whenever $I_t$ has at least one free interval) and every integer
     $i\in[s_m,s_m+h_m]$ of every free interval $J_m=[s_m,s_m+h_m)$ of
     $I_t$,

     $$
     i-\alpha O_w([0,i))\le c_t-2\varepsilon B, \qquad
     \alpha O_w([i,d_t))-(d_t-i)\le(L-d_t)-2\varepsilon B.
     $$

  Let $W_{\max}$ be the maximum number of words in any single profile of
  $\mathcal F_B$. Then for all sufficiently large $B$ (not effective),
  the number of positive integers $x\in[1,2^B)$ whose length-$L$ parity
  word lies in $\mathcal F_B$ is at most

  $$
  8\,|\mathcal F_B|\,\sqrt{W_{\max}}.
  $$

- **(b) Breaking the separate-moment and $1/2$ walls on macroscopic
  sawtooth cells.** Fix any integer $M\ge2$ and let $r=r_B$ satisfy
  $r\to\infty$, $r=o(B)$. Consider the sawtooth cell family at
  $L=\lfloor 10B/7\rfloor$ and $\ell=\lfloor L/M\rfloor$: each of the $M$
  cells $[j\ell,(j+1)\ell)$ ($0\le j<M$) begins with
  $1^{\lfloor 2\ell/5\rfloor}$ followed by a free interval of length
  $\ell-\lfloor 2\ell/5\rfloor$ partitioned into length-$r$ sub-blocks
  having $\lfloor q r\rfloor$ ones (and $\lfloor q r'\rfloor$ ones on any
  incomplete end sub-block of length $r'<r$), with arbitrary letters on
  the remaining $L-M\ell<M$ tail positions. Then the number of integer
  starts $x\in[1,2^B)$ in this family is at most

  $$
  2^{\left(\frac{5}{7}s^*+o(1)\right)B},
  $$

  where $\frac{5}{7}s^*\in(0.4120361985,0.4120361986)$ lies strictly
  below both $1/2$ and the four-piece separate-moment lower limit
  $(4s^*-3/5)/3\in(0.56913423,0.56913424)$ (and the global $M=2$,
  $\tau=3/17$ four-piece floor above $0.502177$).

- **(c) Macroscopic fixed-run thresholds.** For any $K$-block profile
  family with $|\mathcal F_B|=2^{o(B)}$ satisfying hypotheses (1)–(2) at
  $L=\lfloor 2B/(1+\beta)\rfloor$ and $W_{\max}\le 2^{hL+o(B)}$, the
  integer starts in $[1,2^B)$ number at most
  $2^{(h/(1+\beta)+o(1))B}$.

  - Under `H1` word entropy $h=s^*\in(0.5768506779,0.5768506780)$, this
    strictly beats $2^{B/2}$ for every fixed-run share
    $\beta\in(2s^*-1,1)$, where
    $2s^*-1\in(0.1537013559,0.1537013560)$.
  - Without `H1` on the complement (only $\beta L$ fixed ones in at most
    $K$ runs and global one-density $p$),
    $h=(1-\beta)H_2((p-\beta)/(1-\beta))$ strictly beats $2^{B/2}$ for
    every $\beta\in(\beta_0,p)$, where
    $\beta_0\in(0.32999539,0.32999540)<2/5$.

## What it says

**Beats separate-moment Hölder by keeping two balanced halves in $L^2$.**
In
[[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving report]],
clause (d) showed that four-piece separate-moment Hölder hits a hard
lower floor $(4s^*-3/5)/3$ (above $0.569134$) at $\tau=1/3$ on sawtooth
cells because splitting into $m\ge 4$ pieces loses a factor
$W^{1-1/m}$ in Parseval. By using
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]]
to separate all free intervals of each half $I_1,I_2$ *jointly* in
dimension at most $K+1$, the characteristic function factors into just
*two* independent halves $\phi_1(n)\phi_2(n)$. Weighted Cauchy–Schwarz
against the Fejér kernel then captures the full square-root saving
$O(\sqrt{W_1 W_2})=O(\sqrt{W})$.

**Pinpoints the remaining `H1` obstruction.** Clause (b) eliminates
every macroscopic sawtooth geometry ($\ell=\lfloor L/M\rfloor$, fixed
$M\ge2$) well below $2^{B/2}$, and clause (c) lowers the required
macroscopic fixed-run share to $\beta>0.15370135\dots$ under `H1` (and
$\beta>0.32999539\dots$ even without `H1`). The remaining obstruction to
quadratic residence under `H1` is therefore isolated strictly to
sublinear-run regimes ($\ell=o(B)$, growing block count $K\to\infty$).

## What it does not give

- **No coverage of sublinear runs ($K\to\infty$).** Both `L13587` and
  clause (a) require $K$ to be fixed independently of $B$. Sublinear runs
  such as $\ell\asymp\sqrt{\log i}$ in
  [[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495 section 9]]
  have $K=B/\ell\to\infty$.
- **No effective threshold $B_0$.** Inherited from `L13587` (Corvaja and
  Zannier 2005).
- **Controls fail as expected on $\mathbb Z_2$ and odd-denominator
  rationals.** A 2-adic start need not lie in $[1,2^B)$, so
  $R(w)/2^L\notin[0,2^{-E})$. For a rational $x=A/b$ with odd denominator
  $b\gg 2^B$ (such as a rational cycle with $b=2^N-3^K$), the congruence
  $bR(w)\equiv A\pmod{2^L}$ spreads $R(w)/2^L$ across $b$ translates
  $k/b+[0,2^{-E})$, breaking the single-arc Fejér majorant.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/band_residence/strict_saving_under_h1|the strict-saving report]]
  proved the single-block / separate-moment bounds (clauses (a)–(d)),
  including the $0.569134\dots$ four-piece lower limit on sawtooth cells.
- **New here:** the joint two-half multi-block $L^2$ start-count theorem
  for arbitrary fixed $K\ge1$, its sawtooth corollary reaching
  $\frac{5}{7}s^*\in(0.4120361985,0.4120361986)$ for every fixed
  $M\ge2$, and the sharp macroscopic fixed-run thresholds
  $2s^*-1\in(0.1537013559,0.1537013560)$ and
  $\beta_0\in(0.32999539,0.32999540)$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`, and
`wiki/research/g2_divergence/band_residence/` for `5/7`, `0.412036`,
`0.153701`, `0.329995`, and `8 |F_B| sqrt(W_max)`. No multi-block $L^2$
start count breaking the $0.569134\dots$ wall was on file.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof, the trimmed-tail sawtooth margins
(including the $O(r+B/r)$ floor-drift bound), and the numerical
thresholds on 2026-12-07 (`refutation-failed`).

**Dependency roles.**

- [[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587 (tier 0)]]:
  supplies the uniform separation $\|\theta_t(C(u)-C(u'))\|>1/H_0$ on
  each half $I_1,I_2$ in Step 3 of clause (a) (conditional on the
  published Corvaja–Zannier 2005 Subspace Theorem in dimension at most
  $K+1$ at $S=\{\infty,2,3\}$).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 alongside `L13587`.
- [ ] Extend from fixed-profile families to orbit-level residence under
  height hypotheses with at most $K$ macroscopic runs of ones.
