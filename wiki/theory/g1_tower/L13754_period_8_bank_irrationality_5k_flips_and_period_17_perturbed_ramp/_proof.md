---
name: theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_proof
desc: |
  Complete proof of L13754: complementary-pair and direct VW period 1-2/6-point
  alternating projections, zero-import two-prime determinants for periods 1..8
  and perturbed-ramp periods 1..17 (x = 1/2), G_Q decimation/Mahler/Q-difference
  obstructions and Hankels, 5^k-flipped exclusions, affine-block iff balance,
  direct stride p <= 4 cutoff, 5-pair/9-pair gcd, 3-hop/4-hop filters, metric
  and Sturmian bounds, and near-critical plateaus.
tags: []
sources:
  - "K. Väänänen and R. Wallisser, Zu einem Satz von Skolem über lineare Unabhängigkeit von Werten gewisser Thetareihen, Manuscripta Math. 65 (1989), no. 2, 199-212, SATZ, pp. 200-201 (library/vaananen_wallisser_1989_tschakaloff_independence/satz)."
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_proof

[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|..]]

***

This page gives the complete proof of `L13754`. Clauses (a3), (a4), the
$\mathbb{Z}_2$ injection in (a5), the algebraic projection and iff balance
criterion in (a6), and Clauses (b1), (b2), the direct filter in (b3), (b4),
(b5), (b6), and (b7) are self-contained and zero-import; Clauses (a1), (a2),
the $5^k$-flip bound in (a5), the Diophantine measure in (a6), and the VW
measure in (b3) invoke the published SATZ of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989)]]
(read status: claims checked).

Throughout, $\alpha := \log_2 3 = 1.5849625007...$ and
$\sigma := 2\alpha - 3 = 0.1699250014...$. Every ordinary hop from an odd
anchor $x = 2^d m - 1$ ($m \in \mathbb{Z}_{(2)}^\times$) through $d$ odd
steps to $3^d m - 1$ and $g \ge 1$ even steps to $x' = 2^{d'} m' - 1$ satisfies
the ordinary hop bridge ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]
Theorem U)

$$
2^{g + d'} m' = 3^d m + (2^g - 1),
$$

obtained directly by rewriting $3^d m - 1 = 2^g(2^{d'} m' - 1)$.

---

## Proof of (a1): Complementary-pair projection, VW measure, and shift obstruction

For pair index $j \ge 0$, write $d = 20 + 2j$ and $a = 10 + j$. Pair $j$
consists of two ordinary hops with depths $(d, d + 1)$ and gaps
$(a + b_j, a + 1 - b_j)$ ($b_j \in \{0, 1\}$), entering pair $j + 1$ at depth
$d + 2$. Composing the ordinary bridge across the two hops gives the odd-step
count $2d + 1 = 41 + 4j$ and binary shift $(a + b_j + d + 1) + (a + 1 - b_j + d + 2) = 3d + 4 = 64 + 6j$,
both independent of $b_j$. Summing from $0$ to $j - 1$ yields
$K_j = 3 j^2 + 61 j$ and $P_j = 2 j^2 + 39 j$. The combined pair toll is

$$
F_b
:= 3^{d+1}(2^{a+b} - 1) + 2^{a+b+d+1}(2^{a+1-b} - 1)
= 2^{2a+d+2} - 3^{d+1} + 2^{a+b}(3^{d+1} - 2^{d+1}),
$$

which is positive and odd. Setting $R_j := 2^{K_j}/3^{P_j}$ and
$u_j(b) := 2^{K_j} F_b / 3^{P_{j+1}}$, telescoping gives
$R_n M_n = M + \sum_{j < n} u_j(b_j)$. Because $v_2(u_j(b)) = K_j \to \infty$
strictly, the unique compatible $2$-adic bank is
$\xi_b := -\sum_{j \ge 0} u_j(b_j) \in \mathbb{Z}_2$. Every prefix ending at
an odd terminal bank $M_n$ has $R_n M_n = M - \xi_b + \sum_{j \ge n} u_j(b_j)$;
since $v_2(u_n(b_n)) = K_n$ and $v_2(R_n M_n) = K_n$ with odd normalized
quotients, the two odd $2$-adic units cancel modulo $2$, giving
$M - \xi_b \in 2^{K_n + 1} \mathbb{Z}_2$.

Summing the two orientations at pair $j$ gives
$u_j(0) + u_j(1) = \sum_{\ell=1}^4 c_\ell Q^{-\binom{j}{2}} z_\ell^j$ with
$Q = 81/64$, where $(c_\ell, z_\ell)$ is given by:

| $\ell$ | $c_\ell$ | $z_\ell$ | difference coeff. in $u_j(1) - u_j(0)$ |
|---|---|---|---|
| 1 | $3 \cdot 2^{10} / 3^{20}$ | $2^{65}/3^{43}$ | $2^{10}/3^{20}$ |
| 2 | $-2 / 3^{20}$ | $2^{64}/3^{43}$ | $0$ |
| 3 | $2^{43} / 3^{41}$ | $2^{68}/3^{45}$ | $0$ |
| 4 | $-3 \cdot 2^{31} / 3^{41}$ | $2^{67}/3^{45}$ | $-2^{31}/3^{41}$ |

Summing over $j \ge 0$ gives $\Phi := -\xi_b - \xi_{\bar b} = \sum_{\ell=1}^4 c_\ell T_Q(z_\ell)$,
independent of $b$, and $-2\xi_b = \Phi + \Psi_b$ with the difference
coefficients in the last column.

To invoke the SATZ of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989)]]
at $p = 2, \sigma = 0, l = 4$, note that $f(Q z) = T_Q(z)$ for their
$f(x) = \sum_{j \ge 0} Q^{-\binom{j+1}{2}} x^j$. Here $q = r/s = 81/64$ with
$\gcd(81, 64) = 1$, $|r| = 81 > 1$, $s = 64 \ge 1$, $h = \max(|r|, s) = 81$,
$\delta(2) = 1$, and $|s|_2 = 2^{-6}$. Hence
$\gamma = 1 - 6/(4\alpha) = 0.0536053696...$. Since $2^{19} < 3^{12}$ and
$3^{200} < 2^{317}$, we have
$1/19 < \gamma < 17/317 < 1/18 < \Gamma_4 = (9 - \sqrt{65})/8 = 0.11721778...$.
The four rational arguments $Q z_\ell$ are pairwise inequivalent modulo
$Q^{\mathbb{Z}}$: across ternary rows $\Delta v_3 = \pm 2 \not\equiv 0 \pmod 4 = v_3(Q)$,
and within each ternary row the ratio is $2^{\pm 1} \ne 1$ with $\Delta v_3 = 0$.
Therefore $1, T_Q(z_1), \dots, T_Q(z_4)$ are $\mathbb{Q}$-linearly
independent, so $\Phi \notin \mathbb{Q}$ and at most one of $\xi_b, \xi_{\bar b}$
is rational. Furthermore, using $\sqrt{65} < 81/10$, $\gamma < 1/18$, and
$\varepsilon = 1/4$, the printed exponent satisfies
$1 + \theta(4, 0, \gamma) + 1/4 = 15.127515... < 16$. For positive odd integer
followers $M, \widetilde M$ through pair $n$, the integer linear form
$3^{41}(M + \widetilde M + \Phi)$ is nonzero, has height
$H = O(M + \widetilde M + 1)$, and satisfies
$v_2(3^{41}(M + \widetilde M + \Phi)) \ge K_n + 1$. Applying the measure yields
$\max(\log_2 M, \log_2 \widetilde M) \ge K_n/16 - O(1)$ with an additive
constant independent of $b$.

Finally, for $D_j := u_j(1) - u_j(0) = 2^{K_j + 10 + j}(3^{d+1} - 2^{d+1})/3^{P_{j+1}}$
(with $3^{d+1} - 2^{d+1}$ odd) we have $v_2(D_j) = K_j + 10 + j$, so under any
shift $h \ge 1$ the shifted toll $D_j^{[h]} := D_{h+j}/R_h$ satisfies
$v_2(D_j^{[h]}/D_j) = K_{h+j} - K_h - K_j + h = h(6j + 1)$, obstructing scalar
self-pairing already at $j = 0, 1$. For a fixed positive entrance $M$,
$R_h M_h = M + \sum_{j<h} u_j(b_j)$ converges to a finite positive real limit
$O_M(1)$, giving
$\log_2 M_h = \alpha P_h - K_h + O_M(1) = \sigma h^2 + (39\alpha - 61) h + O_M(1)$.

---

## Proof of (a2): Direct VW periods $1$–$2$ and $6$-point alternating

Splitting $j = p m + a$ ($0 \le a < p$) in $T_Q(z_\ell)$ uses
$\binom{p m + a}{2} = p^2 \binom{m}{2} + (p a + \binom{p}{2}) m + \binom{a}{2}$,
producing $4 p$ series $T_{Q^{p^2}}(y_{\ell, a})$ at
$y_{\ell, a} := z_\ell^p Q^{-p a - \binom{p}{2}}$, each scaled by a nonzero
rational coefficient. For any $(\ell, a) \ne (\ell', a')$,
$v_3(y_{\ell, a} / y_{\ell', a'}) = p(4(a' - a) + e)$ with $e \in \{0, \pm 2\}$.
Divisibility by $v_3(Q^{p^2}) = 4 p^2$ forces $4 p \mid (4(a' - a) + e)$, hence
$e = 0$ and $a = a'$; then $\ell \ne \ell'$ lies in the same ternary row so
$y_{\ell, a} / y_{\ell', a} = 2^{\pm p} \ne 1$. Thus all $4 p$ points are
pairwise inequivalent modulo $Q^{p^2 \mathbb{Z}}$. Replacing $Q$ by $Q^{p^2}$
scales both $\log |s|_2$ and $\log h(q)$ by $p^2$, leaving $\gamma$ unchanged.
Since $\Gamma_m = (2m + 1 - \sqrt{1 + 4 m^2})/(2m)$ is strictly decreasing in
$m$, $\gamma < \Gamma_m \iff (2m + 1 - 2m \gamma)^2 > 1 + 4 m^2$. Using
$1/19 < \gamma < 17/317$, we check
$(19 - 18 \cdot 17/317)^2 > 325$ (so $\gamma < \Gamma_9$) and
$(21 - 20/19)^2 < 401$ (so $\gamma > \Gamma_{10}$). Therefore the exact
admissible arities are $1 \le m \le 9$, and $4 p \le 9 \iff p \in \{1, 2\}$.

For an alternating orientation ($b_j = j \bmod 2$ or $1 - (j \bmod 2)$), the
signed series $\sum_{j \ge 0} (-1)^j Q^{-\binom{j}{2}} z_\ell^j = T_Q(-z_\ell)$
($\ell \in \{1, 4\}$) combines with the four unsigned series to give a $6$-point
combination at base $Q$. Because $Q = 81/64 > 0$, no ratio between a positive
and a negative point is a power of $Q$, and
$v_3((-z_1)/(-z_4)) = 2 \not\equiv 0 \pmod 4$. Since $m = 6 \le 9$ and all six
coefficients are nonzero, Väänänen–Wallisser (1989) SATZ applies directly.

---

## Proof of (a3): Zero-import two-prime determinant for periods $1 \le p \le 8$

Let $b$ have period $1 \le p \le 8$, and let $u/v$ ($u, v > 0$ coprime, $v$ odd,
$H = \max(u, v)$) follow $D + (p + 1)(n - 1) + h$ pairs with
$D = h = \lceil n/4 \rceil + 2$. Put $X_j := v M_j \in \mathbb{Z}_{> 0}$. Then

$$
X_{j+1} = A Q^j X_j + v B_j,
\qquad
A := \frac{3^{41}}{2^{64}} > 1,
\qquad
B_j := \frac{F_{b_j}}{2^{64 + 6j}} = \sum_{\ell=1}^4 w_{\ell, b_j} s_\ell^j > 0,
$$

with $(s_\ell, w_{\ell, b})$ given by $(1/4, 2^{-22})$,
$(9/64, -3^{21}/2^{64})$, $(9/32, 2^{10+b} 3^{21}/2^{64})$,
$(1/8, -2^{31+b}/2^{64})$. Set $\mathcal{D} := \det[X_{D + p i + j}]_{0 \le i, j < n} \in \mathbb{Z}$.

**1. Real nonvanishing and upper bound.** Put $U_t := A^t Q^{\binom{t}{2}}$.
Extending the periodic affine law to all $t \ge 0$, $X_t / U_t$ increases to
$\delta := u + v \sum_{j \ge 0} B_j / U_{j+1}$. Since $B_0 > 0$, $B_j$ is
uniformly bounded, and $A > 1$, we have $\delta \asymp H$ uniformly for positive
entrances and $|X_t - U_t \delta| = O(v)$ (as $U_t / U_{t+k} \le A^{-k}$).
Using the exact factorization
$U_{D + p i + j} = U_{D + p i} U_{D + j} Q^{p i j} / U_D$, divide row $i$ by
$U_{D + p i}/U_D$ and column $j$ by $U_{D + j}$ to obtain $\delta V + E$, where
$V_{i j} = g^{i j}$ ($g := Q^p > 1$) and $\|E\|_\infty \ll n v / U_D$. For the
Vandermonde inverse, the $j$-th row sum is bounded by
$\prod_{k \ne j} (1 + g^k) / |g^j - g^k| \le C_g g^{-j(j+1)/2}$, obtained by
factoring the larger power from each factor and bounding the convergent
products $\prod_{k \ge 1}(1 + g^{-k})(1 - g^{-k})^{-2}$. Hence
$\|V^{-1}\|_\infty = O_p(1)$, so $\|\delta^{-1} V^{-1} E\|_\infty \ll_p n v / (\delta U_D) < 1$
for all $n \ge n_0(p)$ (with $v / \delta \le U_1 / B_0$ uniformly for positive
entrances). Along the straight homotopy $\delta V + \tau E$ ($\tau \in [0, 1]$)
the matrix stays nonsingular, so $\mathcal{D} > 0$. By the rearrangement
inequality over the $n!$ determinant terms, with $D = x n + O(1)$ ($x = 1/4$),

$$
\log_2 |\mathcal{D}|
\le n \log_2 H + \sigma\left(x^2 + (p + 1) x + \frac{(p + 1)^2}{3}\right) n^3 + O_p(n^2).
$$

**2. Local $2$-adic and $3$-adic row eliminations.** At $2$, solving backward
$h$ steps from $X_{t + h}$ gives

$$
X_t = -\sum_{k=1}^h \sum_{\ell=1}^4 v w_{\ell, b_{t+k-1}} A^{-k} Q^{-\binom{k}{2}} s_\ell^{k-1} (s_\ell Q^{-k})^t + A^{-h} Q^{-h t - \binom{h}{2}} X_{t + h}.
$$

At $3$, solving forward $h$ steps from $X_{t - h}$ ($t \ge D = h$ so $t - h \ge 0$)
gives

$$
X_t = \sum_{k=0}^{h-1} \sum_{\ell=1}^4 v w_{\ell, b_{t-k-1}} A^k Q^{-\binom{k+1}{2}} s_\ell^{-k-1} (s_\ell Q^k)^t + A^h Q^{h t - \binom{h+1}{2}} X_{t - h}.
$$

Because $b$ has period $p$, each weight $w_{\ell, b_{t \pm k - 1}}$ is constant
down every column $j$ ($t = D + p i + j$). Order the bases
$\lambda = s_\ell Q^{\mp k}$ by nondecreasing local valuation $a_a$: at $2$,
the list repeats $(0, 1, 3, 4) + 6 k'$ ($a_a = \frac{3}{2} a + O(1)$); at $3$,
it repeats $(0, 0, 2, 2) + 4 k'$ ($a_a = a + O(1)$). At each prime separately,
replace row $i$ by $\prod_{a < i}(E - \lambda_a^p)$ applied at row $0$ (unit
lower-triangular over $\mathbb{Z}_2$ and $\mathbb{Z}_3$, preserving
$\mathcal{D}$). Every surviving mode of order $k \ge i/4 + O(1)$ gains at least
$p \sum_{a < i} a_a$, while in the coefficient of $E^s$ the remainder shifts by
$6 h p s$ (at $2$) or $4 h p s$ (at $3$), strictly dominating the $s$ removed
base valuations ($< 6 h, 4 h$), and the endpoint state $X_{t \pm h}$ is
integral. Since $6 k t + 3 k^2$ increases in $k$ and $4 k t - 2 k^2$ increases
for $k \le h \le t$, entry $(i, j)$ has post-elimination valuation at least
$\frac{3}{2} i(D + j) + (\frac{3}{16} + \frac{3 p}{4}) i^2 - O_p(n)$ at $2$ and
$i(D + j) + (\frac{p}{2} - \frac{1}{8}) i^2 - O_p(n)$ at $3$. By the
rearrangement inequality ($\sum i \pi(i) \ge \sum i(n - 1 - i)$), summing over
$0 \le i < n$ yields

$$
v_2(\mathcal{D}) \ge \left(\frac{3 x}{4} + \frac{5}{16} + \frac{p}{4}\right) n^3 - O_p(n^2),
\qquad
v_3(\mathcal{D}) \ge \left(\frac{x}{2} + \frac{1}{8} + \frac{p}{6}\right) n^3 - O_p(n^2).
$$

**3. Margin, cutoff, signed irrationality, and one-cut obstruction.** Because
$2^{v_2(\mathcal{D})} 3^{v_3(\mathcal{D})} \le |\mathcal{D}|$, subtracting the
real upper bound and dividing by $n$ gives
$\log_2 H \ge F_p(1/4) n^2 - O_p(n)$ (absorbing $n < n_0(p)$ into $-O_p(n)$),
where $F_p(x)$ is concave in $p$. Using $\alpha < 317/200$, $F_1(1/4) > 1$ and
$F_8(1/4) > 1447/16 - 1369(317/200)/24 = 127/4800 = 0.0264583... > 1/40$
(256-bit value $0.02859735...$), giving $F_p(1/4) > 1/40$ for all
$1 \le p \le 8$. At $p = 9$, using $\alpha > 19/12$,
$F_9(1/4) = -0.575915... < 0$ and $F'_9(1/4) = -0.241731... < 0$, so concavity
in $x$ forces $F_9(x) < 0$ for all $x \ge 1/4$.

If a fixed rational $u/v$ (either sign of $u$, $v > 0$ odd) equaled $\xi_b$,
every $X_t$ would be an odd integer. If $\delta \ne 0$, then
$n v / (|\delta| U_D) \to 0$, so the same Vandermonde homotopy gives
$\operatorname{sgn}(\mathcal{D}) = \operatorname{sgn}(\delta)^n \ne 0$,
contradicting $F_p(1/4) > 0$ as $n \to \infty$. If $\delta = 0$, then
$X_t = -v U_t \sum_{j \ge t} B_j / U_{j+1}$, so
$|X_t| \le v \sup_{j \ge t} B_j / (A - 1) \to 0$ (since every $s_\ell < 1$),
contradicting odd integrality of $X_t$. Shifting the origin to a periodic tail
$t_0$ replaces $A$ by $A Q^{t_0}$ and $w_{\ell, b}$ by $w_{\ell, b} s_\ell^{t_0}$
with unchanged cubic coefficients, proving irrationality for every eventually
periodic orientation of period $1 \le p \le 8$.

For the one-cut obstruction, in $N_n = 3^{P_n}(M + \sum_{j<n} u_j(b_j))$ every
term before the final hop is divisible by $3^{d + 1}$ ($d = 20 + 2(n - 1)$),
while the final hop contributes a power of $2$ times $2^g - 1$ where
$g = 10 + n - b_{n-1}$. Lifting $4^{g/2} - 1$ gives $v_3(2^g - 1) = 0$ for $g$
odd and $1 + v_3(g/2) < d + 1$ for $g$ even, hence exact $v_3(N_n)$, whereas
$v_2(N_n) = K_n$ and $\log_2 N_n = \alpha P_n + O_M(1)$.

---

## Proof of (a4): $G_Q$ decimation, obstructions, transcendence, and Hankels

Let $h = 2^k$. Because $t_{h m + a} \equiv t_m + s_2(a) \pmod 2$ for
$0 \le a < h$ and
$\binom{h m + a}{2} = h^2 \binom{m}{2} + (\binom{h}{2} + h a) m + \binom{a}{2}$,
grouping $j = h m + a$ gives directly
$G_Q(z) = \sum_{a < h} (-1)^{s_2(a)} Q^{-\binom{a}{2}} z^a G_{Q^{h^2}}(z^h Q^{-\binom{h}{2} - h a})$.
The ratios of distinct arguments are $Q^{h(a' - a)}$ with
$0 < |h(a' - a)| < h^2$, hence pairwise inequivalent modulo $Q^{h^2 \mathbb{Z}}$.

1. *No scalar binary Mahler equation.* Suppose
   $\sum_{i=0}^l A_i(z) G_Q(z^{2^i}) = B(z)$ with $A_i, B \in \mathbb{Q}[z]$
   and $A_0 \ne 0$. Let $e_0$ be the least degree of a nonzero monomial in
   $A_0$. For large $n > \deg B$, the $z^n$ coefficient of $A_0(z) G_Q(z)$ has
   a unique term of strictly minimal $3$-adic valuation, namely
   $-4 \binom{n - e_0}{2} + O(1)$ from the $z^{e_0}$ monomial (higher $e$ in
   $A_0$ increase $v_3$ by $\ge 4(n - e_0 - 1) - O(1)$), while every $i \ge 1$
   term uses index $\le n/2 + O(1)$ and has strictly larger $v_3$. Cancellation
   is impossible.
2. *No scalar linear $Q$-difference equation.* Suppose
   $\sum_s A_s(z) G_Q(Q^s z) = B(z)$ with $A_s, B \in \mathbb{Q}[z]$ not all
   $A_s$ zero. Taking the $z^n$ coefficient ($n > \deg B$) and dividing by
   $Q^{-\binom{n}{2}}$, each monomial $c_{s, e} z^e$ of $A_s$ contributes
   $c_{s, e} Q^{\binom{n}{2} - \binom{n-e}{2} + s(n-e)} \sigma_{n-e} = \tilde{c}_{s, e} Q^{(s+e) n} \sigma_{n-e}$.
   Grouping by $m = s + e$, each group's coefficient lies in a finite rational
   set; since $Q > 1$, the top group must vanish for all large $n$, and by
   induction every group vanishes. In any nonempty group $e$ uniquely determines
   $s = m - e$, so vanishing yields a nontrivial constant-coefficient linear
   recurrence for $\sigma_n \in \{\pm 1\}$, forcing eventual periodicity of
   period $p > 0$. This is impossible because $t_{2^k} = 1$ whereas
   $t_{2^k - p} \equiv k - s_2(p - 1) \pmod 2$ alternates for large $k$.
3. *Transcendence over $\mathbb{C}(z)$.* Since $|Q^{-\binom{j}{2}}| \to 0$
   super-exponentially, $G_Q$ is an entire nonpolynomial function. If
   $\sum_{r=0}^d P_r(z) G_Q(z)^r = 0$ with $P_r \in \mathbb{C}[z]$ and
   $P_d \ne 0$, the Cauchy root bound forces $|G_Q(z)| = O(|z|^M)$ for large
   $|z|$, and Cauchy's integral estimates then force $G_Q$ to be a polynomial,
   contradiction.
4. *Exact coefficient Hankels.* In
   $H = \det[\sigma_{e+i+j} Q^{-\binom{e+i+j}{2}}]_{0 \le i, j < r}$, every
   permutation $\pi \in S_r$ has exponent sum
   $E(\pi) = \sum_{i=0}^{r-1} \binom{e + i + \pi(i)}{2} = \frac{1}{2} \sum (e + i + \pi(i))^2 - \text{const}$.
   By strict rearrangement, $E(\pi)$ is uniquely minimized on the anti-diagonal
   $\pi(i) = r - 1 - i$ (giving $E_{\min} = r \binom{e + r - 1}{2}$, hence
   unique minimal $2$-adic valuation $v_2(H) = 6 r \binom{e + r - 1}{2}$) and
   uniquely maximized on the diagonal $\pi(i) = i$ (giving
   $E_{\max} = \sum_{i=0}^{r-1} \binom{e + 2i}{2}$, hence unique minimal
   $3$-adic valuation $v_3(H) = -4 \sum_{i=0}^{r-1} \binom{e + 2i}{2}$). In
   particular $H \ne 0$ for every sign sequence $\sigma \in \{\pm 1\}^{\mathbb{N}}$.

---

## Proof of (a5): $5^k$-flipped nonperiodic exclusions and $\mathbb{Z}_2$ injection

Fix $\mathrm{ref} \in \{0, 1\}$ and flip $b_j = 1 - \mathrm{ref}$ solely at
$j = 5^k$ ($k \ge 0$). For $k \ge 1$, put $n = 5^k$ and $m = 5^{k-1} + 1$.
Every index $j \in [m, n)$ has $b_j = \mathrm{ref}$, so with
$U := -\xi_{\mathrm{ref}}$ and
$\Delta := \sum_{j < m} (u_j(b_j) - u_j(\mathrm{ref}))$, the difference
$(\Delta + U) + \xi_b$ agrees with $0$ through $j = n - 1$ and begins at
$j = n$ with $\pm D_n$, whose $2$-adic valuation is $K_n + 10 + n > K_n + 1$.
Thus any odd-denominator rational follower $u/v$ (either sign of $u$, $v > 0$
odd, $H = \max(|u|, v)$) of prefix $n$ has
$v_2(u + v(\Delta + U)) \ge K_n + 1$. Since $3^{P_m} \Delta \in \mathbb{Z}$
and $|\Delta| \le \sum_{j \ge 0} |D_j| = O(1)$ uniformly in $m$, multiplying by
$3^{P_m + 41}$ gives a nonzero integer linear form in
$1, T_Q(z_1), \dots, T_Q(z_4)$ (nonzero because $U = -\xi_{\mathrm{ref}}$ is
the constant-reference combination of the four independent Tschakaloff values
of (a1)) of height $O(3^{P_m} H)$. Applying the exponent $< 16$ of (a1) gives

$$
\log_2 H \ge \frac{K_n}{16} - \alpha P_m - O(1)
= \left(\frac{3}{16} - \frac{2\alpha}{25}\right) n^2 - O(n).
$$

Using $3^{200} < 2^{317}$ certifies
$3/16 - 2\alpha/25 > 3/16 - 317/2500 = 607/10000 > 0$ (256-bit value
$0.0607029999... > 0$). Hence neither $5^k$-flipped bank is rational.

Unconditionally, if $b, b' \in \{0, 1\}^{\mathbb{N}}$ first disagree at index
$j$, then $\xi_b - \xi_{b'} = \pm D_j + \sum_{r > j} (u_r(b'_r) - u_r(b_r))$,
where $v_2(D_j) = K_j + 10 + j$ and every $r > j$ term has
$v_2 \ge K_r + 10 + r > K_j + 10 + j$. Hence $v_2(\xi_b - \xi_{b'}) = K_j + 10 + j$,
proving injectivity of $b \mapsto \xi_b$ from $\{0, 1\}^{\mathbb{N}}$ into
$\mathbb{Z}_2$.

---

## Proof of (a6): General affine-block projection and iff balance condition

With $d_i = d_0 + c i$, $g_{r j + s} = u_s + k_s j + e_s^{(a)} \ge 1$, and
common block sum $\sum_{s < r} e_s^{(a)} = E$, the block clocks
$P_j^* = B j + V \binom{j}{2}$ and $K_j^* = A_0 j + U \binom{j}{2}$ (with
$B = \sum_{s<r}(d_0 + c s)$, $A_0 = \sum_{s<r}(d_0 + c(s+1) + u_s) + E$,
$V = c r^2$, $U = c r^2 + \sum_{s<r} k_s$, $q = 3^V / 2^U$) are independent of
all choices. Unrolling the single-hop bridge over block $j$, the completed
binary shift before phase $s$ on tape $a$ is
$K_j^* + A_s + U_s j + \sum_{i < s} e_i^{(a)}$ and the ternary exponent after
phase $s$ is $P_j^* + B_s + (s + 1) c r j$ (where
$B_s = \sum_{i \le s}(d_0 + c i)$, $A_s = \sum_{i < s}(d_0 + c(i+1) + u_i)$,
$U_s = s c r + \sum_{i < s} k_i$). Multiplying by $2^{g_{r j + s}} - 1$ and
weighting by $\omega_a$ gives phase $s$'s exact contribution to the weighted
block-$j$ toll:

$$
q^{-\binom{j}{2}} C_s \Bigl(2^{u_s} W_{s+1} (2^{k_s} z_s)^j - W_s z_s^j\Bigr),
\qquad
C_s := \frac{2^{A_s}}{3^{B_s}},
\quad
z_s := \frac{2^{A_0 + U_s}}{3^{B + (s + 1) c r}},
\quad
W_s := \sum_a \omega_a 2^{\sum_{i < s} e_i^{(a)}}.
$$

If every $W_s$ ($0 \le s \le r$) is constant across allowed tuples, summing
over $j \ge 0$ collapses the weighted bank sum onto a selection-invariant
linear combination of $T_q$ values. Conversely, suppose the weighted bank sum
is selection-invariant. Changing only block $j$ between two allowed tuples
forces the two block-$j$ values to coincide for every $j \ge 0$. Dividing by
$q^{-\binom{j}{2}}$, the exponential bases $z_s$ and $2^{k_s} z_s$ are
pairwise distinct (different phases have distinct $v_3(z_s) = -(B + (s + 1) c r)$,
and within a phase $k_s > 0$ gives ratio $2^{k_s} \ne 1$), hence linearly
independent as sequences in $j$ by the Vandermonde determinant. At every phase
with $k_s > 0$, both $\Delta W_s = 0$ and $\Delta W_{s+1} = 0$; at $k_s = 0$,
$2^{u_s} \Delta W_{s+1} = \Delta W_s$. Since $W_0 = \sum_a \omega_a$ is fixed,
induction gives $\Delta W_s = 0$ for all $0 \le s \le r$.

Under balance, each phase with $k_s > 0$ contributes two nonzero terms
($W_s, W_{s+1} > 0$), and each phase with $k_s = 0$ merges into one positive
term since $2^{u_s} W_{s+1} - W_s = \sum_a \omega_a 2^{\sum_{i<s} e_i^{(a)}}(2^{g_{r j + s}} - 1) > 0$.
Thus exact arity is $m = r + \#\{s < r : k_s > 0\}$. Across phases
$0 < |v_3(z_s / z_{s'})| < c r^2 = v_3(q)$, and within a split phase the ratio
is $2^{k_s}$ ($v_3 = 0$), so all $m$ arguments are pairwise inequivalent modulo
$q^{\mathbb{Z}}$. Here $h(q) = \max(3^V, 2^U)$, giving
$\gamma = 1 - U / \max(\alpha V, U)$ (with $\gamma = 0$ when $2^U > 3^V$).
When $\gamma < \Gamma_m$, Väänänen–Wallisser (1989) SATZ gives irrationality of
the weighted bank sum (hence of at least one bank in every tuple) and the
uniform lower bound
$\max_a \log_2(M_a + 1) \ge K_n^* / (1 + \theta(m, 0, \gamma) + \varepsilon) - O(1)$.

---

## Proof of (b1): Direct stride-$p$ polynomial and exact-$E_*$ cutoff at $p = 5$

On the perturbed expanding ramp, block $i$ is $1^{d_i} 0^{24+i} 010$ with
$d_i = 64 + 2i + \epsilon_i$, $L_i = 91 + 3i + \epsilon_i$,
$s_i = 65 + 2i + \epsilon_i$. On shifted coordinates $Y_i = n_{c_i} + q$,
$1^{d_i}$ multiplies by $(3/2)^{d_i}$, $0^{24+i}$ adds $(2^{24+i} - 1) q$ and
divides by $2^{24+i}$, and $010$ sends $y \mapsto (3 y + 7 q)/8$. Composing
yields

$$
Y_{i+1} = S_i Y_i + q \tau_i,
\qquad
S_i = a b^i c^{\epsilon_i},
\quad
a = \frac{3^{65}}{2^{91}} > 4096,
\quad
b = \frac{9}{8},
\quad
c = \frac{3}{2},
\quad
\tau_i = U - V 2^{-i},
\quad
U = \frac{5}{4},
\quad
V = \frac{3}{2^{27}},
$$

with integer toll $2^{d_i} u_i$ where $u_i = 10 \cdot 2^{24 + i} - 3$. The
opposite-sign-cone transference $H_+/2 \le S_N \le H_+$
([[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]])
follows in two lines from Minkowski / planar lattice duality: any compatible
pair $(n, q)$ and opposite-sign certificate $(A, B)$ satisfy
$2^N \mid A n + B q > 0 \implies (A + B)(n + q) \ge 2^N$, while Gauss
reduction of $(1, -r_N), (0, 2^N)$ gives $H_+ H_- \le 2 \cdot 2^N$.

For periodic $\epsilon$ of period $p$, unrolling $m$ hops backward from
$Y_{J + p u}$ gives inverse tolls whose dependence on $u$ is a linear
combination of the $2m$ geometric modes $(2^{-e} b^{-k})^{p u}$ ($1 \le k \le m, e \in \{0, 1\}$),
since the window sum $\sum_{l=0}^{k-1} \epsilon_{J + p u + l}$ is constant in
$u$. Thus $P(X) = \prod_{k=1}^m \prod_{e=0,1} (3^{2 k p} X - 2^{p(3k - e)})$
annihilates all $2m$ toll modes in $F = P(E^p) Y_J$. Put
$T := p \sum_{k=1}^m \sum_{e=0,1}(3k - e) = p m(3 m + 2)$. At $u$, the
coefficient $P_u$ loses at most $3 p m u$ in $2$-adic valuation from $T$, paid
by the $3 p m u$ shift in $\prod_{l<m} S_{J + p u + l}^{-1}$, so
$v_2(F) \ge \nu := 91 m + 3(m J + \binom{m}{2}) + T$. Since all roots of $P$
are $\le 1$ and successive sampled states grow by $\ge (a b^J)^p$, the leading
term dominates on both axes with $\|P\|_1 \le 2^{2m} 3^{2 p m (m + 1)}$ and
$Y_t \ll 2^{\sigma t^2/2 + O(t)}$. Setting $J = x m + O(1)$ ($x > 0$) and
subtracting yields $\log_2 S_N \ge D_p(x) m^2 - O_p(m)$ with
$D_p(x) = 3 x + 3/2 - p \sigma - \frac{\sigma}{2}(x + 2 p)^2$. At $p = 4$,
$D_4(10) = 3.292449... > 3$; at $p = 5$, the unconstrained maximum
$9/(2\sigma) + 3/2 - 5(6 + \sigma) = -2.867353... < 0$ (and decreases in $p$).

For exact valuation $E_*$ on this unmodified raw filter: if $J = O(m)$, the
distinct binary valuations $p(3k - e)$ fix $v_2(P_u)$ uniquely by the sum of
the $u$ largest factor valuations; on an odd integral representative the $u = 0$
summand has exact valuation $\nu + (E_{J+m} - E_J) + d_{J+m}$, every $0 < u < 2m$
summand increases valuation by at least $2 p u$, and the $u = 2m$ summand has
excess $\ge 6 p m^2 - T - d_{J+m} > 0$ for large $m$, so the $u = 0$ valuation
is unique and exact, locking the gain at $D_p(J/m) m^2 + O_p(m) < 0$ for
$p \ge 5$. If $J / m \to \infty$, the slope has valuation $-c_{J + 2pm}$,
capping any guaranteed valuation at $N - c_{J + 2pm} = O_p(m J + m^2) = o(\sigma J^2/2)$,
again strictly negative for large $J/m$.

---

## Proof of (b2): Two-prime determinant for periodic jitter $p \le 17$ (pinned $x = 1/2$)

Let $\epsilon$ have period $p$, fix the uniform witness $x = 1/2$ with
$D = h = \lceil n/2 \rceil \ge 1$ ($n \ge 2$), and form
$\Delta := \det[Y_{D + p i + j}]_{0 \le i, j < n} \in \mathbb{Z}$ at prefix
length $N = c_{D + (p+1)(n-1) + h}$.

**1. Real nonvanishing with explicit $q = 0$ and $\delta > q$ control.** Put
$P_t := \prod_{k < t} S_k$ and extend $\epsilon$ periodically to define
$\delta := n_0 + q + q \sum_{k \ge 0} \tau_k / P_{k+1}$. For every nonzero
nonnegative compatible pair $(n_0, q)$ with $H = \max(n_0, q)$:

- On the axis $q = 0$, $n_0 > 0$, $Y_t = P_t n_0 = P_t \delta$ exactly, so the
  normalized error matrix is identically $E = 0$ and
  $\Delta = n_0^n (\prod_i P_{D+pi}/P_D)(\prod_j P_{D+j}) \det[b^{p i j}] > 0$.
- For $q > 0$, since $n_0 \ge 0$ and $\tau_k > 0$, we have $\delta > q$
  strictly, and because $S_k > 2$ and $0 < \tau_k < 5/4$,
  $|Y_t - P_t \delta| = q P_t \sum_{k \ge t} \tau_k / P_{k+1} \le \frac{5}{4} q < 2 q < 2 \delta$.

By periodicity, $P_{D + p i + j} = P_{D + p i} P_{D + j} b^{p i j} / P_D$.
Dividing row $i$ by $P_{D + p i}/P_D$ and column $j$ by $P_{D + j}$ gives
$\delta V + E$ with $V_{i j} = (b^{p j})^i$ and
$\|\delta^{-1} E\|_\infty \le n (2 q / \delta) / P_D < 2 n / P_D$. As in (a3),
$\|V^{-1}\|_\infty \le K_n := \sum_{j=0}^{n-1} \prod_{k \ne j} (1 + b^{p k})/|b^{p j} - b^{p k}| = O_p(1)$.
Because $D = \lceil n/2 \rceil \ge 1$ grows linearly with $n$, $2 n K_n < P_D$
for all $n \ge n_0(p)$ (and never encounters $D = 0$), giving
$\|\delta^{-1} V^{-1} E\|_\infty < 1$ and $\Delta > 0$ for all $n \ge n_0(p)$.
Also $0 \le Y_t \le 3 H P_t$ (as $a > 4096$), so the rearrangement inequality
gives $\Delta \le (3 H)^n n! \prod_{i=0}^{n-1} P_{D + (p+1)i}$, whose
$\log_2$ beyond $n \log_2 H$ is at most $W_p(1/2) n^3 + O_p(n^2)$ with
$W_p(x) = \frac{\sigma}{2}(x^2 + (p+1)x + (p+1)^2/3)$.

**2. Local divisibilities and exact cutoffs.** Unrolling $h$ steps forward (at
$2$) and backward (at $3$, using $D = h \implies t - h \ge 0$) gives two
geometric modes per order $k$: at $2$, $(2^{-1} b^{-k}, b^{-k})$ for
$1 \le k \le h$ with valuations $(3k - 1, 3k)$; at $3$, $(b^k, 2^{-1} b^k)$
for $0 \le k < h$ with valuations $(2k, 2k)$. Periodicity fixes the jitter
factors down each column. Note that the $-t$ term in $v_2(V 2^{-(t+k-1)})$ is
$O(n)$ per entry ($O(n^2)$ in $\Delta$), leaving the $n^3$ coefficient exact.
Applying the unit lower-triangular row eliminators $\prod_{a < i}(E_{\mathrm{row}} - \lambda_a^p)$
at $2$ and $3$ separately gives post-elimination entry bounds
$v_2 \ge \frac{3}{2} i(D + j) + (\frac{3p}{4} + \frac{3}{8}) i^2 - O_p(n)$ and
$v_3 \ge i(D + j) + (\frac{p}{2} - \frac{1}{4}) i^2 - O_p(n)$ (with remainder
shifts $3 h p j'$ and $2 h p j'$ paying for all removed base valuations).
Summing over the reverse permutation gives
$v_2(\Delta) \ge B_p(1/2) n^3 - O_p(n^2)$ and
$v_3(\Delta) \ge C_p(1/2) n^3 - O_p(n^2)$, where
$B_p(x) = \frac{3}{4} x + \frac{p}{4} + \frac{3}{8}$ and
$C_p(x) = \frac{x}{2} + \frac{2p + 1}{12}$.

Combining both divisors (or keeping only $v_2$ at $z = 0$) and absorbing
$n < n_0(p)$ into $-O_p(n)$ yields
$\log_2 H \ge M_p^{(z)}(1/2) n^2 - O_p(n)$ with
$M_p^{(z)}(x) := B_p(x) + z \alpha C_p(x) - W_p(x)$, concave in $p$. Using the
exact integer bracket $2^{1584962} < 3^{10^6} < 2^{1584963}$ (and verified to
256 bits in `flint.arb`):

- Binary-only ($z = 0$): $M_1^{(0)}(1/2) > 0$ and
  $M_8^{(0)}(1/2) = 0.0524406... > 0$ (all $1 \le p \le 8$ positive at
  $x = 1/2$), while $M_9^{(0)}(0) = 21/8 - 50\sigma/3 = -0.207083... < 0$ (with
  unconstrained vertex $< 0$).
- Two-prime ($z = 1$): $M_1^{(1)}(1/2) > 0$ and
  $M_{17}^{(1)}(1/2) = 5 + 19\alpha/6 - 469\sigma/8 = 0.0571947... > 1/20$ (all
  $1 \le p \le 17$ positive at $x = 1/2$), while
  $M_{18}^{(1)}(1/2) = 21/4 + 10\alpha/3 - 1561\sigma/24 = -0.518996... < 0$
  (with unconstrained vertex $< 1/2$).

Transfer to $\log_2 S_N$ holds directly via $S_N \ge H_+/2$ and constructively
by Gauss-reducing $(1, -r_N), (0, 2^N)$: if the shortest vector has same-sign
coordinates it gives cost $O(\sqrt{2^N})$; otherwise its quarter-turn gives a
compatible source of norm $s \gg H_+$, so the second basis vector has length
$O(2^N/s)$ and rounding $(R, R)$ with $R = 2(\|v_1\|_1 + \|v_2\|_1)$ produces
a strictly positive row of cost $O(2^N/s)$. At $n = 2, D = h = 1$ and
$\epsilon_i = \mathbf{1}_{p \mid i}$, exact row-0/row-1 elimination gives
certified $(p, N, v_2, v_3, g) = (2, 488, 165, 1, 49)$, $(3, 593, 166, 1, 43)$,
and $(4, 702, 168, 1, 38)$ (all verified directly against $4 K_2 < P_1$ and
exact determinant replay in [the evidence script](evidence/main.py)).

---

## Proof of (b3)–(b4): Complementary balanced pairs, 5-pair Bézout, and 9-pair gcd

Let $w_m = \epsilon_{2m} = 1 - \epsilon_{2m+1}$ ($E_{2m} = m$, pair length
$K_j = 6 j^2 + 180 j$). Composing two hops gives
$Y_{2m+2} = C Q^m Y_{2m} + q T_m(w_m)$ with $C = c a^2 b$,
$Q = b^4 = 3^8 / 2^{12}$, and
$T_m(w) = a b^{2m+1} c^{1-w} \tau_{2m} + \tau_{2m+1}$. For two entrances with
denominators $q, q'$, the sum $q' Y_{2m}(w) + q Y_{2m}(1 - w)$ has slope
$C Q^m$ and toll $q q' \sum_\rho d_\rho \rho^m$ with the four nonzero pairs
$(\rho, d_\rho) = (1, 2U), (1/4, -V), (b^2, \frac{5}{2} a b U), (b^2/4, -\frac{5}{2} a b V)$.

**1. Direct degree-$4m$ filter and VW 4-point measure.** Applying the primitive
integer polynomial of degree $4m$ with roots $\rho Q^{-k}$ ($1 \le k \le m$) at
pair index $m$ and unrolling $m$ further pairs gives positive leading-term
domination, inverse slope shift $12 m^2 + 6 m(m - 1) + 186 m$, root-norm cost
$8 \sigma m^2 + O(m)$, and height through pair $5m$ at most
$\log_2(H H') + 50 \sigma m^2 + O(m)$, yielding
$\log_2(H H') \ge (18 - 58\sigma) m^2 - O(m)$ at $6m$ pairs, with
$18 - 58\sigma = 8.1443499... > 8$.

For the $2$-adic infinite shifted source $\eta_w \in \mathbb{Z}_2$, iterating
backward gives $-\eta_w - \eta_{1-w} = \Phi = \sum_\rho (d_\rho/C) T_Q(\rho/(CQ))$.
At $Q = 3^8/2^{12}$, cross-group ratios have $\Delta v_3 = \pm 4 \not\equiv 0 \pmod 8$,
within-group ratios are $4^{\pm 1}$, and
$\gamma = 1 - 12/(8\alpha) = 1 - 6/(4\alpha) < 1/18 < \Gamma_4$ with printed
exponent $< 16$. Clearing the fixed denominators of
$q'(n + q) + q(n' + q') + q q' \Phi$ gives a nonzero integer linear form of
valuation $\ge K_j - O(1)$ and height $O(H H')$, so Väänänen–Wallisser (1989)
SATZ yields $\log_2(H H') \ge K_j/16 - O(1)$ and
$\max(\log_2 H, \log_2 H') \ge K_j/32 - O(1)$ uniformly (even denominators
included; axis pairs already cost $\ge 2^{K_j}$), so at most one of
$\eta_w, \eta_{1-w}$ is rational.

**2. 5-pair Thue–Morse Bézout and complete 512-word 9-pair gcd.** The odd part
of the pair toll is
$U_m(w) = 3^{68-w} 81^m(10 \cdot 2^{24} 4^m - 3) + 2^{94-w} 64^m(10 \cdot 2^{25} 4^m - 3)$,
which is coprime to $6$ and satisfies
$U_m(0) - 2 U_m(1) = 3^{67} 81^m u_{2m}$. Since $u_{2m+1} - 2 u_{2m} = 3$ and
$3 \nmid u_{2m}$, $\gcd(u_{2m}, u_{2m+1}) = 1$, forcing
$\gcd(U_m(0), U_m(1)) = 1$ for every $m \ge 0$. For fixed $w$, $U_{3j}(w)$
obeys the monic integral order-$4$ recurrence
$\prod_{s \in \{324, 81, 256, 64\}}(X - s^3) = 0$. On Thue–Morse,
$w_0 = w_3 = w_6 = w_9 = 0$ and $w_{21} = 1$, so any common divisor of
$U_0(w_0), U_3(w_3), U_6(w_6), U_9(w_9), U_{21}(w_{21})$ divides $U_{21}(0)$ by
the recurrence and $U_{21}(1)$ directly, hence equals $1$ (and symmetrically on
the complement). Combining the Bézout identity $\sum_m v_m U_m(w_m) = 1$ with
$2^{L_{2m} + L_{2m+1}} Y_{2m+2} - 3^{s_{2m} + s_{2m+1}} Y_{2m} = 2^{d_{2m}} U_m(w_m) q$
and $Y_0 = n + q$ represents $2^{d_*}(An + Bq)$ at identical discount using
only even checkpoints through hop $44$.

For all $512$ nine-pair words, set $V_m := U_m(0) U_m(1)$, a linear combination
of the nine bases $3^8\{1, 4, 16\}, 3^4\{64, 256, 1024\}, \{4096, 16384, 65536\}$.
Any common prime divisor $\ell$ of nine consecutive $U_m(w_m)$ is coprime to
$6$ and annihilates nine consecutive $V_m \pmod \ell$, hence every $V_m$ for
all $m \in \mathbb{Z}$ (the monic order-$9$ recurrence has invertible constant
mod $\ell$). Isolating the top base $X = 16 \cdot 3^8$ (whose coefficient is
$100 \cdot 2^{48} 3^{135}$) forces $\ell$ to divide $100$ or $X - s$ for one of
the other $8$ bases, restricting $\ell$ to $\{5, 7, 11, 13, 17, 29, 97, 113\}$.
Evaluating at $m = -12$ gives $U_{-12}(1) = A + D$ and $U_{-12}(0) = 3A + 2D$
with $A = 7 \cdot 3^{19}, D = 17 \cdot 2^{21}$, whose residues modulo these
eight primes are $(3, 3, 7, 2, 2, 9, 93, 79)$ and $(0, 6, 9, 12, 6, 28, 75, 40)$,
eliminating every prime except $\ell = 5$. Modulo $5$,
$U_m(0) \equiv 2(1 - (-1)^m)$ and $U_m(1) \equiv 4(1 + (-1)^m)$, forcing
$w_m = m \bmod 2$ (unique word `010101010`); at $m = 0$,
$U_0(0) \equiv 5 \pmod{25}$, completing the exact gcd classification
(`511 -> 1`, `1 -> 5`).

---

## Proof of (b5)–(b7): 3-hop/4-hop filters, metric/Sturmian/König bounds, and plateaus

**1. 3-hop representation and 4-hop uniform filter (b5).** Putting
$D_i := 2^{L_i} Y_{i+1} - 3^{s_i} Y_i = 2^{d_i} u_i q$, since
$u_1 - 2 u_0 = 3$ and $3 \nmid u_0$, Euclid gives $v_0 u_0 + v_1 u_1 = 1$, and
$2^{b_*} A Y_0 + (B - A) \sum_{i=0}^1 v_i 2^{b_* - d_i} D_i = 2^{b_*}(An + Bq)$
($b_* = \max(d_0, d_1)$) attains the exact discount of $(A, B)$ from
$Y_0, Y_1, Y_2$. For the adaptive filter
$F = 32 c^{\epsilon_0} Y_0 - 108 c^{\epsilon_1} Y_1 + 81 c^{\epsilon_2} Y_2$
built from $P(X) = (9X - 4)(9X - 8)$, the preweights $c^{\epsilon_i}$ cancel
the one-step perturbation and $P$ kills both toll modes, leaving three future
terms of valuations $162 + \epsilon_1 < 164 + \epsilon_2 < 167 + \epsilon_3$
(exact unique minimum $162 + \epsilon_1$), positive on both axes since
$Y_2 \ge a b Y_1$ and $a > 4096$. With $s = \epsilon_0 + \epsilon_1 + \epsilon_2$,
direct substitution in the recurrence bounds
$180 \cdot 4096^2 c^s < F(1, 1) < 185 \cdot 4200^2 c^s$, giving exact ceilings
$\lceil \log_2 F(1, 1) \rceil = (32, 33, 33, 34)$ for $s = 0, 1, 2, 3$, and
exact certified floors $[130, 129, 130, 130, 129, 129, 130, 129]$ across all
$8$ initial triples. At the first hop ($N = L_0 = d_0 + 27$, $N - d_0 + 1 = 28 < 64 \le d_0$),
any pair $(A, B)$ cheaper than $(2^{N - d_0}, 2^{N - d_0})$ obeys
$|A - B| < 2^{d_0}$ and $A \equiv B \pmod{2^{d_0}}$, forcing $A = B$ and hence
$v_2(r_N + 1) = d_0 \implies S_N = 2^{d_0 - 1}$.

**2. Metric, Kolmogorov, a.e. Sturmian, and König bounds (b6).** At any
precision $T$, two distinct primitive odd-denominator fractions $u_1/v_1, u_2/v_2$
matching the prefix satisfy $2^T \mid (u_1 v_2 - u_2 v_1) \ne 0$, so at most
one of each sign can satisfy $|u| + v \le 2^{(T - 1)/2}$. Because the two
choices $\epsilon_j \in \{0, 1\}$ diverge immediately after the shorter odd
run, a fixed fraction prescribes at most one decision at every later hop (and
likewise per balanced pair).

- *Independent fair jitter (or fair pairs):* Looking back
  $l = \lceil 4 \log_2(r + 2) \rceil$ hops from cut $r$ (earlier precision
  $T = N - O(r l)$ since $N \asymp r^2$), at most $2$ small primitive fractions
  exist at precision $T$, each surviving the next $l$ fair choices with
  probability $\le 2^{-l}$. Summing $2^{1 - l}$ over $r$ and applying
  Borel–Cantelli excludes primitive odd pairs of both signs of cost
  $\le 2^{(T - 1)/2}$ at all sufficiently large cuts $r$. Stripping common
  powers $2^j$ divides $N$ to $N - j$ while multiplying cost by $2^j$, and
  stripping odd gcds only reduces cost; monotonicity across intermediate
  precisions loses $O(r)$, giving both $\log_2 H_+, \log_2 H_- \ge N/2 - O(\sqrt{N}\log N)$
  a.s., and $H_+ H_- \le 2 \cdot 2^N$ yields
  $\log_2 S_N = N/2 + O(\sqrt{N}\log(N + 2))$ a.s.
- *Kolmogorov complexity:* If a primitive fraction of cost $\le 2^{(N_k - 1)/2}$
  survives to rank $r$, specifying $\epsilon_{<k}, k, r$, and its sign
  enumerates the unique fraction at precision $N_k$ and determines $\epsilon_{<r}$
  in $k + O(\log r)$ bits. Taking $k = \lfloor (\delta - \eta) r \rfloor$
  ($0 < \eta < \delta$) contradicts $K(\epsilon_{<r}) \ge (\delta - \eta/2) r$
  for large $r$; since $N_k / N_r \to (\delta - \eta)^2$ and
  $(\delta - \eta)^2/2 < 1$ survives even-factor stripping, letting
  $\eta \downarrow 0$ gives $\liminf N^{-1} \log_2 S_N \ge \delta^2 / 2$.
- *Golden Sturmian phases:* For $\gamma = (\sqrt{5} - 1)/2$, there are $k + 1$
  Sturmian words of length $k$. Each word of length $r$ corresponds to a phase
  interval whose endpoints include $\{-j \gamma \bmod 1 : 0 \le j < q\}$ for
  the largest Fibonacci denominator $q \le r$ ($q > r/2$). Since
  $|\gamma - a/q| < 1/q^2$, the points lie within $1/q$ of a uniform grid of
  mesh $1/q$, bounding every arc length by $3/q < 6/r$. Along dyadic ranks
  $r = 2^j$ with $k = \lfloor r / j^{1 + \eta/2} \rfloor$, the total measure of
  phases where any of the $\le 2(k + 1)$ early small fractions survives to rank
  $r$ is $\le 12(k + 1)/r$, which is summable in $j$. Borel–Cantelli, dyadic
  interpolation, even-factor stripping (using monotonicity of
  $c / (\log(M + 2))^{2 + \eta}$), and transference give
  $\log_2 S_N \gg_{\varphi, \eta} N / (\log(N + 2))^{2 + \eta}$ for a.e.
  $\varphi$ and (by countable intersection) every $\eta > 0$.
- *König criterion:* For fixed $H \ge 1$, the set of finite prefixes admitting
  a nonzero nonnegative compatible pair of cost $\le H$ is a computable
  prefix-closed binary tree. By König's lemma it is infinite iff it has an
  infinite branch; along any infinite branch some fixed nonzero pair repeats
  infinitely often (axes fail immediately after the first run), giving a fixed
  positive rational follower after canceling $\gcd$. Thus universal exclusion
  holds iff every cap-$H$ tree empties at some finite rank $R(H)$.

**3. Fractional-power and logarithmic near-critical plateaus (b7).** If a block
of length $L$ satisfies $2^L Y' = P Y + I q$ with $P$ odd, $P > 2^L$, and
$I > 0$, then $F := (P - 2^L) Y + I q$ obeys
$F' = (P - 2^L)(P Y + I q)/2^L + I q = (P / 2^L)((P - 2^L) Y + I q) = (P / 2^L) F$.
Iterating across $m$ consecutive copies yields $v_2(F_{\mathrm{start}}) \ge m L$,
and $F$ has positive entrance coefficients after any preceding history with
positive shifted rows.

On $d_i = 64 + \lfloor i^\theta \rfloor$ ($\theta \in (0, 1)$) or
$d_i = 64 + \lfloor \log_2(i + 1) \rfloor$, set
$L(d) = \lfloor \alpha(d + 1) \rfloor$ and $g(d) = L(d) - d - 3 > 0$, with
blocks $1^d 0^{g(d)} 010$. Each main clearance is
$3 d_{i+1} - 2(g(d_i) + 3) = (5 - 2\alpha) d_i + O(1) \to \infty$ (and
$< 5 d_i$), while the sole internal odd run has depth $1$ and is never pd, so
both families are formal `H1` tapes
([[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]). Each hop has
surplus $\{\alpha(d + 1)\} \in (0, 1)$, so every slope exceeds $1$ and
$Y_r(1, 1) \le (2 + 2 r) 2^{A_{c_r}}$. Because consecutive integer levels
separate on $\mathbb{R}/\mathbb{Z}$ by $\min(\alpha - 1, 2 - \alpha) > 0.415$
and adjacent plateau lengths have bounded ratios, $A_{c_i} \asymp i$ (hence
$A_{c_i} / d_i \to \infty$ and $A_{c_i} = o(i^2)$). Applying the repeated-block
certificate to a plateau of $m$ copies of depth $d$ starting at rank $r$ gives
paid $\log_2$ gain $m L(d) - A_{c_r} - O(d + \log(r + 2))$:

- For $d_i = 64 + \lfloor i^\theta \rfloor$: $r = \lceil k^{1/\theta} \rceil$,
  $m = \lceil (k + 1)^{1/\theta} \rceil - r \sim \theta^{-1} k^{1/\theta - 1}$,
  so $m L(d) = (\alpha/\theta + o(1)) r$ while $A_{c_r} < r$, giving gain
  $(\alpha/\theta - 1 - o(1)) r \to \infty$.
- For $d_i = 64 + \lfloor \log_2(i + 1) \rfloor$: $r = 2^k - 1$, $m = 2^k$,
  giving gain $(\alpha - o(1)) r \log_2 r \to \infty$.

Neither family admits a positive rational entrance. Exact finite witnesses
(`sqrt` at $d = 70$, ranks $36..48$, $N = 5341$, gain $1320$ bits; `log` at
$d = 69$, ranks $31..62$, $N = 6855$, gain $3393$ bits) and all six hostile
cycle controls (`-5`, `-17`, `23/5`, `187/5`, `3811/29`, `L13737` — every one
of which has bounded depth and zero net depth drift across a period, failing
all increasing-depth hypotheses) are verified in
[the evidence script](evidence/main.py). $\blacksquare$
