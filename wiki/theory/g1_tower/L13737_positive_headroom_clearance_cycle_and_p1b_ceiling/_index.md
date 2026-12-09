---
name: theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling
desc: |
  Explicit positive nonintegral rational (V2) cycle with positive headroom
  (4 < m_i < 256, m_i == 1 mod 256) and clearance 116 or 118 forever, plus
  verbatim L13622(b)(ii) O_q(X^(9769/10000)) extension to q^(-1) N for every
  odd q coprime to 3; exact 2-line P1-B negative-mass ceiling (<= 0.00016%
  at s = 5, R = 2), exact min C_1(64) = 34,098,946,047 (Z_1^(5)(64) < 2^(-154)
  through k <= 153), and exact V^15 (U - (x + 1) V) obstruction to L13718(b).
tags: []
sources: []
id: L13737
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on positive
  odd-denominator rationals Z_(2), with a_t = v_2(x_t + 1), headroom
  H(x) = log_2(x + 1) - v_2(x + 1), valuation inequality (V2): x + 1 >= 2^(v_2(x + 1)),
  and the clearance-chain sets C_r(u), F_r(u) = C_r(u) \ C_(r+1)(u), fair-letter
  exit probabilities p_v, conditional weights pi_d(u) = (p_u - p_(5d + 1))/(1 - p_(5d + 1)),
  and s-weighted sums Z_k^(s)(u) = sum_(x in C_k(u)) (x + 1)^(-s) and
  B_(k,u)^(s)(Y) = sum_(1 <= x <= Y, x in C_(k-1)(u)) (x + 1)^(-s) (1_(C_k(u))(x) - pi_(d_(k-1)(x))(u))
  of L13622.
  (a) POSITIVE-HEADROOM (V2) CLEARANCE CYCLE AND L13622(b)(ii) EXTENSION TO q^(-1) N:
  (a1) Set J = 2^70, b = 64 log_2(3/2), S = ceil(b J) + 1, and
  g_i = floor((i + 1) S / J) - floor(i S / J) in {37, 38} for 0 <= i < J.
  The periodic parity word repeating the J blocks 1^64 0^(g_i) determines a
  unique positive rational T-cycle with common odd denominator q > 1 coprime
  to 6 (odd numerators at all anchors) whose anchor banks m_i = (x_i + 1)/2^64
  satisfy 4 < 10 < m_i < 256 and m_i == 1 (mod 256) in Z_(2) (hence every phase
  is nonintegral), H(x) > 0 and (V2) hold at every odd and even phase of the
  cycle, every block start is a present-dominated anchor of depth 64, and the
  exact clearance at hop i is 3 * 64 - 2 g_i in {116, 118} (>= 64) forever.
  (a2) For every fixed odd integer q >= 1 with 3 nmid q, writing C_r^(q)(u) for
  the odd-numerator starts in q^(-1) N beginning an r-hop pd chain of least
  clearance >= u, the mod-81 Lyapunov bound of L13622(a) transfers verbatim via
  f_81^(q)(z) = f_81(q^(-1) z mod 81) and L13622(b)(ii) extends verbatim on
  numerator height n <= X: there exists K_q > 0 such that uniformly for all
  u >= 64, r >= 1, X >= 2, and every [0, 1]-valued weight W determined by the
  parity prefix through exit e_r,
      |sum_(1 <= n <= X, n/q in C_r^(q)(u)) W(n/q) - X E[1_(C_r(u)) W]| <= K_q X^(9769/10000).
  Taking q to be the denominator of (a1) shows that L13622(b)(ii) and persistent
  positive mass Z_inf^(s,q)(64) = sum_(x in cap_k C_k^(q)(64)) (x + 1)^(-s) > 0
  (with liminf_(k -> inf) B_(k,64)^(s,q)(Y_k) >= (1 - p_64) Z_inf^(s,q)(64) > 0
  for every Y_k -> inf and s > 1, where the rational signed mass B_(k,u)^(s,q)(Y)
  sums over all 0 < x <= Y in q^(-1) N) coexist on a positive-headroom discrete
  arithmetic lattice q^(-1) N.
  (b) P1-B NEGATIVE-MASS CEILING, EXACT min C_1(64), AND L13718(b) OBSTRUCTION:
  (b1) Fix u >= 64, s > 1, and R > 1 with rho = p_u R < 1, and split
  B_(k,u)^(s)(Y_k) = B_pos(k, Y_k) - B_neg(k, Y_k) into continuing (C_k(u)) and
  terminating (F_(k-1)(u)) contributions. Whenever Z_j^(s)(u) <= p_u Z_(j-1)^(s)(u) + R^(-j)
  holds for 2 <= j <= k - 1,
      B_neg(k, Y_k) <= p_u Z_(k-1)^(s)(u) <= (rho / (1 - rho)) R^(-k) + p_u^(k-1) Z_1^(s)(u),
  and strictly B_neg(k, Y_k) < (rho / (1 - rho)) R^(-k) whenever Z_1^(s)(u) <= R^(-1).
  At u = 64, s = 5, R = 2 (where 10^15 p_64 in [397364298, 397364299]),
  B_neg(k, Y_k) / ((1/2) R^(-k)) < 2 rho / (1 - rho) = 0.000001589458... < 0.00016%
  (and < 0.00032% at R = 4). Moreover, for every s > 1 and Y_k -> inf,
  liminf_(k -> inf) B_(k,u)^(s)(Y_k) >= (1 - p_u) Z_inf^(s)(u).
  (b2) Over positive integers, the exact least element of C_1(64) is
  min C_1(64) = 34,098,946,047 = 2^13 * 4,162,469 - 1 (d_0 = 13, g_0 = 1,
  d_1 = 22, Q_0 = 64, Q_1 = 7), with |C_1(64) cap [1, 2^35]| = 1 and
  |C_2(64) cap [1, 2^35]| = 0. Consequently the unsigned mass obeys
  Z_k^(5)(64) <= Z_1^(5)(64) < 2^(-174) + 2^(-155) < 2^(-154) <= 2^(-k-1)
  for all 1 <= k <= 153 with zero signed cancellation.
  (b3) For every positive integer x, the nonzero degree-16 binary form
  F_x(U, V) = V^15 (U - (x + 1) V) has max integer coefficient x + 1 and
  vanishes identically at [x + 1 : 1]; hence every integer start x with
  x + 1 <= 2^(0.04785 h) lies inside the projective exceptional set E_h of
  L13718(b). On any L13718 grid spanning k - 1 hops (E >= k - 1,
  h >= 2^20 (E + log_2 N + 8)), this exceptional threshold exceeds
  2^(50174 (k + 7)), and every constant-depth u = 64 chain (1^22 0)^r has even
  density 1/23 > 10^(-8) > 1/(100 * 2^20), violating L13718's grid sparsity.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13622
  - L13718
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_proof|_proof]]: Complete proof of L13737: explicit J = 2^70 positive-headroom (V2)
clearance cycle with 4 < m_i < 256, m_i == 1 (mod 256), and clearances
116 or 118; verbatim f_81^(q) and L13622(b)(ii) extension to q^(-1) N;
2-line P1-B negative-mass ceiling; exhaustive min C_1(64) = 34,098,946,047
and Z_1^(5)(64) < 2^(-154); and V^15 (U - (x + 1) V) obstruction to L13718(b).

[[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb, exact integer, and exhaustive C verification
for L13737 covering the J = 2^70 positive-headroom (V2) clearance cycle,
all 54 unit twists mod 81 of f_81, exact P1-B negative-mass ceiling ratios,
exhaustive min C_1(64) = 34,098,946,047 through 2^35, Z_1^(5)(64) < 2^(-154),
and the V^15 (U - (x + 1) V) obstruction to L13718(b).

***

**Constructs an explicit positive nonintegral rational `(V2)` cycle with
strictly positive headroom at every phase and clearance $116$ or $118$
forever, proves that `L13622(b)(ii)` extends verbatim to $q^{-1}\mathbb{N}$
for every odd $q$ coprime to $3$ (so `L13622(b)(ii)` coexists with persistent
mass $Z_\infty > 0$), proves the exact two-line `P1-B` negative-mass ceiling
($< 0.00016\%$ cancellation at $s = 5, R = 2$), establishes the exact minimum
$\min C_1(64) = 34{,}098{,}946{,}047$ (pushing empty-support unsigned
$Z_1^{(5)}(64) < 2^{-k-1}$ through $k \le 153$), and proves the exact
algebraic obstruction $V^{15}(U - (x + 1) V)$ placing every small integer
start $x + 1 \le 2^{0.04785 h}$ inside `L13718(b)`'s exceptional set.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on
positive odd-denominator rationals $\mathbb{Z}_{(2)}$, with
$a_t = v_2(x_t + 1)$, headroom $H(x) = \log_2(x + 1) - v_2(x + 1)$, the
valuation inequality `(V2)`: $x + 1 \ge 2^{v_2(x + 1)}$, and the notation
$C_r(u)$, $F_r(u) = C_r(u) \setminus C_{r+1}(u)$, $p_v$,
$\pi_d(u) = (p_u - p_{5d+1})/(1 - p_{5d+1})$,
$Z_k^{(s)}(u) = \sum_{x \in C_k(u)} (x + 1)^{-s}$, and
$B_{k, u}^{(s)}(Y) = \sum_{1 \le x \le Y,\, x \in C_{k-1}(u)} (x + 1)^{-s}(\mathbf{1}_{C_k(u)}(x) - \pi_{d_{k-1}(x)}(u))$
of [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]].

- **(a) Positive-headroom `(V2)` clearance cycle and `L13622(b)(ii)` extension to $q^{-1}\mathbb{N}$.**
  1. Set $J := 2^{70}$, $b := 64\log_2(3/2)$, $S := \lceil b J \rceil + 1$, and
     $g_i := \lfloor (i + 1) S / J \rfloor - \lfloor i S / J \rfloor \in \{37, 38\}$
     for $0 \le i < J$. The periodic parity word repeating the $J$ blocks
     $1^{64} 0^{g_i}$ determines a unique positive rational $T$-cycle with
     common odd denominator $q > 1$ coprime to $6$ (and odd numerators at all
     anchors) whose anchor banks $m_i = (x_i + 1)/2^{64}$ obey
     $4 < 10 < m_i < 256$ and $m_i \equiv 1 \pmod{256}$ in $\mathbb{Z}_{(2)}$
     (hence every phase is nonintegral). At every odd and even phase of the
     cycle, $H(x) > 0$ and `(V2)` hold strictly; every block start is a
     present-dominated anchor of depth $64$; and the exact clearance at hop $i$
     is $3 \cdot 64 - 2 g_i \in \{116, 118\}$ ($\ge 64$) forever.
  2. For every fixed odd integer $q \ge 1$ with $3 \nmid q$, writing
     $C_r^{(q)}(u)$ for the odd-numerator starts in $q^{-1}\mathbb{N}$
     beginning an $r$-hop pd chain of least clearance $\ge u$, the mod-$81$
     Lyapunov bound of `L13622(a)` transfers verbatim via
     $f_{81}^{(q)}(z) := f_{81}(q^{-1} z \bmod 81)$, and `L13622(b)(ii)`
     extends verbatim in numerator height $n \le X$: there exists $K_q > 0$
     such that uniformly for all $u \ge 64$, $r \ge 1$, $X \ge 2$, and every
     $[0, 1]$-valued weight $W$ determined by the parity prefix through exit
     $e_r$,
     $|\sum_{1 \le n \le X,\, n/q \in C_r^{(q)}(u)} W(n/q) - X\,\mathbb{E}[\mathbf{1}_{C_r(u)} W]| \le K_q X^{9769/10000}$.
     Setting $q$ to the denominator of (a1) proves that `L13622(b)(ii)` and
     persistent positive mass
     $Z_\infty^{(s, q)}(64) = \sum_{x \in \bigcap_k C_k^{(q)}(64)} (x + 1)^{-s} > 0$
     (with $\liminf_{k \to \infty} B_{k, 64}^{(s, q)}(Y_k) \ge (1 - p_{64}) Z_\infty^{(s, q)}(64) > 0$
     for every $Y_k \to \infty$ and $s > 1$, where the rational signed mass
     $B_{k, u}^{(s, q)}(Y)$ is defined as $B_{k, u}^{(s)}(Y)$ but sums over
     all $0 < x \le Y$ in $q^{-1}\mathbb{N}$) coexist on a positive-headroom
     discrete arithmetic lattice $q^{-1}\mathbb{N}$.

- **(b) `P1-B` negative-mass ceiling, exact $\min C_1(64)$, and `L13718(b)` obstruction.**
  1. Fix $u \ge 64$, $s > 1$, and $R > 1$ with $\rho := p_u R < 1$, and split
     $B_{k, u}^{(s)}(Y_k) = B_{\mathrm{pos}}(k, Y_k) - B_{\mathrm{neg}}(k, Y_k)$
     into continuing ($C_k(u)$) and terminating ($F_{k-1}(u)$) sums. Whenever
     $Z_j^{(s)}(u) \le p_u Z_{j-1}^{(s)}(u) + R^{-j}$ holds for
     $2 \le j \le k - 1$, one has
     $B_{\mathrm{neg}}(k, Y_k) \le p_u Z_{k-1}^{(s)}(u) \le \frac{\rho}{1 - \rho} R^{-k} + p_u^{k-1} Z_1^{(s)}(u)$,
     and strictly $B_{\mathrm{neg}}(k, Y_k) < \frac{\rho}{1 - \rho} R^{-k}$
     whenever $Z_1^{(s)}(u) \le R^{-1}$. At $u = 64, s = 5, R = 2$
     ($10^{15} p_{64} \in [397364298, 397364299]$), negative mass cancels at
     most $2\rho/(1 - \rho) = 0.000001589458... < 0.00016\%$ of
     $\frac{1}{2} R^{-k}$ ($< 0.00032\%$ at $R = 4$). Moreover, for every
     $s > 1$ and $Y_k \to \infty$,
     $\liminf_{k \to \infty} B_{k, u}^{(s)}(Y_k) \ge (1 - p_u) Z_\infty^{(s)}(u)$.
  2. Over positive integers, the exact smallest element of $C_1(64)$ is
     $\min C_1(64) = 34{,}098{,}946{,}047 = 2^{13} \cdot 4{,}162{,}469 - 1$
     ($d_0 = 13, g_0 = 1, d_1 = 22, Q_0 = 64, Q_1 = 7$), with
     $|C_1(64) \cap [1, 2^{35}]| = 1$ and $|C_2(64) \cap [1, 2^{35}]| = 0$.
     Hence the unsigned mass obeys
     $Z_k^{(5)}(64) \le Z_1^{(5)}(64) < 2^{-174} + 2^{-155} < 2^{-154} \le 2^{-k-1}$
     for every $1 \le k \le 153$ with zero signed cancellation.
  3. For every positive integer $x$, the nonzero degree-$16$ binary form
     $F_x(U, V) := V^{15}(U - (x + 1) V)$ has maximum integer coefficient
     magnitude $x + 1$ and vanishes identically at $[x + 1 : 1]$; thus every
     integer start $x$ with $x + 1 \le 2^{0.04785 h}$ lies inside the
     projective exceptional set $\mathcal{E}_h$ of
     [[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718(b)]].
     On any `L13718` grid spanning $k - 1$ hops ($E \ge k - 1$,
     $h \ge 2^{20}(E + \log_2 N + 8)$), this exceptional threshold exceeds
     $2^{50174(k + 7)}$, and every constant-depth $u = 64$ word $(1^{22} 0)^r$
     has even density $1/23 > 10^{-8} > 1/(100 \cdot 2^{20})$, violating
     `L13718`'s grid sparsity hypothesis.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) sharpens negative-headroom rational clearance controls such as
$(3^{64} - 2^{64})/(2^{102} - 3^{64})$ to an explicit positive nonintegral
rational cycle that simultaneously satisfies strict positive headroom $H > 0$
and `(V2)` at every phase, clearance $116$ or $118$ forever, fixed-denominator
lattice discreteness ($O_q(Y)$ points below $Y$), and the exact `L13622(b)(ii)`
depth-weighted density estimate $O_q(X^{9769/10000})$. Consequently, no proof
of the clearance inequality by a clearance argument that uses only orbitwise
`(V2)` headroom, fixed-denominator discreteness, and the `L13622(b)(ii)`
density estimate can succeed without a mechanism that distinguishes $q = 1$
from odd $q > 1$ coprime to $3$. The witness is periodic with maximum depth
$64$, and positive headroom holds along this witness only (on the same
lattice, $x = 2^d/q - 1 > 0$ has $H(x) = -\log_2 q < 0$), so it does not
obstruct an `L527` argument that uses depth growth $d_r \to \infty$.

Clause (b) seals two proposed small-start closures of the clearance-inequality
signed sum $B_{k, 64}^{(s)}(Y_k)$: inside any `P1-B` induction ($\rho = p_u R < 1$),
negative terminating mass is capped by $\frac{\rho}{1 - \rho} R^{-k}$
($< 0.00016\%$ of $\frac{1}{2} 2^{-k}$ at $s = 5, R = 2$), forcing the
one-sided signed bound to imply the unsigned bound up to a negligible factor;
exact exhaustive search to $2^{35}$ pins $\min C_1(64) = 34{,}098{,}946{,}047$
and clears $k \le 153$ without cancellation; and the explicit reducible form
$V^{15}(U - (x + 1) V)$ places every small integer start
$x + 1 \le 2^{0.04785 h}$ inside `L13718(b)`'s projective exceptional set.

## What it does not give

- **No refutation of `L527` or of the integer clearance inequality.** The
  cycle of Clause (a1) is nonintegral ($q > 1$) with bounded depth $64$; it
  rules out clearance arguments built only from orbitwise `(V2)`,
  discreteness, and the `L13622(b)(ii)` density estimate, not `L527` itself
  or any `L527` argument that uses depth growth $d_r \to \infty$.
- **No proof or disproof of the global integer signed discrepancy bound.**
  Clause (b1) shows that signed cancellation contributes at most
  $O(\rho/(1 - \rho))$ inside the induction, reducing the signed target to an
  unsigned small-start bound, which remains open for large $k$.

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Zero external literature
dependencies; every analytic inequality, all $54$ unit twists mod $81$ of
$f_{81}$, and the exhaustive $x \le 2^{35}$ verification of $\min C_1(64)$ are
self-contained given `L13622` and `L13718`.

**Dependency roles.**

- [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]]:
  supplies the mod-$81$ Lyapunov vector $f_{81}$, geometric sums
  $W(6002/10000)$ and $W_{\mathrm{exit}}(8556/10000)$, three-case balance,
  and definitions of $C_r(u)$, $p_v$, $\pi_d(u)$, and $B_{k, u}^{(s)}(Y)$.
- [[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]]:
  supplies the degree-$16$ projective exceptional set $\mathcal{E}_h$ and
  grid-alignment hypotheses analyzed in Clause (b3).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence/main.py
```

Default mode runs all 256-bit `flint.arb` checks, all $54 \times 81$ unit-twist
Lyapunov checks, exact replay of $34{,}098{,}946{,}047$, and the exhaustive C
scan of $1 \le m \le 2^{22}$ (`assets/min_c1_64.c`) in under three seconds.
Pass `--quick` (pure Python, under one second) to skip the full $2^{35}$ C
scan while checking $x \le 2^{26}$ and all other certificates.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Identify an arithmetic mechanism distinguishing $q = 1$ from odd $q > 1$
      coprime to $3$ on positive-headroom clearance chains toward `L527`.
