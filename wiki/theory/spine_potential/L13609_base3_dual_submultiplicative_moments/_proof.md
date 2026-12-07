---
name: theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_proof
desc: |
  Proof of L13609: finite abelian group cross-moment Cauchy-Schwarz,
  3-adic distributional recurrence, general-weight Base-3
  submultiplicativity, pair-moment bound, phase transition and
  zero-float b = 12 certification, 3-adic shell and 3-lift identities,
  and L13533 Clause (c) drop-in integration.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_proof

[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|..]]

***

Let $\alpha := \log_2 3$, $\theta := 1/\alpha$,
$H_2(p) := -p \log_2 p - (1 - p) \log_2(1 - p)$, and
$e(x) := e^{2\pi i x}$. Recall that for $y \in (0, 1)$,
$\sum_{r \bmod 3^b} G_{b, y}(r) = (y/(1 - y))^b$, so
$P_{b, y}(r) = \mathbb{P}(X_b(g) \equiv r \pmod{3^b})$ when
$g_1, \dots, g_b \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Geom}(1 - y)$
($\mathbb{P}(g_j = m) = (1 - y) y^{m - 1}$ for $m \ge 1$).

## Preliminaries

**Lemma 1 (Cross-moment Cauchy–Schwarz on a finite abelian group).**
For any finite abelian group $A$, integer $k \ge 1$, and nonnegative
$\gamma, \gamma' : A \to \mathbb{R}_{\ge 0}$,

$$\sum_{v \in A} \left(\sum_{u \in A} \gamma(u) \gamma'(u + v)\right)^k \le \bigl(B_k[\gamma]\, B_k[\gamma']\bigr)^{1/2}.$$

*Proof.* Expanding the $k$-th power gives
$\sum_{v \in A} \sum_{u_1, \dots, u_k \in A} \prod_{\ell=1}^k \gamma(u_\ell) \gamma'(u_\ell + v)$.
Substituting $u_\ell = z + o_\ell$ ($o_1 = 0$) and $z' = z + v$ yields
$\sum_{o \in A^{k-1}} s(o) s'(o)$, where
$s(o) := \sum_{z \in A} \prod_{\ell=1}^k \gamma(z + o_\ell)$ and
$s'(o)$ is defined identically for $\gamma'$. Cauchy–Schwarz gives
$\sum_o s(o) s'(o) \le (\sum_o s(o)^2)^{1/2} (\sum_o s'(o)^2)^{1/2}$,
and reversing the substitution gives $\sum_o s(o)^2 = B_k[\gamma]$.

**Lemma 2 (Exact $3$-adic distributional recurrence).** For $y \in (0, 1)$
and $a \ge 2$,
$X_a(g_1, \dots, g_a) \stackrel{d}{=} 2^{-g}(3 X_{a-1} + 1) \pmod{3^a}$
with $g \sim \mathrm{Geom}(1 - y)$ independent of $X_{a-1}$. Hence
$P_{a, y}(r) = 0$ for $3 \mid r$, and for every
$r \in (\mathbb{Z}/3^a\mathbb{Z})^\times$, putting
$\operatorname{pre}_a(u) := ((u \bmod 3^a) - 1)/3 \in \{0, \dots, 3^{a-1} - 1\}$
for $u \equiv 1 \pmod 3$,

$$P_{a, y}(r) = \sum_{\substack{g \ge 1 \\ (-1)^g \equiv r \pmod 3}} (1 - y) y^{g - 1} P_{a-1, y}\!\bigl(\operatorname{pre}_a(2^g r)\bigr). \tag{1}$$

*Proof.* Direct expansion gives
$2^{-g_1}(3 X_{a-1}(g_2, \dots, g_a) + 1) \equiv 2^{-g_1} + \sum_{j=1}^{a-1} 3^j 2^{-(g_1 + \dots + g_{j+1})} = X_a(g_1, \dots, g_a) \pmod{3^a}$,
with $g_1 \perp (g_2, \dots, g_a)$. For fixed $g \ge 1$,
$r' \mapsto 2^{-g}(3 r' + 1) \pmod{3^a}$ maps $\{0, \dots, 3^{a-1} - 1\}$
bijectively onto $\{r \bmod 3^a : r \equiv (-1)^g \pmod 3\}$ with
inverse $\operatorname{pre}_a(2^g r)$. Summing $(1 - y) y^{g - 1}$
over $g \ge 1$ yields (1).

## Proof of (a) (General-Weight Base-3 Submultiplicativity)

Put $G_t := G_t[w_1]$, $G_b := G_b[w_2]$, and
$G_{t+b} := G_{t+b}[w_1 \otimes w_2]$. For
$(g, h) \in \mathbb{Z}_{\ge 1}^t \times \mathbb{Z}_{\ge 1}^b$,

$$X_{t+b}(g, h) \equiv \sum_{j=1}^t 3^{j-1} 2^{-(g_1 + \dots + g_j)} + 3^t \cdot 2^{-(g_1 + \dots + g_t)} \sum_{\ell=1}^b 3^{\ell-1} 2^{-(h_1 + \dots + h_\ell)} \pmod{3^{t+b}}.$$

For each $g \in \mathbb{Z}_{\ge 1}^t$, write the first sum modulo
$3^{t+b}$ uniquely as $m(g) + 3^t \mu(g)$ with $0 \le m(g) < 3^t$ and
$\mu(g) \in \mathbb{Z}/3^b\mathbb{Z}$, and put
$\lambda(g) := 2^{-(g_1 + \dots + g_t)} \in (\mathbb{Z}/3^b\mathbb{Z})^\times$.
Writing residues modulo $3^{t+b}$ uniquely as $m + 3^t u$
($0 \le m < 3^t$, $u \in \mathbb{Z}/3^b\mathbb{Z}$) gives

$$G_{t+b}(m + 3^t u) = \sum_{\substack{g \in \mathbb{Z}_{\ge 1}^t \\ m(g) = m}} w_1(g)\, G_b\!\bigl(\lambda(g)^{-1}(u - \mu(g))\bigr).$$

Expand $B_k[G_{t+b}]$ with $d = e + 3^t v$ ($0 \le e < 3^t$,
$v \in \mathbb{Z}/3^b\mathbb{Z}$), $x_i = m_i + 3^t u_i$, and
$m_i + e = m_i' + 3^t \epsilon_i$ ($\epsilon_i \in \{0, 1\}$). By
Tonelli's theorem (nonnegativity and summability of $w_1, w_2$),

$$B_k[G_{t+b}] = \sum_{e=0}^{3^t - 1} \sum_{m_1, \dots, m_k = 0}^{3^t - 1} \sum_{\substack{g_i : m(g_i) = m_i \\ g_i' : m(g_i') = m_i'}} \left(\prod_{i=1}^k w_1(g_i) w_1(g_i')\right) \Sigma,$$

where $\Sigma := \sum_{v \bmod 3^b} \prod_{i=1}^k \Gamma_i(v)$,
$\Gamma_i(v) := \sum_{u \bmod 3^b} \gamma_i(u) \gamma_i'(u + v)$,
$\gamma_i(u) := G_b(\lambda(g_i)^{-1}(u - \mu(g_i)))$, and
$\gamma_i'(u) := G_b(\lambda(g_i')^{-1}(u + \epsilon_i - \mu(g_i')))$.
By $k$-fold Hölder's inequality over $v \in \mathbb{Z}/3^b\mathbb{Z}$
and Lemma 1 on $A = \mathbb{Z}/3^b\mathbb{Z}$,

$$\Sigma \le \prod_{i=1}^k \left(\sum_{v \bmod 3^b} \Gamma_i(v)^k\right)^{1/k} \le \prod_{i=1}^k \bigl(B_k[\gamma_i]\, B_k[\gamma_i']\bigr)^{1/(2k)}.$$

Because $\lambda(g_i)^{-1}, \lambda(g_i')^{-1} \in (\mathbb{Z}/3^b\mathbb{Z})^\times$
are units, each affine bijection $u \mapsto \lambda^{-1}(u - \mu)$
preserves $B_k$: $B_k[\gamma_i] = B_k[\gamma_i'] = B_k[G_b]$. Hence
$\Sigma \le B_k[G_b]$ uniformly. Summing over $g_i, g_i', m_i, e$ gives
$B_k[G_{t+b}] \le B_k[G_t] B_k[G_b]$. Specializing to $w_y$ gives
$B_{k, t+b}(y) \le B_{k, t}(y) B_{k, b}(y)$. At $b = 1$,
$G_{1, y}(0) = 0$, $G_{1, y}(1) = y^2 / (1 - y^2)$, and
$G_{1, y}(2) = y / (1 - y^2)$, so $\Gamma(0) = y^2(1 + y^2)/(1 - y^2)^2$
and $\Gamma(1) = \Gamma(2) = y^3/(1 - y^2)^2$, yielding the formula for
$B_{k, 1}(y)$.

## Proof of (b) (Base-3 Pair-Moment Bound)

Retaining $g = (1, \dots, 1)$ at $d = 0$ gives
$B_{k, b}(y) \ge y^{2 k b}$, so $F_{k, b}^{(3)}(y) \ge \log_2 y$ and
$p F_{k, b}^{(3)}(y) - \log_2 y \ge (p - 1)\log_2 y \ge 0$ for all
$p \in [0, 1]$. By clause (a), $B_{k, b}(y) \le B_{k, 1}(y)^b$, so
$\rho := B_{k, 1}(y) / B_{k, b}(y)^{1/b} \ge 1$ and
$C_{k, b}(y) = \rho^{(b - 1)/(2 k)} \ge 1$. For $a = 0$,
$|\mathcal{W}| \le 1$ gives
$\|c\|_k^{1/2} \le 1 < y^{-u} \le C_{k, b}(y) 2^{u(0 - \log_2 y)}$.

For $a \ge 1$, map each $w \in \mathcal{W}$ with ones at
$0 \le i_1 < \dots < i_a < u$ injectively to its reversed gap tuple
$g(w) = (g_1, \dots, g_a) \in \mathbb{Z}_{\ge 1}^a$ via
$g_1 := u - i_a$ and $g_j := i_{a + 2 - j} - i_{a + 1 - j}$
($2 \le j \le a$). Then $g_1 + \dots + g_a = u - i_1 \le u$ and

$$C(w) = \sum_{r=1}^a 2^{i_r} 3^{a - r} = \sum_{j=1}^a 3^{j-1} 2^{u - (g_1 + \dots + g_j)} \equiv 2^u X_a(g(w)) \pmod{3^a}.$$

Since $0 < y < 1$ and $g_1 + \dots + g_a \le u$, we have
$1 \le y^{-u} y^{g_1 + \dots + g_a}$, so
$\#\{w \in \mathcal{W} : 2^{-u} C(w) \equiv r \pmod{3^a}\} \le y^{-u} G_{a, y}(r)$
for every $r \bmod 3^a$. Grouping $x \in \mathbb{Z}$ by
$d \equiv 2^{-u} x \pmod{3^a}$ and using
$\sum_{x \mapsto d} c(x)^k \le (\sum_{x \mapsto d} c(x))^k$ gives
$\|c\|_k^k \le y^{-2 k u} B_{k, a}(y)$. Writing $a = b m + r$
($m \ge 0, 0 \le r \le b - 1$), clause (a) gives
$B_{k, a}(y) \le B_{k, b}(y)^m B_{k, 1}(y)^r = B_{k, b}(y)^{a/b} \rho^r \le B_{k, b}(y)^{a/b} \rho^{b - 1}$.
Taking the $(2k)$-th root and multiplying by $y^{-u} = 2^{-u\log_2 y}$
yields $\|c\|_k^{1/2} \le C_{k, b}(y) 2^{u(p F_{k, b}^{(3)}(y) - \log_2 y)}$.

## Proof of (c) (Phase Transition and Zero-Float $b = 12$ Separation)

**Part (c.1).** By Jensen's inequality on $\mathbb{Z}/3^b\mathbb{Z}$,
$B_{k, b}(y) \ge 3^{b(1 - k)} (\sum_r G_{b, y}(r))^{2k} = 3^{b(1 - k)} (y/(1 - y))^{2 k b}$.
Retaining $d = 0$ and the diagonal pairs $g = g'$ inside $G_{b, y}(r)^2$
gives $B_{k, b}(y) \ge (\sum_g y^{2(g_1 + \dots + g_b)})^k = (y^2/(1 - y^2))^{k b}$.
Taking $\log_2$ and dividing by $2 k b$ gives the two-branch lower
bound. The ratio of the diagonal branch to the flat branch is

$$\left[3^{k - 1}\!\left(\frac{1 - y}{1 + y}\right)^k\right]^b = \rho_k(y)^b,$$

so $T_b^{(k)}(y) \ge \rho_k(y)^b$. For $k = 1$,
$\rho_1(y) = (1 - y)/(1 + y) < 1$ on all of $(0, 1)$, so the flat
branch strictly dominates everywhere. For every $k \ge 2$ (indeed
every real $k > 1$), $\rho_k(y) = 1 \iff (1 + y)/(1 - y) = 3^{1 - 1/k}$,
with unique solution $y_k^* = \frac{3^{1 - 1/k} - 1}{3^{1 - 1/k} + 1} \in (0, 1)$.
256-bit `flint.arb` certifies
$y_2^* = 2 - \sqrt{3} = 0.26794919\dots < y_3^* = 0.35066702\dots < 1 - \theta = 0.36907024\dots < y_4^* = 0.39015224\dots$.

**Part (c.2).** Set $y = 8/25$, $p = 18/25$, $b = 12$
($n = 3^{12} = 531{,}441$), $S = 10^9$, $W = 10^8$, $M = 24$, and
exact integer weights $c_g := \lceil W(1 - y) y^{g - 1} \rceil$
($1 \le g \le M$). Construct nonnegative integer arrays $U_j$ on
$\mathbb{Z}/3^j\mathbb{Z}$ ($1 \le j \le 12$) inductively:
$U_1 = (0, \lceil S y/(1 + y) \rceil, \lceil S/(1 + y) \rceil)$
satisfies $S P_{1, y}(r) \le U_1[r]$; for $2 \le j \le 12$, bounding
the $g > M$ tail of (1) by
$y^M \max_{r'} P_{j-1, y}(r') \le (y^M / S) \max_{r'} U_{j-1}[r']$ and
setting $U_j[r] = 0$ ($3 \mid r$) and

$$U_j[r] := \left\lceil \frac{1}{W} \sum_{\substack{1 \le g \le M \\ (-1)^g \equiv r \pmod 3}} c_g \, U_{j-1}\bigl[\operatorname{pre}_j(2^g r)\bigr] \right\rceil + \left\lceil y^M \max_{r'} U_{j-1}[r'] \right\rceil \qquad (3 \nmid r)$$

preserves $S P_{j, y}(r) \le U_j[r]$ identically with pre-operation
64-bit overflow guards (`max_prev * sum(c_g) < 2^62`). At $j = 12$,
$\max_r U_{12}[r] \cdot \sum_r U_{12}[r] < 1.1 \times 10^{16} \ll P = 2^{61} - 1$,
so multiplying $f(X) = \sum_{r=0}^{n-1} U_{12}[r] X^r$ by
$f_{\mathrm{rev}}(X) = \sum_{r=0}^{n-1} U_{12}[n - 1 - r] X^r$ in
`flint.nmod_poly` modulo $P$ recovers the exact integer cyclic
autocorrelation $\bar{\Gamma}(d) \ge S^2 \sum_r P_{12, y}(r) P_{12, y}(r + d)$
with zero wraparound. Summing $\bar{B}_2 := \sum_{d \bmod n} \bar{\Gamma}(d)^2$
in arbitrary-precision integers gives
$B_{2, 12}(8/25) \le (\bar{B}_2 / S^4)(y/(1 - y))^{48}$, and 256-bit
`flint.arb` certifies

$$\frac{18}{25} F_{2, 12}^{(3)}\!\left(\frac{8}{25}\right) - \log_2\!\left(\frac{8}{25}\right) \le 0.604394791105 < 0.605450810560 \le H_2\!\left(\frac{18}{25}\right) - \frac{1}{4},$$

strictly below the infinite-$b$ Base-2 lower bound
$H_2(18/25) - 1/4 \le \inf_{b' \ge 1, z > 0}[F_{2, b'}(z) - \frac{18}{25}\log_2 z]$
(which follows from Jensen's inequality on $\mathbb{Z}/2^{b'}\mathbb{Z}$,
see `L13608(a)`) by $> 0.001056019455$ bits per step.

## Proof of (d) (Exact $3$-Adic Shell Decomposition and $3$-Lift Identity)

By Parseval on $\mathbb{Z}/3^a\mathbb{Z}$,
$T_a^{(2)}(y) = 3^a \sum_d (\sum_r P_{a, y}(r) P_{a, y}(r + d))^2 = \sum_{\xi \bmod 3^a} |\widetilde{\Phi}_a(\xi)|^4$.
Since $X_a(g_1, \dots, g_a) \equiv X_{a-1}(g_1, \dots, g_{a-1}) \pmod{3^{a-1}}$,
$\widetilde{\Phi}_a(3 \eta) = \mathbb{E}[e(\eta X_{a-1} / 3^{a-1})] = \widetilde{\Phi}_{a-1}(\eta)$.
Splitting $\mathbb{Z}/3^a\mathbb{Z}$ into $3\mathbb{Z}/3^a\mathbb{Z}$
and $(\mathbb{Z}/3^a\mathbb{Z})^\times$ yields
$T_a^{(2)}(y) = T_{a-1}^{(2)}(y) + U_a(y)$, giving
$T_a^{(2)}(y) = 1 + \sum_{j=1}^a U_j(y)$ by induction from
$T_0^{(2)}(y) = 1$.

For $a \ge 2$, Lemma 2 gives for every $\xi \in \mathbb{Z}/3^a\mathbb{Z}$:

$$\widetilde{\Phi}_a(\xi) = (1 - y)\sum_{g=1}^\infty y^{g - 1} e\!\left(\frac{\xi \cdot 2^{-g}}{3^a}\right) \widetilde{\Phi}_{a-1}\!\left(\xi \cdot 2^{-g} \bmod 3^{a-1}\right).$$

For $\xi = \tilde{\eta} + c \cdot 3^{a-1}$ ($c \in \{0, 1, 2\}$),
$\xi \cdot 2^{-g} \equiv \eta \cdot 2^{-g} \pmod{3^{a-1}}$ is
independent of $c$, while
$e(c \cdot 3^{a-1} \cdot 2^{-g} / 3^a) = e(c (-1)^g / 3)$ equals
$\omega^c$ for even $g$ and $\omega^{-c}$ for odd $g$. Hence
$\widetilde{\Phi}_a(\tilde{\eta} + c \cdot 3^{a-1}) = \omega^c A(\tilde{\eta}) + \omega^{-c} B(\tilde{\eta})$.
Replacing $\tilde{\eta}$ by $\tilde{\eta} + 3^{a-1}$ multiplies $A$ by
$\omega$ and $B$ by $\omega^{-1}$, leaving $|A|$ and $|B|$ invariant.
Expanding $|\omega^c A + \omega^{-c} B|^4 = (|A|^2 + |B|^2 + \omega^{2c} A \bar{B} + \omega^{-2c} \bar{A} B)^2$
and summing over $c \in \{0, 1, 2\}$ cancels all $\omega^{\pm 2c}, \omega^{\pm 4c}$
terms (since $3 \nmid 2, 4$), leaving

$$\sum_{c=0}^2 |\omega^c A + \omega^{-c} B|^4 = 3(|A|^2 + |B|^2)^2 + 6 |A|^2 |B|^2 = 3\bigl(|A|^4 + 4 |A|^2 |B|^2 + |B|^4\bigr).$$

Summing over $\eta \in (\mathbb{Z}/3^{a-1}\mathbb{Z})^\times$ proves
clause (d).

## Proof of (e) (Drop-In Integration into `L13533` Clause (c))

In
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
the Subspace Theorem (Clause (a)) and two-group projection (Lemmas
2.1–2.2) do not reference $S_k$. Sections 4–5 (Proposition 4.4, Lemma
5.1, Corollary 5.2, and the proof of Clause (c)) rely on $S_k$
($k \in \mathcal{K}$) solely through three properties:

1. $0 \le S_k^{\mathrm{dual}}(p) \le H_2(p) \le 1$ on $[0, 1]$, which
   holds by clause (b) ($p F_{k, b_3}^{(3)}(y) - \log_2 y \ge 0$) and
   $S_k^{\mathrm{dual}}(p) \le \frac{k + 1}{2 k} H_2(p) \le H_2(p) \le 1$;
2. the modulus of continuity
   $|S_k^{\mathrm{dual}}(p) - S_k^{\mathrm{dual}}(p')| \le \Lambda' |p - p'| + H_2(\min(|p - p'|, 1/2))$
   with
   $\Lambda' := 1 + \max(\max_{z \in \mathcal{Z}} |\log_2 z|, \max_{k \in \mathcal{K}, y \in \mathcal{Y}} |F_{k, b_3}^{(3)}(y)|)$,
   since each new branch $p \mapsto p F_{k, b_3}^{(3)}(y) - \log_2 y$
   is affine in $p$ and finite minima preserve the modulus;
3. the piece-pair bound
   $\|c\|_k^{1/2} \le C^* 2^{u S_k^{\mathrm{dual}}(a/u)}$ for every
   $\mathcal{W} \subset \{0, 1\}^u$ of fixed one-count $a$, with
   $C^* := \max((1 + z^*)^{b_2}, \max_{k \in \mathcal{K}, y \in \mathcal{Y}} C_{k, b_3}(y))$
   independent of $u$ and $a$, which holds by `L13533` Corollary 3.1
   together with clause (b).

Substituting $S_k^{\mathrm{dual}}$, $\Lambda'$, and $C^*$ verbatim into
`L13533` Sections 4–5 yields Clause (c) with $R_L^{\mathrm{dual}}(p_0)$
in place of $R_L(p_0)$. $\square$
