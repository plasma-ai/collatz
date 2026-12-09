---
name: theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_proof
desc: |
  Proof of L13689: GP-partition product cap and L13654 orbit sumset
  lower bound, fixed-weight collision height ceiling via L13677(c),
  five sharp obstructions on L13565(c)/L13607/0.0781, and four sharp
  obstructions on width-8 Statement 6 and L13590-L13634.
tags: []
sources: []
created: 2026-12-08T05:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_proof

[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|..]]

***

This page proves
[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/_index|L13654]]
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
(consuming the weighted $\{2, 3\}$-unit height bound $\mathcal{U}(M)$
from
[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]
Clause (c)).

## 1. Proof of Clause (a) (orbit sumset expansion and fixed-weight collision ceiling)

### 1.1 Clause (a1): GP partition and `L13654` $k$-fold sumset lower bound

By `L13565`, $y_{i+1} = \frac{3}{2} y_i$ at every odd (free) step,
where $y_i = T^i(n) + 1$. Splitting $\{0, \dots, N - 1\}$ at the
$E' := E_{N - 1}(n) \le E$ even (payment) positions among
$\{0, \dots, N - 2\}$ partitions $A_N$ into $E' + 1 \le E + 1$
nonempty geometric progressions $G_0, \dots, G_{E'}$ of common ratio
$3/2$ with $\sum_{r=0}^{E'} |G_r| = N$. Every element of
$\mathrm{prods}_k(A_N)$ lies in $G_{r_1} \cdots G_{r_k}$ for some
unordered $k$-tuple $0 \le r_1 \le \dots \le r_k \le E'$ (at most
$\binom{E' + k}{k} \le \binom{E + k}{k}$ choices). Because all $G_r$
share ratio $3/2$,

$$
|G_{r_1} \cdots G_{r_k}| = 1 + \sum_{s=1}^k (|G_{r_s}| - 1) \le k(N - 1) + 1 \le k N,
$$

and $\binom{E + k}{k} = \prod_{j=1}^k \frac{E + j}{j} \le (E + 1)^k$,
proving the unconditional cap
$|\mathrm{prods}_k(A_N)| \le \binom{E + k}{k}(k(N - 1) + 1) \le (E + 1)^k k N$.

Applying `L13654` (`ManyTerms`) to $A_N \subset \mathbb{Q}$ ($d = 1$)
for any integer $m \ge 0$ with
$c_{k, m} := \operatorname{tower}(9, 10^9 k^4 (m + 1)^2 + 2)$ gives
$N^{k - 1/(m + 1)} \le c_{k, m} \max(|\mathrm{sums}_k(A_N)|, |\mathrm{prods}_k(A_N)|)$.
Whenever $(E + 1)^k k c_{k, m} < N^{k - 1 - 1/(m + 1)}$, we have
$c_{k, m} |\mathrm{prods}_k(A_N)| < N^{k - 1/(m + 1)}$, forcing
$|\mathrm{sums}_k(A_N)| \ge c_{k, m}^{-1} N^{k - 1/(m + 1)}$.

### 1.2 Clause (a2): Fixed-weight sparse-collision height bound via `L13677(c)`

If $E = 0$, `L13565` §4 already proves unconditionally by $2$-adic
parity that $M_N(n) = 1$, so no collision exists; hence $E \ge 1$.
Dividing the expanded collision
$\sum_{j=1}^k \sigma_j \gamma_{i_j}(y_0 + \sum_{t_r < i_j} \gamma_{t_r}^{-1}) = 0$
by $\gamma_{i_1}$ and grouping equal $\{2, 3\}$-unit monomials yields
a nondegenerate $\{2, 3\}$-unit equation $\sum_{s=1}^M A_s u_s = 0$
with $u_1 = 1$, $2 \le M \le k(E + 1)$, and every $A_s = c_s y_0 + d_s$
nonzero (since no nonempty proper subsum of the expanded sum vanishes),
satisfying $|A_s| \le k y_0 + k E \le k(E + 1) y_0 =: H_0$.

The distinct unit
$u_* := \gamma_{i_k} / \gamma_{i_1} = 3^{(i_k - i_1) - (E_{i_k} - E_{i_1})} / 2^{i_k - i_1}$
appears among $\{u_1, \dots, u_M\}$ with a nonzero grouped coefficient.
Because $\gcd(2, 3) = 1$, $|u_*|_2 = 2^{i_k - i_1}$, so applying the
weighted $\{2, 3\}$-unit height bound of `L13677` Clause (c)
($h_{\mathrm{proj}}(u_1, \dots, u_M) \le \mathcal{U}(M)(1 + \log H_0)$)
yields

$$
(i_k - i_1)\log 2 \le h_{\mathrm{proj}}(1, u_*) \le \mathcal{U}(k(E + 1))\bigl(1 + \log(k(E + 1)) + \log y_0\bigr) \le \mathcal{U}(k(E + 1))\bigl(1 + \log(k(E + 1))\bigr)(1 + \log y_0).
$$

Dividing by $\log 2$ gives Clause (a2).

## 2. Proof of Clause (b) (five sharp obstructions on `L13565(c)`, `L13607`, and `0.0781`)

1. **Clause (b1) (`L13607` algebraic floor):** By `L13607`, every
   separated $p_i \ge 2$ Fourier–Hölder bound satisfies
   $B_{\mathrm{FH}} \ge \max(\frac{1}{M}\prod |W_i|, \prod |W_i|^{1/2})$,
   fixing $\liminf_{H \to \infty} (\log_2 B_{\mathrm{FH}})/H \ge h/(2 - h) = 0.9046812318...$
   ($\eta_{\mathrm{FH}} = 0.0953187681... < 1/10$) purely from Parseval
   and $\widehat{N}_i(0) = |W_i|$, independent of any arithmetic
   property of $W_i$. Inside `L13533`/`L13632`, `L13653` effectivizes
   thresholds without tightening moments, leaving separated occupation
   capped near `L13608`/`L13632`.
2. **Clause (b2) (ambient-room and multiplication-table obstruction):**
   Put $\alpha = \log_2 3$, $\theta = \log_3 2$, $p = a/u \in [0, 1]$,
   and $c(p) = \max(1, \alpha p)$. For $a = 0$, $W_{u, 0} = \{0\}$ has
   $C(0^u) = 0$ and $|W_{u, 0}| = 1$. For every $1 \le a \le u$
   ($p > 0$), every piece word $C(w) \in W_{u, a}$ satisfies
   $1 \le C(w) \le a 2^{u - a} 3^{a - 1} \le u 2^{(1 + (\alpha - 1)p)u}$
   while $|W_{u, a}| = \binom{u}{a} \le 2^{H_2(p) u}$. For every
   $p \in [0, 1]$, $H_2(p) \le 1 \le c(p) \le 1 + (\alpha - 1)p$
   (with strict gap $1 - h = 0.05004447... > 0$ at $p = \theta$), so
   the ambient interval of $\mathrm{prods}_k(W_{u, a})$ has size
   $\ge |W_{u, a}|^k$ (zero pigeonhole squeeze). Moreover, the
   arithmetic progression $A = \{1, \dots, N\}$ has maximal additive
   energy $E_+(A) = (2 N^3 + N)/3$ while satisfying `L13654`
   (`ThreeSets` and `ManyTerms`) via the Erdős–Ford–Koukoulopoulos
   multiplication-table bound $|\mathrm{prods}_k(A)| = N^k / (\log N)^{O_k(1)}$.
   Direct enumeration (`evidence/main.py`) confirms that $W_{u, a} = \{C(w)\}$
   has near-maximal multiplication-table density $> 0.80$ ($0.8672, 0.8070, 0.8386$
   at $u = 8, 9, 10$), so `L13654` imposes zero additive-energy decay.
3. **Clause (b3) (fourfold collapse on `L13565(c)`):** (i) Subset sums
   concentrate at $k = \lfloor N/2 \rfloor$, whereas `L13654`'s
   `tower 9` constant forces $k \ll (\log^{(9)} N)^{1/4}$; (ii)
   $\mathrm{sums}_k(A_N) \subset [1, k(n + 1)(3/2)^N]$ has exponential
   ambient size while Clause (a1) is polynomial in $N$; (iii) sumset
   size bounds only average multiplicity (witnessed by
   $B = \{1, \dots, M\} \cup \{3^j : 1 \le j \le M\}$, which has
   $|B + B| \ge M^2$ yet peak multiplicity $\ge M$); and (iv) on any
   orbit staying in $[1, V]$, bounded height forces
   $E_N(n) \ge (1 - \theta - o(1))N = (0.36907... - o(1))N$, making
   $(E + 1)^k \gg N^{k - 1}$ and destroying Clause (a1)'s hypothesis.
4. **Clause (b4) (`L13653` dimension cap):** Replacing Shmerkin's
   $h$-term bound in `L13565(b)` or bounding full $M_N(n)$ via `L13653`
   requires $r = h$ (resp. $r = N$), where `singleBound` scales as
   $2^{(32 r)^{3r + 70}}$, capping $r = O((\log\log N)/(\log\log\log N))$.
5. **Clause (b5) (characteristic-$0$ vs. $\mathbb{Z}/3^K\mathbb{Z}$):**
   `L13654` applies only in characteristic $0$, whereas `L13585` counts
   collisions modulo $3^K$. Witnessed in `evidence/main.py` by
   $S = \{1 + j \cdot 3^3 : 0 \le j < 27\} \subset [1, 3^6)$:
   $|S + S \bmod 3^6| = |S \cdot S \bmod 3^6| = 27$ (total modular
   collapse), while in $\mathbb{Z}$ we have $|S \cdot S| > 250$.

## 3. Proof of Clause (c) (four sharp obstructions on width-8 Statement 6 and `L13590`–`L13634`)

1. **Clause (c1) (purely additive fixed-scalar geometry):** For fixed
   admissible lists $(a^-, a^+)$ ($P = 3^n$, $D_\pm = 2^{A_n^\pm}$,
   $m = D_+ / \gcd(D_-, D_+)$, $K = m D_- - P$), the pass equations
   $K w - P x = m C^-$ and $P x + m C^- - C^+ = D_+ y$ are purely
   linear and additive in $(w, x, y, C^-, C^+)$ with fixed scalars and
   zero variable-by-variable multiplication over $\mathbb{Q}$.
2. **Clause (c2) (3-line vacuity proof on every width-8 odd band $[L, 8L)$):**
   Let $L \ge 1$, $W \subseteq [L, 8L) \cap (2\mathbb{Z} + 1)$, and
   $C \subset \{2^a 3^b : a, b \in \mathbb{Z}\}$ finite. If
   $w_1 2^{a_1} 3^{b_1} = w_2 2^{a_2} 3^{b_2}$ with $w_1, w_2 \in W$,
   taking $v_2$ forces $a_1 = a_2$ (since $w_1, w_2$ are odd), whence
   $w_1 / w_2 = 3^{b_2 - b_1} \in (1/8, 8)$. Because $3^2 = 9 > 8$, no
   three distinct elements of $W$ can form a geometric progression
   $w, 3w, 9w$ in $[L, 8L)$ ($9 L > 8 L$). Thus every product in
   $W \cdot C$ has at most $2$ representations, giving
   $|W \cdot C| \ge \frac{1}{2}|W||C|$. Hence `L13654` `ThreeSets` on
   $(W, W, C)$ is satisfied vacuously by the second disjunct for every
   $W$ regardless of $|W|$.
3. **Clause (c3) (finite multiplication-table measurements and exact fixed-block moments):**
   Direct enumeration (`evidence/main.py`) measures the exact
   multiplication-table densities $|\mathcal{C} \cdot \mathcal{C}| / \binom{|\mathcal{C}| + 1}{2}$
   for legal width-8 Sturmian charts ($\phi = 0$) at $n = 5, 6, 7$:
   $2056/2211 = 0.9298...$ ($|\mathcal{C}| = 66$),
   $6528/6903 = 2176/2301 = 0.9456...$ ($|\mathcal{C}| = 117$), and
   $39305/40755 = 7861/8151 = 0.9644...$ ($|\mathcal{C}| = 285$), and
   full pair distinctness $378/378 = 1$ ($|\mathcal{C}| = 27$) for the
   `L13610` sawtooth carry set at $(M, \ell) = (3, 5)$. These four exact
   values are finite empirical measurements showing no observed
   small-product structure at those sizes (not a proof of an asymptotic
   limit $|\mathcal{C} \cdot \mathcal{C}|/\text{pairs} \to 1$).
   Asymptotically, Statement 4 and Statement 5 families already saturate
   $P^{133/(120\alpha) - o(1)} = P^{0.69928\dots}$ and
   $P^{130/(120\alpha) - o(1)} = P^{0.68350\dots}$, `ManyTerms`'s
   `tower 9` constant caps $h = O((\log^{(9)} P)^{1/4}) \ll n$, and
   fixed-block moments in `L13504`, `L13590`, `L13611`, `L13633`, and
   `L13634` are already exact.
4. **Clause (c4) (characteristic-$0$ vs. $\mathbb{Z}/K\mathbb{Z}$):**
   The coupled non-additive interaction between $K w = P x + m C^-$ and
   $P x \equiv C^+ - m C^- \pmod{D_+}$ is multiplicative dilation by
   $P D_+^{-1} \bmod K$ inside $\mathbb{Z}/K\mathbb{Z}$, which lifting
   to characteristic-$0$ $\mathbb{Q}$ destroys completely. $\square$
