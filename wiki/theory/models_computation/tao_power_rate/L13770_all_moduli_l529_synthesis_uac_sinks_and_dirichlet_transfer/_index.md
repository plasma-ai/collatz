---
name: theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer
desc: |
  All-moduli L529 synthesis: universal L13707/L13757 density and
  O(V^(-0.056032)) transfer; ballot-saved single-AP L13756 entrance UAC
  (0.08846478... depth-14; 0.10172927..., 1.34740608... AL depth-30);
  L13758 AP sink loads (P_A >> X^1.726, c < 3.0315417658..., same-box
  P_A = o(X^2) <=> P_sink = o(X^2), clocked endpoints); L13759 odd-level
  Dirichlet rank, balance, and 3^n phase decay; and L13741 AP moments plus
  unconditional CRT escaping singletons.
tags: []
sources:
  - "David Applegate and Jeffrey C. Lagarias, Density bounds for the 3x+1 problem. I. Tree-search method, Math. Comp. 64 (1995), no. 209, 411-426, Table 2.2 p. 417 (library/applegate_lagarias_1995_density_bounds_1/_index; depth-30 width 9788 clause only)."
id: L13770
statement: |
  Use the shortcut map T_d(x) = x/2 (x even), (3 x + d)/2 (x odd) on Z_(>= 1)
  for d in {1, -1, 5}, the odd-to-odd map S_d(x) = (3 x + d)/2^(v_2(3 x + d)),
  and the compressed run map F of L13758. Fix a modulus B >= 1 with gcd(B, d) = 1
  (so 5 nmid B when d = 5) and any residue A mod B; call an odd cylinder
  {x > 0 odd : x = A mod B} eligible iff B is odd or A is odd. Set
  sigma := log_2 3, p := 1/sigma = log_3 2, alpha := H_2(p) = 0.9499555271883306348...,
  delta := 1 - alpha = 0.0500444728116693651..., gamma_14 := log_2(149)/14
  = 0.5156548943187258..., and gamma_30 := log_2(9788)/30 = 0.4418932795359796...
  (Applegate-Lagarias 1995 Table 2.2 p. 417). All results consume L13769's
  quantitative all-moduli transport and ballot bounds with zero Mazur imports.
  (a) UNIVERSAL ALL-MODULI L13707 AND L13757 DENSITY, CLOCK, LP, AND BAND TRANSFER:
  (a1) Uniform-in-V four-density transfer (via L13707(a), L13769(b); relative to
  L13707(a)'s entropy-route sections s02, s04, s08, s14.1-14.3): for
  E_V = {x >= 1 : min_(j >= 0) T_d^j(x) > V} and N_A(X) = #{1 <= x <= X : x = A mod B},
  all four relative densities (lower/upper natural and lower/upper logarithmic)
  and the all-cutoff supremum D_A(V) = sup_(X >= R) #(E_V cap A cap [1, X])/N_A(X)
  (R in [1, B] representing A) are comparable to global D(V) and S_c(V)
  (0 < c <= 1/16) with constants depending only on (A, B, d, c), independent of
  V >= 1. In particular, L13707(b)'s O_(A,B,d)(V^(-0.056032)) barrier mass
  bound transfers uniformly to every eligible AP.
  (a2) All-moduli upgrades of L13757(a1)-(a3), (b1) and band equivalence:
    (i) Conditional on L13707(a) (as is L13757(a1)): on 3x + 1 (and
        structurally for boundedness / L529 via a fertile divergent anchor),
        universal 1-hitting is equivalent to upper relative natural density 1
        (or upper relative logarithmic density 1) of B(1) in any single AP
        A mod B (no 2^a 3^b restriction).
    (ii) Under L13757(a2)'s selected-density premise, every fertile odd y has
         >>_(A,B,y) X ancestors in A mod B within c_0 log_2(X/y) odd steps for
         every c_0 > kappa = (2 - sigma)^(-1) (explicit constant
         2^(-22)/[18 D (T_* + 1) B_ent y]). Under L13757(a3)'s per-head premise
         and L13707(a) (through L13757(a1)), universal 1-hitting is equivalent to
         liminf D_A(X, floor(c log_2 X))/N_A(X) = 0
         for any c > kappa (all integers starting their odd clock at their odd
         part; limit 0 in the universal case). Under a strict positive L13757(b1)
         LP subsolution at s_0, every fertile odd y has >>_(A,B,y,s_0) X^(s_0)
         AP predecessors (via direct fertile frontier transport without log X loss).
    (iii) For every fixed 0 < lambda < 1, cofinal relative density 1 of
          eventual 1-hitting on (lambda X, X] cap A is equivalent to universal
          1-hitting (under L13757(a2)), and on 3x + 1 cofinal vanishing of
          shortcut hitting time > k on (lambda X, X] cap A at X = floor(k^D)
          implies universal hitting (with half-band lambda = 1/2 converse via
          L13756(c3)).
  (b) QUANTITATIVE SINGLE-AP PHYSICAL ENTRANCE & BALLOT-SAVED L13756 UAC TRANSFER:
  Give {1, ..., R - 1} mass 1/R; for 1 <= M < R, deadline H (H = infinity
  allowed), and S subset I_M = (M/2, M] cap Z, let mu(S) be the positive-time
  first-entrance mass of L13756 and mu_A(S) its source-side restriction to
  n = A mod B (same normalization). Set
    F_g(z) := z^(delta/(g + delta)) (1 + log_2(1/z))^(-3 g / [2 (g + delta)])
  for 0 < z <= 1 and F_g(0) := 0. Then uniformly in 1 <= M < R, H, and S,
    mu_A(S) <= mu(S) <<_(A, B, d) F_g(mu_A(S)) + F_1(M/R),
  on all three carries d in {1, -1, 5} (gcd(B, d) = 1), with:
    - Zero-import depth-14 width 149 (g = gamma_14): power
      delta/(gamma_14 + delta) = 0.0884647848..., log saving
      3 gamma_14 / [2 (gamma_14 + delta)] = 1.3673028227...;
    - Applegate-Lagarias (1995) Table 2.2 depth-30 width 9788 (g = gamma_30):
      power delta/(gamma_30 + delta) = 0.1017292789..., log saving
      3 gamma_30 / [2 (gamma_30 + delta)] = 1.3474060816...;
    - Cutoff term (g = 1): power delta/(1 + delta) = 0.0476593840..., log
      saving 3 / [2 (1 + delta)] = 1.4285109239....
  Consequently, global and single-AP physical entrance UAC (and vanishing
  maximal atom separately) transfer bidirectionally along every cofinal
  M -> infinity, M = o(R) at the exact same pool M, cutoff R, and deadline H.
  (c) ALL-MODULI L13758 AP SINK LOADS, SAME-BOX EQUIVALENCE, & CLOCKED BALLOT SAVING:
  Keep L13758's full paid graph on V_X = [1, X) cap (2 Z + 1) (X = 2^k,
  I = V_X cap [1, floor(X^eta)]), restricting sources to an eligible odd AP A mod B
  (loads J_A(e), W_A(e), P_A = sum_e J_A(e)^2, first-entry q_A(t), anchor G_(A,X)(y)):
  (c1) Anchored AP gates & deep-arrival cutoff: on a divergent orbit with fixed
  fertile odd boundary y, W_A(l_X(y)) >>_(A,y) X^beta, max_e J_A(e) >>_(A,y) X^beta,
  and P_A >>_(A,y) X^(2 beta) across L13758's tiers beta in {21/32, 0.863, 1}
  (giving P_A >> X^1.726 directly from L13757(b1)-(b2) without log X loss, and
  fixed-anchor equivalence liminf 2^(-beta k) G_(A, 2^k)(y) = 0 <=> no divergent
  orbit). Using AL Table 2.2 (gamma_30 = 0.4418932795...) and beta = 0.863, the
  AP deep-arrival small-hit gate holds for every fixed
    c < 0.863 / gamma_30 + 1 / [sigma (sigma - 1)] = 3.0315417658....
  The 0.863 tier transfers to 3x - 1 and 3x + 5 (5 nmid B) by carry conjugacy,
  and the linear tier transfers via the four-zone word estimate inside L13709(c1).
  The linear tier (beta = 1) is relative to L13709(c1)'s entropy-route sections
  s02, s04, s08, s14.1-14.3 (equations (74), (79)-(83)).
  (c2) Same-box linear equivalences & all-carry localization: along every
  cofinal dyadic sequence,
    P_A = o(X^2) <=> P_sink = o(X^2),   max W_A = o(X) <=> max W = o(X),
    q_A(S_X) = o(X) <=> q(S_X) = o(X)   (varying S_X subset I),
  and max_e (J_A(e) - W_A(e)) = O_eta(X^(1 - d_eta)) on all three carries.
  (c3) Clocked ballot saving & endpoint inclusion: in the clocked graph
  (full completed paid runs covering >= k shortcuts before exit), on all three
  carries d in {1, -1, 5},
    #{active exits} << X^alpha k^(-3/2),   sum_e J_(A, <= h)(e)^2 << X^alpha k^(-3/2) 2^(2 g h),
  gaining (log X)^(-3/2) and giving o(X^1.04) through the exact endpoints
  h = floor([(1.04 - alpha)/(2 g)] k + c log_2 k) for every c < 3/(4 g)
  (including c = 0): (1.04 - alpha)/(2 gamma_14) = 0.0873107904... (zero-import
  depth-14) and (1.04 - alpha)/(2 gamma_30) = 0.10188486336... (AL Table 2.2
  depth-30).
  (c4) Obstructions: sterile exit labels have load <= 1; the strict graph has
  Theta(X) active exits (blocking the clocked ballot saving); and, relative to
  L13709(c1) as in the linear tier of (c1), the internal Cheeger wall persists
  with >>_A X AP sources on each side of 13 -> 5 vs 85 -> 1 (3x + 1),
  11 -> 1 vs 43 -> 1 (3x - 1), and 65 -> 25 -> 5 vs 425 -> 5 (3x + 5, 5 nmid B,
  inside C_5(X)).
  (d) ODD-MODULI L13759 DIRICHLET TRANSFER, COMPONENT BALANCE, & MIXED PHASE DECAY:
  (d1) Exact transfer, full row rank, coherent lifting, & no-positive-dual: for
  every fully invariant odd set M and every odd N >= 1 (including 3 nmid N),
  v_N(s) = Q v_(3 N)(s) = P_N(s) v_(3 N)(s) + e_N(s) (subtracting (3/2)^s in
  row -1 iff d = 5 and 1 in M; at even B via 2^j n = 3 r + d mod 3 B). For
  every odd N >= 1 and s > 0, Q - P_N(s) has full row rank N, with coherent
  lifting P_N(ker Q_N) = ker Q_(N/3) (3 | N) and R^N (3 nmid N); whenever
  gcd(N, d) = 1 (including k = 0), no nonzero w >= 0 satisfies
  Q^T w >= P_N(s)^T w (s > 0) or P_N(s)^T w >= Q^T w (s > 1).
  (d2) All-AP component balance (via L13756(a1) (E3)): for every eligible
  odd-source AP A mod B (gcd(B, d) = 1), put nu_B := 2 / lcm(2, B). Then
    (H_(B, A)(X) - nu_B H(X)) / log X -> 0,   t (D_(B, A)(1 + t) - nu_B D(1 + t)) -> 0,
  and at every odd N (gcd(N, d) = 1) both the Abel row law and log-averaged
  cutoff row law hold with exact leading term +(log(4/3)/N) t D(1 + t) (resp.
  +(log(4/3)/N) H(X)/log X).
  (d3) Uniform mixed-modulus phase decay & obstructions: for N = 3^n,
  r = floor(n/2), any odd m coprime to 3, any primitive quadratic phase
  psi(z) = e_N(u z^2 + v z) (3 nmid u) or primitive character psi mod N, and
  every t in R,
    |E[1_(Z_n = A mod m) psi(Z_n) exp(i t H_n)]| << (1 + n)^2 (2/3)^(r/2)
  uniformly in A, m, t (including 5 | m, d = 5; bounded auxiliary weights on
  Z/mZ cost at most sqrt(m); quinary N = 5^n, gcd(m, 10) = 1 gives (8/9)^(r/2)).
  Conversely: M = 5(2 N - 1) on 3x + 5 refutes unconditional mod-5 balance; at
  m = 5, s = 1 the auxiliary kernel has trace 13/15 != 1 (no finite rank-1
  reset); and without a growing native conductor, the mod-5 quadratic average
  tends to Gauss magnitude 1/sqrt(5) (d = +/-1) and equals 1 (d = 5).
  (e) AP-RESTRICTED L13741 UNCUT PHYSICAL MOMENTS & UNCONDITIONAL CRT ESCAPES:
  (e1) AP tilted-moment transfer: for fixed positive odd/even weights, integer
  horizon k >= 1, fertile (or odd) shell samples S_L subset [2^L, 2^(L+1)), and
  any A mod B with gcd(B, c) = 1, L13769(b) implies
    limsup_(J -> infinity) J^(-1) log_2(2^(-J) sum_(2^J <= a < 2^(J+1), a = A mod B) F_(k J)(a))
      >= limsup_(L -> infinity) L^(-1) log_2(2^(-L) sum_(x in S_L) F_(k L)(x)).
  Applying to L13741(a1)-(a2) (under L13741(a2)'s Vandehey-free s02/s04/s08/s14.1-14.3
  and cycle premises) yields the lower exponent > 0.2118046588... in every AP
  for any hypothetical nontrivial 3x + 1 cycle, > 0.1495763773... in every
  5 nmid B AP on 3x + 5, and unconditionally > 4.9374418990... in every AP on
  3x - 1.
  (e2) Unconditional CRT own-length escaping singleton in every AP: for any
  A mod B (B = 2^d v, v odd), R = 2^k, h = ceil(3 k / sigma), prescribing the
  first d parities of A mod 2^d followed by 1^h yields via CRT a positive
  z = A mod B in [Q, (v + 1) Q) (Q = 2^(d + h)) with d + h <= floor(log_2 z),
  z = Theta_B(R^(3/sigma)) < R^3 (large k), and T_1^(d + h)(z) > 3^h >= R^3 = H
  within its own-length block, giving zero multi-site cell mass and quarter-power
  residual charge m_0(R^(3/4) - z^(1/4)) = m_0 R^(3/4)(1 - o_B(1)) in L13741(b).
  [map: shortcut T_d, accelerated S_d, and compressed run map F]
status: proved
tier: 0
depends_on:
  - L13707
  - L13741
  - L13756
  - L13757
  - L13758
  - L13759
  - L13769
created: 2026-12-10T07:17:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_proof|_proof]]: Proof of L13770: all-moduli L13707/L13757 density and O(V^(-0.056032)) transfer; ballot-saved single-AP L13756 entrance UAC at identical (R, M, H, S); L13758 AP sink gates (1.726, 3.0315417658...), same-box o(X^2) equivalence with cycle-above-Y closure, clocked ballot endpoints, and AP Cheeger bridges; odd-level L13759 rank/lifting, all-AP balance via L13756(E3), and uniform 3^n phase decay; plus L13741 AP moments and CRT own-length escapes.

[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb, exact int/Fraction, and fmpq_mat verification for L13770 certifying all tightened exponents, 131,072 stopped prefixes, depth-14 width 149 (4,782,969 residues), AL Table 2.2 sum 9788, strict and clocked (>= k-shortcut run cover) sink checks, AP Cheeger bridges, odd-level Dirichlet rank and P_N(ker Q_N) across 24 (N, d) pairs, mixed phase splitting, trace 13/15, Gauss 1/sqrt(5), and 840 CRT escapes.

***

**Synthesizes the all-moduli consequences of `L13769`'s quantitative physical
transport and full-horizon ballot counting across the `L529` density, physical
entrance, sink-load, Dirichlet-balance, and uncut-moment frontiers—lifting
`L13707` and `L13757` uniformly to arbitrary moduli without Mazur, proving a
quantitative ballot-saved bidirectional single-AP UAC transfer for `L13756` at
identical $(R, M, H, S)$, upgrading `L13758` to all-moduli AP sink gates
($P_A \gg X^{1.726}$, $c < 3.0315417658...$), same-box $o(X^2)$ equivalence,
and clocked $(\log X)^{-3/2}$ endpoint closure, extending `L13759`'s transfer,
rank, balance, and $3^n$ phase decay to arbitrary auxiliary odd moduli, and
transferring `L13741`'s uncut physical moments and CRT own-length escapes to
every arithmetic progression.**

## Statement

Use the shortcut maps $T_d(x) = x/2$ ($x$ even), $(3 x + d)/2$ ($x$ odd) for
$d \in \{1, -1, 5\}$, the odd-to-odd map $S_d(x) = (3 x + d)/2^{v_2(3 x + d)}$,
and the compressed run map $F$ of `L13758`. Fix any modulus $B \ge 1$ with
$\gcd(B, d) = 1$ (restricting only $5 \nmid B$ when $d = 5$) and any residue
$A \bmod B$; an odd cylinder $\{x > 0 \text{ odd} : x \equiv A \pmod B\}$ is
**eligible** iff $B$ is odd or $A$ is odd. Set $\sigma := \log_2 3$,
$p := 1/\sigma = \log_3 2$, $\alpha := H_2(p) = 0.9499555271883306348...$,
$\delta := 1 - \alpha = 0.0500444728116693651...$,
$\gamma_{14} := \log_2(149)/14 = 0.5156548943187258...$, and
$\gamma_{30} := \log_2(9788)/30 = 0.4418932795359796...$ (from
[[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Table 2.2, p. 417]]).

- **(a) Universal all-moduli `L13707` and `L13757` density, clock, LP, and band transfer.**
  - *(a1) Uniform-in-$V$ four-density transfer (`L13707(a)`, `L13769(b)`;
    relative to `L13707(a)`'s entropy-route sections
    `s02`/`s04`/`s08`/`s14.1`–`14.3`):* For
    $E_V = \{x \ge 1 : \min_{j \ge 0} T_d^j(x) > V\}$ and
    $N_A(X) = \#\{1 \le x \le X : x \equiv A \pmod B\}$, all four relative
    densities ($\underline{d}_A, \underline{e}_{\log, A}, \overline{e}_{\log, A}, \overline{d}_A$)
    and the all-cutoff supremum
    $D_A(V) = \sup_{X \ge R} \#(E_V \cap A \cap [1, X])/N_A(X)$ ($R \in [1, B]$
    representing $A$) are comparable to global $D(V)$ and $S_c(V)$
    ($0 < c \le 1/16$) with constants depending only on $(A, B, d, c)$,
    independent of $V \ge 1$ (zero Mazur import). Consequently, `L13707(b)`'s
    $O_{A, B, d}(V^{-0.056032})$ barrier mass transfers uniformly to every
    eligible AP.
  - *(a2) All-moduli upgrades of `L13757(a1)`–`(a3)`, `(b1)` and band equivalence:*
    1. Conditional on `L13707(a)` (as is `L13757(a1)`): on $3x + 1$ (and
       structurally for boundedness / `L529` via a fertile divergent anchor),
       universal $1$-hitting is equivalent to upper relative natural density $1$
       (or upper relative logarithmic density $1$) of $B(1)$ in any single AP
       $A \bmod B$ (removing `L13757(a)`'s $2^a 3^b$ restriction).
    2. Under `L13757(a2)`'s selected-density premise, every fertile odd $y$ has
       $\gg_{A, B, y} X$ ancestors in $A \bmod B$ within $c_0\log_2(X/y)$ odd
       steps for every $c_0 > \kappa = (2 - \sigma)^{-1}$ (explicit constant
       $2^{-22}/[18 D(T_* + 1) B_{\mathrm{ent}} y]$). Under `L13757(a3)`'s
       per-head premise and `L13707(a)` (through `L13757(a1)`), universal
       $1$-hitting is equivalent to
       $\liminf D_A(X, \lfloor c\log_2 X \rfloor)/N_A(X) = 0$ for every
       $c > \kappa$ (all integers starting their odd clock at their odd part;
       limit $0$ in the universal case). Under a strict positive `L13757(b1)` LP
       subsolution at $s_0$, every fertile odd $y$ has $\gg_{A, B, y, s_0} X^{s_0}$
       AP predecessors via direct fertile frontier transport without $\log X$ loss.
    3. For every fixed $0 < \lambda < 1$, cofinal relative density $1$ of
       eventual $1$-hitting on $(\lambda X, X] \cap A$ is equivalent to
       universal $1$-hitting (under `L13757(a2)`), and on $3x + 1$ cofinal
       vanishing of shortcut hitting time $> k$ on $(\lambda X, X] \cap A$ at
       $X = \lfloor k^D \rfloor$ implies universal hitting (with half-band
       $\lambda = 1/2$ converse routed via `L13756(c3)`).

- **(b) Quantitative single-AP physical entrance and ballot-saved `L13756` UAC transfer.**
  Give $\{1, \dots, R - 1\}$ mass $1/R$; for $1 \le M < R$, deadline $H$
  ($H = \infty$ allowed), and $S \subseteq I_M = (M/2, M] \cap \mathbb{Z}$, let
  $\mu(S)$ be the positive-time first-entrance submeasure of `L13756` and
  $\mu_A(S)$ its source-side restriction to $n \equiv A \pmod B$ (same
  normalization). Put

  $$
  F_g(z) := z^{\delta/(g + \delta)}\bigl(1 + \log_2(1/z)\bigr)^{-3 g / [2(g + \delta)]} \quad (0 < z \le 1),
  \qquad F_g(0) := 0.
  $$

  Then uniformly in $1 \le M < R$, $H$, and $S \subseteq I_M$, on all three
  carries $d \in \{1, -1, 5\}$ ($\gcd(B, d) = 1$),

  $$
  \mu_A(S) \;\le\; \mu(S) \;\ll_{A, B, d}\; F_g(\mu_A(S)) + F_1(M/R),
  $$

  with certified 256-bit exponents:

  - *Zero-import depth-14 width $149$ ($g = \gamma_{14}$):* power
    $\delta/(\gamma_{14} + \delta) = 0.0884647848...$, log saving
    $3\gamma_{14}/[2(\gamma_{14} + \delta)] = 1.3673028227...$;
  - *Applegate–Lagarias Table 2.2 depth-30 width $9788$ ($g = \gamma_{30}$):*
    power $\delta/(\gamma_{30} + \delta) = 0.1017292789...$, log saving
    $3\gamma_{30}/[2(\gamma_{30} + \delta)] = 1.3474060816...$;
  - *Cutoff error ($g = 1$):* power $\delta/(1 + \delta) = 0.0476593840...$,
    log saving $3/[2(1 + \delta)] = 1.4285109239...$.
  Hence global and single-AP physical entrance UAC (and vanishing maximal atom
  separately) transfer bidirectionally along every cofinal $M \to \infty$,
  $M = o(R)$ at the exact same pool $M$, cutoff $R$, and deadline $H$.

- **(c) All-moduli `L13758` AP sink loads, same-box equivalence, and clocked ballot saving.**
  Keep `L13758`'s full paid graph on $V_X = [1, X) \cap (2\mathbb{Z} + 1)$
  ($X = 2^k$, $I = V_X \cap [1, \lfloor X^\eta \rfloor]$), restricting sources
  to an eligible odd AP $A \bmod B$ (loads $J_A(e), W_A(e)$,
  $P_A = \sum_e J_A(e)^2$, first-entry $q_A(t)$, anchor $G_{A, X}(y)$):
  - *(c1) Anchored AP gates & deep-arrival cutoff:* On a divergent orbit with
    fixed fertile odd boundary $y$, $W_A(\ell_X(y)) \gg_{A, y} X^\beta$,
    $\max_e J_A(e) \gg_{A, y} X^\beta$, and $P_A \gg_{A, y} X^{2\beta}$ across
    `L13758`'s floor tiers $\beta \in \{21/32, 0.863, 1\}$ (delivering
    $P_A \gg X^{1.726}$ directly from `L13757(b1)`–`(b2)` without $\log X$ loss,
    and fixed-anchor equivalence
    $\liminf 2^{-\beta k} G_{A, 2^k}(y) = 0 \iff$ no divergent orbit). With
    AL Table 2.2 ($\gamma_{30} = 0.4418932795...$) and $\beta = 0.863$, the
    AP deep-arrival small-hit gate holds for every fixed
    $c < 0.863/\gamma_{30} + 1/[\sigma(\sigma - 1)] = 3.0315417658...$. The
    $0.863$ tier transfers to $3x - 1$ and $3x + 5$ ($5 \nmid B$) by carry
    conjugacy, and the linear tier transfers via the four-zone word estimate
    inside `L13709(c1)` (consumed through `L13758`). The linear tier
    ($\beta = 1$) is relative to `L13709(c1)`'s entropy-route sections
    `s02`/`s04`/`s08`/`s14.1`–`14.3` (equations (74), (79)–(83)).
  - *(c2) Same-box linear equivalences & all-carry localization:* Along every
    cofinal dyadic sequence,
    $P_A = o(X^2) \iff P_{\mathrm{sink}} = o(X^2)$,
    $\max W_A = o(X) \iff \max W = o(X)$, and
    $q_A(S_X) = o(X) \iff q(S_X) = o(X)$ (for varying $S_X \subseteq I$), and
    $\max_e (J_A(e) - W_A(e)) = O_\eta(X^{1 - d_\eta})$ holds on all three
    carries $d \in \{1, -1, 5\}$.
  - *(c3) Clocked ballot saving & endpoint inclusion:* In the clocked graph
    (full completed paid runs covering $\ge k$ shortcuts before exit), on all
    three carries $d \in \{1, -1, 5\}$,

    $$
    \#\{\text{active exits}\} \ll X^\alpha k^{-3/2}, \qquad
    \sum_e J_{A, \le h}(e)^2 \ll X^\alpha k^{-3/2} 2^{2 g h},
    $$

    gaining $(\log X)^{-3/2}$ and yielding $o(X^{1.04})$ through the exact
    endpoints $h = \lfloor \frac{1.04 - \alpha}{2 g} k + c\log_2 k \rfloor$
    for every $c < 3/(4 g)$ (including $c = 0$):
    $(1.04 - \alpha)/(2\gamma_{14}) = 0.0873107904...$ (zero-import depth-14)
    and $(1.04 - \alpha)/(2\gamma_{30}) = 0.10188486336...$ (AL Table 2.2
    depth-30).

  - *(c4) Obstructions:* Sterile exit labels have load $\le 1$; the strict
    graph has $\Theta(X)$ active exits (so the clocked ballot bound does not
    apply); and, relative to `L13709(c1)` as in the linear tier of (c1), the
    internal Cheeger bottleneck persists with $\gg_A X$ AP sources on each side
    of $13 \to 5$ vs $85 \to 1$ ($3x + 1$), $11 \to 1$ vs $43 \to 1$
    ($3x - 1$), and $65 \to 25 \to 5$ vs $425 \to 5$ ($3x + 5$, $5 \nmid B$,
    inside $C_5(X)$).

- **(d) Odd-moduli `L13759` Dirichlet transfer, component balance, and mixed-conductor phase decay.**
  - *(d1) Exact transfer, full row rank, coherent lifting, & no-positive-dual:*
    For every fully invariant odd set $\mathcal{M}$ and every odd $N \ge 1$
    (including $3 \nmid N$),
    $v_N(s) = Q v_{3 N}(s) = P_N(s) v_{3 N}(s) + e_N(s)$ (subtracting
    $(3/2)^s$ in row $-1$ iff $d = 5$ and $1 \in \mathcal{M}$; at even $B$ via
    $2^j n \equiv 3 r + d \pmod{3 B}$). For every odd $N \ge 1$ and $s > 0$,
    $Q - P_N(s)$ has full row rank $N$, with coherent lifting
    $P_N(\ker Q_N) = \ker Q_{N/3}$ ($3 \mid N$) and $\mathbb{R}^N$
    ($3 \nmid N$); whenever $\gcd(N, d) = 1$ (including $3 \nmid N$), no
    nonzero $w \ge 0$ satisfies $Q^T w \ge P_N(s)^T w$ ($s > 0$) or
    $P_N(s)^T w \ge Q^T w$ ($s > 1$).
  - *(d2) All-AP component balance (via `L13756(a1)` `(E3)`):* For every
    eligible odd-source AP $A \bmod B$ ($\gcd(B, d) = 1$), put
    $\nu_B := 2/\operatorname{lcm}(2, B)$. Then
    $(H_{B, A}(X) - \nu_B H(X))/\log X \to 0$ and
    $t(D_{B, A}(1 + t) - \nu_B D(1 + t)) \to 0$, and at every odd $N$
    ($\gcd(N, d) = 1$) both the Abel row law and log-averaged cutoff row law
    hold with exact leading term $+\frac{\log(4/3)}{N} t D(1 + t)$ (resp.
    $+\frac{\log(4/3)}{N} H(X)/\log X$).
  - *(d3) Uniform mixed-modulus phase decay & obstructions:* For $N = 3^n$,
    $r = \lfloor n/2 \rfloor$, any odd $m$ coprime to $3$, any primitive
    quadratic phase $\psi(z) = e_N(u z^2 + v z)$ ($3 \nmid u$) or primitive
    character $\psi \bmod N$, and every $t \in \mathbb{R}$,

    $$
    \bigl|\mathbb{E}\bigl[\mathbf{1}_{Z_n \equiv A \pmod m}\psi(Z_n) e^{i t H_n}\bigr]\bigr|
    \;\ll\; (1 + n)^2 (2/3)^{r/2}
    $$

    uniformly in $A, m, t$ (even when $5 \mid m, d = 5$; bounded auxiliary
    weights on $\mathbb{Z}/m\mathbb{Z}$ cost at most $\sqrt{m}$; quinary
    $N = 5^n, \gcd(m, 10) = 1$ gives $(8/9)^{r/2}$). Conversely:
    $\mathcal{M} = 5(2\mathbb{N} - 1)$ on $3x + 5$ refutes unconditional
    mod-$5$ balance; at $m = 5, s = 1$ the auxiliary kernel has trace
    $13/15 \ne 1$ (no finite rank-$1$ reset); and without a growing native
    conductor, the mod-$5$ quadratic average tends to Gauss magnitude
    $1/\sqrt{5}$ ($d = \pm 1$) and equals $1$ ($d = 5$).

- **(e) AP-restricted `L13741` uncut physical moments and unconditional CRT escapes.**
  - *(e1) AP tilted-moment transfer:* For fixed positive odd/even weights,
    integer horizon $k \ge 1$, fertile (or odd) shell samples
    $S_L \subseteq [2^L, 2^{L + 1})$, and any $A \bmod B$ with $\gcd(B, c) = 1$,
    `L13769(b)` gives

    $$
    \limsup_{J \to \infty}\frac{1}{J}\log_2\!\left(2^{-J}\sum_{\substack{2^J \le a < 2^{J + 1} \\ a \equiv A \pmod B}} F_{k J}(a)\right)
    \;\ge\;
    \limsup_{L \to \infty}\frac{1}{L}\log_2\!\left(2^{-L}\sum_{x \in S_L} F_{k L}(x)\right).
    $$

    Applied to `L13741(a1)`–`(a2)` (under `L13741(a2)`'s Vandehey-free
    `s02`/`s04`/`s08`/`s14.1`–`14.3` and cycle premises), this preserves lower
    exponent $> 0.2118046588...$ in every AP under any hypothetical nontrivial
    $3x + 1$ cycle, $> 0.1495763773...$ in every $5 \nmid B$ AP on $3x + 5$,
    and unconditionally $> 4.9374418990...$ in every AP on $3x - 1$.

  - *(e2) Unconditional CRT own-length escaping singleton in every AP:* For any
    $A \bmod B$ ($B = 2^d v$, $v$ odd), $R = 2^k$, and
    $h = \lceil 3 k / \sigma \rceil$, prescribing the first $d$ parities of
    $A \bmod 2^d$ followed by $1^h$ produces via CRT a positive
    $z \equiv A \pmod B$ in $[Q, (v + 1) Q)$ ($Q = 2^{d + h}$) with
    $d + h \le \lfloor \log_2 z \rfloor$,
    $z = \Theta_B(R^{3/\sigma}) < R^3$ (for large $k$), and
    $T_1^{d + h}(z) > 3^h \ge R^3 = H$ inside its own-length block, giving zero
    multi-site cell mass and quarter-power residual charge
    $m_0(R^{3/4} - z^{1/4}) = m_0 R^{3/4}(1 - o_B(1))$ in `L13741(b)`.

The complete proof is on [the proof page](_proof.md).

## What it says

`L13770` removes the $2^a 3^b$ modulus restriction across the corpus's `L529`
density, entrance, sink-load, Dirichlet-balance, and tilted-moment toolkit in
one unified pass, consuming `L13769`'s quantitative transport and full-horizon
ballot counting with zero Mazur imports:

- Clause (a) lifts all four relative densities, the uniform-in-$V$ barrier mass
  $O(V^{-0.056032})$, and every clause of `L13757(a1)`–`(a3), (b1)` plus
  proportional-band equivalences to arbitrary eligible moduli $B \ge 1$.
- Clause (b) turns `L13769`'s ballot counting into an explicit quantitative
  modulus $F_g$ comparing unrestricted and single-AP physical first-entrance
  laws at the **exact same** $(R, M, H, S)$, showing global and single-AP UAC
  (and vanishing maximal atom) are bidirectionally equivalent with explicit
  logarithmic savings ($1.36730282...$ zero-import depth-14; $1.34740608...$
  AL depth-30).
- Clause (c) upgrades `L13758` to arbitrary eligible odd AP sources—raising the
  LP sink-pair floor to $P_A \gg X^{1.726}$ and deep-arrival cutoff to
  $c < 3.0315417658...$ (computed from the true integer `9788`), proving the
  same-box equivalence $P_A = o(X^2) \iff P_{\mathrm{sink}} = o(X^2)$,
  closing the previously strict clocked $o(X^{1.04})$ endpoints via the
  $(\log X)^{-3/2}$ ballot factor, and documenting the persistent AP Cheeger
  and sterile-exit obstructions.
- Clause (d) generalizes `L13759` from pure powers $3^k$ to arbitrary odd
  levels $N$ and mixed conductors $3^n m$, establishing full row rank,
  coherent lifting $P_N(\ker Q_N) = \ker Q_{N/3}$ / $\mathbb{R}^N$, all-AP
  component balance with share $2/\operatorname{lcm}(2, B)$ under `L13756(E3)`,
  uniform $3^n$-conductor phase decay $\ll (1 + n)^2 (2/3)^{\lfloor n/2 \rfloor/2}$
  independent of $m$, and exact auxiliary-modulus obstructions (mod-$5$
  $3x + 5$ invariant, trace $13/15$, and Gauss floor $1/\sqrt{5}$).
- Clause (e) carries `L13741`'s uncut tilted shell obstructions and post-handoff
  own-length escaping singleton into every arithmetic progression $A \bmod B$.

## What it does not give

- Does not prove `L529` (no divergent orbit), `L526` (no nontrivial cycle), or
  universal $1$-hitting: every reduction is structural and applies across the
  eligible carries (where $3x - 1$ and $3x + 5$ possess non-trivial cycles),
  and single-AP physical UAC holds unconditionally on non-universal mirrors by
  `L13756(a2)`.
- Clause (c2)'s same-box equivalence holds at linear normalization $o(X^2)$
  (allowing a vanishing discarded source fraction) and does not establish a
  two-way unanchored equivalence at exponent $1.68$.
- Clause (d3) yields no new decay rate for purely **linear** primitive ternary
  phases or for pure auxiliary moduli without a growing native conductor $3^n$.
- Clause (e2) constructs a single post-handoff escaping atom in every AP
  without showing that $\Theta(R)$ original labels actually concentrate on it.

## What was on file and what is new

- **On file:** `L13707`, `L13741`, `L13756`, `L13757`, `L13758`, and `L13759`
  established the global or $2^a 3^b$ / $3^k$ versions of four-density
  equivalence, uncut physical-shell obstructions, physical entrance UAC,
  odd-class Collatz reduction, sink-pair gates, and Dirichlet/Syracuse phase
  estimates; `L13769` supplied the full-horizon ballot counting and
  quantitative all-moduli physical transport; Applegate–Lagarias (1995) Table
  2.2 p. 417 supplied the published depth-$30$ pruned width $9788$.
- **New here:** uniform all-moduli lifting of `L13707`/`L13757` (zero Mazur);
  quantitative ballot-saved single-AP entrance theorem with modulus $F_g$ at
  identical $(R, M, H, S)$; AP sink gates ($1.726$, $3.0315417658...$),
  same-box $o(X^2)$ equivalence, all-carry localization, AP Cheeger bridges,
  and clocked $(\log X)^{-3/2}$ ballot endpoint closure; odd-level Dirichlet
  transfer/rank/lifting, all-AP component balance, uniform mixed-modulus
  quadratic/multiplicative phase decay, and auxiliary obstructions; and
  AP-restricted `L13741` moment floors plus CRT own-length escapes in every AP.

## Standing

Proved, tier 0 (author-recorded). Zero Mazur, Lau, Vandehey, Inselmann, or
Allikvere inputs are consumed anywhere. The depth-$30$ constants in Clauses
(b), (c1), and (c3) consume the published integer `9788` from Applegate–Lagarias
(1995) Table 2.2 (p. 417; zero-import depth-$14$ alternatives are provided
alongside each).

**Dependency roles.**

- [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769]]
  (proved, tier 0, zero-import): supplies the full-horizon ballot upper bound
  (Clause (a)) used in Clauses (b) and (c3), and the quantitative all-moduli
  physical transport and proportional-band refinement (Clause (b)) used across
  Clauses (a), (b), (c), and (e1).
- [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  (proved, tier 0, Vandehey-free `entropy_route`): supplies the global
  four-density equivalence (Clause (a)) and $O(V^{-0.056032})$ barrier bound
  (Clause (b)) lifted to arbitrary moduli in Clause (a1).
- [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757]]
  (proved, tier 0): supplies the global fixed-target linear floor (Clause (a2)),
  clocked late-hit estimate (Clause (a3)), and fertile $3^{13}$ LP frontier
  $0.863$ with carry conjugacy (Clauses (b1)–(b2)) lifted in Clauses (a2) and
  (c1).
- [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
  (proved, tier 0): supplies the physical first-entrance submeasure framework
  and timed half-band converse `L13756(c3)` (via Tao Prop. 1.11) used in
  Clauses (a2) and (b), and the zero-import digit mixing `(E3)` (Clause (a1))
  used for all-AP component balance in Clause (d2).
- [[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758]]
  (proved, tier 0): supplies the strict/clocked paid-run graph, floor-tiered
  boxed predecessor routes (via `L5432`, `L13757`, and `L13709(c1)`), depth-14
  inverse width $149$, short-block parity estimate, and Cheeger-bridge setup
  upgraded to arbitrary odd APs in Clause (c).
- [[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759]]
  (proved, tier 0): supplies the native height-packing collision bound $D_r$,
  head max-atom bound $w_p^r$ (Clause (a1)), and pure-power Dirichlet transfer
  framework (Clause (b)) generalized to arbitrary odd moduli and mixed
  conductors in Clause (d).
- [[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_index|L13741]]
  (proved, tier 0): supplies the uncut physical-shell tilted moment samples
  (Clauses (a1)–(a2), relative to Vandehey-free `s02`/`s04`/`s08`/`s14.1`–`14.3`)
  and post-handoff relaxation (Clause (b), via `L5444`/`L13733`) extended to
  arbitrary APs in Clause (e).
- [[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Table 2.2, p. 417]]:
  supplies the published depth-$30$ pruned maximum width `9788`
  ($\gamma_{30} = \log_2(9788)/30 = 0.4418932795...$) for the depth-$30$
  clauses of Clauses (b), (c1), and (c3) only.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(e) for
  tier-1 promotion.
- [ ] Combine Clause (c)'s AP sink-load gates and Clause (d)'s all-AP component
  balance with non-Cheeger global control of late common-suffix mass toward
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
