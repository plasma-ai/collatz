---
name: theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_proof
desc: |
  Proof of L13619: greedy Lambda-spacing, shifted past/future integer
  linear forms, elementary pigeonhole and Hoeffding-sharpened kernel
  existence, nonvanishing two-sided divisibility by 2^(a r + phi_r) 3^(d r),
  universal d^2 and doubling-schedule deductions, exact d = 12 audit, and
  theta-Holder scaling.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_proof

[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|..]]

***

## Setup and exact telescoping growth bound

Let $T(x) = x/2$ for even $x$ and $T(x) = (3x + 1)/2$ for odd $x$ on
$\mathbb{Z}_{\ge 1}$, and put $\alpha := \log_2 3$. Fix depth $d \ge 6$,
$a := \lfloor \alpha d \rfloor - 2 \ge 7$, $p := 2^a$, $R := 3^d$,
$u := R - 2^d > 0$, and $v := u / R \in (0, 1)$. Suppose positive
integers $X_0, \dots, X_k$ ($k \ge 1$) satisfy

$$p 2^{b_i} X_{i+1} = R X_i + u \qquad (0 \le i < k) \tag{1}$$

along $b = b_0 \dots b_{k-1} \in \{0, 1\}^k$. Put
$\lambda_i := \alpha d - a - b_i = 2 + \{\alpha d\} - b_i$ and
$\Lambda := \sum_{i=0}^{k-1} \lambda_i$. Since $\alpha d \notin \mathbb{Z}$,
$1 < \lambda_i < 3$ strictly for all $i$, and (1) reads
$X_{i+1} = 2^{\lambda_i}(X_i + v) > 2^{\lambda_i} X_i$. Dividing by
$2^{\lambda_0 + \dots + \lambda_i}$ gives
$X_{i+1}/2^{\lambda_0 + \dots + \lambda_i} = X_i/2^{\lambda_0 + \dots + \lambda_{i-1}} + v 2^{-(\lambda_0 + \dots + \lambda_{i-1})}$
(with empty sum $0$ at $i = 0$); telescoping over $0 \le i < k$ and
using $v < 1$ and $\lambda_i > 1$ yields

$$2^\Lambda X_0 < X_k < 2^\Lambda \!\left(X_0 + \sum_{m=0}^\infty 2^{-m}\right) = 2^\Lambda(X_0 + 2). \tag{2}$$

For integers $1 \le r \le k/2$ and $r \le t \le k - r$, define
$P_{t, j} := \sum_{i=t-j}^{t-1} b_i$ ($1 \le j \le r$) and
$F_{t, j} := \sum_{i=t}^{t+j-1} b_i$ ($0 \le j \le r$, $F_{t, 0} := 0$).

---

## Proof of (a): discrepancy-adaptive two-sided divisibility engine

### Step 1: greedy $\Lambda$-spacing

Given any nonempty $T \subset \{r, \dots, k - r\}$ and integer $s \ge 1$,
define $t_1 := \min T$ and recursively
$t_{\nu+1} := \min\{t \in T : \sum_{i=t_\nu}^{t-1} \lambda_i \ge s\}$
while such $t$ exists, producing $T_{\mathrm{sp}} = \{t_1 < \dots < t_n\}$.
For each $\nu \in \{1, \dots, n\}$, let $t_\nu^{\max}$ be the largest
element of $T$ in $[t_\nu, t_{\nu+1})$ (with $t_{n+1} := \infty$). By
construction $\sum_{i=t_\nu}^{t_\nu^{\max}-1} \lambda_i < s$; because
every $i \in T \cap [t_\nu, t_{\nu+1})$ lies in $[t_\nu, t_\nu^{\max}]$
and $0 < \lambda_i < 3$,

$$\sum_{i \in T \cap [t_\nu, t_{\nu+1})} \lambda_i \le \left(\sum_{i=t_\nu}^{t_\nu^{\max}-1} \lambda_i\right) + \lambda_{t_\nu^{\max}} < s + 3.$$

Summing over $\nu = 1, \dots, n$ gives $\sum_{t \in T} \lambda_t < n(s + 3)$.

### Step 2: two-sided expansions and normalized integer forms

Iterating $X_i = (R/p) 2^{-b_{i-1}} X_{i-1} + (u/p) 2^{-b_{i-1}}$
backwards $r$ steps and $X_i = (p 2^{b_i}/R) X_{i+1} - v$ forwards $r$
steps yields, for every $t \in T_{\mathrm{sp}}$,

$$X_t = \frac{R^r X_{t-r}}{p^r 2^{P_{t, r}}} + u \sum_{j=1}^r \frac{R^{j-1}}{p^j 2^{P_{t, j}}}, \qquad X_t = \frac{p^r 2^{F_{t, r}} X_{t+r}}{R^r} - v \sum_{j=0}^{r-1} \frac{p^j 2^{F_{t, j}}}{R^j}. \tag{3}$$

Define $2r$ integer linear forms on
$w' = (w'_1, \dots, w'_n) \in \{0, 1, \dots, 2^s - 1\}^n$ by

$$L_j^-(w') := \sum_{\nu=1}^n w'_\nu \, 2^{\pi_j + \delta_j^- - P_{t_\nu, j}} \;\; (1 \le j \le r), \qquad L_j^+(w') := \sum_{\nu=1}^n w'_\nu \, 2^{F_{t_\nu, j} - \phi_j} \;\; (0 \le j < r).$$

By hypothesis, every coefficient $c_{\ell, \nu}$ of the $\ell$-th form
($\ell \in \{1, \dots, 2r\}$) is an integer in $[1, 2^{\delta_\ell}]$,
where $\sum_{\ell=1}^{2r} \delta_\ell = \Sigma_\delta$.

### Step 3: existence of a nonzero small kernel vector $w$

- *Under condition (i):* Each form $L_\ell(w')$ takes integer values in
  $[0,\, n(2^s - 1) 2^{\delta_\ell}]$, hence at most
  $n(2^s - 1) 2^{\delta_\ell} + 1 \le n \cdot 2^{s + \delta_\ell}$
  distinct values (since $n \ge 1$ and $2^{\delta_\ell} \ge 1$). Across
  all $2r$ forms, the number of possible $2r$-tuples is at most
  $\prod_{\ell=1}^{2r} (n \cdot 2^{s + \delta_\ell}) = n^{2r} 2^{2 r s + \Sigma_\delta} < 2^{n s}$
  by (i). By the pigeonhole principle, two distinct vectors
  $w', w'' \in \{0, \dots, 2^s - 1\}^n$ share all $2r$ values.
- *Under condition (ii) (Hoeffding-sharpened):* Draw
  $w' = (w'_1, \dots, w'_n)$ uniformly at random in
  $\{0, \dots, 2^s - 1\}^n$. For each $\ell \in \{1, \dots, 2r\}$, the
  summands $Y_\nu := c_{\ell, \nu} w'_\nu$ are independent and obey
  $0 \le Y_\nu \le (2^s - 1) c_{\ell, \nu} < 2^{s + \delta_\ell}$. By
  Hoeffding's inequality ($\mathbb{P}(|\sum (Y_\nu - \mathbb{E} Y_\nu)| > \tau) \le 2 \exp(-2\tau^2 / \sum (b_\nu - a_\nu)^2)$),
  setting $\tau_\ell := \sqrt{\frac{1}{2} n \ln(8r)}\, 2^{s + \delta_\ell}$
  gives

  $$\mathbb{P}\!\left(\big|L_\ell(w') - \mathbb{E}[L_\ell]\big| > \tau_\ell\right) \le 2 \exp\!\left(-\frac{2 \tau_\ell^2}{n \cdot 2^{2(s + \delta_\ell)}}\right) = 2 e^{-\ln(8r)} = \frac{1}{4 r}.$$

  Summing over all $2r$ forms shows that at least
  $\frac{1}{2} \cdot 2^{n s} = 2^{n s - 1}$ vectors $w'$ lie
  simultaneously in
  $\prod_{\ell=1}^{2r} [\mathbb{E}[L_\ell] - \tau_\ell,\, \mathbb{E}[L_\ell] + \tau_\ell]$.
  Each interval contains at most $\lfloor 2\tau_\ell \rfloor + 1 \le 2\tau_\ell + 1$
  integers. For all $n, r, s \ge 1$ and $\delta_\ell \ge 0$,
  $(2 - \sqrt{2})\sqrt{n \ln(8r)}\, 2^{s + \delta_\ell} \ge (2 - \sqrt{2})\sqrt{\ln 8} \cdot 2 = 1.6894395\dots > 1$
  (certified in [the evidence script](evidence/main.py)), so
  $2\tau_\ell + 1 < 2\sqrt{n \ln(8r)}\, 2^{s + \delta_\ell}$. Taking the
  product over $\ell = 1, \dots, 2r$, the box contains strictly fewer
  than

  $$\big(4 n \ln(8r)\big)^r 2^{2 r s + \Sigma_\delta} = 2^{\Sigma_\delta + 2 r s + r \log_2 n + r \log_2(4 \ln(8r))}$$

  integer $2r$-tuples. By condition (ii) this is strictly less than
  $2^{n s - 1}$, so two distinct vectors $w', w'' \in \{0, \dots, 2^s - 1\}^n$
  again share all $2r$ values.

In either case, $w := w' - w'' \in \mathbb{Z}^n \setminus \{0\}$ obeys
$|w_\nu| \le 2^s - 1$ for all $\nu$, and
$\sum_{\nu=1}^n w_\nu 2^{-P_{t_\nu, j}} = 0$ ($1 \le j \le r$) together
with $\sum_{\nu=1}^n w_\nu 2^{F_{t_\nu, j}} = 0$ ($0 \le j < r$).

### Step 4: nonvanishing, size bound, and two-sided divisibility

Set $Z := \sum_{\nu=1}^n w_\nu X_{t_\nu} \in \mathbb{Z}$, and let
$\nu^*$ be the largest index with $w_{\nu^*} \ne 0$. Because
$X_{t_\nu} < 2^{-s} X_{t_{\nu+1}}$ strictly (since $v > 0$),

$$\left|\sum_{\nu < \nu^*} w_\nu X_{t_\nu}\right| < (2^s - 1) \sum_{m=1}^\infty 2^{-m s} X_{t_{\nu^*}} = X_{t_{\nu^*}} \le |w_{\nu^*}| X_{t_{\nu^*}},$$

so $Z \ne 0$ and
$|Z| < ((2^s - 1) + 1) X_{t_{\nu^*}} = 2^s X_{t_{\nu^*}} \le 2^s X_k < 2^{s + \Lambda}(X_0 + 2)$
by (2). Summing the two expansions (3) against $w_\nu$ cancels every
toll term in both expansions:

$$p^r 2^{P_{\max}} Z = R^r \sum_{\nu=1}^n w_\nu 2^{P_{\max} - P_{t_\nu, r}} X_{t_\nu - r}, \qquad R^r Z = p^r 2^{\phi_r} \sum_{\nu=1}^n w_\nu 2^{F_{t_\nu, r} - \phi_r} X_{t_\nu + r},$$

where $P_{\max} := \max_\nu P_{t_\nu, r}$ and
$\phi_r = \min_\nu F_{t_\nu, r}$. Since $\gcd(2, 3) = 1$, $R^r = 3^{d r}$
divides $Z$ from the first equation and $p^r 2^{\phi_r} = 2^{a r + \phi_r}$
divides $Z$ from the second, hence $2^{a r + \phi_r} 3^{d r} \mid Z$. As
$Z \in \mathbb{Z} \setminus \{0\}$,
$2^{a r + \phi_r} 3^{d r} \le |Z| < 2^{s + \Lambda}(X_0 + 2)$; taking
base-2 logarithms yields
$\log_2(X_0 + 2) + \Lambda > (a + \alpha d) r + \phi_r - s$, establishing
clause (a).

---

## Proof of (b): universal $d^2$ bound, doubling schedule, and $d = 12$ audit

### Universal plateau bound and clearance range

Take $T = \{r, \dots, k - r\}$, $\pi_j = \phi_j = 0$, and
$\delta_j^- = \delta_j^+ = j$, so $\Sigma_\delta = r^2$ and
$\sum_{t \in T} \lambda_t \ge \Lambda - 6r$ (as $\lambda_i < 3$). Choose
$s = \lceil k^{1/4} \rceil$ and
$r = \lfloor (1 - k^{-1/8}) \sqrt{\Lambda} \rfloor$. For all
sufficiently large $k$ (independent of $d$ and $b$), greedy
$\Lambda$-spacing gives $n \le k + 1$ and
$n s > \frac{s}{s + 3}(\Lambda - 6r) \ge \Lambda - O(k^{3/4})$, while
$r^2 + 2 r (s + \log_2 n) \le \Lambda - k^{7/8} + O(k^{3/4})$, so
condition (i) of clause (a) holds. Since
$\log_2(X_0 + 2) - \log_2(X_0 + 1) \le 1$, clause (a) gives

$$\log_2(X_0 + 1) + \Lambda \ge (1 - c k^{-1/8})(a + \alpha d)\sqrt{\Lambda}$$

for an absolute constant $c > 0$ (absorbing finitely many small $k$ by
choosing $c$ sufficiently large so the right-hand side is $\le 0$).

If in addition $\mathrm{depth}(X_k) = d$, then every hop has clearance
$Q_i = 5 d - 2(a + b_i) = (5 - 2\alpha) d + O(1)$, so
$\log_2(1 + q) = \log_2 d + O(1)$. Using $\Lambda \in (k, 3k)$ and
$a + \alpha d = 2\alpha d - O(1)$,

$$\frac{1.01 \log_2(X_0 + 1)}{k} \ge \frac{2.02 \alpha - o(1)}{\sqrt{k}}\, d - 3.03$$

as $d, k \to \infty$. Whenever $k \le A (d / \log_2 d)^2$ with fixed
$A < (2.02 \alpha)^2 = 10.25039784\dots$, the right-hand side is at
least $(2.02 \alpha / \sqrt{A} - o(1)) \log_2 d$, strictly exceeding
$\log_2(1 + q) = \log_2 d + O(1)$ for all $d \ge d_0(A)$ (while bounded
$k$ is covered immediately by $\log_2(X_0 + 1) \ge d$).

### Doubling-schedule threshold

Let $d_n = 64 \cdot 2^n$ ($n \ge 0$), let $H_n := \log_2(X_0^{(n)} + 1) \ge d_n$
be the entry height at level $n$, and let $\Lambda_n$ be the sum of
$\lambda_i$ over the $L_n$ hops of level $n$. In $Y = X + 1$, each hop
with $g_i = a_n - d_n + b_i$ even steps obeys
$Y_{i+1} = 2^{\lambda_i} Y_i + 1 - 2^{-g_i}$; dividing by
$2^{\lambda_0 + \dots + \lambda_i}$ and telescoping over $0 \le i < L_n$
gives $0 < 2^{-\Lambda_n} Y_{L_n} - Y_0 < \sum_{m=1}^\infty 2^{-m} = 1 < Y_0$,
hence

$$0 < H_{n+1} - H_n - \Lambda_n < 1. \tag{4}$$

Put $E := \limsup_{n \to \infty} \Lambda_n / d_n^2$.

- If $E = \infty$, then $\limsup L_n / d_n^2 \ge E/3 = \infty$.
- If $E < \infty$, summing (4) over $j < n$ and using
  $\sum_{j=0}^{n-1} d_j^2 / d_n^2 < 1/3$ gives
  $\limsup H_n / d_n^2 \le E/3$.
  - If $0 < E < \infty$, then along a subsequence with
    $\Lambda_n / d_n^2 \to E$ we have $L_n \to \infty$, so the universal
    bound yields $E/3 + E \ge 2\alpha\sqrt{E}$, i.e.
    $E \ge 9\alpha^2 / 4$, hence $\limsup L_n / d_n^2 \ge E/3 \ge 3\alpha^2 / 4 = 1.88407959\dots$
    since $\Lambda_n < 3 L_n$.
  - If $E = 0$, then $H_n / d_n^2 \to 0$ and $\Lambda_n / d_n^2 \to 0$.
    When $L_n$ exceeds a fixed threshold, the universal bound gives
    $H_n \ge d_n \sqrt{\Lambda_n} - \Lambda_n \ge \frac{1}{2} d_n \sqrt{\Lambda_n}$
    for large $n$; when $L_n$ is bounded, $\Lambda_n = O(1)$ and
    $H_n \ge d_n$. In both cases $\Lambda_n \le C_1 (H_n / d_n)^2$, so
    (4) implies $H_{n+1}/H_n \le 1 + C_1 H_n / d_n^2 + 1/H_n \le 3/2$
    for all large $n$, contradicting $H_n \ge d_n = 64 \cdot 2^n$.

### Exact $d = 12$ witness audit

At $d = 12$ ($a = 17$, $b = \texttt{01101001100101101001}$, $N = 350$),
[the evidence script](evidence/main.py) computes the unique odd least
bank $m_0$ modulo $2^{351}$ (bit length $350$), verifies all $20$ hops
and all $350$ shortcut steps, verifies that $w = (1, -1, -1, 1)$ on
$T = (2, 4, 5, 6)$ annihilates all four shifted rows ($j = 1, 2$ past;
$j = 0, 1$ future), checks $Z = X_2 - X_4 - X_5 + X_6 > 0$ ($370$ bits,
$v_2(Z) = 34 = 2a$, $v_3(Z) = 24 = 2d$) alongside the one-sided
differences $X_5 - X_2$ ($v_2 = 17$, $v_3 = 24$) and $X_4 - X_2$
($v_2 = 52$, $v_3 = 0$), and simulates the orbit forward until the exact
score upper envelope $3\lceil \log_2(x_t + 1) \rceil - 2t$ drops
strictly below $-664 = B_{350}$ (at $t = 796$, using $5 - 3\alpha > 0$),
certifying that all $21$ anchors are present-dominated on the entire
future.

---

## Proof of (c): $\theta$-Holder discrepancy scaling

Suppose $b \in \{0, 1\}^k$ admits $\rho \in [0, 1]$ and
$T \subset \{r, \dots, k - r\}$ of size $|T| \ge \delta(k - 2r + 1)$
with $|P_{t, j} - \rho j| \le C j^\theta$ ($1 \le j \le r$) and
$|F_{t, j} - \rho j| \le C j^\theta$ ($0 \le j < r$) for all $t \in T$.
Then $\delta_j^-, \delta_j^+ \le 2 C j^\theta$, so

$$\Sigma_\delta \le 4 C \sum_{j=1}^r j^\theta \le \frac{4 C}{1 + \theta} r^{1 + \theta} + 4 C r^\theta.$$

Since $\lambda_t > 1$ for every $t \in T$, greedy $\Lambda$-spacing
yields $n s > \frac{s}{s + 3} \delta (k - 2r + 1)$.

- **Case $\theta \in (0, 1)$:** Set
  $s := \lceil k^{\theta / (2(1 + \theta))} \rceil$ and
  $r := \lfloor (\frac{1 + \theta}{8 C} \delta k)^{1/(1 + \theta)} \rfloor$.
  Then $r = o(k)$, $r s \asymp k / s \asymp k^{1 - \theta/(2(1 + \theta))} = o(k)$,
  $2 r \log_2 n = o(k)$, and
  $\Sigma_\delta \le \frac{1}{2} \delta k + O(r^\theta)$, while
  $n s \ge (\delta - o(1)) k$. Thus condition (i) of clause (a) holds
  for all $k \ge k_0(\delta, C, \theta)$, giving

  $$\log_2(X_0 + 1) + \Lambda \ge c_1(\delta, C, \theta)\, d \cdot k^{1/(1 + \theta)} - O(k^{1/(1 + \theta)}).$$

  Since $\Lambda < 3k$, choosing $k \asymp d^{(1 + \theta)/\theta}$
  (with a small constant matching $c_1$) yields an entry-height floor of
  order $\Omega(d^{(1 + \theta)/\theta})$ bits.

- **Case $\theta = 0$:** Here $\Sigma_\delta \le 4 C r$. Setting
  $s := \lceil \log_2 k \rceil$ ($k \ge 4$) in condition (i) of clause
  (a) allows $r \asymp \min(\lfloor k/2 \rfloor,\, \delta k / (4 C + 4 \log_2 k + O(1)))$,
  yielding linear-in-$k$ lower growth of $\log_2(X_0 + 1) + \Lambda$
  whenever $\log_2 k = o(d)$. $\blacksquare$
