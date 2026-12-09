---
name: theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_proof
desc: |
  Proof of L13684: single-index effective finite-prefix multi-gap
  rational height floor and 2-adic irrationality exponent for all six
  ordered pairs of L1206, L9960, and L9400, plus separable order-(s+1)
  Collatz Skolem-positivity ceilings, squarefree minimal-polynomial
  L269(d) trace decidability, and scope boundaries.
tags: []
sources: []
created: 2026-12-08T05:10:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_proof

[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_index|..]]

***

This page proves
[[theory/g2_divergence/L13684_effective_multigap_two_block_floors_and_skolem/_index|L13684]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/_index|L13666]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/_index|L13667]].
Clause (a) uses `L13653`, `L13677`, `L13593` (tier 0; finite
telescoping display (68) in `L13593/_proof.md`), and `L13624` (tier 0).
Clause (b) uses `L13667`, `L13666`, and `L269` (tier 0).

## 1. Proof of Clause (a) (effective finite-prefix multi-gap height floor and $2$-adic irrationality measure)

### 1.1 Exact two-block invariants across all six ordered pairs

Let $(B_0, B_1)$ be any of the six ordered admissible two-block pairs
listed below, where block $B_a$ has bit length $L_a$, odd count $O_a$,
$D_a := 3^{O_a} - 2^{L_a} > 0$, contraction factor
$r_a := 2^{L_a} / 3^{O_a} \in (0, 1)$, $\rho := \max(r_0, r_1) < 1$,
periodic fixed point $x_a^* \in \mathbb{Z}_{(2)} \cap \mathbb{Q}$, and
$\gamma := (1 - r_1)(x_0^* - x_1^*) \in \mathbb{Q} \setminus \{0\}$.
Writing $(x_0^* - x_0)/\gamma = c_\alpha + c_\beta x_0$ with
$c_\alpha = u_\alpha / g_{\mathrm{den}}$,
$c_\beta = u_\beta / g_{\mathrm{den}}$
($g_{\mathrm{den}} = \operatorname{lcm}(\operatorname{den}(c_\alpha), \operatorname{den}(c_\beta))$),
define $\kappa_{\mathrm{pair}} := \max(|u_\alpha| + |u_\beta|,\, g_{\mathrm{den}})$.
Every value below is certified in exact `Fraction` arithmetic in
`evidence/main.py` (12/12 checks pass):

| Pair | $B_0,\; B_1$ | $(O_0, O_1)$ | $(L_0, L_1)$ | $(D_0, D_1)$ | $x_0^*,\; x_1^*$ | $\gamma$ | $v_2(\gamma) < L_1$ | $\frac{1}{1-\rho}$ | $\kappa_{\mathrm{pair}}$ |
|---|---|---|---|---|---|---|---|---|---|
| `L1206` | $(110)^5 10,\; (110)^6 10$ | $(11, 13)$ | $(17, 20)$ | $(46075, 545747)$ | $-\frac{426983}{46075},\; -\frac{4301599}{545747}$ | $-\frac{65536}{138225}$ | $16 < 20$ | $\frac{177147}{46075}$ | $1{,}419{,}174$ |
| `L1206`-swap | $(110)^6 10,\; (110)^5 10$ | $(13, 11)$ | $(20, 17)$ | $(545747, 46075)$ | $-\frac{4301599}{545747},\; -\frac{426983}{46075}$ | $\frac{196608}{545747}$ | $16 < 17$ | $\frac{177147}{46075}$ | $4{,}847{,}346$ |
| `L9960` | $110,\; 101$ | $(2, 2)$ | $(3, 3)$ | $(1, 1)$ | $-5,\; -7$ | $\frac{2}{9}$ | $1 < 3$ | $9$ | $54$ |
| `L9960`-swap | $101,\; 110$ | $(2, 2)$ | $(3, 3)$ | $(1, 1)$ | $-7,\; -5$ | $-\frac{2}{9}$ | $1 < 3$ | $9$ | $72$ |
| `L9400` | $1110110,\; 1101110$ | $(5, 5)$ | $(7, 7)$ | $(115, 115)$ | $-\frac{251}{115},\; -\frac{287}{115}$ | $\frac{4}{27}$ | $2 < 7$ | $\frac{243}{115}$ | $9{,}882$ |
| `L9400`-swap | $1101110,\; 1110110$ | $(5, 5)$ | $(7, 7)$ | $(115, 115)$ | $-\frac{287}{115},\; -\frac{251}{115}$ | $-\frac{4}{27}$ | $2 < 7$ | $\frac{243}{115}$ | $10{,}854$ |

In particular, both $v_2(\gamma) < L_1$ and $1/(1 - \rho) \le 9$ hold
across all six ordered pairs.

### 1.2 Step 1: Finite-prefix $2$-adic reduction to exact valuation $Q_{K+1}$

Extend the finite block word $W_{K+1} = B_{a_0} \cdots B_{a_{I_{K+1}}}$
by infinitely many copies of $B_0$ after index $I_{K+1}$, forming the
eventually periodic word $c^{\mathrm{ext}}$ whose finite set of
$B_1$-positions is $\{I_0, \dots, I_{K+1}\}$. Because the suffix
$B_0^\infty$ has unique $2$-adic seed $x_0^*$ (so $z_N = 0$ at
$N = I_{K+1} + 1$), the exact finite telescoping identity in
`L13593/_proof.md` display (68) gives

$$
x(c^{\mathrm{ext}}) = x_0^* - \gamma S_{K+1} \in \mathbb{Z}_2, \qquad S_j := \sum_{k=0}^{j} t_k, \qquad t_k := \frac{2^{Q_k}}{3^{P_k}} = r_0^{I_k - k} r_1^k.
$$

The prefix $W_{K+1}$ contains $K + 2$ copies of $B_1$ and
$I_{K+1} - (K + 1)$ copies of $B_0$, so its total bit length is

$$
|W_{K+1}| = L_0(I_{K+1} - K - 1) + L_1(K + 2) = Q_{K+1} + L_1.
$$

Let $x_0 = A/B \in \mathbb{Z}_{(2)}$ ($\gcd(A, B) = 1$, $B \ge 1$ odd)
have shortcut Collatz parity word beginning with $W_{K+1}$. By the
$2$-adic parity-prefix bijection,
$v_2(x_0 - x(c^{\mathrm{ext}})) \ge |W_{K+1}| = Q_{K+1} + L_1$. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

Write $P/Q := (x_0^* - x_0)/\gamma \in \mathbb{Q}$ in lowest terms
($\gcd(P, Q) = 1$, $Q \ge 1$) and set $H_0 := \ln \max(|P|, Q) \ge 0$.
From $x_0 - x(c^{\mathrm{ext}}) = \gamma(S_{K+1} - P/Q)$ and the
verified strict inequality $v_2(\gamma) < L_1$,

$$
v_2\!\left(\frac{P}{Q} - S_{K+1}\right) = v_2\bigl(x_0 - x(c^{\mathrm{ext}})\bigr) - v_2(\gamma) \ge Q_{K+1} + L_1 - v_2(\gamma) \ge Q_{K+1} + 1.
$$

Two immediate consequences follow:

1. **$Q$ is odd:** Since $S_{K+1} \in \mathbb{Z}_{(2)}$ has
   $v_2(S_{K+1}) \ge 0$ and $v_2(P/Q - S_{K+1}) \ge Q_{K+1} + 1 > 0$,
   we obtain $v_2(P/Q) \ge 0$, so $Q$ is odd.
2. **Exact $2$-adic tail valuation:** Since
   $S_{K+1} - S_K = t_{K+1}$ has
   $v_2(t_{K+1}) = Q_{K+1} < Q_{K+1} + 1 \le v_2(P/Q - S_{K+1})$, the
   strict ultrametric inequality yields

$$
v_2\!\left(\frac{P}{Q} - S_K\right) = v_2\!\left(\left(\frac{P}{Q} - S_{K+1}\right) + t_{K+1}\right) = Q_{K+1} < \infty.
$$

In particular, $P/Q \neq S_K$ automatically without invoking any
infinite tail $k > K + 1$. Furthermore,
$P/Q = (u_\alpha B + u_\beta A)/(g_{\mathrm{den}} B)$ implies
$|P| \le (|u_\alpha| + |u_\beta|) H_{\mathrm{rat}}(x_0)$ and
$Q \le g_{\mathrm{den}} H_{\mathrm{rat}}(x_0)$, whence

$$
\max(|P|, Q) \le \kappa_{\mathrm{pair}} H_{\mathrm{rat}}(x_0) \implies H_0 \le \ln \kappa_{\mathrm{pair}} + \ln H_{\mathrm{rat}}(x_0).
$$

### 1.3 Step 2: Single-index `L13653` setup and automatic subsumption

Suppose for contradiction that both

$$
\text{(i)}\quad H_0 < \frac{P_K \ln 3}{B(m+2, m+3, 1, n)} - (1 + \ln 6)
\qquad\text{and}\qquad
\text{(ii)}\quad H_0 \le \frac{(G_{\min}(K, m) - 1)\ln 2}{4^{m+2}(m+3)^2 + 1} - 1.
$$

Form the integer vector
$\mathbf{x}_K = (x_{-1}, x_0, x_1, \dots, x_m) \in \mathbb{Z}^{m+2}$ of
`L13624`:

$$
x_{-1} := Q \cdot 3^{P_K} S_{K-m}, \qquad x_0 := 3^{P_K}, \qquad x_j := 2^{Q_{K-m+j}} 3^{P_K - P_{K-m+j}} \quad (1 \le j \le m).
$$

Because $P_k$ is strictly increasing and $Q_k \ge 0$, every coordinate
is an integer; since $\gcd(x_0, x_m) = \gcd(3^{P_K}, 2^{Q_K}) = 1$,
$\mathbf{x}_K$ is primitive, with $\|\mathbf{x}_K\|_2 = \|\mathbf{x}_K\|_3 = 1$,
projective height $h_{\mathrm{proj}}(\mathbf{x}_K) = \ln H(\mathbf{x}_K)$
(per the `L13653` height conventions recorded in `L13677`), and

$$
3^{P_K} \le H(\mathbf{x}_K) := \|\mathbf{x}_K\|_\infty \le C_1 \cdot 3^{P_K}, \qquad C_1 := \max\!\left(1,\, \frac{Q}{1 - \rho}\right) \le 9 e^{H_0}.
$$

Apply `L13653` over $\mathbb{Q}$ ($d = 1$, $\ln |\Delta_{\mathbb{Q}}| = 0$)
with dimension $r = m + 2 \ge 3$, $R = m + 3$ linear forms
$L_i(\mathbf{z}) = z_i$ ($-1 \le i \le m$) and
$L_{\mathrm{extra}}(\mathbf{z}) = P z_0 - z_{-1} - Q \sum_{j=1}^m z_j$,
and finite place set $T = \{2, 3\}$ ($\sum_{v \in T} \ln N(v) = \ln 6$).

- **Exact `listHeight`:** Each coordinate form $L_i$ has
  `formHeight` $= h_{\mathrm{proj}}(1, 0, \dots, 1, \dots, 0) = 0$. The
  form $L_{\mathrm{extra}}$ has integer coefficient vector
  $(-1, P, -Q, \dots, -Q)$, so prepending $1$ gives
  $(1, -1, P, -Q, \dots, -Q)$ with all finite norms equal to $1$,
  yielding `formHeight` $(L_{\mathrm{extra}}) = \ln\max(1, |P|, Q) = H_0$
  and `listHeight` $= h(L) = H_0$.
- **Frames:** At $v \in \{\infty, 3\}$, choose
  $\{L_{-1}, L_0, \dots, L_m\}$ ($\det = 1$). At $v = 2$, choose
  $\{L_{\mathrm{extra}}, L_0, \dots, L_m\}$ ($\det = -1 \neq 0$).
- **Product evaluation:** Since
  $L_{\mathrm{extra}}(\mathbf{x}_K) = Q \cdot 3^{P_K}(P/Q - S_K)$ with
  $Q$ odd and $v_2(P/Q - S_K) = Q_{K+1}$, we have
  $|L_{\mathrm{extra}}(\mathbf{x}_K)|_2 = 2^{-Q_{K+1}}$. Just as in
  `L13624/_proof.md`, $|x_j|_\infty |x_j|_2 |x_j|_3 = 1$ for
  $0 \le j \le m$, while $|x_{-1}|_\infty \le C_1 3^{P_K}$ and
  $|x_{-1}|_3 \le 3^{-(P_K - P_{K-m})}$, yielding

$$
\Lambda(\mathbf{x}_K) \le C_1\, H(\mathbf{x}_K)^{-(m+2)} \cdot 3^{P_{K-m}} 2^{-Q_{K+1}} \le C_1\, H(\mathbf{x}_K)^{-(m+2)} \cdot 2^{-\delta P_K}.
$$

- **Verification of both `L13653` hypotheses:**
  - *Height cutoff (Condition 2):* From assumption (i) and
    $h_{\mathrm{proj}}(\mathbf{x}_K) \ge P_K \ln 3$,

    $$
    h_{\mathrm{proj}}(\mathbf{x}_K) \ge P_K \ln 3 > B(m+2, m+3, 1, n)(1 + \ln 6 + H_0).
    $$

  - *Product inequality (Condition 1, automatically subsumed):* Since
    $n = \lceil (2 \log_2 3)/\delta \rceil \ge 1$, we have
    $(\log_2 3)/(n + 1) < \delta/2$, $1 + 1/(n + 1) \le 3/2 < 2$, and
    $4/\delta < 2(n + 1)/\log_2 3$. Using $C_1 \le 9 e^{H_0}$ and
    $\ln 9 = 2.1972... < 1 + \ln 6 = 2.7917...$ (`evidence/main.py`),

    $$
    \frac{4}{\delta} \log_2 C_1 \le \frac{2(n+1)}{\ln 3}(H_0 + \ln 9) < \frac{2(n+1)}{\ln 3}(1 + \ln 6 + H_0) < \frac{B(m+2, m+3, 1, n)}{\ln 3}(1 + \ln 6 + H_0) < P_K,
    $$

    since $B(m+2, m+3, 1, n) \ge B(3, 4, 1, 1) > 2^{10^{150}} \gg 2(n + 1)$.
    Hence $(\delta/2) P_K \ge 2 \log_2 C_1 > (1 + 1/(n+1))\log_2 C_1$,
    giving $C_1 2^{-\delta P_K} < C_1^{-1/(n+1)} 3^{-P_K/(n+1)} \le H(\mathbf{x}_K)^{-1/(n+1)}$,
    so $\Lambda(\mathbf{x}_K) < H(\mathbf{x}_K)^{-(m + 2 + 1/(n+1))}$.

### 1.4 Step 3: Single-index $2$-adic ultrametric elimination

By `L13653`, there exists a nonzero vector
$\mathbf{y} \in \mathbb{Q}^{m+2} \setminus \{0\}$ with
$\mathbf{y} \cdot \mathbf{x}_K = 0$ and
$h_{\mathrm{proj}}(\mathbf{y}) \le 4^{m+2}(m+3)^2 (1 + H_0)$. Clearing
denominators and dividing by the gcd gives a primitive integer vector
$\mathbf{c} = (c_{-1}, c_0, c_1, \dots, c_m) \in \mathbb{Z}^{m+2} \setminus \{0\}$
such that

$$
c_{-1} x_{-1} + c_0 x_0 + \sum_{j=1}^m c_j x_j = 0
\qquad\text{and}\qquad
\|\mathbf{c}\|_\infty = e^{h_{\mathrm{proj}}(\mathbf{y})} \le C_{\mathrm{hyp}} := \exp\!\bigl(4^{m+2}(m+3)^2 (1 + H_0)\bigr).
$$

Dividing by $3^{P_K}$ and substituting
$S_{K-m} = \frac{P}{Q} - (\frac{P}{Q} - S_K) - \sum_{j=1}^m t_{K-m+j}$
gives the exact rational identity

$$
M_0 + \sum_{j=1}^m d_j\, t_{K-m+j} - c_{-1} Q \left(\frac{P}{Q} - S_K\right) = 0, \tag{$\star$}
$$

where $M_0 := c_{-1} P + c_0 \in \mathbb{Z}$ and
$d_j := c_j - c_{-1} Q \in \mathbb{Z}$ ($1 \le j \le m$). Since
$H_0 \ge 0$ implies $e^{H_0} + 1 \le 2 e^{H_0} < 2 e^{1 + H_0}$, every
coefficient $u \in \{M_0, d_1, \dots, d_m\}$ satisfies

$$
|u| \le C_{\mathrm{hyp}}(e^{H_0} + 1) < 2 \exp\!\Bigl(\bigl(4^{m+2}(m+3)^2 + 1\bigr)(1 + H_0)\Bigr).
$$

Hence for any nonzero $u \in \{M_0, d_1, \dots, d_m\}$, $2^{v_2(u)} \le |u|$
and assumption (ii) give

$$
v_2(u) < 1 + \frac{\bigl(4^{m+2}(m+3)^2 + 1\bigr)(1 + H_0)}{\ln 2} \le G_{\min}(K, m).
$$

Applying the $2$-adic ultrametric triangle inequality to $(\star)$:

1. **Elimination of $M_0$:** Every $d_j t_{K-m+j}$ ($1 \le j \le m$)
   has $v_2 \ge Q_{K-m+j} \ge Q_{K-m+1} \ge G_{\min}(K, m)$, and
   $-c_{-1} Q (P/Q - S_K)$ has $v_2 \ge Q_{K+1} > Q_{K-m+1} \ge G_{\min}(K, m)$.
   If $M_0 \neq 0$, then $v_2(M_0) < G_{\min}(K, m)$ is the unique
   strictly minimal valuation in $(\star)$, contradicting $(\star) = 0$.
   Thus $M_0 = 0$.
2. **Elimination of $d_1, \dots, d_m$:** If some $d_j \neq 0$, let
   $j_0 \in \{1, \dots, m\}$ be minimal with $d_{j_0} \neq 0$. Then
   $v_2(d_{j_0} t_{K-m+j_0}) = v_2(d_{j_0}) + Q_{K-m+j_0} < G_{\min}(K, m) + Q_{K-m+j_0}$.
   Every term with $j > j_0$ has
   $v_2(d_j t_{K-m+j}) \ge Q_{K-m+j_0+1} \ge Q_{K-m+j_0} + G_{\min}(K, m)$,
   and the tail term has
   $v_2 \ge Q_{K+1} \ge Q_{K-m+j_0+1} \ge Q_{K-m+j_0} + G_{\min}(K, m)$
   (using $Q_{K+1} - Q_K \ge G_{\min}(K, m)$ when $j_0 = m$). Again
   $d_{j_0} t_{K-m+j_0}$ has unique strictly minimal valuation,
   contradiction. Thus $d_1 = \dots = d_m = 0$.
3. **Elimination of $c_{-1}$:** $(\star)$ reduces to
   $-c_{-1} Q (P/Q - S_K) = 0$. Since $Q \ge 1$ and
   $v_2(P/Q - S_K) = Q_{K+1} < \infty$, $P/Q \neq S_K$, forcing
   $c_{-1} = 0$, whence $c_0 = 0$ and $c_1 = \dots = c_m = 0$,
   contradicting $\mathbf{c} \neq 0$.

Therefore (i) and (ii) cannot both hold. Combining $\neg(\text{(i)} \land \text{(ii)})$
with $H_0 \le \ln \kappa_{\mathrm{pair}} + \ln H_{\mathrm{rat}}(x_0)$
proves Clauses (a1) and (a2).

### 1.5 Step 4: Effective $2$-adic irrationality exponent (Clause (a3))

Suppose $I_{k_0} \ge 1$ and $1 < \alpha \le I_{k+1}/I_k \le \Lambda$ for
all $k \ge k_0$, and take minimal $m \ge 1$ with
$\alpha^{m+1} > (O_0 \log_2 3)/L_0$ (for example, on `L9960` at
$\alpha = 102/100$, $(102/100)^3 = 1.061208 > \frac{2}{3}\log_2 3 = 1.05664...$,
so $m = 2$ and $4^{m+2}(m+3)^2 = 6400$). For every
$K \ge \max(k_0 + m, m)$:

- Iterating $I_{k+1} \le \Lambda I_k$ over the $m - 1$ steps from
  $K - m + 1$ to $K$ yields $I_{K - m + 1} \ge \Lambda^{-(m - 1)} I_K$.
- Since $Q_k = L_0 I_k + (L_1 - L_0) k$ and $k = O(\log I_k) = o(I_k)$,
  there is an explicit $K_1 \ge \max(k_0 + m, m)$ (computable from
  $k_0, I_{k_0}, \alpha, \Lambda, m, \delta$) such that for all
  $K \ge K_1$,
  $Q_{K - m + 1} - 1 \ge \frac{1}{2} L_0 \Lambda^{-(m - 1)} I_K$,
  $Q_{k+1} - Q_k - 1 \ge \frac{1}{2} L_0 (\alpha - 1) \Lambda^{-(m - 1)} I_K$
  for all $k \in \{K - m + 1, \dots, K\}$, and therefore

  $$
  Q_{K+1} - P_{K-m} \log_2 3 \ge \delta P_K
  \qquad\text{and}\qquad
  G_{\min}(K, m) - 1 \ge \frac{1}{2} L_0 \min(1, \alpha - 1)\, \Lambda^{-(m - 1)} I_K.
  $$

- Set $A_m := 4^{m+2}(m+3)^2 + 1$,
  $M_1 := \frac{L_0 \Lambda^2 \ln 2}{O_0 \ln 3} B(m+2, m+3, 1, n)$, and
  $M_2 := \frac{2 \Lambda^{m+1} A_m}{\min(1, \alpha - 1)}$, so
  $\mu_{\mathrm{eff}} = \max(M_1, M_2) + 1$. Using
  $Q_{K+2} + L_1 \le L_0 \Lambda^2 I_K + |L_1 - L_0|(K+2) + L_1$ and
  $P_K \ge O_0 I_K - |O_1 - O_0| K$, choose an explicit $K_2 \ge K_1$
  so that for all $K \ge K_2$, both relative $O(K/I_K)$ remainders are
  absorbed into $+ 1$:

  $$
  \frac{(Q_{K+2} + L_1)\ln 2}{P_K \ln 3 / B(m+2, m+3, 1, n)} \le M_1 + 1
  \qquad\text{and}\qquad
  \frac{(Q_{K+2} + L_1)\ln 2}{(G_{\min}(K, m) - 1)\ln 2 / A_m} \le M_2 + 1.
  $$

Now let $x_0 \in \mathbb{Z}_{(2)}$ be arbitrary. Notice that $x(c) \neq x_0$ (hence $v_2(x(c) - x_0) < +\infty$): if $x(c) = x_0$, then $x_0$ would agree with $W_{K+1}$ for every $K \ge K_1$, driving the right-hand side of Clause (a1) to $+\infty$ as $K \to \infty$ and contradicting finite $H_{\mathrm{rat}}(x_0)$. If
$v_2(x(c) - x_0) \ge Q_{K_2 + 1} + L_1$, let $K \ge K_2$ be the unique
index with $Q_{K+1} + L_1 \le v_2(x(c) - x_0) < Q_{K+2} + L_1$. Then
$x_0$ agrees with $W_{K+1}$, so Clause (a1) (using $1 < 1 + \ln 6$ to
combine both offsets) yields

$$
\ln H_{\mathrm{rat}}(x_0) + 1 + \ln 6 + \ln \kappa_{\mathrm{pair}}
\ge \min\!\left(\frac{P_K \ln 3}{B(m+2, m+3, 1, n)},\;\; \frac{(G_{\min}(K, m) - 1)\ln 2}{A_m}\right)
\ge \frac{(Q_{K+2} + L_1)\ln 2}{\mu_{\mathrm{eff}}}.
$$

Hence $v_2(x(c) - x_0)\ln 2 < (Q_{K+2} + L_1)\ln 2 \le \mu_{\mathrm{eff}}(\ln H_{\mathrm{rat}}(x_0) + 1 + \ln 6 + \ln \kappa_{\mathrm{pair}})$,
giving $|x(c) - x_0|_2 \ge (6 e \kappa_{\mathrm{pair}})^{-\mu_{\mathrm{eff}}} H_{\mathrm{rat}}(x_0)^{-\mu_{\mathrm{eff}}}$.
If instead $v_2(x(c) - x_0) < Q_{K_2 + 1} + L_1$, then
$|x(c) - x_0|_2 > 2^{-(Q_{K_2 + 1} + L_1)} \ge 2^{-(Q_{K_2 + 1} + L_1)} H_{\mathrm{rat}}(x_0)^{-\mu_{\mathrm{eff}}}$.
Setting
$C_{\mathrm{eff}}(c, \delta) := \min\bigl(2^{-(Q_{K_2 + 1} + L_1)},\; (6 e \kappa_{\mathrm{pair}})^{-\mu_{\mathrm{eff}}}\bigr)$
establishes Clause (a3) for all $x_0 \in \mathbb{Z}_{(2)}$.
(For super-exponential schedules $I_{k+1}/I_k \to \infty$, $x(c)$ can be
a $2$-adic Liouville number with $\mu_2 = \infty$; Clause (a1) still
provides the explicit finite-prefix height floor at every prefix
$W_{K+1}$.)

## 2. Proof of Clause (b) (effective Skolem–positivity ceilings, `L269(d)` traces, and boundaries)

### 2.1 Coefficient-indexing protocol for `L13667` and `L13666`

In `L13667`, Group I declarations (`recSeq`, `recSeqList`,
`SkolemDecidable`, `SkolemZeroSet`, `skolemBound_explicit`,
`skolemZerosPeriodic_explicit`) use **reversed** coefficients
$c = [c_0, \dots, c_{N-1}]$, where
$u(m + N) = \sum_{i=0}^{N-1} c_i u(m + N - 1 - i)$, whereas Group II
declarations (`IsLinearRecurrence`, `listRecurrence`,
`IsSimpleRecurrence`, `positivityDecision`, `positivity_explicit`) and
all of `L13666` use **forward** coefficients $a = [a_0, \dots, a_{N-1}]$,
where $u(m + N) = \sum_{i=0}^{N-1} a_i u(m + i)$. For any recurrence
with characteristic polynomial
$\chi(X) = X^N - \sum_{i=0}^{N-1} a_i X^i$, every cross-application
passes $a = [a_0, \dots, a_{N-1}]$ to Group II / `L13666` and
$c = \operatorname{reverse}(a) = [a_{N-1}, \dots, a_0]$ to Group I.

### 2.2 Proof of Clause (b1) (1-parameter exponential Collatz templates)

Let $w(k) = u_0 v_1^k u_1 \cdots v_s^k u_s$ ($s \ge 1$, $|v_j| \ge 1$)
have bit length $n(k) = n_0 + \alpha k$ ($\alpha = \sum_{j=1}^s |v_j|$)
and odd count $K(k) = K_0 + \beta k$ ($\beta = \sum_{j=1}^s O(v_j)$).
For every $1 \le r \le s$, $|v_r| \ge 1$ forces $2^{|v_r|}$ even and
$3^{O(v_r)}$ odd, so the affine multiplier
$\alpha_r := 3^{O(v_r)} / 2^{|v_r|} \neq 1$. Hence
$T_{v_r}^k(x) = \alpha_r^k x + c_r(\alpha_r^k - 1)$ with $c_r \in \mathbb{Q}$
having denominator dividing $3^{O(v_r)} - 2^{|v_r|}$.

Inducting on $s \ge 1$ through the affine composition
$T_{u_s} \circ T_{v_s}^k \circ \dots \circ T_{v_1}^k \circ T_{u_0}$
shows that $T_{w(k)}(0) = \rho(w(k))/2^{n(k)}$ lies in the
$(s + 1)$-dimensional rational span of
$\bigl\{\prod_{j=i}^{s} \alpha_j^k : 1 \le i \le s + 1\bigr\}$ (empty
product $1$ at $i = s + 1$). Multiplying by
$2^{n(k)} = 2^{n_0}(2^\alpha)^k$ converts these $s + 1$ generators
identically into $\lambda_i^k$, where

$$
\lambda_i := 2^{\sum_{j < i} |v_j|}\, 3^{\sum_{j \ge i} O(v_j)} \qquad (1 \le i \le s + 1),
$$

with $\lambda_1 = 3^\beta$ and $\lambda_{s+1} = 2^\alpha$. Since
$\Delta(k) = 2^{n_0} \lambda_{s+1}^k - 3^{K_0} \lambda_1^k$ already
lies in the same span, clearing the finite denominators by a fixed
integer $D_w \ge 1$ makes
$u_{w, x_0}(k) = D_w(B \rho(w(k)) - A \Delta(k)) \in \mathbb{Z}$ an
exact integer linear combination of $\lambda_1^k, \dots, \lambda_{s+1}^k$.

Because $|v_j| \ge 1$, the $2$-adic valuations
$v_2(\lambda_i) = \sum_{j < i} |v_j|$ are strictly increasing, so all
$s + 1$ positive integer roots $\lambda_1, \dots, \lambda_{s+1}$ are
distinct and nonzero. Therefore
$\chi_w(X) = \prod_{i=1}^{s+1}(X - \lambda_i) = X^{s+1} - \sum_{i=0}^s a_i X^i \in \mathbb{Z}[X]$
is monic, automatically separable, of exact degree $N = s + 1$, with
$\chi_w(0) = (-1)^{s+1}\prod_i \lambda_i \neq 0$, and initial values
$u_{w, x_0}(0), \dots, u_{w, x_0}(s)$ are linear in $(A, B)$. Choosing an
integer $C_w \ge \max(1, \max_{0 \le i \le s} |a_i|)$ depending only on
$w$ large enough that $|u_{w, x_0}(j)| \le C_w M$ for $0 \le j \le s$
(for any integer $M \ge 1$) gives an integer height bound
$H = C_w M \ge \max(\max_i |a_i|, \max_{j \le s} |u_{w, x_0}(j)|)$
meeting `L13667`'s hypothesis.

- Passing $c = \operatorname{reverse}(a)$ to `L13667` Group I
  (`skolemBound_explicit`, `skolemZerosPeriodic_explicit`) gives the
  polynomial-in-$M$ ceiling
  $k \le B_{\mathrm{Sk}}(s + 1, C_w M) = O_{s, w}(M^{P(s+1) + (s+1)^2})$
  ($P(N) = ((2 N!)^{N!+1})!$) whenever $u_{w, x_0} \not\equiv 0$ and
  $\Delta(k) \neq 0$ (excluding degenerate self-realizations such as
  $w(k) = (10)^k, x_0 = 1$ where $u_{w, 1} \equiv 0$, and vacuous
  $k = 0$ when $n_0 = K_0 = 0$). No infinite periodic zero tail can
  occur because $\lambda_i / \lambda_j \in \mathbb{Q}_{>0} \setminus \{1\}$
  for $i \neq j$ is never a root of unity.
- Passing forward $a$ to `L13667` Group II (`positivity_explicit`)
  decides $\forall k,\, u_{w, x_0}(k) \ge 0$ with explicit
  sign-stabilization threshold $\operatorname{tower}(7, (s+1)! + C_w M + 490)$,
  while `L13666` (`SignThresholdEffective`) yields an existential
  computable threshold on residue classes modulo `skolemPeriod (s + 1)`.

### 2.3 Proof of Clause (b2) (fixed-depth `L269(d)` trace decidability)

By `L269` Clause (d), at fixed depth $R^*$ ($c$ odd nonzero,
$q \in \mathbb{Z}_{\ge 1}$), the census transfer matrix $B_c(q)$ is a
block-diagonal direct sum of cyclic-shift atom blocks of sizes
$r_0 \le R^*$ with characteristic polynomial
$\chi_{B_c(q)}(X) = \prod_{\text{atoms } r_0 \le R^*} (X^{r_0} - q^{E_0}) \in \mathbb{Z}[X]$.
Since $q \ge 1$ implies $q^{E_0} \ge 1$, every block $X^{r_0} - q^{E_0}$
has $r_0$ distinct nonzero eigenvalues in $\mathbb{C}$, so $B_c(q)$ is
diagonalizable over $\mathbb{C}$ with all eigenvalues nonzero.

Consequently, $B_c(q)$ satisfies its squarefree minimal polynomial

$$
\mu_{B_c(q)}(X) := \operatorname{rad}\bigl(\chi_{B_c(q)}(X)\bigr) = \frac{\chi_{B_c(q)}(X)}{\gcd(\chi_{B_c(q)}(X),\, \chi'_{B_c(q)}(X))},
$$

and taking traces of $B_c(q)^k \mu_{B_c(q)}(B_c(q)) = 0$ shows that
$\mu_{B_c(q)}$ annihilates $t_k := \operatorname{tr}(B_c(q)^k)$ for all
$k \ge 0$. Likewise,
$\mu_{\mathrm{disc}}(X) := \operatorname{rad}((X - q^2)\chi_{B_c(q)}(X))$
is divisible by both $\mu_{B_c(q)}(X)$ and $(X - q^2)$, so it
annihilates $d_k := t_k - q^{2k}$ for all $k \ge 0$. Both polynomials
are monic factors in $\mathbb{Q}[X]$ of monic integer polynomials,
hence lie in $\mathbb{Z}[X]$ by Gauss's lemma, are separable by
definition of $\operatorname{rad}$, and have nonzero constant term
since $0$ is not a root. In particular, this holds even when
$\chi_{B_c(q)}$ has repeated factors (as on `L269(b)` $c = +5$, where
$\chi_{B_{+5}(2)}(X) = (X - 4)(X - 8)(X^3 - 32)^2$ reduces to separable
degree-$5$ $\mu_{B_{+5}(2)}(X) = (X - 4)(X - 8)(X^3 - 32)$) or when
$c = +1$ (where $(X - q^2) \mid \chi_{B_{+1}(q)}$). Applying `L13667`
Group I (reversed coefficients), `L13667` Group II (forward
coefficients, explicit `tower 7`), and `L13666` (`positivitySimple` and
existential `SignThresholdEffective`) yields Clause (b2).

### 2.4 Proof of Clause (b3) (exact structural boundaries)

Direct inspection of the domains of `L13667` and `L13666` shows three
hard boundaries:

1. **Varying-$x_0$ divisibility:** `L13667` decides
   $B \rho(w(k)) - A \Delta(k) = 0$ for fixed $(A, B)$ of height
   $\le M$; it does not decide the quotient divisibility condition
   $\Delta(k) \mid \rho(w(k))$ with unconstrained $x_0 = \rho(w(k))/\Delta(k)$.
2. **Infinite-depth limit $R^* \to \infty$ of `L269(c)`:** At each
   fixed depth $R^*$, $B_{+1}(q)$ is already finite and explicit,
   whereas as $R^* \to \infty$ the automaton dimension $N(R^*) \to \infty$
   causes `L13667`'s `tower 6` / `tower 7` bounds in $N(R^*)!$ to blow
   up without settling $\zeta_{+1}^{\mathrm{real}}(u, z) = (1 - u z^2)^{-1}$.
3. **Non-commuting two-generator semigroups:** Non-periodic two-block
   trajectories in $\{B_0, B_1\}^\infty$ are products of two
   non-commuting $2 \times 2$ affine matrices in $\mathrm{GL}_2(\mathbb{Q})$,
   not powers of a single matrix; constant-coefficient LRS theory does
   not apply. $\square$
