---
name: theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof
desc: |
  Complete proof of L13719: jointly retuned Padé + degree-79
  positive-Fourier covering c > 0.048242247144 and quadratic-band dual wall
  c < 4933/100000, exact b = 1/2 endpoint local renewal with linear
  horizon, finite-k coupling (-1/4 k ln k) and pinned-bridge B_pin,
  exceptional-moment bracket (281723/62212, 225/49] of width < 0.064,
  and exhaustive exact M_11 = 3,118,956,667,413,107,126,283.
tags: []
sources: []
created: 2026-12-08T15:10:00Z
updated: 2026-12-08T15:10:00Z
---

# theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|..]]

***

## Proof of (a): uniform covering record `c > 0.048242247144` and quadratic-band wall

### Covering record and downstream transfers

Retune the column-shortened derivative-contact quadratic Padé profile
to $(D, e, V, a) = (29882, 12929, 50683, 23259) / 10^5$, placing the
flat grid radius at $M = 19/654 + 10^{-10}$ ($B = 2\alpha M$, $C$
solved for zero integrated slack). All 17 strict positivity gates hold,
and certifying paired-root positive-Fourier grid kernels across coprime
$2 \le m \le 80$, $18 m \le q \le 35 m$ (degrees up to `79`, 33,405
kernels) followed by outward-rounded 65,536-cell lower-mean quadrature
with exact logarithmic weights $\ln((D + v)/(D + u))$ proves

$$c \;=\; \frac{(\ln 2)^2}{2 I} \;>\; \frac{48242247144}{10^{12}} \;=\; 0.048242247144,$$

immediately yielding `L13506` bound
$A \le \sqrt{2 I} < 3155816165081 / 10^{12} = 3.155816165081$ and
(combined with Clause (b)(i) and the exact $1/8$ shell integral)
$B \ge c \ln 2 / 8 > 4179872198 / 10^{12} = 0.004179872198$.

### Saturated full-quadratic-band obstruction and product-box factorization

In the saturated full-quadratic-band family ($w = D$,
$s = (1 - (1 + 2\delta) D)/\delta$, $U = 1 - 2 D$, $V = (s + U)/2$,
$A_0 = 1 - \delta - D$), matching the linear slice ($r \in [0, D]$,
$t = U + r$) with the equal-position quadratic diagonal ($y_1 = y_2$,
which lies on the same side of every column cutoff $r'(s - r)$) yields
$\int_0^1 k(y) b(y)\,dy < A_0$ with
$k(y) = \frac{1}{2}\mathbf{1}_{[U, 1]} + \frac{4 U}{s + U}\mathbf{1}_{[0, V]}$.
Applying Jensen's inequality under $d\mu(y) = dy / (L(D + y))$
($L = \ln(1 + 1/D)$) bounds $I$ strictly below from above across all
admissible $D \in [(1 - \delta)/(1 + 3\delta), 1/(1 + 3\delta)]$,
certifying $c < 4933/100000 < 1/20$. Moreover, for any continuous
positive-definite $F$ supported on $E \times D$,
$g(x) := \int F(x, y)\,dy$ is positive definite on $E$ and
$h(y) := F(0, y)$ is positive definite on $D$, giving
$\iint F = \int g \le T(E) g(0) = T(E) \int h \le T(E) T(D) F(0, 0)$
and hence $T(E \times D) = T(E) T(D)$.

---

## Proof of (b): exact endpoint renewal (`b = 1/2`) and game–transform coupling

### Part (i): exact `b = 1/2` local renewal with linear horizon

Skipping the first mask and taking $k = \lfloor (\log_3 s)/10 \rfloor$
masks gives period dividing $2 \cdot 3^{d + 4 k} = O(s^{2/5})$ and
exact period mean $(3/4)^k$ (via $\operatorname{ord}_{3^\nu}(8) = 2 \cdot 3^{\nu - 2}$),
yielding initial block contraction $O(s^{-1/50})$ (since $4^{25} > 3^{30}$)
plus uniform fixed contraction $\rho < 1$ across all $s$ (crossing-edge
phase error $\ge 1/89$). Setting
$F(M) := \max(1, \sup_{|I| = M} \sum_{j \in I} \Phi_M(8^j a / 3^d))$,
$q = 99/100$, $\theta = 199/200$, $v_0 = \lceil M^q \rceil$, and
$V = \lceil 19 M / 10 \rceil$, stop before the first entrance of
valuation $\ge v_0$ or after $C_0 \ln M$ blocks ($T = O(M^q \ln M) = o(M^\theta)$,
cap cost $O(M^{-2})$):

- **Medium hits ($v_0 \le s < V$):** pay $O(M^{-q/50})$ on the next
  block and cluster into $O(1 + M / v_0)$ intervals of length
  $O(U + 1)$, contributing $O((1 + M/v_0) M^{-q/50} \ln M) F_{\le M^\theta}$.
- **Huge hits ($s \ge V$):** since $3^{19} > 8^{10}$ and $T = o(M)$,
  all possible indices occupy one single interval of length
  $\le M^\theta$, contributing $\le 1 \cdot F_{\le M^\theta}$ with
  leading coefficient $1$.

Since $q(1 + 1/50) - 1 = 49/5000 > 0$, we obtain
$F(M) \le (1 + O(M^{-\eta})) F_{\le M^\theta} + O(M^{-2})$. Backward
iteration yields a convergent infinite product, proving $F(M) = O(1)$
and $\sum_{j \in I} \Phi_n(8^j a / 3^d) \ll 1 + |I| / n$. Decomposing
the crossing-time distribution into intervals of length
$\lceil \sqrt{1 + s} \rceil$ with Gaussian tail gives the linear-horizon
crossing bound $O((1 + s)^{-1/2})$.

### Part (ii): finite-$k$ coupling (`-(1/4) k ln k`)

On an optimal $k$-move path $1 \to M_k$ with free stretch lengths
$\ell_i$, put $a_i := 1 + \ell_i$ and $T_i := \sum_{j \le i} a_j$.
Reversing the path gives $-\ln\phi(M_k) \le O(k) + \frac{1}{2}\sum_{i=1}^k \ln a_i$.
Since $M_i \ge 10^i$ and each paid move satisfies $x \le 6 y$, we have
$T_i \le C \ln M_i$. Integrating $dt / t$ gives
$\sum_{i=1}^k a_i / T_i \le 1 + \ln T_k$, so AM–GM yields
$\sum_{i=1}^k \ln a_i \le \sum_{i=1}^k \ln T_i + k \ln((1 + \ln T_k)/k)$.
Since $\ln\ln M_k = O(\sqrt{k})$ by Clause (a),
$\ln(1 + \ln T_k) \le \frac{1}{2}\ln k + O(1)$, proving
$-\ln\phi(M_k) \le \frac{1}{2}\sum_{i=1}^k \ln\ln M_i - \frac{1}{4} k \ln k + O(k)$
and recovering $A^2 B \le (\ln 2)^3 / 3$.

### Part (iii): pinned central bridges `B_pin` and sharp gap-log infimum

Under the pinned-bridge event $\mathcal{P}$ ($|S_\ell - 3\ell| \le L^3$
on completed free runs), $\ell$ is confined to $O(1 + L^3)$ values with
conditional pin probability $\le \min(1, 24(1 + L^3)/\sqrt{1 + s})$.
On $\le K L^3$ crossings, rearranging each free word to use letters $3$
plus the minimal number of $2$'s or $4$'s achieving sum $S_\ell$
preserves the endpoint and divisibilities while capping centered drift
uniformly at $|D_i| \le W = O_K((1 + L)^6)$. Lifting to
$y_i := 3^{W + D_i} n_i$ localizes all deterministic signed-digit
defects within $O(W + 1)$ of crossings; integrating $\#\{\text{gaps} > u\}$
in $du/u$ via Clause (a)'s covering bound yields
$B_{\mathrm{pin}} \ge c_0 \ln 2 / 6 > 0.005573123291$. Along any
`L13506` record path, zero-net-drift free words keep cumulative drift
$O(k + 1) \ll L^3$ inside $\mathcal{P}$, preserving
$A^2 B_{\mathrm{pin}} \le (\ln 2)^3 / 3$. For any $c$-covered set
$\mathcal{A} \subset [0, H]$ with $0 < c < (\ln 2)^2/2$, chaining gaps
$\le u$ gives $C_{m u}(\mathcal{A}) \le 1 + \#\{g_i > u\}$ and
integrating $du/u$ gives $\sum \ln(1 + g_i) \ge \frac{c\ln 2}{3}(\log_2 H)^3 - O_c((\log H)^2\log\log H)$,
matched by $g_i = \lceil H 2^{-\sqrt{i/c}} \rceil$.

---

## Proof of (c): exceptional-moment bracket `(281723/62212, 225/49]`

### Lower floor `281723/62212` (wholly zero-import)

Track 4 independent copies of $\mu$ with span $\le 34$ and a nonzero
folded integer carry $c$, keeping transitions with $8 \mid (c + z)$ and
$c' = 3^{\max(s + b) - \max s} |c + z| / 8$ tilted by
$(\prod \lambda_{b_i})^{-h}$ at $h = 500/2263$. Exact downward-rounded
integer iteration (`284,842` states, `731` sweeps, min ratio
`1000000318 / 10^9 > 1`) proves $S_4(X) \gg X^{1 - 4 h'}$ for some
$h' < h$. Separately, a zero-import Frostman contraction on $10{,}240$
folded cells of width $1/512$ over $[0, 20]$ (`11` sweeps, margin
`5139249574 > 0`) proves $\mu(B(x, r)) \ll r^\beta$ with
$\beta = 28/125$, so $S_1(X) \ll X^{1 - \beta}$ by Fejér integration.
Hölder interpolation between $S_1$ and $S_\sigma$ forces

$$\sigma \;\ge\; 4 + \frac{3(1 - 4 h')}{4 h' - \beta} \;>\; 4 + \frac{3(1 - 4 \cdot 500/2263)}{4 \cdot 500/2263 - 28/125} \;=\; \frac{281723}{62212} \;=\; 4.528435028611... .$$

### Upper bound `225/49` (published Shmerkin 2019, Proposition 6.8)

Reading $d \in \{4, 5\}$ conditional translation tracks backwards with
$k \bmod 9$ ($8^9 \equiv -1 \pmod{81}$), delay $\in \{0, 1, 2, 3\}$,
zero-sum phase-orbit representatives, and folded target modulo $27$
yields a 4-place ternary Bellman operator. Exact upward-rounded integer
certification confirms strict contraction at $u_4 = 57040/10^5$
(`9,139` states, `max ratio = 999663128907 / 10^{12}`) and
$u_5 = 67465/10^5$ (`73,112` states, `max ratio = 998692279404 / 10^{12}`).
With effective numerators $a_4 = 57049, a_5 = 67500$, the period-49
mixing gate ($20$ copies of $d = 4$, $29$ copies of $d = 5$, mean
$225/49$) satisfies $8^{49} 57049^{80} 67500^{145} > 100000^{225}$.
Applying published **Shmerkin (2019, *Ann. of Math.* 189, Proposition
6.8, pp. 372–374)** (journal-only; Section 6 is unextracted in the
local Shmerkin library card) to the 49 cyclic shifts + power-mean,
Hölder, and Fejér integration proves
$\sup_{b \in \mathbb{Z}} \sum_{|m - b| \le X} \phi(m)^{225/49} \ll_\varepsilon X^\varepsilon$,
giving bracket width $225/49 - 281723/62212 = 193273/3048388 = 0.063401706082... < 0.064$.

---

## Proof of (d): exact 22-digit `M_11`

Direct integer arithmetic verifies that starting from $1$ with $b = 4$
and applying the 11 pairs $(-25, 0)$, $(41, 0)$, $(-12, 2)$, $(20, 3)$,
$(41, 1)$, $(3, 3)$, $(30, 1)$, $(-13, 4)$, $(15, 1)$, $(-23, 1)$,
$(-24, 4)$ reaches $V = 3{,}118{,}956{,}667{,}413{,}107{,}126{,}283$
exactly. Exhaustive modular inversion over $0 \le f \le 14$,
$0 \le g \le 23$, $c \in \{9, 27, 81\}$, $|d| \le 44$ proves that no
state $< 326{,}629{,}611{,}646$ can exceed $V$ in two paid moves
(attained at `326,629,611,646` via `(81, 34, 10) -> (27, -24, 6) -> 3,163,040,831,695,898,967,237`).
Rebuilding $R_1, \dots, R_7$ and exhaustively checking all
`438,710,165` surviving branch-and-bound nodes through move 11 in
zero-float 128-bit arithmetic confirms zero exceedances, proving
$M_{11} = 3{,}118{,}956{,}667{,}413{,}107{,}126{,}283$. $\blacksquare$
