---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion
desc: |
  Differential transcendence (hypertranscendence) of the Collatz generating
  series F(X) on all zero-lower-even-density orbits, formal algebraic
  independence of dilates F(X^(K_j)) on every not eventually periodic orbit
  with R < 1, all-orbit exclusion of every explicit rational first-order ODE
  and autonomous first-order ADE, exact integer-tail O(r^(d+2)) / Mahler U_d /
  affine-dilate redistribution ceilings, single-scale linear-complexity shell
  exclusion, signed literal threshold < 3.15582780 with N/ln N shortest-vector
  growth, and live 250-run literal C = 1 height certificate H > 2^3737852.
tags: []
sources: []
id: L13726
statement: |
  For a shortcut Collatz orbit (x_t)_(t >= 0) on Z_(>= 1) with even times
  t_0 < t_1 < ..., E(T) = #{j : t_j < T}, e(T) = 1 + E(T), S = {0} union {t_j},
  q = 2/3, alpha = log_2 3, and sigma = alpha - 1, define the formal power
  series over Z
  F(X) = x_0 + 1 + sum_(j >= 0) 3^j X^(t_j) and
  G(X) = sum_(n >= 0) 3^(E(n)) X^n = (1 + 2 X (F(X) - x_0 - 1))/(1 - X).
  Put a = liminf E(n)/n, b = limsup E(n)/n, and R = 3^(-b) in [1/3, 1].
  An orbit is supercritical if liminf (T - E(T))/T > 1/alpha, which ensures
  F(u) < infinity for some real u in (q, 1) and finite real phase
  lambda = F(q).
  (a) DIFFERENTIAL TRANSCENDENCE AND FORMAL DILATE INDEPENDENCE:
  (a1) Whenever C_0 in Z and strictly increasing t_n >= 0 obey
  ln(1 + t_n) = o(n), any nontrivial algebraic differential equation (ADE)
  over Q(X) satisfied by F(X) forces t_n = O(n). Hence on every positive
  integer Collatz orbit with liminf E(T)/T = 0, F(X) is differentially
  transcendental (hypertranscendental) over Q(X).
  (a2) On every not eventually periodic positive integer Collatz orbit with
  R < 1 (equivalently b = limsup E(n)/n > 0) and any distinct positive
  integers K_1, ..., K_m, the formal power series F(X^(K_1)), ..., F(X^(K_m))
  are algebraically independent over Q(X). In particular, among positive
  integer orbits with R < 1, F satisfies a nontrivial nonlinear Mahler
  equation in any base k >= 2 if and only if the orbit is eventually periodic.
  (b) POSITIVE-RADIUS SINGULARITY DICHOTOMY AND ALL-ORBIT FIRST-ORDER ODE
  EXCLUSION: On every not eventually periodic positive integer Collatz orbit:
  (b1) If a = b, |X| = R is a natural boundary of G and F, and F satisfies
  no nontrivial implicit first-order ADE P(X, F, F') = 0 over C.
  (b2) If a < b, G has no convergent Laurent-Puiseux germ at X = R.
  Consequently F satisfies no nontrivial autonomous first-order ADE
  P(F, F') = 0 over C at any density (zero-import when a < b or R = 1;
  via (b1) when a = b > 0).
  (b3) At every density (including oscillating positive density), F
  satisfies no explicit rational first-order ODE F'(X) = R(X, F(X)) with
  R in C(X, Y) (in particular, no Riccati equation over C(X)).
  (c) NUMERICAL DILATE REDISTRIBUTION, MAHLER U_d PHASES, AND SINGLE-SCALE
  COMPLEXITY:
  (c1) On any supercritical positive integer orbit (so F(u) < infinity for
  some u in (q, 1)), any nonzero integer polynomial relation
  P(F(q^(K_1)), ..., F(q^(K_m))) = 0 (P in Z[Y_1, ..., Y_m]) of degree d
  obeying the packet-splitting criterion (every negative monomial of
  F(X) P(F(X^(K_1)), ..., F(X^(K_m))) is assigned a positive monomial whose
  dilate-weight multiset, after dropping a subset B_0 of slots, partitions
  into packets summing to the negative monomial's weights, with |B_0| >= 1 or
  some packet of size >= 2; this covers all rational graphs
  F(q^2) = A_0(F(q))/B_0(F(q)) over Z with deg A_0 >= deg B_0 + 2 or
  deg A_0 <= deg B_0) forces e(T) >>_P T^(1/(d + 2)). Under quantitative
  doubling-match redistribution (a directed graph on S with edges j -> k
  obeying t_j <= t_k <= 3 t_j, every large j having >= 1 outgoing edge,
  g = k - j -> infinity uniformly, |h| = |t_k - 2 t_j| <= A g, and
  ln(3/2) max(h, 0) <= (1 - delta) g ln 3; automatically satisfied whenever
  a partner map pi : S -> S obeys |pi(t) - 2 t| <= D_0 eventually), every
  positive-slope rational affine relation p F(q^2) = r F(q) + s (p, r in Z_(> 0),
  s in Z) forces e(T) >> T^(1/3) and every nonzero degree-d integer relation
  whose top homogeneous part contains Y_1^d forces e(T) >>_P T^(1/(d + 2)).
  On every not eventually periodic orbit with R < 1 (and for m = 1 at R = 1),
  every nonzero degree-<= d integer polynomial relation at
  (F(q^(L K_i)))_(1 <= i <= m) for large L >= 3 (ensuring q^L < 1/3 <= R)
  has height H(P) >> (3/2)^L.
  (c2) Slot-aware smooth-denominator bounds for monic p(Y) = Y^d + sum b_j Y^j
  (|b_j| <= K, m 2^(u_j) 3^(v_j) b_j in Z, gcd(m, 6) = 1) give
  T << e(T)^(d + 2) + ln(2 m) e(T)^(d + 1) + sum (u_j + v_j) e(T)^(j + 1)
  whenever |lambda p(lambda)| q^(-kappa T) <= 1. Consequently, on any
  supercritical orbit realizing lambda: (i) arbitrary-base Liouville phases
  lambda = L + sum B^(-n_j) (B >= 2) and rapid continued fractions with
  power-law gaps n_(j+1) >= n_j^gamma or ln q_(j+1) >= (ln q_j)^gamma
  (gamma > 1) obey all-scale e(T) >> T^(1/C) with
  C = max(5, 2 + 2 gamma/(gamma - 1)); (ii) for integer d >= 2, B >= 2,
  prime p nmid B, and lambda = [p(1 + p sum B^(-n_j))]^(1/d), weaker gaps
  L_0 = liminf n_(j+1)/n_j > d - 1, limsup = infinity ensure lambda is an
  exact Mahler U_d-number with w_k(lambda) <= d - 1 + d k/(1 - k/L_0)
  (1 <= k < d), power-law gaps n_(j+1) >= n_j^gamma (gamma > 1) yield
  all-scale e(T) >> T^(1/C) with C = d + 1 + max(d + 2, (d + 1) gamma/(gamma - 1))
  (general B) or C = 1 + max(d + 2, gamma/(gamma - 1)) ({2, 3}-smooth B,
  giving c_r = O(r^(d + 3)) under bounded stretches for gamma >= (d + 2)/(d + 1)),
  and polylog gaps n_(j+1) >= n_j (ln n_j)^A (A > 0) yield
  e(T) >> (ln T)^(A / s_0) (s_0 = 1 for {2, 3}-smooth B, s_0 = d + 1
  otherwise); (iii) continued fractions [0; a_1, a_2, ...] with a_k = 1 for
  k notin {n_j} and independent a_(n_j) in {2, 3} along n_(j+1)/n_j -> infinity
  form an uncountable family of exact Mahler U_2-numbers with optimal
  irrationality exponent mu(lambda) = 2.
  (c3) On shells [s, floor(rho s)) (rho > alpha, H = floor(rho s) - s) with
  shell even count E_sh and factor complexity p_sh of the shell parity word,
  for every fixed C > 0 there exists B_0(C, rho) such that for fixed
  B >= B_0, the single-scale linear complexity bound
  p_sh(h) <= C h + O(1) at h = floor(H / B) forces E_sh >>_(C, B, rho, orb) H.
  (d) SIGNED LITERAL THRESHOLD < 3.15582780 AND 250-RUN CERTIFICATE:
  For the unmodified literal beta = 1/2 schedule
  d_i = floor((C / (2 sqrt(i))) e^(C sqrt(i))), G_i = 1 with signed
  odd-denominator prefix lattice Lambda_N = {(u, v) in Z^2 : u = X_N v mod 2^N},
  every fixed C > C_cert = 3.15582779951075376491... < 3.15582780 (base-2
  4.55289711625369431700... < 4.55289712) excludes all signed
  odd-denominator rational seeds with near-linear shortest-vector growth
  ln(2 + lambda_1(Lambda_N)) >>_C N / ln N (and >>_C N for positive
  followers). At C = 1, the first 250 runs (d_250 = 232701, N = 7475709
  bits, 2182856 Euclid divisions) exclude every signed odd-denominator
  rational seed of height <= 2^3737852 (exact minimum height 3737853 bits).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13534
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T21:40:00Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof|_proof]]: Complete proof of L13726: 3-adic compressed-forest mass bound for
differential transcendence, Puiseux/compact-group proof of dilate
independence at R < 1, Polya-Kronecker/Gamma-law singularity dichotomy and
self-contained p-closedness exclusion of explicit rational first-order
ODEs, numerical support-redistribution and smooth-denominator U_d
ceilings, single-scale Rauzy-graph complexity exclusion, and signed
literal Pade-kernel certificate.

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/_index|evidence/]]: Verification suite for L13726 checking 2-field integer-tail identities,
3-adic Lagrange and Hankel bounds, support-redistribution and U_d
Eisenstein checks, live 25-gate Pade row + full positive-Fourier kernel
ball-arithmetic integral certifying C_cert < 3.15582780, exact bounded
rational reconstruction on literal C = 1 prefixes, and optional full
250-run replay.

***

**Proves differential transcendence (hypertranscendence) of $F(X)$ on every
zero-lower-even-density Collatz orbit, formal algebraic independence of
dilates $F(X^{K_1}), \dots, F(X^{K_m})$ on every not eventually periodic
orbit with $R < 1$, all-orbit exclusion of every explicit rational
first-order ODE $F' = \mathcal{R}(X, F)$ and every autonomous first-order
ADE, exact $O(r^{d+2})$ / Mahler $U_d$ / affine-dilate redistribution
ceilings, single-scale macroscopic linear-complexity shell exclusion,
signed literal threshold $3.15582779951075376491... < 3.15582780$ with
$N/\ln N$ growth, and the live-certified 250-run $C = 1$ floor
$H > 2^{3737852}$.**

## Statement

For a shortcut Collatz orbit $(x_t)_{t \ge 0}$ on $\mathbb{Z}_{\ge 1}$ with
even times $t_0 < t_1 < \dots$, $S := \{0\} \cup \{t_j : j \ge 0\}$,
$E(T) = \#\{j : t_j < T\}$, $e(T) = 1 + E(T)$, $q = 2/3$,
$\alpha = \log_2 3$, and $\sigma = \alpha - 1$, put
$F(X) = x_0 + 1 + \sum_{j \ge 0} 3^j X^{t_j} \in \mathbb{Z}[\![X]\!]$ and
$G(X) = \sum_{n \ge 0} 3^{E(n)} X^n = (1 + 2 X(F(X) - x_0 - 1))/(1 - X)$,
with $a = \liminf E(n)/n$, $b = \limsup E(n)/n$, and $R = 3^{-b} \in [1/3, 1]$.
Call an orbit **supercritical** if $\liminf_{T \to \infty}(T - E(T))/T > 1/\alpha$,
which implies $F(u) < \infty$ for some real $u \in (q, 1)$ and finite real
phase $\lambda := F(q)$.

- **(a) Differential transcendence and formal dilate independence (zero-import).**
  - *(a1)* If $C_0 \in \mathbb{Z}$ and strictly increasing $t_n \ge 0$ obey
    $\ln(1 + t_n) = o(n)$ and $F(X) = C_0 + \sum_{n \ge 0} 3^n X^{t_n}$
    satisfies a nontrivial algebraic differential equation (ADE) over
    $\mathbb{Q}(X)$, then $t_n = O(n)$. Hence $F(X)$ is **differentially
    transcendental** over $\mathbb{Q}(X)$ on every positive integer Collatz
    orbit with $\liminf E(T)/T = 0$ (since
    [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
    gives $\ln(1 + t_n) = O(\sqrt{n})$).
  - *(a2)* On every not eventually periodic positive integer Collatz orbit
    with $R < 1$ (equivalently $b = \limsup E(n)/n > 0$) and any distinct
    $K_1, \dots, K_m \in \mathbb{Z}_{\ge 1}$,
    $F(X^{K_1}), \dots, F(X^{K_m})$ are algebraically independent over
    $\mathbb{Q}(X)$. In particular, among positive integer orbits with
    $R < 1$, $F$ satisfies a nontrivial nonlinear Mahler equation in any base
    $k \ge 2$ if and only if the orbit is eventually periodic.

- **(b) Positive-radius singularity dichotomy and all-orbit first-order ODE exclusion.**
  On every not eventually periodic positive integer Collatz orbit:
  - *(b1)* If $a = b$, then $|X| = R$ is a natural boundary of $G$ and $F$,
    and $F$ satisfies no nontrivial implicit first-order ADE
    $P(X, F, F') = 0$ over $\mathbb{C}$.
  - *(b2)* If $a < b$, then $G$ has no convergent Laurent–Puiseux germ at
    $X = R$. Consequently $F$ satisfies no nontrivial autonomous first-order
    ADE $P(F, F') = 0$ over $\mathbb{C}$ at any density (**100% zero-import**
    for $a < b$ or $R = 1$; via Part (b1) published Pólya 1928 / Kronecker
    1881 for $a = b > 0$).
  - *(b3)* At every density (including oscillating positive density), $F$
    satisfies no explicit rational first-order ODE
    $F'(X) = \mathcal{R}(X, F(X))$ with $\mathcal{R} \in \mathbb{C}(X, Y)$
    (including arbitrary Riccati equations over $\mathbb{C}(X)$, even with
    poles at $X = R$).

- **(c) Numerical dilate redistribution, Mahler $U_d$ ceilings, and single-scale complexity.**
  - *(c1)* On any supercritical positive integer orbit (so $F(u) < \infty$
    for some $u \in (q, 1)$), let $P \in \mathbb{Z}[Y_1, \dots, Y_m] \setminus \{0\}$
    have total degree $d$ and satisfy $P(F(q^{K_1}), \dots, F(q^{K_m})) = 0$,
    and form $A(X) := F(X) P(F(X^{K_1}), \dots, F(X^{K_m}))$, representing
    each monomial of $A$ by its multiset of positive dilate weights (including
    the extra weight $1$). If, after choosing an overall sign of $P$, every
    negative monomial $N$ can be assigned a positive monomial $M$ such that
    after discarding a subset $B_0$ of slots of $M$ the remaining slots
    partition into packets whose weight sums equal the weights of $N$, with
    either $|B_0| \ge 1$ or at least one packet of size $\ge 2$ (the
    *packet-splitting criterion*; covering all rational graphs
    $F(q^2) = A_0(F(q))/B_0(F(q))$ with $A_0, B_0 \in \mathbb{Z}[Y]$,
    $B_0(F(q)) \ne 0$, and $\deg A_0 \ge \deg B_0 + 2$ or
    $\deg A_0 \le \deg B_0$), then $e(T) \gg_P T^{1/(d + 2)}$.
    Under *quantitative doubling-match redistribution* — a directed graph on
    $S$ with edges $j \to k$ obeying $t_j \le t_k \le 3 t_j$, every large $j$
    having at least one outgoing edge, $g := k - j \to \infty$ uniformly, and
    fixed $A < \infty, \delta > 0$ with $|h| := |t_k - 2 t_j| \le A g$ and
    $\ln(3/2)\max(h, 0) \le (1 - \delta) g \ln 3$ (automatically satisfied
    whenever a partner map $\pi : S \to S$ satisfies $|\pi(t) - 2 t| \le D_0$
    for all large $t \in S$) — every positive-slope rational affine relation
    $p F(q^2) = r F(q) + s$ ($p, r \in \mathbb{Z}_{> 0}, s \in \mathbb{Z}$)
    forces $e(T) \gg T^{1/3}$ and every nonzero integer relation $P \in \mathbb{Z}[Y_1, Y_2]$
    of degree $d$ whose degree-$d$ homogeneous part contains $Y_1^d$ forces
    $e(T) \gg_P T^{1/(d + 2)}$.
    On every not eventually periodic positive integer orbit with $R < 1$ (and
    for $m = 1$ at $R = 1$), for all sufficiently large $L \ge 3$ (ensuring
    $q^L < 1/3 \le R$), every nonzero degree-$\le d$ integer polynomial
    relation vanishing at $(F(q^{L K_i}))_{1 \le i \le m}$ obeys
    $H(P) \gg (3/2)^L$.
  - *(c2)* For any monic $p(Y) = Y^d + \sum_{j = 0}^{d - 1} b_j Y^j$ with
    $|b_j| \le K$ and $m 2^{u_j} 3^{v_j} b_j \in \mathbb{Z}$
    ($\gcd(m, 6) = 1$, $u_j, v_j \ge 0$), on any supercritical positive
    integer orbit with $|\lambda p(\lambda)| q^{-\kappa T} \le 1$ (fixed
    $\kappa \in (0, 1)$ from $F(u) < \infty$),
    $$T \;\ll_{d, K, \mathrm{orb}}\; e(T)^{d + 2} + \ln(2 m)\, e(T)^{d + 1} + \sum_{j = 0}^{d - 1} (u_j + v_j)\, e(T)^{j + 1}.$$
    Consequently, on any supercritical orbit realizing real phase $\lambda$:
    1. *Arbitrary-base Liouville and rapid continued-fraction ceilings:* for
       $\lambda = L + \sum_{j \ge 1} B^{-n_j}$ ($L \in \mathbb{Z}$, integer
       $B \ge 2$) with power-law gaps $n_{j + 1} \ge n_j^\gamma$, or continued
       fractions with $\ln q_{j + 1} \ge (\ln q_j)^\gamma$ eventually
       ($\gamma > 1$), one has all-scale $e(T) \gg T^{1/C}$ with
       $C = \max(5, 2 + 2\gamma/(\gamma - 1))$.
    2. *Exact Mahler $U_d$ family:* fix integers $d \ge 2$, $B \ge 2$, prime
       $p \nmid B$, and strictly increasing $(n_j)_{j \ge 1}$ ($n_1 \ge 2$),
       and set $\lambda = [p(1 + p\sum_{j \ge 1} B^{-n_j})]^{1/d}$. Under
       weaker gaps $L_0 := \liminf n_{j + 1}/n_j > d - 1$ and
       $\limsup n_{j + 1}/n_j = \infty$, $\lambda$ is an exact Mahler
       $U_d$-number with $w_k(\lambda) \le d - 1 + d k / (1 - k / L_0)$
       ($1 \le k < d$). Under power-law gaps $n_{j + 1} \ge n_j^\gamma$
       ($\gamma > 1$), one has all-scale $e(T) \gg T^{1/C}$ with
       $C = d + 1 + \max(d + 2, (d + 1)\gamma/(\gamma - 1))$ (general $B$) or
       $C = 1 + \max(d + 2, \gamma/(\gamma - 1))$ ($\{2, 3\}$-smooth $B$,
       yielding $c_r = O(r^{d + 3})$ under bounded stretches for
       $\gamma \ge (d + 2)/(d + 1)$). Under polylog gaps
       $n_{j + 1} \ge n_j(\ln n_j)^A$ ($A > 0$), one has all-scale
       $e(T) \gg (\ln T)^{A / s_0}$ ($s_0 = 1$ for $\{2, 3\}$-smooth $B$,
       $s_0 = d + 1$ otherwise).
    3. *Uncountable optimal $\mu = 2$ exact $U_2$ family:* continued fractions
       $[0; a_1, a_2, \dots]$ with $a_k = 1$ for all $k \notin \{n_j\}$ and
       independent $a_{n_j} \in \{2, 3\}$ along any sequence with
       $n_{j + 1} / n_j \to \infty$ form an uncountable family of exact Mahler
       $U_2$-numbers with irrationality exponent $\mu(\lambda) = 2$.
  - *(c3)* On shells $[s, \lfloor \rho s \rfloor)$ ($\rho > \alpha$,
    $H := \lfloor \rho s \rfloor - s$) with shell even count
    $E_{\mathrm{sh}} := E(\lfloor \rho s \rfloor) - E(s)$ and factor
    complexity $p_{\mathrm{sh}}$ of the shell parity word, for every fixed
    $C > 0$ there exists $B_0(C, \rho)$ such that for every fixed
    $B \ge B_0(C, \rho)$, the single-scale macroscopic bound
    $p_{\mathrm{sh}}(h) \le C h + O(1)$ at $h := \lfloor H / B \rfloor$
    forces $E_{\mathrm{sh}} \gg_{C, B, \rho, \mathrm{orb}} H$ (via
    Schlickewei 1977).

- **(d) Signed literal threshold $< 3.15582780$ and live 250-run certificate (zero-import).**
  For the unmodified literal $\beta = 1/2$ schedule
  $d_i = \lfloor \frac{C}{2\sqrt{i}} e^{C\sqrt{i}} \rfloor$, $G_i = 1$ with
  signed odd-denominator prefix lattice
  $\Lambda_N = \{(u, v) \in \mathbb{Z}^2 : u \equiv X_N v \pmod{2^N}\}$,
  every fixed $C > C_{\mathrm{cert}} = 3.15582779951075376491... < 3.15582780$
  (base-2 $4.55289711625369431700... < 4.55289712$) excludes all signed
  odd-denominator rational seeds with near-linear shortest-vector growth
  $\ln(2 + \lambda_1(\Lambda_N)) \gg_C N / \ln N$ (and $\gg_C N$ for positive
  followers). At $C = 1$, the first 250 runs ($d_{250} = 232{,}701$,
  $N = 7{,}475{,}709$ bits, $2{,}182{,}856$ Euclid divisions) exclude every
  signed odd-denominator rational seed of height $\le 2^{3737852}$ (exact
  minimum height $3{,}737{,}853$ bits).

The complete proof is on [the proof page](_proof.md).

## What it says

Closes the formal differential-algebraic (at zero lower even density),
positive-density dilate/Mahler, and all-orbit explicit first-order ODE
frontiers on the Collatz generating function $F(X)$. The $3$-adic
compressed-forest mass bound (Clause (a1)) defeats arbitrary $3$-adic
valuation records in $A(t_n)$ to prove full hypertranscendence whenever
$\liminf E(T)/T = 0$, while combining Christol and Cobham mod-$p$
transcendence with Seidenberg resolution and a first-principles
$p$-closedness singularity theorem (Clause (b3)) eliminates every explicit
rational first-order ODE at all densities without any unreleased preprints.
Clauses (c)–(d) pair these global transcendence results with quantitative
$2$-field ($\mathbb{R} + \mathbb{Q}_2$) integer-tail ceilings, single-scale
macroscopic linear-complexity shell exclusion, and the live-certified signed
literal Padé-kernel threshold $< 3.15582780$ with 250-run $C = 1$ certificate.

## What it does not give

- Formal algebraic independence of multiple distinct dilates
  $F(X^{K_1}), \dots, F(X^{K_m})$ when $R = 1$ ($E(n)/n \to 0$) is left open
  here (only the single-series hypertranscendence (a1) is proved at $R = 1$).
- Unrestricted positive-slope affine dependence $F(q^2) = a F(q) + b$
  ($a > 0$) at the single real point $q = 2/3$ without doubling-match
  redistribution remains open.
- Submacroscopic complexity bounds $p_{\mathrm{sh}}(h) \le h + 1$ with
  $h = o(H)$ without an additional consecutive-gap or sparse-gap arithmetic
  hypothesis are not proved here (alternating gaps $h + 1$ and $2 h + 2$
  satisfy $p_{\mathrm{sh}}(h) \le h + 1$ with only $O(\ln H)$ even sites).
- Higher-order implicit ADEs at oscillating positive even density and
  asymptotic exclusion of the unmodified literal $C = 1$ word remain open.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  supplied the quadratic-log even-step floor $E(T) \gg (\log_2 T)^2$
  (giving $\ln(1 + t_n) = O(\sqrt{n})$).
- **New here:** full hypertranscendence at zero lower even density; formal
  dilate independence and Mahler characterization for all $R < 1$;
  natural-boundary / no-Puiseux-germ dichotomy and all-orbit exclusion of
  every explicit rational first-order ODE and autonomous first-order ADE;
  numerical support-redistribution, slot-aware smooth-denominator / exact
  $U_d$ / optimal $\mu = 2$ $U_2$ families, single-scale macroscopic
  linear-complexity shell exclusion, and the signed literal threshold
  $< 3.15582780$ with $N/\ln N$ growth and live-certified 250-run certificate.

## Standing

Proved, tier 0 (author-recorded). Zero provisional premises and zero
unrefereed external preprints.

**Provenance split and external literature disclosures.**

- **100% zero-import clauses:** Clauses (a1)–(a2), (b2) for $a < b$ or
  $R = 1$, (c1)–(c2), and (d) use zero external literature (Clauses (a1) and
  the bounded doubling-error corollary of (c1) use `L13534` only for
  $E(T) \gg (\log_2 T)^2$).
- **Classical published peer-reviewed journal citations (no dedicated
  `library/` card yet; corpus holds adjacent
  [[../library/bell_miles_ward_2013_polya_carlson_dichotomy/_index|Bell–Miles–Ward (2013)]]
  and
  [[../library/bell_lagarias_2014_genfun_natural_boundaries/_index|Bell–Lagarias (2014)]]):**
  - *Pólya (1928, Math. Ann. 99, Satz I)* and *Kronecker (1881)*: used in
    Clause (b1) and the $a = b > 0$ branch of Clause (b2).
  - *Painlevé (1888)* (see *Ince 1926, Ordinary Differential Equations,
    Ch. XIII §13.6, p. 311*, referring to *§12.5*): used in Clause (b1) for
    implicit first-order ADEs.
  - *Christol–Kamae–Mendès France–Rauzy (1980, Bull. SMF 108)*, *Cobham
    (1969, Math. Systems Theory 3)*, *Seidenberg (1968, Amer. J. Math. 90)*,
    and *Briot–Bouquet (1856)*: used in Clause (b3) (the $p$-closedness
    reduced-singularity step is proved completely from first principles on
    [the proof page](_proof.md), with zero unreleased preprints).
  - *Schlickewei (1977, Arch. Math. 29, 267–270)* (subsumed by carded
    [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002)]]):
    used in Clause (c3) for single-scale linear-complexity shells.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/main.py
```

Pass `--full-250` to also live-replay the full 250-run literal $C = 1$
certificate ($N = 7{,}475{,}709$ bits).

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend formal dilate independence (a2) to the $R = 1$ boundary and
  all-orbit ODE exclusion to implicit first-order ADEs at oscillating
  positive even density.
