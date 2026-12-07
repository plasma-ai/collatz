---
name: theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_proof
desc: |
  Complete proof of L13611: generalized fixed-1 and free block-moment lifting,
  two-parameter 2D energy increment and L13533-H1 local estimate, single-hyperplane
  reverse-Markov reduction for b = 1 and b = 16, and the H1 orbit residence and
  window-maximum growth corollary.
tags: []
sources: []
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_proof

[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|..]]

***

## 1. Conventions and preliminaries

Use the shortcut map $T(x) = x/2$ ($x$ even), $T(x) = (3x + 1)/2$ ($x$ odd)
on $\mathbb{Z}_{\ge 1}$. Put $\alpha := \log_2 3$, $p_0 := 1/\alpha$,
$a_0 := 2/5$, $H_2(z) := -z\log_2 z - (1 - z)\log_2(1 - z)$
($H_2(0) = H_2(1) = 0$), and
$s^* := \frac{3}{5} H_2\bigl((p_0 - 2/5)/(3/5)\bigr)$. For a binary word
$W = (w_0, \dots, w_{q-1}) \in \{0, 1\}^q$, let $a(W) = \sum_{i=0}^{q-1} w_i$
be its ones count,
$C(W) = \sum_{i=0}^{q-1} w_i 2^i 3^{w_{i+1} + \dots + w_{q-1}}$ its numerator,
and $n(W) \in \{0, \dots, 2^q - 1\}$ the unique residue modulo $2^q$ whose
first $q$ parity letters under $T$ form $W$
(`L13495` Lemma 1(b): $n(W) \equiv -3^{-a(W)} C(W) \pmod{2^q}$). Write
$a_q(n)$ for the number of odd terms among $n, T(n), \dots, T^{q-1}(n)$.

Note that $A_{k,1}(z) = (1 + z^2)^k + (2z)^k \le (1 + z)^{2k}$, and
$A_{k,b}(z) \ge 1$ (from the $d = 0, v = 0$ term where $a_b(0) = 0$), so
$0 \le F_{k,b}(z) \le \log_2(1 + z)$.

## 2. Proof of clause (a): generalized block-moment lifting

**(1) Multiplicative bound $A_k[G] \le A_k[g_t] A_k[g]$.**
Following `L13533` `_proof.md` Section 3, observe that the proof uses only
nonnegativity of $g$ and affine invariance of $A_k[g]$. Write
$x = m_0 + 2^t r$ ($0 \le m_0 < 2^t$, $r \in \mathbb{Z}/2^m\mathbb{Z}$) and
$d = e + 2^t s$ ($0 \le e < 2^t$, $s \in \mathbb{Z}/2^m\mathbb{Z}$), and
write $m_0 + e = m_0' + 2^t \varepsilon(m_0, e)$ with $0 \le m_0' < 2^t$ and
carry $\varepsilon(m_0, e) \in \{0, 1\}$, so
$x + d = m_0' + 2^t(r + s + \varepsilon(m_0, e))$. By `L13495` Lemma 1(b),
$T^t(m_0 + 2^t r) \equiv T^t(m_0) + 3^{a_t(m_0)} r \pmod{2^m}$ and
$T^t(m_0' + 2^t(r + s + \varepsilon(m_0, e))) \equiv \mu(m_0, e) + 3^{a_t(m_0')}(r + s) \pmod{2^m}$.
Expanding the $k$-th power in $A_k[G]$ gives

$$
A_k[G] = \sum_{e \bmod 2^t} \sum_{m_1, \dots, m_k \bmod 2^t}
\left(\prod_{i=1}^k g_t(m_i)\, g_t(m_i + e)\right) \Sigma(e; m_1, \dots, m_k),
$$

where

$$
\Sigma(e; m_1, \dots, m_k) := \sum_{s \bmod 2^m} \prod_{i=1}^k
\left(\sum_{r \bmod 2^m} \gamma_i(r)\, \gamma_i'(r + s)\right),
$$

with $\gamma_i(r) := g(\lambda_i r + \mu_i)$,
$\gamma_i'(r) := g(\lambda_i' r + \mu_i')$, and odd multipliers
$\lambda_i = 3^{a_t(m_i)}$, $\lambda_i' = 3^{a_t(m_i + e)}$. By Hölder's
inequality with exponents $(k, \dots, k)$:

$$
\Sigma \le \prod_{i=1}^k
\left(\sum_{s \bmod 2^m} \left(\sum_{r \bmod 2^m} \gamma_i(r)\, \gamma_i'(r + s)\right)^k\right)^{1/k}.
$$

For any two nonnegative functions $\gamma, \gamma'$ on
$\mathbb{Z}/2^m\mathbb{Z}$, substituting $r_l = y + o_l$ ($o_1 = 0$) and
$y' = y + s$ gives

$$
\sum_{s \bmod 2^m} \left(\sum_{r \bmod 2^m} \gamma(r)\, \gamma'(r + s)\right)^k
= \sum_{o_2, \dots, o_k \bmod 2^m} S_\gamma(o)\, S_{\gamma'}(o)
\le \bigl(A_k[\gamma]\, A_k[\gamma']\bigr)^{1/2}
$$

by Cauchy–Schwarz, where $S_\gamma(o) = \sum_y \prod_{l=1}^k \gamma(y + o_l)$
satisfies $\sum_o S_\gamma(o)^2 = A_k[\gamma]$. Because
$r \mapsto \lambda r + \mu$ with $\lambda$ odd is an automorphism of
$\mathbb{Z}/2^m\mathbb{Z}$ permuting differences bijectively
($d \mapsto \lambda d$), $A_k[\gamma_i] = A_k[\gamma_i'] = A_k[g]$ for every
$i$. Hence $\Sigma \le A_k[g]$, and summing over $e, m_1, \dots, m_k$ yields
$A_k[G] \le A_k[g_t] A_k[g]$.

**(2) Fixed all-one indicator.** By `L13495` Lemma 2, $a_m(v) = m$ holds iff
$2^m \mid (v + 1)$, i.e., $v \equiv -1 \pmod{2^m}$. Therefore
$\sum_{v \bmod 2^m} g_{\mathrm{one},m}(v) g_{\mathrm{one},m}(v + d)$ equals
$1$ when $d \equiv 0 \pmod{2^m}$ and $0$ otherwise, giving
$A_k[g_{\mathrm{one},m}] = 1^k + 0 = 1$.

**(3) Partition bound.** Apply (1) inductively from left to right across the
contiguous partition of $[0, u)$, using (2) on each fixed-`1` interval
(factor $1$), $A_k[g_{b,z}] = A_{k,b}(z) = 2^{2 k b F_{k,b}(z)}$ on each
length-$b$ free block, and $A_{k,1}(z) \le (1 + z)^{2k}$ on each single free
position. Since $F_{k,b}(z) \ge 0$ and $n_b b \le u - f$,
$A_{k,b}(z)^{n_b} \le 2^{2 k (u - f) F_{k,b}(z)}$. $\square$

## 3. Proof of clause (b): two-parameter joint-projection local estimate

For any dual multiplier $l \ge 0$, define
$\psi_l(a, p) := \min_{k \in \mathcal{K}}[V_k(a, p) + l W_k(p)]$. Since
$W_1 = 0$ and $0 \le V_k \le 1$, the linear-programming duality proof of
`L13533` Lemma 5.1 applies verbatim to every 2D profile $\pi$:

$$
V_g(\pi) = \max_{l \in [0, 1/g]} \left[\sum_i m_i \psi_l(a_i, p_i) - l g\right],
\qquad
V_{g'}(\pi) \le V_g(\pi) + \frac{g - g'}{g'} \quad (0 < g' < g).
\tag{2.1}
$$

**Step 1 (Uniform continuity of $H$ and $S_k$ on $\Delta$).** Let
$\Lambda := 1 + \max_{z \in \mathcal{Z}} |\log_2 z|$ and
$\eta(x) := H_2(\min(x, 1/2))$. For $f(x) = -x\log_2 x$ on $[0, 1]$ (concave
with $f(0) = f(1) = 0$), any $0 \le x < y \le 1$ with $\tau = y - x$
satisfies $|f(x) - f(y)| \le \eta(\tau)$. Putting $u = 1 - a$ and
$v = p - a$, $H(a, p) = f(v) + f(u - v) - f(u)$. Whenever
$(a, p), (a', p') \in \Delta$ satisfy $|a - a'| \le \tau$ and
$|p - p'| \le \tau$, one has $|u - u'| \le \tau$, $|v - v'| \le 2\tau$, and
$|(u - v) - (u' - v')| = |p - p'| \le \tau$, giving
$|H(a, p) - H(a', p')| \le 3\eta(2\tau)$. Moreover, since
$0 \le F_{k,b}(z) \le \log_2(1 + z) \le \Lambda$, the affine tilt
$T_{k,z}(a, p) := (1 - a) F_{k,b}(z) - (p - a)\log_2 z$ satisfies
$|T_{k,z}(a, p) - T_{k,z}(a', p')| \le 3\Lambda\tau$. Thus every $S_k$
($k \in \mathcal{K}$) satisfies
$|S_k(a, p) - S_k(a', p')| \le 3\eta(2\tau) + 3\Lambda\tau$ uniformly on
$\Delta$, including the corner $(1, 1)$.

**Step 2 (Constants and 2D energy increment).** Put
$K_\Sigma := 1 + \sum_{k \in \mathcal{K}_{\mathrm{fin}}} k$ and $g := g_L$.
Choose in order (depending only on $b, \mathcal{Z}, \mathcal{K}, L, e$):
$t \in (0, 1/4]$; $\delta \in (0, \min(t^2, t/18)]$; an even integer
$P_0 \ge 10$; an integer $D \ge 4 P_0/\delta$; and
$N := \lceil 16/(e\kappa_0) \rceil$ with $\kappa_0 := (\delta/(4 P_0))^2$,
such that $6\delta + t < g$ and

$$
\frac{6\delta + t}{g - 6\delta - t} + 4t + \frac{10 + 2 K_\Sigma}{P_0} +
6\eta(4\sqrt{\delta}) + (6\Lambda + 1)\sqrt{\delta} \le \frac{e}{4}.
\tag{2.2}
$$

Define the level-$l$ blocks $[\lfloor i q/D^l \rfloor, \lfloor (i+1)q/D^l \rfloor)$
($0 \le l \le N + 1$), cell size $r_l := \lfloor \lfloor q/D^l \rfloor/P_0 \rfloor$,
and $P_0$ cells of length $r_l$ as in `L13533` Section 4. For a word $W$ of
length $q$ and fixed macro-cell set $S_{\mathrm{one}} = S_{\mathrm{one}}(W)$,
call a level-$l$ block $B$ of length $n_B$ **jointly regular** if both
$|a_x - p_B x| \le \delta r_l$ and $|A_x - a_B x| \le \delta r_l$ for all
$0 \le x \le n_B$, where $a_x$ and $A_x$ count the ones of $W$ and the
positions of $I_{\mathrm{one}}$ in the first $x$ letters of $B$. Define the
2D energy $Q_l := \sum_B \frac{n_B}{q}(p_B^2 + a_B^2) \in [0, 2]$. By
refinement,

$$
Q_{l+1} - Q_l = \sum_B \frac{n_B}{q} \sum_{B' \subset B} \frac{n_{B'}}{n_B}
\bigl((p_{B'} - p_B)^2 + (a_{B'} - a_B)^2\bigr) \ge 0.
$$

If $B$ fails joint regularity at level $l \le N$, then for large $h$
($r_l \ge 2/\delta$), rounding the violating index $x$ to the nearest
sub-block boundary leaves discrepancy $> \delta r_l / 2$, and Cauchy–Schwarz
yields $\sum_{B' \subset B} \frac{n_{B'}}{n_B}((p_{B'} - p_B)^2 + (a_{B'} - a_B)^2) > \kappa_0$.
Since $Q_{N+1} \le 2 < (N + 1) e \kappa_0 / 8$, there is a least level
$l(W) \le N$ whose non-jointly-regular blocks hold at most $e q / 8$ letters.
This defines $\pi(n)$ with $\sum_B \frac{n_B}{q} a_B = a^{(r_0)}(n)$ and
$\sum_B \frac{n_B}{q} p_B = p(n)$.

**Step 3 (Fixed-$1^{r_0}$ pair-moment bound on a piece).** Fix
$S_{\mathrm{one}} \subset \{0, \dots, J - 1\}$ first; there are at most
$2^J \le 2^{q/r_0} \le 2^{(e/32) q}$ choices. For fixed $S_{\mathrm{one}}$,
define the **2D class** of $W$ by recording $l = l(W)$, which blocks are
jointly regular, the counts $(n_B a_B, n_B p_B)$ of every block, and in
every selected block ($u = \max(0, \lfloor (\omega(p_B) - t) r_l \rfloor) \ge t r_l$)
the ones count and $I_{\mathrm{one}}$-count of every cell and every piece
(the length-$u$ suffix of usable cells $4, \dots, P_0 - 5$). There are at
most $(q + 1)^{c_0}$ 2D classes ($c_0$ depending only on $D, N, P_0$).

Consider one piece $J_j = [s_j, s_j + u)$ in a selected jointly regular
block of type $(a, p)$, with recorded densities $(a_j', p_j')$. Joint
regularity and $u \ge t r_l$ give $|p_j' - p| \le 2\sqrt{\delta}$ and
$|a_j' - a| \le 2\sqrt{\delta}$. Let $\mathcal{W}_j$ be the set of words $w$
of length $u$ on $J_j$ that equal $1$ on $J_j \cap I_{\mathrm{one}}$, have
$u p_j'$ ones, and satisfy $0 \le C(w) \le u\, 2^{c(p) u + 4\delta r_l}$, and
let $c_j(x)$ count pairs $(w, w') \in \mathcal{W}_j^2$ with
$C(w) - C(w') = x$.

- *Combinatorial bound ($1 \le k \le \infty$):* Fixing `1` on
  $J_j \cap I_{\mathrm{one}}$ leaves
  $|\mathcal{W}_j| \le \binom{u(1 - a_j')}{u(p_j' - a_j')} \le 2^{u H(a_j', p_j')}$.
  Injectivity of $C(w) \bmod 2^u$ on fixed-weight words (`L13533` Corollary 3.1)
  gives $\|c_j\|_k^{1/2} \le 2^{u \frac{k+1}{2k} H(a_j', p_j')}$.
- *Tilted moment bound ($k \in \mathcal{K}_{\mathrm{fin}}$, $z \in \mathcal{Z}$):*
  Let $J_{\mathrm{fix}} := \bigcup\{M_m : m \in S_{\mathrm{one}},\, M_m \subset J_j\}$
  have size $f \in [u a_j' - 2 r_0, u a_j']$. Every complete non-fixed
  macro-cell inside $J_j$ has length $r_0$ divisible by $b$, splitting with
  zero remainder into $r_0/b$ free length-$b$ blocks; only the at most
  $2 r_0$ boundary letters at the two ends of $J_j$ remain as single free
  positions ($n_1 \le 2 r_0$). Setting $a_{\mathrm{free}} := u p_j' - f$,
  every $w \in \mathcal{W}_j$ has $G_{J_j}(n(w)) = z^{a_{\mathrm{free}}}$.
  Grouping $x$ by $\delta \equiv 3^{-u p_j'} x \pmod{2^u}$ and applying
  clause (a) yields

  $$
  \|c_j\|_k^{1/2} \le z^{-a_{\mathrm{free}}} A_k[G_{J_j}]^{1/(2k)}
  \le (1 + z)^{2 r_0} 2^{(u - f) F_{k,b}(z) - a_{\mathrm{free}}\log_2 z}
  \le (1 + z)^{2 r_0} 2^{4 r_0 \Lambda} 2^{u T_{k,z}(a_j', p_j')}.
  $$

Combining both bounds via Step 1 ($\tau = 2\sqrt{\delta}$) gives, with
$z^* := \max(1, \max \mathcal{Z})$,

$$
\|c_j\|_k^{1/2} \le (1 + z^*)^{2 r_0} 2^{4 r_0 \Lambda}
2^{u (S_k(a, p) + 3\eta(4\sqrt{\delta}) + 6\Lambda\sqrt{\delta})}.
\tag{2.3}
$$

**Step 4 (Admissibility and bit count).** Choose $\lambda$ attaining
$V_{g'}(\pi)$ at budget $g' = g - 6\delta - t$, and build piece orders,
batches, and random choices $B^\nu$ as in `L13533` Section 4. Because
`L13533` Lemmas 4.2 and 4.3 depend only on ones regularity
$|a_x - p_B x| \le \delta r_l$ and ones density $p_B$ (and $W_k(p_B)$ is
unchanged), every $B^\nu$ is admissible verbatim for `L13533` Lemma 2.2 and
Clause (a) for all $h \ge h_0$. Applying `L13533` Lemma 2.2 with (2.3) and
counting letters outside the pieces exactly as in `L13533` Proposition 4.4
(with $H(a, p)$ replacing $H_2(p)$ after fixing `1` on $I_{\mathrm{one}}$),
equations (2.1) and (2.2) bound the number of $n \in I$ in each fixed
$(S_{\mathrm{one}}, \text{class})$ of profile $\pi$ by
$2^{q(V_g(\pi) + 3e/8) + O(1)}$. Summing over at most $2^{(e/32) q}$ sets
$S_{\mathrm{one}}$ and $(q + 1)^{c_0}$ classes with $\pi \in \Pi$ gives at
most $2^{q(\sup_{\pi \in \Pi} V_g(\pi) + e)}$ integers $n \in I$ for all
sufficiently large $h \ge h_0$. $\square$

## 4. Proof of clauses (c) and (d): explicit unconditional `H1` exponents

Fix a certified parameter tuple $(b, \mathcal{K}, \mathcal{Z}, L, s_p, \sigma^*, \Gamma_{\max})$:
for $b = 1$, $L = 139/100$, $s_p = -7/10$, $\sigma^* = 5728/10000$; for
$b = 16$, $L = 7/5$, $s_p = -18/25$, $\sigma^* = 5719/10000$. The continuous
133-bit `flint.arb` interval certificate in `evidence/main.py` establishes:
for every $l \in [0, 1/g_L]$ there exists $\gamma(l) \in [0, \Gamma_{\max}]$
(constant on each interval of a finite exact dyadic partition of $[0, 1/g_L]$)
such that for all $(a, p) \in \Delta$,

$$
\psi_l(a, p) + \gamma(l)\bigl((a - \tfrac{2}{5}) + s_p(p - p_0)\bigr) - l g_L
\le \frac{\sigma^*}{L}.
\tag{3.1}
$$

Let $(B_i, N_i)$ satisfy the depth condition at $a_0 = 2/5$, and put
$\sigma := \limsup_{i \to \infty} (\log_2 N_i)/B_i$. If $\sigma = 0$, the
bound is trivial. Otherwise pass to a subsequence attaining $\sigma > 0$,
along which $B_i \to \infty$ and $B_i / N_i \to 0$. Fix small
$e, \delta_0 \in (0, 1)$, and set $r_0 := b\lceil 32/(b e) \rceil$,
$q_i := \lfloor L B_i \rfloor$, $J_i := \lfloor q_i/r_0 \rfloor$, and
$U_i := [b_i, b_i + N_i - q_i)$ ($|U_i| = (1 - o(1)) N_i$).

**Step 1 (Row averages).** By `L13495` Lemma 2, macro-cell
$[u + j r_0, u + (j+1) r_0)$ is all ones iff $2^{r_0} \mid (x_{u + j r_0} + 1)$.
Averaging over $u \in U_i$ shifts each $j \in \{0, \dots, J_i - 1\}$ by at
most $q_i = o(N_i)$ boundary times, so the depth condition at $2/5$ (for
fixed $d = r_0$) gives

$$
\frac{1}{|U_i|} \sum_{u \in U_i} a^{(r_0)}(x_u)
\ge \frac{J_i r_0}{q_i}\left(\frac{1}{N_i} \sum_{t=b_i}^{b_i+N_i-1}
\mathbf{1}_{2^{r_0} \mid (x_t + 1)} - \frac{q_i}{N_i}\right)
\ge \frac{2}{5} - o(1).
$$

Similarly, letting $K_i$ be the total odd count in row $i$, multiplying
$x_{t+1} = \frac{3}{2}(1 + \frac{1}{3 x_t}) x_t$ (odd) and
$x_{t+1} = x_t/2$ (even) over the distinct values $x_{b_i}, \dots, x_{b_i+N_i-1} \in [1, 2^{B_i})$
(`L13495` Lemma 1(a) and $\sum_{x \text{ odd}} \log_2(1 + 1/(3x)) \le (1 + \ln N_i)/(3\ln 2)$)
gives $|\alpha K_i - N_i| \le B_i + O(\log N_i)$, so $K_i/N_i = p_0 + o(1)$
and $\frac{1}{|U_i|} \sum_{u \in U_i} p(x_u) = p_0 + o(1)$.

**Step 2 (Single-hyperplane reverse Markov).** Put
$Z(u) := (a^{(r_0)}(x_u) - \frac{2}{5}) + s_p(p(x_u) - p_0) \le C_Z := \frac{3}{5} + |s_p| \le 2$.
By Step 1, $\mathbb{E}_{u \in U_i}[Z(u)] \ge -\delta_0/2$ for all large $i$.
Setting $U_i^+ := \{u \in U_i : Z(u) \ge -\delta_0\}$ yields
$|U_i^+| / |U_i| \ge \frac{\delta_0}{2(C_Z + \delta_0)} =: c_{\delta_0} > 0$.

**Step 3 (Dual bound and clause (b)).** For every $u \in U_i^+$, the profile
$\pi(x_u) = ((m_\nu, a_\nu, p_\nu))_\nu$ of clause (b) satisfies
$\sum_\nu m_\nu Z(a_\nu, p_\nu) = Z(u) \ge -\delta_0$. By (2.1) and (3.1),
for every $l \in [0, 1/g_L]$,

$$
\sum_\nu m_\nu \psi_l(a_\nu, p_\nu) - l g_L
\le \sum_\nu m_\nu \bigl(\psi_l(a_\nu, p_\nu) + \gamma(l) Z(a_\nu, p_\nu)\bigr) +
\gamma(l)\delta_0 - l g_L
\le \frac{\sigma^*}{L} + \Gamma_{\max}\delta_0,
$$

so $V_{g_L}(\pi(x_u)) \le \frac{\sigma^*}{L} + \Gamma_{\max}\delta_0$.
Because the values $x_u$ ($u \in U_i^+$) are pairwise distinct integers in
$I_i = [0, 2^{B_i})$, clause (b) gives for all $B_i \ge h_0$:

$$
c_{\delta_0} (N_i - q_i) \le |U_i^+|
\le 2^{q_i(\sigma^*/L + \Gamma_{\max}\delta_0 + e)}
\le 2^{B_i(\sigma^* + L\Gamma_{\max}\delta_0 + L e)}.
$$

Taking $\frac{1}{B_i}\log_2$, sending $i \to \infty$, and then sending
$\delta_0 \to 0$ and $e \to 0$ (with $\Gamma_{\max}$ fixed) yields
$\sigma \le \sigma^*$, proving clause (c).

**Proof of clause (d).** For a divergent $T$-orbit with `H1`, all values are
distinct. Along $X_i \to \infty$ attaining
$\sigma = \limsup (\log_2 R_n(X))/\log_2 X > 0$, putting
$B_i = \lceil \log_2(X_i + 1) \rceil$ and $N_i = R_n(X_i)$ yields a sequence
of rows with $B_i/\log_2 X_i \to 1$ and $B_i = o(N_i)$. By `L13495`
Lemma 3(iii), row $i$ contains at least
$(2 N_i - 3\log_2((3 X_i + 3)/2))/5$ present-dominated times, and by `H1`
only finitely many pd times have depth $< d$ for any fixed $d \ge 1$. Thus
the depth condition holds at $2/5$, so clause (c) gives
$\sigma \le 5719/10000$. For window-maximum growth, if
$\max_{s \le t \le s + M} x_t \le X$, then
$M + 1 \le R_n(X) \le X^{5719/10000 + \varepsilon}$ for $X \ge X_0$ (and
$X \to \infty$ as $M \to \infty$ by divergence), giving
$X \ge (M + 1)^{1/(5719/10000 + \varepsilon)}$ for all $M \ge M_0$. $\square$
