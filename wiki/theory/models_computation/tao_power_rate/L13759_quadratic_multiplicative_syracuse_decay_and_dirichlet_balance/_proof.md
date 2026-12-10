---
name: theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_proof
desc: |
  Proof of L13759: height-packing D_r, head max-atom w_p^r, 2k >= m
  linearization for quadratic/multiplicative Syracuse phases, Gauss
  counterexample, sharp single-row deficit (4)-(5), periodic kernel (3),
  UB-free minorant ceilings kappa_2..4, quinary m^(-1/2) barrier, and p=139
  cycle; exact Dirichlet transfer (2)-(3), dual/full-rank barrier, Component
  Balance (9)-(11) via L13756 (E3) or Tao Prop. 1.14, and O/5O/dO controls.
tags: []
sources:
  - Terence Tao, Almost all orbits of the Collatz map attain almost bounded
    values, Forum Math. Pi 10 (2022), e12 (arXiv:1909.03562v7), Propositions
    1.14 and 1.17 (library/tao_2019_almost_all_orbits/proposition_1_14,
    library/tao_2019_almost_all_orbits/proposition_1_17).
  - D. Barina, Improved verification limit for the convergence of the Collatz
    conjecture, J. Supercomput. 81 (2025), 810
    (library/barina_2025_improved_verification_limit).
created: 2026-12-10T01:35:00Z
updated: 2026-12-10T01:35:00Z
---

# theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_proof

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|..]]

***

Clause (a) (except the $A_\infty < \infty$ corollary citing Tao Prop. 1.17) and
Clauses (b1) and (b3) are completely self-contained (zero imports). Clause (b2)
consumes the zero-import Syracuse fine-digit mixing bound
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1)]]
`(E3)` (equivalently
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao (2019), Proposition 1.14]]).

## Proof of (a): Quadratic/multiplicative Syracuse decay, block kernels, and cycle divisors

### Part (a1): Height-packing collision bound, head max-atom, and exponential decay

Fix $(p, c) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$ and $N = p^m$. Since unit
dilation $x \mapsto c x$ permutes residues and frequencies identically, take
$c = 1$ without loss of generality and set $Y_n = \sum_{j = 1}^n p^{j - 1} 2^{-H_j}$.

1. *Height-packing collision bound $D_r$:* For fixed height $H_n = h$, the
   positive integer numerator $V_n = 2^h Y_n$ determines the gap word
   $(a_1, \dots, a_n)$ uniquely: for $n \ge 2$,
   $V_n - p^{n - 1} = 2^{a_n} V_{n - 1}$ with $V_{n - 1}$ odd, recovering
   $a_n$ recursively and finally $a_1$ from $h$. Within any residue cell mod
   $N$, distinct numerators $V_w$ at height $h$ are spaced by at least $N$; if
   a cell contains $t$ words, ordering them gives
   $t^2 \le \sum_w (1 + 2 V_w / N)$. Multiplying by $N 2^{-2 h}$ and summing
   over cells gives, for $P_h(x) = \Pr(Y_n \equiv x \bmod N,\; H_n = h)$,
   $$
   N \sum_x P_h(x)^2 \le N\,\mathbb{E}[2^{-H_n}; H_n = h] + 2\,\mathbb{E}[Y_n; H_n = h].
   $$
   Cut at $L = 12(n + m)$ and apply Cauchy–Schwarz across $h \le L$. Since
   $\mathbb{E}[(4/3)^{H_n}] = 2^n$, the omitted tail $h > L$ contributes at
   most $\sqrt{N}\, 2^n (3/4)^L \le 1$ to $\sqrt{D}$ for $N \le 5^m$. Using
   $\mathbb{E}[2^{-H_n}] = 3^{-n}$ and
   $\mathbb{E}[Y_n] = \frac{1}{3}\sum_{j = 0}^{n - 1} (p/3)^j$ gives
   $$
   \sqrt{D} \le 1 + \sqrt{L\left(N 3^{-n} + \frac{2}{3}\sum_{j = 0}^{n - 1} (p/3)^j\right)}.
   $$
   At native depth $r$ ($N = p^r$), this proves $D_r = O((1 + r)^2)$ for
   $p = 3$ and $D_r = O((1 + r)(5/3)^r)$ for $p = 5$. (On ternary maps,
   combining $\sum_{\mathrm{prim}} |\widehat{P}_j|^4 \le M_j^2 D_j$ with
   $M_j = O_B(j^{-B})$ from
   [[../library/tao_2019_almost_all_orbits/proposition_1_17|Tao (2019), Proposition 1.17]]
   gives $A_m \uparrow A_\infty < \infty$.)
2. *Head max-atom bound $w_p^r$:* Fixing $Z_j \bmod p$ forces a unique class of
   $a_1 \bmod (p - 1)$ (since $\operatorname{ord}_p(2) = p - 1$), whose
   maximum probability is $(1/2)/(1 - 2^{-(p - 1)}) = w_p$, where $w_3 = 2/3$
   and $w_5 = 8/15$. Conditioned on $a_1$, fixing $Z_j \bmod p^j$ forces a
   unique residue mod $p^{j - 1}$ for the remaining $j - 1$ letters; induction
   gives $\max_x \Pr(Z_j \equiv x \bmod p^j) \le w_p^j$ (hence also for any
   head of length $k \ge j$ by projection).
3. *Linearization and Cauchy–Schwarz:* Set $r = \lfloor m/2 \rfloor$ and
   $k = m - r$ (so $2 k \ge m$), and split $Z_m = Z_k + p^k 2^{-H_k} Z'_r$
   with independent suffix $(H'_r, Z'_r)$.
   - *Quadratic phase ($p \nmid u$):* Because $2 k \ge m$,
     $u Z_m^2 + v Z_m \equiv u Z_k^2 + v Z_k + p^k \eta Z'_r \pmod{p^m}$ with
     random suffix frequency $\eta := 2^{-H_k}(v + 2 u Z_k) \bmod p^r$.
   - *Multiplicative phase ($\chi \bmod p^m$ primitive, $m \ge 2$; $m = 1$
     trivial):* On the subgroup $1 + p^k \mathbb{Z}/p^m\mathbb{Z}$ (which is
     additive since $2 k \ge m$), primitivity gives $\chi(1 + p^k y) = e_{p^r}(d y)$
     with $p \nmid d$, so factoring out $\chi(Z_k)$ produces suffix frequency
     $\eta := d 2^{-H_k} Z_k^{-1} \bmod p^r$.

   In both cases, for any fixed height $h \le 12 k$ and residue $y \bmod p^r$,
   the event $\{\eta = y,\; H_k = h\}$ specifies at most one head residue
   $Z_k \bmod p^r$, having probability $\le w_p^r$. Heights $h > 12 k$ have
   probability at most $2^k (3/4)^{12 k} = d^k$ where
   $d = 2(3/4)^{12} = 0.063352... < w_5 < w_3$. Hence
   $\|\operatorname{Law}(\eta)\|_\infty \le (12 k + 1) w_p^r + d^k \ll (1 + m) w_p^r$.
   By Parseval and pointwise domination of twisted by untwisted mass,
   $\sum_{y \bmod p^r} |\Phi_r(y, t)|^2 \le D_r$. Applying Cauchy–Schwarz to
   $\mathbb{E}[\Phi_r(\eta, t) e^{i t H_k} \cdot (\text{unit phase})]$ yields
   $$
   \le \sqrt{D_r \|\operatorname{Law}(\eta)\|_\infty}
   \ll (1 + m)^2 \begin{cases} (2/3)^{r/2} & (p = 3), \\ (8/9)^{r/2} & (p = 5), \end{cases}
   $$
   since $(5/3)(8/15) = 8/9$ for $p = 5$.
4. *Unit-supported Gauss counterexample:* For $m \ge 2$, $0 < \beta \le 1$, and
   primitive $v$, let
   $p(x) := \varphi(N)^{-1}(1 + \beta\cos(2\pi v x / N))\mathbf{1}_{p \nmid x}$.
   Since $m \ge 2$ and $p \nmid v$, Ramanujan sums at $v$ and $2 v$ vanish, so
   $p$ is a probability distribution with linear Fourier coefficient
   $\hat{p}(v) = \beta/2$. Writing $\mathbf{1}_{p \nmid x} = 1 - p^{-1}\sum_{j = 0}^{p - 1} e_p(j x)$
   decomposes every primitive quadratic average into complete primitive Gauss
   sums of modulus $N^{1/2}$ (normalized by $\varphi(N)^{-1} = O_p(N^{-1})$),
   giving $O_p(N^{-1/2})$; similarly, for every primitive multiplicative $\chi$,
   the constant mode vanishes and the two primitive additive twists have
   modulus $N^{1/2}$, giving $O_p(N^{-1/2})$. Moreover, squaring and shifting
   shows $|N^{-1}\sum_x e_N(-u x^2 - a x)| = N^{-1/2}$ for every $a$, so
   chirp inversion has $\ell^1$ mass $N^{1/2}$.

### Part (a2): Sharp single-row deficit `(4)`–`(5)` and pathwise obstruction

Fix $L \ge 2$, $p \in \{3, 5\}$, $m \ge L$, and primitive $v$; let
$u \equiv c v / 4 \pmod N$ be the nonzero centered representative
($|u| < N/2$) and $b := v_2(|u|)$.

- *Upper bound on $1 - \gamma_{m, L}(v)$:* Factor out the common final-letter
  phase at each height $h$. For compositions with $H_{L - 1} \le b + 2$, every
  interior gap satisfies $H_j \le b + 2$, so using $c v \equiv 4 u$ every
  phase in $S_{L, h}(v)$ lifts to a real angle of magnitude
  $\le C_{p, L} |u| / N$; taking real parts and $1 - \cos x \le x^2/2$ loses
  at most $O_{p, L}((u/N)^2)$. All words with $H_{L - 1} > b + 2$ contribute at
  most twice their probability
  $2 \cdot 2^{-(b + 2)} \sum_{i = 0}^{L - 2} \binom{b + 2}{i} \ll_L (1 + b)^{L - 2} 2^{-b}$.
- *Lower bound on $1 - \gamma_{m, L}(v)$:* At height $L + 1$, pairing the two
  compositions $(1, 2, 1, \dots, 1)$ and $(2, 1, 1, \dots, 1)$ loses
  $2^{-(L + 1)} \cdot 2(1 - |\cos(\pi u/N)|) \gg_L (u/N)^2$. For the second
  term, write $u = 2^b d$ ($d$ odd); we may assume $|u|/N \le (2 p^{L - 2})^{-1}$
  (otherwise $(u/N)^2 \gg_{p, L} 1$). For every positive length-$(L - 2)$
  prefix of sum $s \le b + 1$ (there are $\binom{b + 1}{L - 2}$ of them), pair
  the two extensions appending $(b + 2 - s, 2)$ and $(b + 3 - s, 1)$ at height
  $b + 4$. Their phase difference in turns is
  $p^{L - 2} d \cdot 2^{-1} / N \equiv \frac{1}{2} + \frac{p^{L - 2} d}{2 N} \in [1/4, 3/4] \pmod 1$
  (since $p^{L - 2} d$ is odd and $|p^{L - 2} d| \le N/2$), losing at least
  $(2 - \sqrt{2}) 2^{-(b + 4)}$ per disjoint pair. (For $b < L$, place the two
  variable letters at the start followed by $L - 2$ ones, at height $b + L + 2$.)
  This proves `(4)`.
- *Optimization `(5)` and pathwise obstruction:* Since $|u| \ge 2^b$, balancing
  $2^{2 b}/N^2$ against $(1 + b)^{L - 2} 2^{-b}$ (using weighted geometric mean
  $(1/3, 2/3)$ when $b \ge \frac{1}{2}\log_2 N$) gives lower bound
  $\gg_{p, L} N^{-2/3} (1 + \log N)^{2(L - 2)/3}$, matched by $u = 2^b$ with
  $2^b \asymp N^{2/3} (1 + \log N)^{(L - 2)/3}$. Starting at $c v \equiv 2^m$
  and taking minimal block heights yields residual frequencies $2^j$ at depth
  $j$, whose losses $\ll_{p, L} (2/p)^{2 j} + j^{L - 2} 2^{-j}$ are summable,
  bounding the pathwise row-product supremum strictly away from $0$.

### Part (a3): Exact periodic formula `(3)`, rate ceilings $\kappa_L$, quinary barrier, and `(6)`

1. *Exact $d_m$-periodic formula `(3)`:* Set $P_0(h) = 1$,
   $F_j(h) = e_N(c p^{j - 1} v 2^{-h}) P_{j - 1}(h)$, and
   $P_j(h) = \sum_{1 \le u < h} F_j(u)$, so $|S_{\ell, h}(v)| = |P_{\ell - 1}(h)|$.
   Let $E_k$ average $d_m$-periodic functions over fibers of reduction mod $d_k$.
   For any primitive phase at conductor $p^k$ ($k \ge 2$), the $p$ lifts sum to
   $0$, giving $E_{m - 1} F_1 = 0$. Inductively, $E_{m - j} F_j = 0$ implies
   $F_j$ has zero mean, so $P_j$ is $d_m$-periodic with $E_{m - j} P_j$
   constant; multiplying by the conductor-$p^{m - j}$ phase and applying
   $E_{m - j - 1}$ yields $E_{m - j - 1} F_{j + 1} = 0$ while $m - j \ge 2$.
   Thus $P_{\ell - 1}$ is $d_m$-periodic and
   $$
   B_{m, L}(v) = \frac{\sum_{h = 1}^{d_m} 2^{-h} |P_{\ell - 1}(h)|\, B_{m - \ell, L}(v 2^{-h})}{1 - 2^{-d_m}}. \tag{3}
   $$
2. *Weighted ternary rate ceilings $\kappa_2, \kappa_3, \kappa_4$:* Discretize
   $y = (c v 2^{-(H - 1)} \bmod N) / N \in [0, 1)$ into $K = 2^{19}$ cells
   $i = \lfloor K y \rfloor$ ($H = 13, Q = 2^{30}$). Evaluating the interior
   sum at the cell midpoint $(2 i + 1)/(2 K)$ with 128-bit `flint.arb` roots
   and exact floor-division integer arithmetic (verified in
   [evidence/main.py](evidence/main.py) with zero signed-shift UB and exact
   2-limb integer norm bounds) subtracts both the Lipschitz error
   $(22/7)(K 2^h)^{-1} \sum_{\mathrm{cuts}} d$ and the fixed-point error
   $32 / 2^{46}$ to yield a rigorous lower weight $W_{h, i} / Q \le w_{m, L}(v, h)$.
   Since child states obey $2^h y' \equiv p^L y \pmod 1$ and $2^h \mid K$,
   every possible child cell lies in $\{b_s + k K / 2^h : 0 \le k < 2^h\}$ for
   $p^L i \le s < p^L (i + 1)$. Iterating $T_- F$ yields strictly positive
   integer vectors $F$ with $T_- F \ge (\lambda_L / Q) F$ for
   $\lambda_2 = 561762230/Q$, $\lambda_3 = 332736822/Q$,
   $\lambda_4 = 154497294/Q$, giving $B_{k, L}(v) \ge C_L a^k$ ($a = \lambda_L^{1/L}$)
   at every conductor $k$.

   Now fix $\sigma < s < 2$ ($\sigma = \log_2 3$), large constant $d$,
   $b = \lfloor \sigma m \rfloor - d$, $n = L\lfloor b / (s L) \rfloor$, and
   $c v \equiv 2^b \pmod{3^m}$. Condition on $H_n = b$; by cyclic rotation of
   centered increments, at least a $1/n$ fraction of compositions satisfy
   $H_j \ge b j / n$ for all $0 \le j \le n$. On that block-measurable event,
   at every prefix block $j$ we have $2^{b - H_j}/3^{m - j} \le 2^{-d} (3/2^s)^j$,
   so squared-angle losses sum to $< 1/2$ for large $d$, giving prefix product
   $\ge 1/2$ while the suffix starts at frequency $1$ and satisfies
   $\ge C_L a^{m - n}$. By Stirling,
   $2^{-b}\binom{b - 1}{n - 1} \gg_{s, L} n^{-1/2} e^{-n I(s)}$ where
   $I(s) = \ln(2/s) + (s - 1)\ln(2(s - 1)/s)$, giving
   $\overline{M}_{m, L} \gg m^{-3/2} \exp(-m[(\sigma/s) I(s) + (1 - \sigma/s)(-\ln a)])$.
   Optimizing at $s = 1 + a > \sigma$ yields
   $\kappa_L = -\ln a + \sigma\ln(2 a / (1 + a))$:
   $\kappa_2 = 0.046521559292... < 0.046522$,
   $\kappa_3 = 0.051015649541... < 0.051016$, and
   $\kappa_4 = 0.054487395551... < 0.054488$.
3. *Quinary $m^{-1/2}$ obstruction:* For $p = 5$, fix $2 < t_0 < \log_2 5$, set
   $n = m - d$ divisible by $L$ ($d$ large constant), force the terminal $d$
   gaps to $1$, condition on $H_n = 2 n$, and take $c v \equiv 2^{2 n + d}$.
   For a uniform composition of $2 n$, the reversed partial sum $S_i > t_0 i$
   means fewer than $i$ of the $n - 1$ separators lie in $[1, \lfloor t_0 i \rfloor]$;
   by Hoeffding's sampling-without-replacement inequality, its negative
   exponential moment is at most $(1 - \theta + \theta e^{-\lambda})^{\lfloor t_0 i \rfloor}$
   ($\theta = (n - 1)/(2 n - 1)$), yielding $\Pr(S_i > t_0 i) \le C e^{-c i}$
   since $t_0 / 2 > 1$. Choosing $M$ so the tail union bound is $< 1/2$ ensures
   that with probability $\ge 1/2$, $S_i \le t_0(i + M)$ at all block
   boundaries, bounding angles by $O_L((2/5)^d 2^{t_0 M}(2^{t_0}/5)^i)$ and
   making squared-angle losses sum to $< 1/2$ for large $d$. Since
   $\Pr(H_n = 2 n) = 2^{-2 n}\binom{2 n - 1}{n - 1} \gg n^{-1/2}$, this proves
   $\overline{M}_{m, L} \gg_L m^{-1/2}$.
4. *Occupation equivalence `(6)`:* Under the normalized chain
   $Q(v, h) = w(v, h) / \gamma(v)$, $\gamma \ge 2^{-L}$ gives
   $-\ln \gamma(v) \asymp_{p, L} D(v, m) := (u/N)^2 + (1 + b)^{L - 2} 2^{-b}$,
   so splitting $\mathbb{E}_Q[\prod \gamma(v_r)]$ at
   $\sum_r D(v_r, m - r L) \le \eta m$ proves equivalence of exponential decay
   of $\overline{M}_{m, L}$ and uniform exponential decay of `(6)`.

### Part (a4): Full-group cycle-divisor counterexample and small inverse trees

Iterating a composition $(a_0, \dots, a_{K - 1})$ with $\sum a_i = S$ gives
$x_0 \Delta = c C$ where $\Delta = 2^S - p^K$ and
$C = \sum_{i = 0}^{K - 1} p^{K - 1 - i} 2^{s_i}$. On $3x - 1$, the $17$-cycle
$17 \to 25 \to 37 \to 55 \to 41 \to 61 \to 91 \to 17$ has gap word
$(1, 1, 1, 2, 1, 1, 4)$, $(S, K) = (11, 7)$, $\Delta = 2048 - 2187 = -139$,
and $C = 2363 = 17 \cdot 139$. Direct modular exponentiation modulo prime $139$
gives $2^{69} \equiv -1$, $2^{46} \equiv 96$, $2^6 \equiv 64 \pmod{139}$,
certifying $\operatorname{ord}_{139}(2) = 138$; since $2^{11} \equiv 3^7$
generates $\mathbb{F}_{139}^\times$, $\operatorname{ord}_{139}(3) = 138$ as
well. Similarly, $3811/29$ on $3x + 1$ at $(65, 41)$ has
$\Delta = 19 \cdot 29 \cdot 17021 \cdot 44835377399$ with $2$ primitive modulo
$19$ and $29$. Direct enumeration of $B_k \cap [1, X]$ gives $E / |B|^3 = 7/16$
($3x + 1$) vs $139/343$ ($3x - 1$) at $(4, 16)$ and $1/2$ vs $19/36$ at $(8, 8)$.

## Proof of (b): Exact Dirichlet transfer, barriers, and Component Balance

### Part (b1): Exact transfer `(2)`–`(3)`, averaged spectrum, dual obstruction, and full-rank barrier

1. *Exact transfer `(2)`–`(3)` and error bound:* Every $m \in M$ pairs
   bijectively with $(n, j) = (S(m), v_2(p m + c))$ where $n \in M$, $p \nmid n$,
   $n \equiv b_j(r) \pmod{p N}$ for $r = m \bmod N$, and $m = (2^j n - c)/p > 0$.
   Summing $m^{-s} = (p / 2^j)^s n^{-s} + [m^{-s} - (m + c/p)^{-s}]$ over
   $m \in M, m \equiv r \pmod N$ and subtracting any congruent nonpositive
   children $m = (2^j n - c)/p \le 0$ ($Z_{N, r}(s)$) yields
   $v_N(s) = Q v_{p N}(s) = P_N(s) v_{p N}(s) + e_N(s)$. For $c \in \{1, -1\}$,
   $2^j n - c \ge 2 - 1 > 0$ always, so $Z_N = 0$; for $(3, 5)$, $2^j n - 5 \le 0$
   holds iff $n = 1, j = 1$ (giving $m = -1$), subtracting $(3/2)^s$ in row
   $-1 \bmod N$ iff $1 \in M$. At $s = 1$ on $3x + 1$ with $\min M > B$,
   $0 < E = \sum_{m \in M} \frac{1}{m(3 m + 1)} < \sum_{k \ge B} \frac{1}{3 k(k + 1)} = \frac{1}{3 B}$
   (and $< 2^{-71}/3$ on $1$-free $M$ by Bařina 2025).
2. *Averaged operator `(4)`–`(5)`:* With uniform lift $U$, $A = P_N U = \lambda K$
   where $\lambda = p^{s - 1}/(2^s - 1)$ and
   $(K f)(r) = \sum_{j \ge 1} (2^s - 1) 2^{-j s} f((p r + c) 2^{-j} \bmod N)$.
   After $k$ steps the initial residue is multiplied by $p^k \equiv 0 \pmod{p^k}$,
   so $K^k = \mathbf{1}\pi_{k, s}^T$ with $\pi_{k, s}$ given explicitly by the
   finite geometric sum `(5)`.
3. *Exact finite dual obstruction:* Let $k \ge 1$, $s > 0$, and suppose
   $w \ge 0$ satisfies $Q^T w \ge P_N(s)^T w$. Pick the unit
   $r \equiv -c / (p - 2) \pmod N$ and its lift
   $b \equiv (p r + c)/2 \pmod{p N}$. Then $b \equiv r \pmod N$ and $b = b_1(r)$,
   so reading column $b$ gives $w_r \ge (p/2)^s w_r$, forcing $w_r = 0$ (since
   $p/2 > 1, s > 0$). Because every row $r'$ has $P_N(s)_{r', b} > 0$ (as $2$
   generates $(\mathbb{Z}/p N \mathbb{Z})^\times$), column $b$ yields
   $0 = w_r \ge \sum_{r'} P_N(s)_{r', b} w_{r'} \implies w = 0$. Conversely, at
   $s > 1$, testing $P_N(s)^T w \ge Q^T w$ against the finite strictly-positive
   full odd column $v_{p N}(s)$ (conjugated to $c = 1$) gives
   $0 \ge w^T(Q - P_N(s)) v_{p N}(s) = w^T e_N(s) > 0$ unless $w = 0$.
4. *Full row rank and finite-positive / infinite-signed barrier:* Suppose
   $w^T (Q - P_N(s)) = 0$ ($w \in \mathbb{R}^N$, $s > 0$). Define
   $h(b) := w((b - c)/p)$ for $b \equiv c \pmod p$ (and $0$ otherwise) on
   $\mathbb{Z}/p N\mathbb{Z}$, and $F(b) := \sum_{j \ge 1} t^j h(2^j b)$
   ($t = 2^{-s}$). Then $P_N(s)^T w = p^s F$ and $h(b) = t^{-1} F(b/2) - F(b)$.
   Equality $P_N(s)^T w = Q^T w$ says $F$ is constant on lifts mod $N$; hence
   $h$ descends to mod $N$, so $w$ descends to level $k - 1$ satisfying the
   same equation. Inducting to $k = 0$ ($N = 1$), the nonunit column $0 \bmod p$
   gives $w_0 = 0$, proving $w = 0$. Thus $Q - P_N(s)$ has full row rank for
   all $k \ge 1, s > 0$. At $s = 1$, $Q\mathbf{1} = P_N(1)\mathbf{1}$, so for
   any finite forcing $u \in \mathbb{R}^N$ any solution of $(Q - P_N(1)) z = u$
   shifted by $+C \mathbf{1}$ is strictly positive. Across the infinite tower,
   the same $F$-descent shows $P_k^T w \in \operatorname{im} Q_k^T \iff w \in \operatorname{im} Q_{k - 1}^T$;
   taking annihilators gives $P_k(\ker Q_k) = \ker Q_{k - 1}$ ($k \ge 1$) and
   $P_0(\ker Q_0) = \mathbb{R}$, inductively lifting any coherent signed
   forcing $\{u_k\}$ to an exact infinite solution $z_k = Q_k z_{k + 1} = P_k z_{k + 1} + u_k$.

### Part (b2): Unconditional Component Balance Theorem `(9)`–`(11)`

Fix $p = 3$, $c \in \{1, -1, 5\}$, and any fully invariant odd set $M$.

1. *Compactness and Haar-invariant density:* Taking any simultaneous
   subsequential limit of $t v_N(1 + t)$ ($t \downarrow 0$) or
   $H_N(X) / \log X$ ($X \to \infty$) across all $N = 3^k$ yields coherent
   cylinder masses bounded by $1/(2 N)$ (by comparison with all odd integers in
   each residue class), hence a measure $f\, dU_3$ on $\mathbb{Z}_3$ with
   $0 \le f \le 1/2$ ($U_3$ Haar probability). Because $e_N(1)$ and the cutoff
   flux $F_N(X)$ in `(6)` are $O(1)$ entrywise, the limiting measure satisfies
   the homogeneous tower $Q = P_N(1)$ at every $N = 3^k$. Defining
   $(K f)(x) := \sum_{j \ge 1} 2^{-j} f((3 x + c)/2^j)$ on $\mathbb{Z}_3$,
   integrating over every cylinder $C$ and changing variables (Jacobian $3$)
   shows $f = K f$ $U_3$-almost everywhere; since every branch preserves
   Haar-null sets, $f = K^n f$ $U_3$-a.e. for every $n \ge 1$.
2. *Ergodic constancy via `L13756(a1)` `(E3)` (or Tao Prop. 1.14):* Let $g_n$
   be the uniformly lifted density of $\pi_{n, 1}$ on $\mathbb{Z}_3$. Starting
   from Haar $U_3$, the $n$-step pushforward is $g_n\, dU_3$. By
   `L13756(a1)` `(E3)` (after unit permutation $v \mapsto c v$, zero imports;
   or equivalently Tao Prop. 1.14), $\|g_n - g_m\|_1 \ll_A m^{-A}$ for all
   $n \ge m \ge 1$, so $g_n \to g$ in $L^1(U_3)$ and $\{g_n\}$ is uniformly
   integrable. Starting instead from $U_3$ conditioned on any level-$k$
   cylinder $C$, the $n$-step law is dominated by $3^k g_n\, dU_3$ and agrees
   identically with $\pi_{n, 1}$ modulo $3^n$ (since $3^n$ erases the input).
   Approximating bounded $f$ in $L^1(U_3)$ by cylinder functions and using
   uniform integrability gives
   $\frac{1}{U_3(C)} \int_C f\, dU_3 = \frac{1}{U_3(C)} \int_C K^n f\, dU_3 \to \int f g\, dU_3$
   for every cylinder $C$. Thus $f$ is constant $U_3$-a.e., proving `(9)`.
3. *Order-one Abel balance `(10)`, `(10a)`, and averaged cutoff `(11)`:* For
   $N = 3^k$, Taylor-expanding $P_N(1 + t) = P_N(1) + t P'_N(1) + O(t^2)$ in
   $e_N(1 + t) + P_N(1 + t) v_{3 N}(1 + t) - v_N(1 + t) = 0$, noting
   $e_N(1 + t) = e_N(1) + o(1)$, $v_{3 N}(1 + t) = O(1/t)$, and applying `(9)`
   at level $3 N$ with derivative row sum
   $\sum_{j \ge 1} 3 \cdot 2^{-j} \log(3/2^j) = 3\log(3/4)$ yields `(10a)`; at
   $N = 1$, $P_1(1)$ has weights $a = 1$ on $l \equiv c \pmod 3$ and $b = 2$ on
   $h \equiv 2^{-1} c \pmod 3$, so $P_1(1) v_3 - v_1 = D_h - D_0$, giving
   `(10)`. For `(11)`, the exact cutoff identity `(6)` gives
   $H_h(u) - H_0(u) + \Delta_M(1) = -F_1(u) + \Delta_M(1) - e_1[u]$;
   integrating $\frac{du}{u}$ from $1$ to $X$, noting
   $e_1[u] \to \Delta_M(1)$, truncating the geometrically weighted $j$-sum
   using the uniform $O(1 + j)$ flux bound, using
   $\int_1^X [H_{3, b_j}((3 u + c)/2^j) - H_{3, b_j}(u)]\,\frac{du}{u} = \log(3/2^j) H_{3, b_j}(X) + O_j(1)$,
   and substituting `(9)` with $\sum_{j \ge 1} j 2^{-j} = 2$ yields `(11)`.

### Part (b3): Exact closed-form controls ($O, 5 O, d O$)

On all positive odd integers $O$ for $3x + 1$, writing $\psi$ for the digamma
function gives
$E_O = \sum_{k \ge 0} \frac{1}{(2 k + 1)(6 k + 4)} = \frac{1}{2}[\psi(2/3) - \psi(1/2)] = \log 2 - \frac{3}{4}\log 3 + \frac{\pi\sqrt{3}}{12}$
and
$C = \gamma_{O, 2} - \gamma_{O, 0} = \frac{1}{6}[\psi(1/2) - \psi(5/6)] = \frac{1}{4}\log 3 - \frac{\pi\sqrt{3}}{12}$
by Gauss's digamma theorem, whence $E_O + C = \frac{1}{2}\log(4/3)$ identically.
For $3x - 1$, switching the sign of $\frac{\pi\sqrt{3}}{12}$ gives the
corresponding values for $\gamma_{O, 1} - \gamma_{O, 0}$. For $3x + 5$ on
$M = 5 O$ (and generally $3x + d$ on $M = d O$ with $\gcd(d, 6) = 1$),
multiplication by $d$ conjugates $S_{3, 1}$ on $O$ to $S_{3, d}$ on $d O$,
scaling $R$, $E$, and the constant difference identically by $1/d$ (the extra
$d^{-s}$ derivative term cancels in the difference).
