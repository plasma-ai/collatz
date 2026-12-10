---
name: theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance
desc: |
  Zero-import exponential decay << m^2 (2/3)^(m/4) (p=3) and (8/9)^(m/4) (p=5)
  for quadratic and multiplicative Syracuse phases closing L1166, Gauss
  counterexample, sharp single-row deficit (4)-(5), exact-int kernel ceilings
  kappa_2..4 (< 0.046522..0.054488), quinary m^(-1/2) barrier, and p=139
  full-group 17-cycle; exact Dirichlet transfer, dual/full-rank barrier, and
  Component Balance (9)-(11) via L13756 (E3) or Tao Prop. 1.14.
tags: []
sources:
  - Terence Tao, Almost all orbits of the Collatz map attain almost bounded
    values, Forum Math. Pi 10 (2022), e12 (arXiv:1909.03562v7), Propositions
    1.14 and 1.17 (library/tao_2019_almost_all_orbits/proposition_1_14,
    library/tao_2019_almost_all_orbits/proposition_1_17).
  - D. Barina, Improved verification limit for the convergence of the Collatz
    conjecture, J. Supercomput. 81 (2025), 810
    (library/barina_2025_improved_verification_limit).
id: L13759
statement: |
  Let (p, c) in {(3, 1), (3, -1), (3, 5), (5, 1)}, N = p^m, e_N(x) =
  exp(2 pi i x / N), a_1, a_2, ... i.i.d. geometric random variables with
  Pr(a_i = a) = 2^(-a) (a >= 1), H_j = sum_(i <= j) a_i, and
  Z_m = c sum_(j=1)^m p^(j-1) 2^(-H_j) in Z / N Z with law P_m, normalized
  collision D_m = N sum_x P_m(x)^2, additive energy A_m = N sum_z (P_m * P_m)(z)^2,
  and height-twisted transform Phi_m(v, t) = E[e_N(v Z_m) exp(i t H_m)]. For
  1 <= ell <= m, set S_(ell, h)(v) = sum_(H_ell = h) e_N(c v sum_(j=1)^ell p^(j-1) 2^(-H_j)),
  w_(m, ell)(v, h) = 2^(-h) |S_(ell, h)(v)|, gamma_(m, ell)(v) = sum_h w_(m, ell)(v, h),
  B_(0, L) = 1, B_(m, L)(v) = sum_(h >= ell) w_(m, ell)(v, h) B_(m - ell, L)(v 2^(-h))
  (ell = min(L, m)), and Mbar_(m, L) = max_(p nmid v) B_(m, L)(v).
  (a) QUADRATIC AND MULTIPLICATIVE SYRACUSE DECAY, SINGLE-ROW DEFICIT, KERNEL
  CEILINGS, AND CYCLE-DIVISOR COUNTEREXAMPLE (ZERO-IMPORT):
  (a1) Elementary exponential decay closing L1166: the height-packing collision
  bound gives D_r << (1 + r)^2 (p = 3) and D_r << (1 + r) (5/3)^r (p = 5)
  (and with Tao Prop. 1.17, A_m increases to A_infty < infinity on ternary
  maps). With head max-atom bound w_p^r (w_3 = 2/3, w_5 = 8/15) and
  r = floor(m/2), uniformly over every unit u (p nmid u), every v in Z, every
  primitive multiplicative character chi mod p^m, and every real t,
    |E[e_(p^m)(u Z_m^2 + v Z_m) exp(i t H_m)]|,  |E[chi(Z_m) exp(i t H_m)]|
      << (1 + m)^2 * ((2/3)^(r/2) for p = 3;  (8/9)^(r/2) for p = 5).
  Conversely, for m >= 2, 0 < beta <= 1, and primitive v, the unit-supported
  distribution p(x) = phi(N)^(-1) (1 + beta cos(2 pi v x / N)) 1_(p nmid x)
  exhibits O_p(N^(-1/2)) decay for every primitive quadratic and multiplicative
  phase while keeping linear Fourier mode beta/2 = Theta(1) (and chirp
  inversion of e_N(-u x^2) has l^1 mass N^(1/2)).
  (a2) Sharp single-row deficit (4)-(5) and pathwise obstruction: for fixed
  L >= 2, p in {3, 5}, m >= L, and primitive v with nonzero centered
  u = c v / 4 mod N and b = v_2(|u|), uniformly in v and m,
    1 - gamma_(m, L)(v) asymp_(p, L) (u/N)^2 + (1 + b)^(L - 2) 2^(-b)          (4),
    1 - max_(p nmid v) gamma_(m, L)(v) asymp_(p, L) N^(-2/3) (1 + log N)^(2(L-2)/3) (5).
  Along c v = 2^m taking minimal block heights, losses sum to O_(p, L)(1), so
  the supremum of pathwise row products stays bounded away from 0.
  (a3) Exact periodic kernel (3), weighted ternary rate ceilings, quinary
  m^(-1/2) obstruction, and occupation equivalence (6): B_(m, L)(v) admits the
  exact d_m-periodic representation (3) (d_m = (p - 1) p^(m - 1)). For p = 3
  and L in {2, 3, 4}, UB-free exact-integer cell minorants at K = 2^19, H = 13,
  Q = 2^30 (live-verified in evidence/main.py) certify lambda_2 = 561762230/Q,
  lambda_3 = 332736822/Q, lambda_4 = 154497294/Q, yielding
    Mbar_(m, L) >= c_L m^(-3/2) exp(-kappa_L m),
  with kappa_2 = 0.046521559292... < 0.046522,
  kappa_3 = 0.051015649541... < 0.051016,
  kappa_4 = 0.054487395551... < 0.054488.
  For p = 5 and every fixed L >= 2, Mbar_(m, L) >>_L m^(-1/2) for all m >= 1.
  Exponential decay of Mbar_(m, L) is equivalent to uniform exponential decay
  of Pr_Q(sum_r D(v_r, m - r L) <= eta m) for some eta > 0 (6).
  (a4) Full-group cycle-divisor counterexample and small inverse trees: on
  3x - 1, the 17-cycle has (S, K) = (11, 7), gap word (1, 1, 1, 2, 1, 1, 4),
  Delta = 2^11 - 3^7 = -139, C = 2363 = 17 * 139, and ord_139(2) = ord_139(3)
  = 138 = |F_139^*| (full multiplicative group); on 3x + 1, rational cycle
  3811/29 at (65, 41) has 2 generating F_19^* and F_29^*. Exact small
  inverse-tree energies E/|B|^3 reverse rank between (4, 16) and (8, 8) on
  3x + 1 vs 3x - 1.
  (b) EXACT DIRICHLET TRANSFER, DUAL/FULL-RANK BARRIER, AND COMPONENT BALANCE:
  For S(m) = (p m + c)/2^(v_2(p m + c)) on positive odd integers, any fully
  invariant odd set M, N = p^k, residue Dirichlet column v_N(s) with entries
  D_(M, r)^(k)(s) = sum_(m in M, m = r mod N) m^(-s), harmonic sum H_(N, r)(X),
  lifting sum Q, b_j(r) = (p r + c) 2^(-j) mod p N,
  P_N(s)_(r, b) = p^s sum_(j >= 1) 2^(-j s) 1_(b = b_j(r)) (2), and
  e_(N, r)(s) = sum_(m in M, m = r mod N) [m^(-s) - (m + c/p)^(-s)] - Z_(N, r)(s) (3):
  (b1) Exact transfer, averaged spectrum, finite dual obstruction, and
  full-rank barrier (zero-import): v_N(s) = Q v_(p N)(s) = P_N(s) v_(p N)(s)
  + e_N(s), where Z_N(s) = 0 except for the unique hole (n = 1, j = 1) on
  3x + 5 when 1 in M (subtracting (3/2)^s in row -1 mod N). For 3x + 1 with
  min M > B, 0 < Delta_M(1) := e_1(1) < 1/(3 B) (and < 2^(-71)/3 on 1-free M
  via Barina 2025). The averaged operator A = P_N U = lambda K has
  lambda = p^(s - 1)/(2^s - 1) and K^k = 1 pi_(k, s)^T (5). For every k >= 1
  and s > 0, no nonzero w >= 0 satisfies Q^T w >= P_N(s)^T w (and for s > 1,
  no nonzero w >= 0 satisfies P_N(s)^T w >= Q^T w). Moreover Q - P_N(s) has
  full row rank for every k >= 1 and s > 0: at s = 1 every prescribed finite
  forcing admits a strictly positive solution z > 0, and across the infinite
  tower P_k(ker Q_k) = ker Q_(k - 1) lifts every coherent signed forcing to
  an exact infinite solution.
  (b2) Unconditional Component Balance Theorem (zero-import via L13756 (E3),
  or via Tao 2019 Proposition 1.14): for p = 3, c in {1, -1, 5}, every fully
  invariant odd set M, every N = 3^k, and h = 2^(-1) c mod 3 (h = 2 for +1;
  h = 1 for -1, +5), as t -> 0+ and X -> infinity,
    t (D_(M, r)^(k)(1 + t) - D_M(1 + t)/N) -> 0,   (H_(N, r)(X) - H_M(X)/N)/log X -> 0   (9),
    D_h(1 + t) - D_0(1 + t) + Delta_M(1) = log(4/3) t D_M(1 + t) + o(1)                  (10),
    e_(N, r)(1) + [P_N(1) v_(3 N)(1 + t)]_r - v_(N, r)(1 + t) = N^(-1) log(4/3) t D_M(1 + t) + o(1) (10a),
    (1 / log X) int_1^X [H_h(u) - H_0(u) + Delta_M(1)] (du/u) = log(4/3) H_M(X)/log X + o(1) (11).
  (b3) Exact closed-form controls (zero-import): on all positive odds O for
  3x + 1, E_O = log 2 - (3/4) log 3 + pi sqrt(3)/12 = 0.322637805117417503519317...,
  C = (1/4) log 3 - pi sqrt(3)/12 = -0.178796768891527039799708..., and
  E_O + C = (1/2) log(4/3) = 0.143841036225890463719609...; on 3x + 5 with
  M = 5 O, E + (gamma_1 - gamma_0) = (1/10) log(4/3) = 0.028768207245178092743921...,
  and M = d O on 3x + d (gcd(d, 6) = 1) realizes exact balance at arbitrarily
  large minimum.
  [map: accelerated S and shortcut T]
status: proved
tier: 0
depends_on:
  - L13756
created: 2026-12-10T01:35:00Z
updated: 2026-12-10T01:35:00Z
---

# theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_proof|_proof]]: Proof of L13759: height-packing D_r, head max-atom w_p^r, 2k >= m linearization for quadratic/multiplicative Syracuse phases, Gauss counterexample, sharp single-row deficit (4)-(5), periodic kernel (3), UB-free minorant ceilings kappa_2..4, quinary m^(-1/2) barrier, and p=139 cycle; exact Dirichlet transfer (2)-(3), dual/full-rank barrier, Component Balance (9)-(11) via L13756 (E3) or Tao Prop. 1.14, and O/5O/dO controls.

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/_index|evidence/]]: Zero-assert flint.arb, exact int/Fraction, and sympy verification suite for L13759 verifying Syracuse level-1/2 laws and 1/sqrt(21) quadratic transform, periodic kernel (3), UB-free exact-integer K=2^19 minorant certificates for kappa_2..4 (< 0.046522..0.054488), 17-cycle ord_139(2)=138, small inverse-tree energies, exact Dirichlet cutoff (6) at X=128 (with 3x+5 hole), symbolic full row rank of Q - P_N(s), and 24-digit O/5O constants.

***

**Proves elementary zero-import exponential decay
$\ll (1 + m)^2 (2/3)^{\lfloor m/2 \rfloor/2}$ ($p = 3$) and
$(8/9)^{\lfloor m/2 \rfloor/2}$ ($p = 5$) for primitive quadratic and
multiplicative Syracuse phases closing `L1166`, together with the sharp
single-row deficit `(4)`–`(5)`, exact UB-free positive-kernel rate ceilings
$\kappa_2 < 0.046522, \kappa_3 < 0.051016, \kappa_4 < 0.054488$, quinary
$m^{-1/2}$ obstruction, and $17$-cycle $p = 139$ full-group counterexample; and
establishes the exact Dirichlet transfer `(2)`–`(3)`, dual and full-rank
barriers, and the unconditional Component Balance Theorem `(9)`–`(11)` (zero-import
via `L13756` `(E3)`, or via Tao Prop. 1.14).**

## Statement

Let $(p, c) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$, $N = p^m$,
$e_N(x) = \exp(2\pi i x / N)$, $a_1, a_2, \dots \stackrel{\mathrm{i.i.d.}}{\sim} \operatorname{Geom}(1/2)$
($a_i \ge 1$), $H_j = \sum_{i \le j} a_i$, and
$Z_m = c\sum_{j = 1}^m p^{j - 1} 2^{-H_j} \in \mathbb{Z}/N\mathbb{Z}$ with law
$P_m$, normalized collision $D_m = N\sum_x P_m(x)^2$, additive energy
$A_m = N\sum_z (P_m * P_m)(z)^2$, and height-twisted transform
$\Phi_m(v, t) = \mathbb{E}[e_N(v Z_m) e^{i t H_m}]$. For $1 \le \ell \le m$,
define $S_{\ell, h}(v) = \sum_{H_\ell = h} e_N(c v \sum_{j = 1}^\ell p^{j - 1} 2^{-H_j})$,
$w_{m, \ell}(v, h) = 2^{-h}|S_{\ell, h}(v)|$,
$\gamma_{m, \ell}(v) = \sum_h w_{m, \ell}(v, h)$, $B_{0, L} = 1$,
$B_{m, L}(v) = \sum_{h \ge \ell} w_{m, \ell}(v, h) B_{m - \ell, L}(v 2^{-h})$
($\ell = \min(L, m)$), and $\overline{M}_{m, L} = \max_{p \nmid v} B_{m, L}(v)$.

- **(a) Quadratic and multiplicative Syracuse decay, single-row deficit, kernel ceilings, and cycle-divisor counterexample (zero-import).**
  - *(a1) Elementary exponential decay closing `L1166`:* Height-packing yields
    $D_r \ll (1 + r)^2$ ($p = 3$) and $D_r \ll (1 + r)(5/3)^r$ ($p = 5$) (and
    on ternary maps, combining with Tao Prop. 1.17 gives
    $A_m \uparrow A_\infty < \infty$). With head max-atom bound $w_p^r$
    ($w_3 = 2/3, w_5 = 8/15$) and $r = \lfloor m/2 \rfloor$, uniformly over
    every unit $u$ ($p \nmid u$), every $v \in \mathbb{Z}$, every primitive
    multiplicative character $\chi \bmod p^m$, and every real $t$,

    $$
    \bigl|\mathbb{E}[e_{p^m}(u Z_m^2 + v Z_m) e^{i t H_m}]\bigr|,\;
    \bigl|\mathbb{E}[\chi(Z_m) e^{i t H_m}]\bigr|
    \;\ll\; (1 + m)^2 \begin{cases} (2/3)^{r/2} & (p = 3), \\ (8/9)^{r/2} & (p = 5). \end{cases}
    $$

    Conversely, for $m \ge 2$, $0 < \beta \le 1$, and $p \nmid v$, the
    unit-supported law
    $p(x) = \varphi(N)^{-1}(1 + \beta\cos(2\pi v x/N))\mathbf{1}_{p \nmid x}$
    satisfies $O_p(N^{-1/2})$ decay for every primitive quadratic and
    multiplicative phase while retaining linear Fourier mode
    $\beta/2 = \Theta(1)$ (and Gauss inversion of $e_N(-u x^2)$ costs $\ell^1$
    mass $N^{1/2}$).

  - *(a2) Sharp single-row deficit and pathwise obstruction:* For fixed
    $L \ge 2$, $p \in \{3, 5\}$, $m \ge L$, and primitive $v$ with nonzero
    centered $u \equiv c v / 4 \pmod N$ and $b = v_2(|u|)$, uniformly in
    $v, m$,

    $$
    1 - \gamma_{m, L}(v) \asymp_{p, L} \left(\frac{u}{N}\right)^2 + (1 + b)^{L - 2} 2^{-b}, \tag{4}
    $$

    $$
    1 - \max_{p \nmid v} \gamma_{m, L}(v) \asymp_{p, L} N^{-2/3} (1 + \log N)^{2(L - 2)/3}. \tag{5}
    $$

    Along $c v \equiv 2^m$ taking minimal block heights, losses sum to
    $O_{p, L}(1)$, keeping the pathwise row-product supremum bounded away from
    $0$.

  - *(a3) Exact periodic kernel, weighted ternary rate ceilings, quinary
    $m^{-1/2}$ obstruction, and occupation equivalence:* $B_{m, L}(v)$ admits
    the exact $d_m$-periodic expression `(3)` ($d_m = (p - 1) p^{m - 1}$). For
    $p = 3$ and $L \in \{2, 3, 4\}$, UB-free exact-integer cell minorants at
    $K = 2^{19}, H = 13, Q = 2^{30}$ (live-verified in
    [evidence/main.py](evidence/main.py)) certify
    $\lambda_2 = 561762230/Q$, $\lambda_3 = 332736822/Q$,
    $\lambda_4 = 154497294/Q$, proving

    $$
    \overline{M}_{m, L} \ge c_L m^{-3/2} e^{-\kappa_L m}, \qquad
    \kappa_2 = 0.046521559292... < 0.046522,\quad
    \kappa_3 = 0.051015649541... < 0.051016,\quad
    \kappa_4 = 0.054487395551... < 0.054488.
    $$

    For $p = 5$ and every fixed $L \ge 2$, $\overline{M}_{m, L} \gg_L m^{-1/2}$
    for all $m \ge 1$. Exponential decay of $\overline{M}_{m, L}$ is equivalent
    to uniform exponential decay of $\Pr_Q(\sum_r D(v_r, m - r L) \le \eta m)$
    for some $\eta > 0$ `(6)`.

  - *(a4) Full-group cycle-divisor counterexample and small inverse trees:* On
    $3x - 1$, the $17$-cycle has $(S, K) = (11, 7)$, gap word
    $(1, 1, 1, 2, 1, 1, 4)$, $\Delta = 2^{11} - 3^7 = -139$,
    $C = 2363 = 17 \cdot 139$, and
    $\operatorname{ord}_{139}(2) = \operatorname{ord}_{139}(3) = 138 = |\mathbb{F}_{139}^\times|$;
    on $3x + 1$, the rational cycle $3811/29$ at $(65, 41)$ has $2$ generating
    $\mathbb{F}_{19}^\times$ and $\mathbb{F}_{29}^\times$. Exact small
    inverse-tree energies $E/|B|^3$ reverse rank between $(4, 16)$ and $(8, 8)$
    on $3x + 1$ vs $3x - 1$.

- **(b) Exact Dirichlet transfer, dual/full-rank barrier, and Unconditional Component Balance.**
  For $S(m) = (p m + c)/2^{v_2(p m + c)}$ on positive odd integers, any fully
  invariant odd set $M$, $N = p^k$, residue Dirichlet column $v_N(s)$ with
  entries $D_{M, r}^{(k)}(s) = \sum_{m \in M,\, m \equiv r \pmod N} m^{-s}$,
  harmonic sum $H_{N, r}(X) = \sum_{m \le X,\, m \in M,\, m \equiv r \pmod N} 1/m$,
  lifting sum $Q$, $b_j(r) = (p r + c) 2^{-j} \bmod p N$,

  $$
  P_N(s)_{r, b} = p^s \sum_{j \ge 1} 2^{-j s}\mathbf{1}_{b = b_j(r)}, \tag{2}
  $$

  and
  $e_{N, r}(s) = \sum_{m \in M,\, m \equiv r \pmod N} [m^{-s} - (m + c/p)^{-s}] - Z_{N, r}(s)$
  `(3)`:

  - *(b1) Exact transfer, averaged spectrum, finite dual obstruction, and
    full-rank barrier (zero-import):* $v_N(s) = Q v_{p N}(s) = P_N(s) v_{p N}(s) + e_N(s)$,
    where $Z_N(s) = 0$ except for the unique nonpositive-child hole
    $(n = 1, j = 1)$ on $3x + 5$ when $1 \in M$ (subtracting $(3/2)^s$ in row
    $-1 \bmod N$). For $3x + 1$ with $\min M > B$,
    $0 < \Delta_M(1) := e_1(1) < 1/(3 B)$ (and $< 2^{-71}/3$ on $1$-free $M$
    via Bařina 2025). The averaged matrix $A = P_N U = \lambda K$ has
    $\lambda = p^{s - 1}/(2^s - 1)$ and $K^k = \mathbf{1}\pi_{k, s}^T$ `(5)`.
    For every $k \ge 1$ and $s > 0$, no nonzero $w \ge 0$ satisfies
    $Q^T w \ge P_N(s)^T w$ (and for $s > 1$, no nonzero $w \ge 0$ satisfies
    $P_N(s)^T w \ge Q^T w$). Moreover, $Q - P_N(s)$ has full row rank for every
    $k \ge 1$ and $s > 0$: at $s = 1$, every prescribed finite forcing admits a
    strictly positive solution $z > 0$, and across the infinite tower
    $P_k(\ker Q_k) = \ker Q_{k - 1}$ lifts every coherent signed forcing to an
    exact infinite solution.
  - *(b2) Unconditional Component Balance Theorem (zero-import via `L13756` `(E3)`,
    or via Tao 2019 Proposition 1.14):* For $p = 3$, $c \in \{1, -1, 5\}$,
    every fully invariant odd set $M$, every $N = 3^k$, and
    $h \equiv 2^{-1} c \pmod 3$ ($h = 2$ for $+1$; $h = 1$ for $-1, +5$), as
    $t \downarrow 0$ and $X \to \infty$,

    $$
    t\bigl(D_{M, r}^{(k)}(1 + t) - D_M(1 + t)/N\bigr) \longrightarrow 0, \qquad
    \frac{H_{N, r}(X) - H_M(X)/N}{\log X} \longrightarrow 0, \tag{9}
    $$

    $$
    D_h(1 + t) - D_0(1 + t) + \Delta_M(1) = \log(4/3)\, t D_M(1 + t) + o(1), \tag{10}
    $$

    $$
    e_{N, r}(1) + [P_N(1) v_{3 N}(1 + t)]_r - v_{N, r}(1 + t) = N^{-1}\log(4/3)\, t D_M(1 + t) + o(1), \tag{10a}
    $$

    $$
    \frac{1}{\log X} \int_1^X \bigl[H_h(u) - H_0(u) + \Delta_M(1)\bigr]\,\frac{du}{u} = \log(4/3)\frac{H_M(X)}{\log X} + o(1). \tag{11}
    $$

  - *(b3) Exact closed-form controls (zero-import):* On all positive odds $O$
    for $3x + 1$,
    $E_O = \log 2 - \frac{3}{4}\log 3 + \frac{\pi\sqrt{3}}{12} = 0.322637805117417503519317...$,
    $C = \gamma_{O, 2} - \gamma_{O, 0} = \frac{1}{4}\log 3 - \frac{\pi\sqrt{3}}{12} = -0.178796768891527039799708...$,
    and $E_O + C = \frac{1}{2}\log(4/3) = 0.143841036225890463719609...$. On
    $3x + 5$ with $M = 5 O$, $E = E_O / 5$ and
    $E + (\gamma_1 - \gamma_0) = \frac{1}{10}\log(4/3) = 0.028768207245178092743921...$;
    more generally, $M = d O$ on $3x + d$ ($\gcd(d, 6) = 1$) realizes exact
    constant-term balance at arbitrarily large minimum.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) closes the exact missing atom and collision inputs noted in
[[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_index|L1166]],
proving completely elementary exponential decay for both primitive quadratic
and primitive multiplicative Syracuse phases across all four native maps, while
exhibiting sharp barriers against extracting linear Fourier decay (`L1150`)
from either curved norm bounds (unit-supported Gauss counterexample) or
positive block kernels (sharp single-row deficit `(4)`–`(5)`, pathwise
row-product obstruction, certified rate ceilings $\kappa_2 < 0.046522$,
$\kappa_3 < 0.051016$, $\kappa_4 < 0.054488$, and quinary $m^{-1/2}$ floor),
and demonstrating with the $17$-cycle on $3x - 1$ ($\Delta = -139$,
$\operatorname{ord}_{139}(2) = 138$) that nontrivial cycle words can close in
the full multiplicative group $\mathbb{F}_p^\times$.

Clause (b) gives the exact residue Dirichlet transfer `(2)`–`(3)` (accounting
for the unique $(1, 1)$ hole on $3x + 5$), rules out both finite positive dual
witnesses and finite-level / infinite-signed linear obstructions on $Q - P_N(s)$,
and establishes the unconditional Component Balance Theorem `(9)`–`(11)` for
every fully invariant ternary odd set without assuming existence of a density
or Laurent expansion—upgraded to a **zero-import** proof by invoking
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1)]]
`(E3)` in place of Tao Proposition 1.14.

## What it does not give

- Does not prove uniform exponential (or stretched-exponential) decay of the
  purely **linear** height-twisted Syracuse transform $\Phi_m(v, t)$ (the
  hypothesis of `L1150`), nor does it decide whether the weighted ternary
  positive kernels $\overline{M}_{m, L}$ have any positive exponential rate.
- Component Balance `(9)`–`(11)` does not establish harmonic divergence
  $D_M(1) = \infty$ or rule out a $1$-free invariant set $M$ (it does not
  settle `L526` or `L529`).

## What was on file and what is new

- **On file:** `L1166` proved the conditional Cauchy–Schwarz character bound
  without quantitative atom or collision upper bounds; `L1167` gave the true
  joint-transform ceiling $I(\sigma) = 0.054979472810...$; `L13756` `(E3)` (and
  [[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao (2019), Proposition 1.14]])
  supplied fine-digit $L^1$ mixing of the Syracuse offset law;
  [[../library/tao_2019_almost_all_orbits/proposition_1_17|Tao (2019), Proposition 1.17]]
  supplied $O_B(m^{-B})$ additive decay (used only for the $A_\infty < \infty$
  remark);
  [[../library/barina_2025_improved_verification_limit/_index|Bařina (2025)]]
  supplied the $2^{71}$ verification cutoff.
- **New here:** elementary height-packing collision bound $D_r$ and head
  max-atom $w_p^r$ closing `L1166` for both quadratic and multiplicative
  phases; unit-supported Gauss counterexample; sharp single-row deficit
  `(4)`–`(5)` and pathwise obstruction; exact $d_m$-periodic formula `(3)`,
  UB-free exact-integer minorant ceilings $\kappa_2, \kappa_3, \kappa_4$,
  quinary $m^{-1/2}$ obstruction, and occupation equivalence `(6)`; $17$-cycle
  $p = 139$ full-group counterexample; exact Dirichlet transfer `(2)`–`(3)`,
  finite dual and full-rank barriers, unconditional Component Balance
  `(9)`–`(11)` (zero-import via `L13756` `(E3)`), and closed-form $O, 5 O, d O$
  controls.

## Standing

Proved, tier 0 (author-recorded). Clause (a) (except the $A_\infty < \infty$
remark citing Tao Prop. 1.17) and Clauses (b1) and (b3) are **zero-import**.
Clause (b2) is zero-import relative to `L13756(a1)` `(E3)` (or alternatively
conditional on Tao Prop. 1.14).

**Dependency roles.**

- [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
  (proved, tier 0, zero-import): Clause (b2) uses `L13756(a1)` `(E3)` to supply
  the $L^1$-Cauchy uniform-integrability mixing estimate
  $\|g_n - g_m\|_1 \ll_A m^{-A}$ without external imports.
- [[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao (2019), Proposition 1.14]]
  and
  [[../library/tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17]]:
  Proposition 1.14 provides an alternative published source for `(E3)` in
  Clause (b2); Proposition 1.17 is used only for the ternary
  $A_m \uparrow A_\infty < \infty$ corollary in Clause (a1).
- [[../library/barina_2025_improved_verification_limit/_index|Bařina (2025)]]:
  used only for the corollary bound $\Delta_M(1) < 2^{-71}/3$ on a $1$-free
  invariant set $M$ in Clause (b1).
- `L1150`, `L1166`, `L1167`, `L13740`, Tao Proposition 7.3, and
  Bourgain–Glibichuk–Konyagin (2006) are cited for context and comparison only.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(b) for
  tier-1 promotion.
- [ ] Determine whether the weighted ternary positive kernels
  $\overline{M}_{m, L}$ decay exponentially (via occupation criterion `(6)`)
  below the certified ceilings $\kappa_2, \kappa_3, \kappa_4$, or admit a
  subexponential lower counterexample.
