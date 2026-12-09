---
name: theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_proof
desc: |
  Proof of L13696: Regime I and Regime II effective L13524(d) sharpening,
  Tonelli/Stieltjes reciprocal tail and N^(13/12) threshold for L13632,
  unconditional and conditional explicit L12950 constants, L13495
  H1-modulus parameterization, and 15-card effective-upgrade sweep audit.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_proof

[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_index|..]]

***

This page proves
[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_index|L13696]],
conditional on the provisional statements-only import
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
(imported through
[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]]).
Clauses (c1) and (c3) are unconditional.

## 1. Proof of Clause (a) (effective sharpened `L13524(d)`)

Fix $\kappa > 0$ and $A > 0$. Recall from `L13678` and `L13632` the certified
dual menu $L = 44/25$, $p_0 = 15773/25000$, $\overline{R} = 523769205109 \cdot 10^{-12}$,
$e = 10^{-6}$, and

$$
\nu = L(\overline{R} + e) = \frac{5761472256199}{6250000000000} = 0.92183556099184, \qquad \eta_\nu := 1 - \nu = \frac{488527743801}{6250000000000} = 0.07816443900816 > \frac{781}{10000},
$$

so $c_A^{\mathrm{new}} := (A + 2)/\eta_\nu = 12.7935415\dots(A + 2) < \frac{10000(A + 2)}{781} = 12.804097\dots(A + 2)$,
reducing the slope from $1/\eta_{\mathrm{Terras}} = 19.982226\dots$ by
$35.975\dots\%$ (at $A = 1$, $c_1$ drops from $60.946680\dots$ to
$38.380624\dots$, or $38.412291\dots$ using $\eta = 781/10000$). Partition
$1 \le n \le X$ by bit-length $H \in \{1, \dots, H_{\max}\}$ with
$2^{H - 1} \le n < 2^H$ and $H_{\max} := \lfloor \log_2 X \rfloor + 1$.

### 1.1 Low shells ($H < H_0(A, \kappa)$)

There are at most $\sum_{H = 1}^{H_0 - 1} 2^{H - 1} < 2^{H_0(A, \kappa)}$
integers in low shells. On $[2, \infty)$, the function $f(X) = X(\log X)^{-A}$
has a unique critical point at $X = e^A$ (value $(e/A)^A$) and boundary value
$2(\ln 2)^{-A}$ at $X = 2$, so
$X(\log X)^{-A} \ge \min(2(\ln 2)^{-A}, (e/A)^A)$ for all $X \ge 2$. This
gives the first term of $C_{L13524(d)}^{\mathrm{eff}}(A, \kappa)$.

### 1.2 High shells ($H \ge H_0(A, \kappa)$) and odd-density floor

Fix $H \ge H_0(A, \kappa)$ and let $n \in [2^{H - 1}, 2^H)$ be counted by
$N_{\kappa, A}^{\mathrm{high}}(X)$ with witness $(s, y)$. Put
$m := \min_{0 \le i \le s} C^i(n)$ and let $h$ be its bit-length
($2^{h - 1} \le m < 2^h$). Then $h \le H$, and
$m \ge (\log_2 n)^{c_A^{\mathrm{new}}} \ge (H - 1)^{c_A^{\mathrm{new}}}$
with $m < 2^h$ forces

$$
h \;\ge\; h_{\min}(H) := \bigl\lfloor c_A^{\mathrm{new}} \log_2(H - 1) \bigr\rfloor + 1 \;>\; c_A^{\mathrm{new}} \log_2(H - 1) \;\ge\; h_0^{(9219)} \;\ge\; 200,
$$

because $H \ge 2^{\lceil h_0^{(9219)} / c_A^{\mathrm{new}} \rceil} + 1$. In
particular, $m \ge 2^{199} > 19627$. By `L13524`, $m$ is odd and
$C^k(m) \ge m$ for $1 \le k \le \kappa \log n$, so the shortcut map $T$
obeys $T^j(m) \ge m$ for every $0 \le j \le q_0$, where

$$
q_0 := \left\lfloor \frac{\kappa}{2}\log n \right\rfloor \;\ge\; \left\lfloor \frac{\kappa \ln 2}{2}(H - 1) \right\rfloor.
$$

Because $H \ge \lceil \frac{88}{25 \kappa \ln 2}(h_0^{(9219)} + 2) + 2 \rceil$
and $h_0^{(9219)} \ge 200$, we have
$\frac{\kappa \ln 2}{2}(H - 1) \ge \frac{44}{25}(h_0^{(9219)} + 2) > 355$,
yielding $\kappa \log n > 700 > 1$ and $q_0 \ge \frac{\kappa \ln 2}{3} H$.
Along any $q \le q_0$ shortcut steps from $m$, every term satisfies
$T^j(m) \ge m$, so each odd step multiplies by at most $(3 + 1/m)/2$ and each
even step by $1/2$. With $a_q(m)$ odd steps,
$m \le T^q(m) \le m(3 + 1/m)^{a_q(m)} 2^{-q}$, whence

$$
a_q(m) \;\ge\; \frac{q}{\log_2(3 + 1/m)} \;\ge\; \frac{q}{\log_2(3 + 1/19627)} \;>\; \frac{15773}{25000}\, q = p_0\, q.
$$

### 1.3 Counting qualifying $m \in [2^{h - 1}, 2^h)$ across Regimes I and II

- **Regime I ($\lfloor \frac{44}{25} h \rfloor \le q_0$):** Put
  $q := \lfloor \frac{44}{25} h \rfloor \le q_0$. Since
  $h \ge h_{\min}(H) \ge h_0^{(9219)}$ and
  $[2^{h - 1}, 2^h) \subset [0, 2^h)$, `L13678` (effective `L13533(c)` +
  `L13609(e)`) together with `L13632` yields

  $$
  \#\{m \in [2^{h - 1}, 2^h) : m \text{ qualifies}\} \;\le\; \#\{m \in [0, 2^h) : a_q(m) \ge p_0 q\} \;\le\; 2^{q(\overline{R} + e)} \;\le\; 2^{\nu h} = 2^{h - \eta_\nu h}.
  $$

- **Regime II ($\lfloor \frac{44}{25} h \rfloor > q_0$):** Put
  $h' := \lfloor \frac{25}{44} q_0 \rfloor$ and
  $q' := \lfloor \frac{44}{25} h' \rfloor \le q_0$. Since
  $\lfloor \frac{44}{25} h \rfloor \ge q_0 + 1$, we have
  $h > \frac{25}{44} q_0 \ge h'$, so $h' \le h - 1$. Moreover,
  $H \ge H_0(A, \kappa)$ gives $h' \ge h_0^{(9219)}$ and
  $h' \ge \frac{25}{44} q_0 - 1 \ge \frac{25 \kappa \ln 2}{176} H$. Partition
  $[2^{h - 1}, 2^h)$ into $2^{h - 1 - h'}$ disjoint blocks of $2^{h'}$
  consecutive integers. Because `L13533(c)` (and its effective form in
  `L13678`) holds on every block of $2^{h'}$ consecutive integers, each block
  contains at most $2^{\nu h'}$ qualifying values, whence

  $$
  \#\{m \in [2^{h - 1}, 2^h) : m \text{ qualifies}\} \;\le\; 2^{h - 1 - h'} \cdot 2^{\nu h'} = 2^{h - 1 - \eta_\nu h'} \;\le\; 2^{h - 1 - \lambda_\kappa H}.
  $$

### 1.4 Starts behind $m$ via `L13528(a)` and summation over $h$ and $H$

Write $n = 2^a n'$ with $n'$ odd ($0 \le a \le H - 1$), so $n'$ has $H - a$
bits. Every odd iterate of $n'$ before $m$ is $\ge m$, and $m$ is its $p$-th
odd iterate ($0$-indexed) with
$0 \le p \le \lfloor s/2 \rfloor + 1 \le P_{\max} := \lfloor 3.63 H + 1 \rfloor$
(since $s \le 10.46 \log n < 7.2504 H$). For every $H \ge 5$,
$m \ge (H - 1)^{c_A^{\mathrm{new}}} > (H - 1)^{25.5} > P_{\max}$, so
`L13528(a)` applies with $M = m \ge 2^{h - 1}$, giving at most
$2 + 2^{H - a - 1} p/m \le 2 + 2^{H - a - h} p$ odd starts $n'$ per triple
$(a, p, m)$. Summing over $0 \le a \le H - 1$ and $0 \le p \le P_{\max}$
with $1 \le 2^{H - h}$ gives

$$
\sum_{a = 0}^{H - 1}\sum_{p = 0}^{P_{\max}} \bigl(2 + 2^{H - a - h} p\bigr) \;\le\; \bigl(2 H(P_{\max} + 1) + P_{\max}(P_{\max} + 1)\bigr)\, 2^{H - h} \;\le\; 24 H^2\, 2^{H - h} \qquad (\forall H \ge 5).
$$

Summing over $h \in [h_{\min}(H), H]$:

- *Regime I:*
  $\sum_{h = h_{\min}(H)}^{H} 24 H^2 2^{H - h} \cdot 2^{h - \eta_\nu h} \le \frac{24}{1 - 2^{-\eta_\nu}} H^2 2^{H - \eta_\nu h_{\min}(H)} < \frac{24}{1 - 2^{-\eta_\nu}} H^2 (H - 1)^{-(A + 2)} 2^H \le \frac{24 \cdot 2^{A + 2}}{1 - 2^{-\eta_\nu}} H^{-A} 2^H$,
  using $\eta_\nu c_A^{\mathrm{new}} = A + 2$ and $H/(H - 1) \le 2$.
- *Regime II:* At most $H$ values of $h \le H$ contribute at most
  $12 H^3 2^{H - \lambda_\kappa H} \le 12 \bigl(\frac{A + 3}{e \lambda_\kappa \ln 2}\bigr)^{A + 3} H^{-A} 2^H$,
  using $\max_{u > 0} u^{A + 3} 2^{-\lambda_\kappa u} = (\frac{A + 3}{e \lambda_\kappa \ln 2})^{A + 3}$.

Thus shell $H$ contributes at most $K_1(A, \kappa) H^{-A} 2^H$ starts.
Splitting $\sum_{H = H_0}^{H_{\max}} H^{-A} 2^H$ at $H_{\max}/2$: the lower
half is at most $2^{H_{\max}/2 + 1} \le 4\sqrt{X} \le 4(2A/e)^A X (\log X)^{-A}$,
and the upper half has $H^{-A} \le 2^A H_{\max}^{-A} \le (2\ln 2)^A (\log X)^{-A}$
times $\sum_{H \le H_{\max}} 2^H < 4 X$. Combining with Section 1.1 yields
Clause (a).

## 2. Proof of Clause (b) (Stieltjes tail and $N^{13/12}$ threshold for `L13632`)

Let $A(u) := \#\{t \ge 0 : x_t \le u\}$. By `L13678` (effective `L13632(a)`),
$A(u) \le C_{\mathrm{eff}} u^\beta$ for all $u \ge 1$ and $A(u) = 0$ on
$(0, 1)$. For every $x_t > V \ge 1$,
$x_t^{-s} = s \int_{x_t}^{\infty} u^{-s - 1}\,du = s \int_V^\infty \mathbf{1}_{V < x_t \le u}\, u^{-s - 1}\,du$.
Summing over $t$ by Tonelli's theorem gives

$$
\sum_{t \ge 0,\; x_t > V} x_t^{-s} = s \int_V^\infty \bigl(A(u) - A(V)\bigr) u^{-s - 1}\,du \;\le\; s \int_V^\infty C_{\mathrm{eff}}\, u^{\beta - s - 1}\,du = \frac{s}{s - \beta}\, C_{\mathrm{eff}}\, V^{-(s - \beta)}.
$$

Taking $V \to 1^-$ (since $x_t \ge 1$) yields
$\sum_{t \ge 0} x_t^{-s} \le \frac{s}{s - \beta} C_{\mathrm{eff}}$. At $s = 1$,
the factor $\frac{10000}{781} = 12.804097\dots$ improves on dyadic summation
$\frac{2^\beta}{1 - 2^{-\eta}} = 35.9538\dots$ by a ratio of $2.8079\dots > 2.80$.

For the running maximum $M := \max_{s \le t \le s + N} x_t$, `L13678` gives
$N + 1 \le C_{\mathrm{eff}} M^{9219/10000}$, so
$M \ge ((N + 1)/C_{\mathrm{eff}})^{10000/9219}$. Since
$\frac{10000}{9219} - \frac{13}{12} = \frac{17}{12292} > 0$, we have
$M \ge N^{13/12}$ whenever
$N^{17/12292} \ge C_{\mathrm{eff}}^{10000/9219}$, i.e.,
$N \ge \lceil C_{\mathrm{eff}}^{40000/51} \rceil = N_{13/12}$ (where
$40000/51 = 784.3137...$).

## 3. Proof of Clause (c) (explicit `L12950` constants and `L13495` H1-modulus)

### 3.1 Clauses (c1)–(c2): explicit `L12950` constants

In `L12950`, $\alpha = 17/27$, $\rho = \frac{17}{27}\log_2 3 = 0.9979393\dots < 1$,
$\theta = 20/21$, and $N(k) \le N(\lfloor \rho k \rfloor + 2) + 2^{\theta k} + k$.
For every $k \ge k_0 := \lceil (2 + 21/20)/(1 - \rho) \rceil = 1481$, we have
$\lfloor \rho k \rfloor + 2 < k$,
$2^{\theta(\lfloor \rho k \rfloor + 2 - k)} \le 2^{\theta(2 - (1 - \rho) k)} \le 1/2$,
and $k \le 2^{\theta k}$. Strong induction with $C_0 := 2^{1481}$ gives
$N(k) \le C_0 2^{\theta k}$ for all $k \ge 0$, hence
$A(V) \le C_{20/21} V^{20/21}$ with $C_{20/21} = 2^{1481 + 20/21}$ for all
$V \ge 1$. Applying Section 2's Tonelli bound with $\theta = 20/21$ at $s = 1$
gives $\sum 1/x_j \le 21 C_{20/21}$, so the `L6000` carry product satisfies

$$
B_m = m \prod_{j \ge 0,\; x_j \text{ odd}} \left(1 + \frac{1}{3 x_j}\right) \;\le\; m \exp\!\left(\frac{1}{3}\sum_{j \ge 0} \frac{1}{x_j}\right) \;\le\; m \exp\!\bigl(7\, C_{20/21}\bigr),
$$

and `L12950` yields
$c_{m, 20/21}^{\mathrm{uncond}} = \log(\frac{27}{8} m C_{20/21}^{21/20}) + 7 C_{20/21}$.
Replacing $(\theta, C_{20/21})$ by $(\beta, C_{\mathrm{eff}})$ from Clause (b)
gives $\frac{1}{3}\sum 1/x_j \le \frac{10000}{2343} C_{\mathrm{eff}}$, proving
Clause (c2) with slope $\frac{1}{\beta} - 1 = \frac{781}{9219} > \frac{1}{12}$.

### 3.2 Clause (c3): explicit `L13495` H1-modulus parameterization

Let $p = 1/\log_2 3$, $q = (p - 2/5)/(3/5)$, $l_1 = -\log_2 q$,
$l_0 = -\log_2(1 - q)$, $s^* = \frac{3}{5} H_2(q) = 0.5768506779\dots$, and
$K_{\mathrm{H1}} = p(l_1 - l_0) + \frac{3}{5} l_1$. For every real $\varepsilon > 0$,
$r = \lceil 2/\varepsilon \rceil$, and $X \ge X_0(\varepsilon, c_r) = 2^{L_X(\varepsilon, c_r)}$,
suppose $R_n(X) \ge X^{s^* + \varepsilon}$. Since $L < \log_2 X + 2 + r$ and
$L_X(\varepsilon, c_r) \ge \max(200, \frac{4(A_\varepsilon + 1)}{\varepsilon}, \frac{4}{s^*}\log_2\max(2, 32(K_{\mathrm{H1}} + l_1 c_r + r + 2)))$:

1. $X^{s^* + \varepsilon} \ge X^{s^*} \ge 2(\log_2 X + 2 + r)$, so
   $M = R_n(X) - L + 1 > R_n(X)/2$;
2. $2(\log_2 X + 2 + r)(K_{\mathrm{H1}} \log_2(3X) + l_1 c_r) X^{-(s^* + \varepsilon)} < 1$;
3. $(\varepsilon/2) \log_2 X \ge 2(A_\varepsilon + 1) > A_\varepsilon + 1$.

These three inequalities contradict Proposition 6 of `L13495`, proving
$R_n(X) < X^{s^* + \varepsilon}$ for all $X \ge X_0(\varepsilon, c_r)$, and
hence the dual escape-time clause at
$L_0(\varepsilon, c_r) = \lfloor X_0(\varepsilon, c_r)^{s^* + \varepsilon} \rfloor$.

## 4. Proof of Clause (d) (15-card effective-upgrade sweep audit)

1. **Upgraded conditionally by `L13653`:** `L13524(d)` (Clause (a)), `L13632`
   (Clause (b)), and `L12950` (Clause (c2)); in addition, `L13697`
   conditionally removes the `(V2)` and denominator-cap hypotheses of
   `L13580`–`L13582`.
2. **Upgraded unconditionally:** `L12950` (Clause (c1)) and `L13495`
   modulus-parameterized thresholds (Clause (c3)).
3. **Already 100% effective unconditionally:** `L13580` (elementary),
   `L13581` (via effective `L328`), `L13582` (via effective `L13555`),
   `L13567` (elementary, explicit $2^{N/4}$), `L13553` (elementary, explicit
   $1/(3(2^\gamma - 1))$), `L13555` (elementary, explicit $N \ge 2^{1000}$;
   `L13653` growing-$r$ caps at $\frac{\log t \log\log t}{\log\log\log t} \ll (\log_2 t)^2$),
   `L13564` (complemented per-gap by `L13697`, not improved overall), and
   `L13522` (unconditional analytic predecessor count $t^{-25/11}/D$).
4. **Sharp walls:**
   - `L13524(c)` is blocked at $d = 3/\log(4/3) = 10.4281\dots$ because
     $3x - 1$ admits finite positive cycles ($\{5, 7, 10\}$ of length $3$ and
     the $11$-cycle from $17$), obstructing any universal fixed-horizon
     $m$-descent step that does not distinguish the $+1$ and $-1$ signs;
   - `L13495` cannot lose its $c_r$ dependence while `H1` (`L527`) remains open;
   - `L13506` ($M_k \le A^{k+1}$), `L13516` (digit hypothesis `(T)`), and
     `L13535` (the five equivalences of `(LF)`) all require $O(r)$
     linear-in-dimension $S$-unit bounds, whereas `L13653` scales as
     $2^{(16 r)^{3r}}$ in dimension $r$. $\square$
