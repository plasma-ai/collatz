---
name: theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_proof
desc: |
  Proof of L13620: reflection principle and Hoeffding bound for pointwise
  tube failure p_bad <= 8 exp(-9/2) < 1/10, 2r-spaced independence
  concentration giving >= (4/5)(k - 2r + 1) good indices, self-contained
  two-sided divisibility at r = floor(k^(2/3)/4), cubic entry/clearance/
  doubling deductions via Borel-Cantelli, and multiscale L-block adversary
  sharpness remark.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_proof

[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|..]]

***

## Setup

Fix depth $d \ge 6$, $a := \lfloor \alpha d \rfloor - 2$, $p := 2^a$,
$R := 3^d$, $u := R - 2^d > 0$, $v := u/R \in (0, 1)$, and
$\alpha := \log_2 3$. For positive integers $X_0, \dots, X_k$ obeying
$p 2^{b_i} X_{i+1} = R X_i + u$ along $b = b_0 \dots b_{k-1} \in \{0, 1\}^k$,
set $\lambda_i := \alpha d - a - b_i \in (1, 3)$ and
$\Lambda := \sum_{i=0}^{k-1} \lambda_i$. Telescoping
$X_{i+1} = 2^{\lambda_i}(X_i + v)$ over $0 \le i < k$ gives
$2^\Lambda X_0 < X_k < 2^\Lambda(X_0 + 2)$ as in
$X_{i+1}/2^{\lambda_0 + \dots + \lambda_i} - X_i/2^{\lambda_0 + \dots + \lambda_{i-1}} = v 2^{-(\lambda_0 + \dots + \lambda_{i-1})}$.
Put $r := \lfloor k^{2/3}/4 \rfloor$,
$\Delta := \lceil \frac{3}{2}\sqrt{r} \rceil$,
$s := \lceil k^{1/6} \rceil$, and
$m_0 := \lfloor (k - 2r + 1)/(2r) \rfloor$. For $t \in \{r, \dots, k - r\}$,
write $P_{t, j} := \sum_{i=t-j}^{t-1} b_i$ ($1 \le j \le r$) and
$F_{t, j} := \sum_{i=t}^{t+j-1} b_i$ ($0 \le j \le r$, $F_{t, 0} := 0$).

---

## Proof of (a): super-quadratic entry bound on all but exponentially few words

### Step 1: reflection principle and pointwise bad probability

Draw $b \in \{0, 1\}^k$ uniformly at random, and fix
$t \in I := \{r, \dots, k - r\}$. Consider the symmetric $\pm 1$ random
walk $S_j := \sum_{i=1}^j (2 b_{t-i} - 1) = 2(P_{t, j} - j/2)$ for
$1 \le j \le r$. For any real $m > 0$, let
$\tau := \min\{1 \le j \le r : S_j \ge m\}$. On the event $\{\tau \le r\}$,
reflecting the post-hitting increments $(2 b_{t-i} - 1)$ for
$\tau < i \le r$ is a measure-preserving involution sending
$\{S_r < m\}$ injectively into $\{S_r > m\}$ (since $S_\tau \ge m$ and
$S_r < m$ imply $2 S_\tau - S_r > m$). Hence
$\mathbb{P}(S_r \ge m \mid \tau \le r) \ge 1/2$, giving
$\mathbb{P}(\max_{1 \le j \le r} S_j \ge m) \le 2\,\mathbb{P}(S_r \ge m)$.
By Hoeffding's bound ($\mathbb{E}[e^{\theta(2b - 1)}] = \cosh\theta \le e^{\theta^2/2}$),
$\mathbb{P}(S_r \ge m) \le e^{-m^2/(2r)}$. Applying this bound to
$\pm S_j$ and to the future walk $\pm 2(F_{t, j} - j/2)$ at
$m = 2\Delta \ge 3\sqrt{r}$ gives, by the union bound,

$$p_{\mathrm{bad}} := \mathbb{P}\!\left(\max_{1 \le j \le r} \left|P_{t, j} - \frac{j}{2}\right| > \Delta \;\;\text{or}\;\; \max_{0 \le j < r} \left|F_{t, j} - \frac{j}{2}\right| > \Delta\right) \le 8 e^{-2\Delta^2 / r} \le 8 e^{-9/2} = 0.08887197\dots < \frac{1}{10}.$$

### Step 2: $2r$-spaced independence concentration

Call $t \in I$ *good* if both maxima above are at most $\Delta$.
Partition $I$ into $2r$ residue classes $I_0, \dots, I_{2r-1} \pmod{2r}$;
each class has size $m_q := |I_q| \ge m_0 = \lfloor (k - 2r + 1)/(2r) \rfloor$.
Within a single class $I_q$, distinct indices satisfy $|t - t'| \ge 2r$,
so their windows $[t - r, t + r)$ are pairwise disjoint and the
bad-index indicators $\{\mathbf{1}_{t \text{ bad}} : t \in I_q\}$ are
mutually independent Bernoulli random variables of mean $\le 1/10$. By
Hoeffding's inequality,

$$\mathbb{P}\!\left(\#\{t \in I_q : t \text{ bad}\} > \frac{1}{5} m_q\right) \le \exp\!\left(-2\left(\frac{1}{5} - \frac{1}{10}\right)^2 m_q\right) = e^{-m_q / 50} \le e^{-m_0 / 50}.$$

Taking a union bound over all $2r$ classes, all but at most a
$2 r e^{-m_0 / 50}$ fraction of words $b \in \{0, 1\}^k$ have a good
subset $T \subset I$ of size $|T| \ge \frac{4}{5}(k - 2r + 1)$.

### Step 3: self-contained shifted-row two-sided divisibility on $T$

Fix any word $b$ with $|T| \ge \frac{4}{5}(k - 2r + 1)$. Construct
$T_{\mathrm{sp}} = \{t_1 < \dots < t_n\} \subset T$ greedily by
$t_1 := \min T$ and
$t_{\nu+1} := \min\{t \in T : \sum_{i=t_\nu}^{t-1} \lambda_i \ge s\}$.
On each interval $[t_\nu, t_{\nu+1})$ the sum of $\lambda_i$ over
$i \in T$ is strictly less than $s + 3$ (as $\lambda_i < 3$), while
$\lambda_t > 1$ for all $t \in T$; hence
$n(s + 3) > \sum_{t \in T} \lambda_t > |T| \ge \frac{4}{5}(k - 2r + 1)$,
giving

$$n s > \frac{s}{s + 3} \cdot \frac{4}{5}(k - 2r + 1) = \frac{4}{5} k - O(k^{5/6}), \qquad n \le k.$$

For every $t \in T$ and $1 \le j \le r$, put
$\pi_j := \lceil j/2 - \Delta \rceil$ and $\delta_j^- := \lfloor j/2 + \Delta \rfloor - \pi_j \le 2\Delta$,
so $\pi_j \le P_{t, j} \le \pi_j + \delta_j^-$; similarly for
$1 \le j < r$ put $\phi_j := \lceil j/2 - \Delta \rceil$ and
$\delta_j^+ := \lfloor j/2 + \Delta \rfloor - \phi_j \le 2\Delta$, with
$\phi_0 = \delta_0^+ = 0$. Define the $2r$ integer linear forms on
$w' \in \{0, \dots, 2^s - 1\}^n$ by

$$L_j^-(w') := \sum_{\nu=1}^n w'_\nu 2^{\pi_j + \delta_j^- - P_{t_\nu, j}} \;\; (1 \le j \le r), \qquad L_j^+(w') := \sum_{\nu=1}^n w'_\nu 2^{F_{t_\nu, j} - \phi_j} \;\; (0 \le j < r).$$

Each form has integer coefficients in $[1, 2^{\delta_\ell}]$ and takes
at most $n \cdot 2^{s + \delta_\ell}$ distinct values, where
$\Sigma_\delta := \sum_{j=1}^r \delta_j^- + \sum_{j=0}^{r-1} \delta_j^+ \le (2r - 1)(2\Delta) < 4 r(\frac{3}{2}\sqrt{r} + 1) = 6 r^{3/2} + 4 r \le \frac{3}{4} k + k^{2/3}$
(using $r \le k^{2/3}/4 \implies 6 r^{3/2} \le \frac{6}{8} k = \frac{3}{4} k$).
Thus the total number of value $2r$-tuples is at most
$2^{\Sigma_\delta + 2 r (s + \log_2 n)}$ where
$\Sigma_\delta + 2 r (s + \log_2 n) \le \frac{3}{4} k + O(k^{5/6})$.
Because $\frac{4}{5} - \frac{3}{4} = \frac{1}{20} > 0$, there is an
absolute integer $k_0$ (independent of $d$) such that for all $k \ge k_0$,
$n s > \Sigma_\delta + 2 r (s + \log_2 n)$.

By the pigeonhole principle, two distinct vectors
$w', w'' \in \{0, \dots, 2^s - 1\}^n$ share all $2r$ form values; put
$w := w' - w'' \in \mathbb{Z}^n \setminus \{0\}$ ($|w_\nu| \le 2^s - 1$).
Then $\sum_{\nu=1}^n w_\nu 2^{-P_{t_\nu, j}} = 0$ ($1 \le j \le r$) and
$\sum_{\nu=1}^n w_\nu 2^{F_{t_\nu, j}} = 0$ ($0 \le j < r$). Put
$Z := \sum_{\nu=1}^n w_\nu X_{t_\nu} \in \mathbb{Z}$. At the largest
index $\nu^*$ with $w_{\nu^*} \ne 0$, the strict spacing
$X_{t_\nu} < 2^{-s} X_{t_{\nu+1}}$ yields
$|\sum_{\nu < \nu^*} w_\nu X_{t_\nu}| < (2^s - 1)\sum_{m=1}^\infty 2^{-m s} X_{t_{\nu^*}} = X_{t_{\nu^*}} \le |w_{\nu^*}| X_{t_{\nu^*}}$,
so $Z \ne 0$ and $|Z| < 2^s X_{t_{\nu^*}} \le 2^s X_k < 2^{s + \Lambda}(X_0 + 2)$.
On the other hand, expanding $X_{t_\nu}$ backwards $r$ steps and
forwards $r$ steps and summing against $w_\nu$ cancels every toll term:

$$p^r 2^{P_{\max}} Z = R^r \sum_{\nu=1}^n w_\nu 2^{P_{\max} - P_{t_\nu, r}} X_{t_\nu - r}, \qquad R^r Z = p^r \sum_{\nu=1}^n w_\nu 2^{F_{t_\nu, r}} X_{t_\nu + r},$$

so $2^{a r} 3^{d r} \mid Z$ since $\gcd(2, 3) = 1$. Hence
$2^{a r} 3^{d r} \le |Z| < 2^{s + \Lambda}(X_0 + 2)$; taking $\log_2$
gives $\log_2(X_0 + 2) + \Lambda > (a + \alpha d) r - s$, proving (a).

---

## Proof of (b), (c), and (d)

### Clause (b): cubic entry-height floor

Since $\Lambda < 3k$, $a + \alpha d > 2\alpha d - 3$, and
$\log_2(X_0 + 2) - \log_2(X_0 + 1) \le 1$, clause (a) gives

$$\log_2(X_0 + 1) > \frac{\alpha}{2} d k^{2/3} - 3k - O(k^{2/3}).$$

Setting $k = \lfloor (\alpha/9)^3 d^3 \rfloor$
($(\alpha/9)^3 = 0.00546172\dots$) yields
$(\frac{\alpha^3}{162} - \frac{\alpha^3}{243} - o(1)) d^3 = (\frac{\alpha^3}{486} - o(1)) d^3$
($\frac{\alpha^3}{486} = 0.00819258\dots$), with exception fraction
$2 r e^{-m_0 / 50} = \exp(-\Omega(d))$.

### Clause (c): cubic clearance-inequality range

On a depth-$d$ chain with $\mathrm{depth}(X_k) = d$, the clearances are
$Q_i = 5d - 2(a + b_i) = (5 - 2\alpha) d + O(1)$, so
$\log_2(1 + q) = \log_2 d + O(1)$. Dividing $1.01 \log_2(X_0 + 1)$ by
$k$ using clause (a) gives

$$\frac{1.01 \log_2(X_0 + 1)}{k} \ge \left(\frac{1.01 \alpha}{2} - o(1)\right) d k^{-1/3} - 3.03.$$

For every $k \in [\lfloor (d/\log_2 d)^2 \rfloor,\, A_3 (d/\log_2 d)^3]$
with fixed $A_3 < (1.01\alpha / 2)^3 = 0.51278003\dots$, the right-hand
side is at least $((1.01\alpha / 2) A_3^{-1/3} - o(1)) \log_2 d$, which
strictly exceeds $\log_2(1 + q) = \log_2 d + O(1)$ for all sufficiently
large $d$, outside an exception fraction of at most
$\exp(-\Omega(k^{1/3})) \le \exp(-\Omega((d/\log_2 d)^{2/3}))$.

### Clause (d): almost-sure cubic doubling-schedule exclusion

Let $E_n$ be the event that $L_n \ge \max(k_0, d_n / 10)$ (assuming
without loss of generality $k_0 \ge 8$, so $r_n = \lfloor L_n^{2/3}/4 \rfloor \ge 1$)
and level $n$ has fewer than $\frac{4}{5}(L_n - 2 r_n + 1)$ good
indices. Whenever $L_n \ge \max(k_0, d_n/10) \ge 6.4 \cdot 2^n$, we have
$m_0(n) \ge 2 L_n^{1/3} - 2 \ge 3.7 \cdot 2^{n/3} - 2$ and
$L_n = O(d_n^3) = O(2^{3n})$, so
$\sum_{n=0}^\infty \mathbb{P}(E_n) \le \sum_{n : L_n \ge \max(k_0, d_n/10)} 2 r_n e^{-m_0(n)/50} < \infty$.
By the Borel-Cantelli lemma, with probability $1$ only finitely many
$E_n$ occur.

Fix any realization where $E_n$ occurs only finitely often, and suppose
for contradiction that a positive integer follows $(d_n, L_n, b)$. Let
$H_n := \log_2(X_0^{(n)} + 1) \ge d_n$ be the entry height at level $n$
and $\Lambda_n$ the level sum. In $Y = X + 1$, each hop obeys
$Y_{i+1} = 2^{\lambda_i} Y_i + 1 - 2^{-g_i}$, so telescoping gives
$0 < 2^{-\Lambda_n} Y_{L_n} - Y_0 < \sum_{m=1}^\infty 2^{-m} = 1 < Y_0$,
hence $0 < H_{n+1} - H_n - \Lambda_n < 1$ and $H_{n+1} \le H_n + 3 L_n + 1$.
Put $\kappa := \limsup_{n \to \infty} L_n / d_n^3 < (7\alpha / 48)^3$.
Summing over $j < n$ using $\sum_{j=0}^{n-1} d_j^3 / d_n^3 < 1/7$ gives
$\limsup_{n \to \infty} H_n / d_n^3 \le \frac{3}{7} \kappa$.

- **Case $\kappa > 0$:** Along a subsequence with $L_n / d_n^3 \to \kappa$,
  $L_n \ge \max(k_0, d_n/10)$ and $E_n$ fails for large $n$, so clause
  (a) gives
  $\frac{3}{7} \kappa + 3\kappa \ge \frac{\alpha}{2} \kappa^{2/3}$,
  hence $\kappa \ge (7\alpha / 48)^3 = 0.01234887\dots$, contradicting
  $\kappa < (7\alpha / 48)^3$.
- **Case $\kappa = 0$:** Here $H_n / d_n^3 \to 0$ and $L_n / d_n^3 \to 0$.
  For all large $n$ (with $d_n / 10 \ge k_0$): if
  $L_n < d_n / 10 \le H_n / 10$, then
  $H_{n+1} \le 1.3 H_n + 1 \le \frac{3}{2} H_n$; if $L_n \ge d_n / 10$,
  then $E_n$ fails and clause (a) gives
  $H_n + 3 L_n \ge \frac{\alpha}{3} d_n L_n^{2/3}$, hence
  $H_n \ge \frac{\alpha}{4} d_n L_n^{2/3}$ (since $L_n = o(d_n^3)$) and
  $L_n \le (4/\alpha)^{3/2} (H_n / d_n)^{3/2}$, whence
  $H_{n+1}/H_n \le 1 + 3(4/\alpha)^{3/2}\sqrt{H_n / d_n^3} + 1/H_n \le 3/2$.
  Thus $H_{n+1} \le \frac{3}{2} H_n$ for all large $n$, contradicting
  $H_n \ge d_n = 64 \cdot 2^n$.

---

## Remark: sharpness of single-tube selection

Consider a word $b \in \{0, 1\}^k$ formed by concatenating $k/L$
independent random blocks of length $L = \lfloor \sqrt{k} \rfloor$, each
block chosen uniformly between a random word of weight $\lfloor L/4 \rfloor$
and one of weight $\lfloor 3L/4 \rfloor$. For radius $r \le L/2$, a
window stays inside one block (spread $\sim \sqrt{r}$), capping
$r \le L/2 \asymp \sqrt{k}$; for radius $r > L$, a window crosses
$\sim r/L$ independent density-switching blocks, forcing spread
$\Delta(r) \gtrsim \sqrt{(r/L) L^2} = \sqrt{r L} = r^{1/2} k^{1/4}$, so
$r \Delta(r) < k$ again caps $r \lesssim \sqrt{k}$ (up to logarithmic
factors). Surpassing $O(d^2)$ uniformly across all words therefore
requires cancellations across multiple density regimes rather than a
single tube. $\blacksquare$
