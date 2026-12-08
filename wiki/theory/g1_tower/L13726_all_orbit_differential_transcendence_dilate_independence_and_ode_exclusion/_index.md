---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion
desc: |
  Differential transcendence (hypertranscendence) of the Collatz generating
  series F(X) on all zero-lower-even-density orbits, formal algebraic
  independence of dilates F(X^(K_j)) on every nonperiodic orbit (D-finite
  <=> Mahler <=> rational <=> periodic), all-orbit exclusion of every
  explicit rational first-order ODE and autonomous first-order ADE, exact
  integer-tail O(r^(d+2)) / Mahler U_d / affine-dilate redistribution
  ceilings, single-scale linear-complexity shell exclusion, signed literal
  threshold < 3.15582780 with N/ln N shortest-vector growth, and live
  250-run literal C = 1 height certificate H > 2^3737852.
tags: []
sources: []
id: L13726
statement: |
  For a shortcut Collatz orbit (x_t)_(t >= 0) on Z_(>= 1) with even times
  t_0 < t_1 < ..., E(T) = #{j : t_j < T}, e(T) = 1 + E(T), q = 2/3,
  alpha = log_2 3, and sigma = alpha - 1, define
  F(X) = x_0 + 1 + sum_(j >= 0) 3^j X^(t_j) in `Z[[X]]` and
  G(X) = sum_(n >= 0) 3^(E(n)) X^n = (1 + 2 X (F(X) - x_0 - 1))/(1 - X).
  Put a = liminf E(n)/n, b = limsup E(n)/n, and R = 3^(-b) in [1/3, 1].
  (a) DIFFERENTIAL TRANSCENDENCE AND FORMAL DILATE INDEPENDENCE:
  (a1) Whenever C_0 in Z and strictly increasing t_n >= 0 obey
  ln(1 + t_n) = o(n), any nontrivial algebraic differential equation (ADE)
  over Q(X) satisfied by F(X) forces t_n = O(n). Hence on every positive
  integer Collatz orbit with liminf E(T)/T = 0, F(X) is differentially
  transcendental (hypertranscendental) over Q(X).
  (a2) On every nonperiodic positive integer Collatz orbit and any distinct
  positive integers K_1, ..., K_m, the formal power series
  F(X^(K_1)), ..., F(X^(K_m)) are algebraically independent over Q(X). In
  particular, F satisfies a nonlinear Mahler equation in any base k >= 2
  if and only if the orbit is eventually periodic.
  (b) POSITIVE-RADIUS SINGULARITY DICHOTOMY AND ALL-ORBIT FIRST-ORDER ODE
  EXCLUSION: On every nonperiodic positive integer Collatz orbit:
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
  (c1) On any supercritical orbit (F(u) < infinity for some u in (q, 1),
  real phase lambda = F(q)), any signed polynomial relation
  P(F(q^(K_1)), ..., F(q^(K_m))) = 0 of degree d obeying the packet-splitting
  criterion (in particular any rational graph F(q^2) = A_0(F(q))/B_0(F(q))
  with deg A_0 >= deg B_0 + 2 or deg A_0 <= deg B_0) forces
  e(T) >>_P T^(1/(d + 2)); under quantitative doubling-match redistribution
  (automatically satisfied whenever |pi(t) - 2 t| <= D_0 eventually),
  positive-slope affine relations p F(q^2) = r F(q) + s (p, r > 0) force
  e(T) >> T^(1/3), and moving-scale degree-<= d integer relations at
  (F(q^(L K_i)))_i have height >> (3/2)^L on every nonperiodic orbit.
  (c2) Slot-aware smooth-denominator bounds yield exact all-scale ceilings
  for arbitrary-base Liouville phases (C = max(5, 2 + 2 gamma/(gamma - 1))),
  exact Mahler U_d phases [p(1 + p sum B^(-n_j))]^(1/d) (weaker-gap
  liminf n_(j+1)/n_j > d - 1, limsup = infinity, smooth-base c_r = O(r^(d+3))),
  and an uncountable exact U_2 family with optimal mu(lambda) = 2.
  (c3) On shells [s, floor(rho s)) (rho > alpha, H = floor(rho s) - s),
  single-scale linear complexity p_sh(floor(H/B)) <= C h + O(1) (B >= B_0)
  forces E_sh >>_(C, B, rho, orb) H; at rho = 13/3, submacroscopic
  p_sh(h) <= h + 1 with liminf h ln H / H > ln 31 forces E_sh >> sqrt(H).
  (d) SIGNED LITERAL THRESHOLD < 3.15582780 AND 250-RUN CERTIFICATE:
  For the unmodified literal beta = 1/2 schedule
  d_i = floor((C / (2 sqrt(i))) e^(C sqrt(i))), G_i = 1 with signed
  odd-denominator prefix lattice Lambda_N = {(u, v) in Z^2 : u = X_N v mod 2^N},
  every C > C_cert = 3.15582779951075376491... < 3.15582780 (base-2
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
updated: 2026-12-08T15:59:32Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof|_proof]]: Complete proof of L13726: 3-adic compressed-forest mass bound for
differential transcendence, Puiseux/compact-group proof of all-orbit
dilate independence, Polya-Kronecker/Gamma-law singularity dichotomy and
self-contained p-closedness exclusion of explicit rational first-order
ODEs, numerical support-redistribution and smooth-denominator U_d
ceilings, single-scale Rauzy-graph complexity exclusion, and signed
literal Pade-kernel certificate.

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/_index|evidence/]]: Pure-Python 100-digit mpmath.iv and exact integer/rational verification
suite for L13726 checking 2-field integer-tail identities, compressed-forest
mass bounds, 46/67 occupation gates, strict Pade-row gates for < 3.15582780,
and live 50-run literal C = 1 Euclid replay.

***

**Proves differential transcendence (hypertranscendence) of $F(X)$ on every
zero-lower-even-density Collatz orbit, formal algebraic independence of
dilates $F(X^{K_1}), \dots, F(X^{K_m})$ on every nonperiodic orbit, all-orbit
exclusion of every explicit rational first-order ODE $F' = \mathcal{R}(X, F)$
and every autonomous first-order ADE, exact $O(r^{d+2})$ / Mahler $U_d$ /
affine-dilate redistribution ceilings, single-scale linear-complexity shell
exclusion, signed literal threshold $3.15582779951075376491... < 3.15582780$
with $N/\ln N$ growth, and the live 250-run $C = 1$ certificate
$H > 2^{3737852}$.**

## Statement

For a shortcut Collatz orbit $(x_t)_{t \ge 0}$ on $\mathbb{Z}_{\ge 1}$ with
even times $t_0 < t_1 < \dots$, $E(T) = \#\{j : t_j < T\}$,
$e(T) = 1 + E(T)$, $q = 2/3$, $\alpha = \log_2 3$, and $\sigma = \alpha - 1$,
put $F(X) = x_0 + 1 + \sum_{j \ge 0} 3^j X^{t_j} \in \mathbb{Z}[\![X]\!]$ and
$G(X) = \sum_{n \ge 0} 3^{E(n)} X^n = (1 + 2 X(F(X) - x_0 - 1))/(1 - X)$,
with $a = \liminf E(n)/n$, $b = \limsup E(n)/n$, and $R = 3^{-b} \in [1/3, 1]$.

- **(a) Differential transcendence and formal dilate independence (zero-import).**
  - *(a1)* If $C_0 \in \mathbb{Z}$ and strictly increasing $t_n \ge 0$ obey
    $\ln(1 + t_n) = o(n)$ and $F(X) = C_0 + \sum_{n \ge 0} 3^n X^{t_n}$
    satisfies a nontrivial algebraic differential equation (ADE) over
    $\mathbb{Q}(X)$, then $t_n = O(n)$. Hence $F(X)$ is **differentially
    transcendental** over $\mathbb{Q}(X)$ on every positive integer Collatz
    orbit with $\liminf E(T)/T = 0$ (since
    [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
    gives $\ln(1 + t_n) = O(\sqrt{n})$).
  - *(a2)* On **every** nonperiodic positive integer Collatz orbit and any
    distinct $K_1, \dots, K_m \in \mathbb{Z}_{\ge 1}$,
    $F(X^{K_1}), \dots, F(X^{K_m})$ are algebraically independent over
    $\mathbb{Q}(X)$. In particular, $F$ satisfies a nonlinear Mahler equation
    in any base $k \ge 2$ if and only if the orbit is eventually periodic.

- **(b) Positive-radius singularity dichotomy and all-orbit first-order ODE exclusion.**
  On every nonperiodic positive integer Collatz orbit:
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
  - *(c1)* On any supercritical positive integer orbit (real phase
    $\lambda = F(q) < \infty$), any signed polynomial relation
    $P(F(q^{K_1}), \dots, F(q^{K_m})) = 0$ of degree $d$ satisfying the
    packet-splitting criterion (covering all rational graphs
    $F(q^2) = A_0(F(q))/B_0(F(q))$ with $\deg A_0 \ge \deg B_0 + 2$ or
    $\deg A_0 \le \deg B_0$) forces $e(T) \gg_P T^{1/(d + 2)}$. Under
    quantitative doubling-match redistribution (automatic whenever
    $|\pi(t) - 2 t| \le D_0$ eventually), positive-slope affine relations
    $p F(q^2) = r F(q) + s$ ($p, r > 0$) force $e(T) \gg T^{1/3}$ and
    degree-$d$ relations containing $Y_1^d$ force $e(T) \gg_P T^{1/(d + 2)}$.
    On every nonperiodic orbit, moving-scale degree-$\le d$ integer relations
    at $(F(q^{L K_i}))_i$ obey $H(P) \gg (3/2)^L$.
  - *(c2)* Slot-aware smooth-denominator bounds yield all-scale ceilings
    $e(T) \gg T^{1/C}$ for arbitrary-base Liouville phases
    ($C = \max(5, 2 + 2\gamma/(\gamma - 1))$), exact Mahler $U_d$ phases
    $[p(1 + p\sum B^{-n_j})]^{1/d}$ under weaker gaps
    $\liminf n_{j+1}/n_j > d - 1, \limsup = \infty$ (smooth-base
    $c_r = O(r^{d+3})$ under bounded stretches), and an uncountable exact
    $U_2$ family with optimal irrationality exponent $\mu(\lambda) = 2$.
  - *(c3)* On shells $[s, \lfloor \rho s \rfloor)$ ($\rho > \alpha$,
    $H = \lfloor \rho s \rfloor - s$), single-scale linear complexity
    $p_{\mathrm{sh}}(\lfloor H / B \rfloor) \le C h + O(1)$ ($B \ge B_0(C, \rho)$)
    forces $E_{\mathrm{sh}} \gg_{C, B, \rho, \mathrm{orb}} H$ (via
    Schlickewei 1977). At $\rho = 13/3$, elementary submacroscopic
    $p_{\mathrm{sh}}(h) \le h + 1$ with $\liminf h\ln H / H > \ln 31$ forces
    $E_{\mathrm{sh}} \gg \sqrt{H}$.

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

Closes the formal differential-algebraic, Mahler, and explicit first-order
ODE frontiers on the Collatz generating function $F(X)$ across all
nonperiodic orbits. The $3$-adic compressed-forest mass bound (Clause (a1))
defeats arbitrary $3$-adic valuation records in $A(t_n)$ to prove full
hypertranscendence whenever $\liminf E(T)/T = 0$, while combining Christol
and Cobham mod-$p$ transcendence with Seidenberg resolution and a
first-principles $p$-closedness singularity theorem (Clause (b3)) eliminates
every explicit rational first-order ODE at all densities without any
unreleased preprints. Clauses (c)–(d) pair these global transcendence results
with quantitative $2$-field ($\mathbb{R} + \mathbb{Q}_2$) integer-tail
ceilings, single-scale complexity exclusions, and the sharp signed literal
Padé-kernel threshold $< 3.15582780$.

## What it does not give

- Unrestricted positive-slope affine dependence $F(q^2) = a F(q) + b$
  ($a > 0$) at the single real point $q = 2/3$ without doubling-match
  redistribution remains open.
- Higher-order implicit ADEs at oscillating positive even density and
  asymptotic exclusion of the unmodified literal $C = 1$ word remain open.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  supplied the quadratic-log even-step floor $E(T) \gg (\log_2 T)^2$
  (giving $\ln(1 + t_n) = O(\sqrt{n})$).
- **New here:** full hypertranscendence at zero lower even density; all-orbit
  formal dilate independence and Mahler characterization; natural-boundary /
  no-Puiseux-germ dichotomy and all-orbit exclusion of every explicit
  rational first-order ODE and autonomous first-order ADE; numerical
  support-redistribution, exact $U_d$ / optimal $\mu = 2$ $U_2$ families,
  single-scale complexity exclusion, and the signed literal threshold
  $< 3.15582780$ with $N/\ln N$ growth and live 250-run certificate.

## Standing

Proved, tier 0 (author-recorded). Zero provisional premises and zero
unrefereed external preprints.

**Provenance split and external literature disclosures.**

- **100% zero-import clauses:** Clauses (a1)–(a2), (b2) for $a < b$ or
  $R = 1$, (c1)–(c2), (c3) submacroscopic $\rho = 13/3$, and (d) use zero
  external literature (Clause (a1) uses `L13534` only for the specialization
  to $\liminf E(T)/T = 0$).
- **Classical published peer-reviewed journal citations (no dedicated
  `library/` card yet; corpus holds adjacent
  [[../library/bell_miles_ward_2013_polya_carlson_dichotomy/_index|Bell–Miles–Ward (2013)]]
  and
  [[../library/bell_lagarias_2014_genfun_natural_boundaries/_index|Bell–Lagarias (2014)]]):**
  - *Pólya (1928, Math. Ann. 99, Satz I)* and *Kronecker (1881)*: used in
    Clause (b1) and the $a = b > 0$ branch of Clause (b2).
  - *Painlevé (1888)* (see *Ince 1926, Ch. XIII §13.1*; *Hille 1976, Ch. 11,
    Thm. 11.1.1*): used in Clause (b1) for implicit first-order ADEs.
  - *Christol–Kamae–Mendès France–Rauzy (1980, Bull. SMF 108)*, *Cobham
    (1969, Math. Systems Theory 3)*, *Seidenberg (1968, Amer. J. Math. 90)*,
    and *Briot–Bouquet (1856)*: used in Clause (b3) (the $p$-closedness
    reduced-singularity step is proved completely from first principles on
    [the proof page](_proof.md), with zero 2024/2025 arXiv preprints).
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

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend the all-orbit ODE exclusion to implicit first-order ADEs at
  oscillating positive even density.
