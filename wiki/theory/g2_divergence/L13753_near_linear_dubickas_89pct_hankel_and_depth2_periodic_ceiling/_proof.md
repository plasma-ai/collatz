---
name: theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_proof
desc: |
  Complete self-contained proof of L13753: master Hankel certificate,
  89.27%... fixed-suffix exclusion, inlined rounding/desubstitution/pairing
  for the near-linear 9/8 window and improved margin, bounded-bank regular
  cycles with denominator bound (L13737: q > 2^98) and L611 ESS bound,
  Evertse Thm 2 depth-2 periodic-stretch ceiling, depth-D census, VW
  moving-window quadratic defect exclusion, and aligned L10265 / two-place
  bounds.
tags: []
sources: []
created: 2026-12-10T01:25:00Z
updated: 2026-12-10T01:25:00Z
---

# theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_proof

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|..]]

***

This proof is self-contained in every elementary step and isolates each
external import explicitly: Clauses (a1), (a2), (a3), (a4)(1)–(2), (b1), (b3),
and (b5) are wholly zero-import; Clause (a4)(3) consumes `L13737`; Clause
(a4)(4) consumes `L611` (Evertse–Schlickewei–Schmidt 2002, Theorem 1.1);
Clause (b2) consumes Evertse (1984), Theorem 2 (read with $C > 0$, claims
checked, proof not verified, ineffective), with Clause (b2)(2) additionally
consuming `L683` (`FLOOR`); and Clause (b4) consumes Väänänen–Wallisser (1989),
SATZ (claims checked pp. 200–201, proof not read).

---

## Proof of (a)

### Part (a1): Master finite Hankel determinant exclusion certificate

Assume integers $H_0, \dots, H_{2 T}$ ($H_0 \neq 0$) satisfy
$Q H_{i+1} = L H_i + C b_i$ ($|b_i| \le B$, $\gcd(Q, L) = \gcd(C, Q) = 1$,
$L > Q \ge 2$, $\alpha = L/Q$) and $H_i = Z \alpha^i + E_i$
($1 \le Z \le X$, $|E_i| \le E$), and that all four strict inequalities of
(a1) hold.

1. **Divisibility and vanishing of $A_D, \dots, A_T$.** For $1 \le d \le T$,
   let $A_d := \det(H_{i+j})_{0 \le i, j < d}$ (using $H_0, \dots, H_{2 T - 2}$).
   Replacing columns $j = d - 1, \dots, 1$ right to left by
   $Q\,\mathrm{col}_j - L\,\mathrm{col}_{j - 1}$ multiplies the determinant by
   $Q^{d - 1}$ and makes every replaced column divisible by $C$; hence
   $C^{d - 1} \mid Q^{d - 1} A_d$, and $\gcd(C, Q) = 1$ gives
   $C^{d - 1} \mid A_d$. Independently, subtracting $\alpha$ times row $i - 1$
   from row $i$ (bottom to top for $i = d - 1, \dots, 1$) leaves row $0$ equal
   to $(H_0, \dots, H_{d - 1})$ and factors $(C/Q)^{d - 1}$ out of rows
   $1, \dots, d - 1$, leaving $(b_{i + j - 1})_{1 \le i < d,\, 0 \le j < d}$.
   Apply the unimodular column transform $V$ ($\det V = 1$, either identity
   with $\kappa = 1$ or right-to-left lag-$p$ differencing
   $\mathrm{col}_j \mapsto \mathrm{col}_j - \mathrm{col}_{j - p}$ for $j \ge p$
   with $\kappa = 2$). Each column of $V$ has $\ell_1$-norm at most $\kappa$,
   and every top-row entry obeys $|H_j| \le (X + E)\alpha^j \le (X + E)\alpha^{d - 1}$,
   so the transformed top row has Euclidean norm at most
   $\kappa\sqrt{d}(X + E)\alpha^{d - 1}$, while each of the $d - 1$ lower rows
   has Euclidean norm at most $W$ (or $W_d = B\sqrt{d}$ when $\kappa = 1$). By
   Hadamard's inequality and gate (i), for every $D \le d \le T$,
   $|A_d|/|C|^{d - 1} \le \kappa\sqrt{d}(X + E)(\alpha W/Q)^{d - 1} < 1$, so
   the integer $A_d / C^{d - 1}$ vanishes: $A_D = \dots = A_T = 0$.
2. **Berlekamp–Massey extension to shift $T - 1$.** Since $A_1 = H_0 \neq 0$,
   let $d < D$ be the largest index in $\{1, \dots, D - 1\}$ with $A_d \neq 0$.
   Inverting the leading $d \times d$ Hankel matrix yields a unique monic
   degree-$d$ rational polynomial $G(z) = z^d + \sum_{j = 0}^{d - 1} g_j z^j$
   such that $(G(S) H)_i = 0$ for $0 \le i \le d - 1$ ($S$ being forward shift).
   If $v \in [d, T - 1]$ were the least index with $(G(S) H)_v \neq 0$, then
   in the $(v + 1) \times (v + 1)$ matrix $A_{v + 1}$ (using $H_0, \dots, H_{2 v}$),
   replacing columns $j = v, v - 1, \dots, d$ by $\sum_{r = 0}^d g_r \mathrm{col}_{j - d + r}$
   leaves a $d \times (v + 1 - d)$ zero block in the top right and a
   $(v + 1 - d) \times (v + 1 - d)$ block in the bottom right that is zero
   above its antidiagonal and equals $(G(S) H)_v \neq 0$ along its antidiagonal.
   Thus $A_{v + 1} = \pm A_d ((G(S) H)_v)^{v + 1 - d} \neq 0$, contradicting
   either the maximality of $d$ (if $v + 1 < D$) or $A_D = \dots = A_T = 0$
   (if $D \le v + 1 \le T$). Hence $(G(S) H)_i = 0$ for all $0 \le i \le T - 1$.
   Applying $Q S - L$ and using $Q H_{i+1} - L H_i = C b_i$ ($C \neq 0$) gives
   $(G(S) b)_i = 0$ for all $0 \le i \le T - 2$ (using $b_0, \dots, b_{2 T - 3}$).
3. **Integral cofactor null vector $R$.** Form the $(T - 1) \times (d + 1)$
   matrix $U = (b_{i + j})_{0 \le i \le T - 2,\, 0 \le j \le d}$. Because
   $G$ annihilates the columns of $U$, $\operatorname{rank}(U V) = h \le d$.
   If $h = 0$ (all entries of $U$ vanish), take $R(z) := 1$ ($\|R\|_1 = 1 \le \mathcal{R}$).
   Otherwise choose $h$ linearly independent columns of $U V$, $h$ pivot rows
   spanning the row space of $U V$, and one extra column of $U V$. The signed
   $h \times h$ cofactors on those $h + 1$ columns form a nonzero integer null
   vector $w \in \mathbb{Z}^{d + 1}$ with $U V w = 0$ and, by Hadamard on the
   restricted $h$-row norms $\le W$, $\|w\|_\infty \le W^h$ and
   $\|w\|_1 \le (h + 1) W^h$. Setting $r_{\mathrm{vec}} := V w \neq 0$ gives a
   nonzero integer polynomial $R(z)$ of degree $\le d$ annihilating $b$ through
   $T - 2$, with $\|R\|_1 \le \kappa (h + 1) W^h \le \kappa D W^{D - 1} = \mathcal{R}$
   (since $h \le d \le D - 1$).
4. **Root removal at $\alpha = L/Q$.** If $R(\alpha) = 0$, then since
   $\gcd(Q, L) = 1$, Gauss's lemma gives $R(z) = (Q z - L) R_1(z)$ with
   $R_1 \in \mathbb{Z}[z] \setminus \{0\}$. By the triangle inequality,
   $(L - Q)\|R_1\|_1 \le \|Q z R_1 - L R_1\|_1 = \|R\|_1 \le \mathcal{R}$
   (hence $\|R_1\|_1 \le \mathcal{R}$). Put $u_i := (R_1(S) b)_i$ for
   $0 \le i \le T - 1$; then $Q u_{i+1} - L u_i = (R(S) b)_i = 0$ for
   $0 \le i \le T - 2$, so $Q^{T - 1} u_{T - 1} = L^{T - 1} u_0$. By
   $\gcd(Q, L) = 1$, $Q^{T - 1} \mid u_0$. Yet
   $|u_0| \le B \|R_1\|_1 \le B \mathcal{R} < Q^{T - 1}$ by gate (ii), forcing
   $u_0 = 0$ and hence $u_i = 0$ for all $0 \le i \le T - 1$. Repeating at most
   $d$ times yields a nonzero $R \in \mathbb{Z}[z]$ of degree $\le d$ with
   $R(\alpha) \neq 0$, $\|R\|_1 \le \mathcal{R}$, and $(R(S) b)_i = 0$ for
   $0 \le i \le T - 2$.
5. **Final contradiction at $K_{T - 1}$.** Put $K_i := (R(S) H)_i \in \mathbb{Z}$
   for $0 \le i \le T - 1$ (using $H_0, \dots, H_{T - 1 + d}$ with
   $T - 1 + d \le 2 T - 2$). Then
   $Q K_{i+1} - L K_i = C (R(S) b)_i = 0$ for $0 \le i \le T - 2$, so
   $Q^{T - 1} K_{T - 1} = L^{T - 1} K_0$ and $Q^{T - 1} \mid K_0$. Since
   $|K_0| \le \|R\|_1 \max_{0 \le j \le d} |H_j| \le \mathcal{R} (X + E) \alpha^d \le \mathcal{R} (X + E) \alpha^{D - 1} < Q^{T - 1}$
   by gate (iii), we obtain $K_0 = 0$ and hence $K_{T - 1} = 0$. On the other
   hand, $Q^d R(L/Q)$ is a nonzero integer, so $|R(\alpha)| \ge Q^{-d} \ge Q^{-(D - 1)}$.
   Expanding $H_{T - 1 + j} = Z \alpha^{T - 1 + j} + E_{T - 1 + j}$ gives
   $|K_{T - 1}| \ge Z \alpha^{T - 1} |R(\alpha)| - E \|R\|_1 \ge \alpha^{T - 1} Q^{-(D - 1)} - E \mathcal{R} > 0$
   by gate (iv), contradicting $K_{T - 1} = 0$.

### Part (a2): Fixed-suffix Hankel exclusion ($89.27\%...$ free-digit threshold)

With $P = 3^k > q_0 = 2^\ell$, $L = P^M$, $Q = q_0^M$, and
$c_w = \sum_{h = 0}^{M - 1} P^{M - 1 - h} q_0^h c(w_h)$, splitting a length-$M$
word $w = u v$ with fixed suffix $v$ of length $a$ gives
$c_{u v} = P^a c_u + q_0^{M - a} c_v = P^a c_u + t$. On $Q y' = L y + c_{u v}$,
multiplying by $L - Q$ and adding $(L - Q) t / (L - Q) = t$ yields
$Q((L - Q) y' + t) = L((L - Q) y + t) + (L - Q) P^a c_u$, i.e.
$Q H_{i+1} = L H_i + C b_i$ with $H = (L - Q) y + t$, $C = (L - Q) P^a$ (odd
because $L$ is odd and $Q$ is even), and $b_i = c_{u_i} \le c_{\max}(P^{M - a} - q_0^{M - a})/(P - q_0)$
(and $0 \le b_i \le 9^{M - a} - 8^{M - a}$ for binary macros $c(e) \in \{0, 1\}$).
On a fixed odd-denominator ($q_*$) positive orbit, multiply $H, C, Z, E$ by
$q_*$ (preserving $\gcd(C, Q) = 1$). Extending $b_j = 0$ past the window gives
$Z = H_0 + (C/L)\sum_{j \ge 0} b_j \alpha^{-j} \ge H_0 \ge 1$ and
$|E_i| \le C B / (L - Q) = q_* P^a B = O(P^M)$ for $B = \max(1, \lceil c_{\max} P^{M - a}/(P - q_0) \rceil)$
(or $B = 9^{M - a}$).

Because the first row of $A_d$ grows like $\alpha^{d - 1}$, the exponential
per-row ratio in gate (i) is
$\alpha B / Q \asymp P^{2 M - a} / q_0^{2 M} = 2^{(2 M - a) k \log_2 3 - 2 M \ell}$.
Strict exponential decay requires
$a / M > \tau_H(k, \ell) := 2(1 - \ell/(k \log_2 3))$, i.e. free-digit fraction
strictly below $1 - \tau_H(k, \ell) = 2\ell/(k\log_2 3) - 1$. Evaluating at
$(k, \ell) = (2, 3), (3, 4), (5, 7)$ gives the three displayed thresholds.

**Simultaneous onset.** Suppose $\alpha B / Q \le 2^{-\gamma M}$ ($\gamma > 0$),
$X, E \le 2^s$ ($s \ge 1$), $D = 4 + \lceil 8(s + 1)/(\gamma M) \rceil$,
$A \ge 6$ integral with $(P/q_0)^{A - 1} > q_0^4$, and $T = A D \le 2^{\gamma M / 2}$.
Since $\alpha > 1$ and $B \ge 1$, $\alpha B / Q \le 2^{-\gamma M}$ forces
$2^{\gamma M} \le Q = 2^{\ell M}$ (so $\gamma < \ell$) and
$W = B\sqrt{T} \le B \cdot 2^{\gamma M / 4} < Q / \alpha < Q$, hence
$B, \alpha, W < Q$ and $\alpha W / Q \le 2^{-3\gamma M / 4}$. Then:

- Gate (i): $\log_2(\sqrt{d}(X + E)(\alpha W / Q)^{d - 1}) \le (s + 1) + \frac{1}{4}\gamma M - \frac{3}{4}\gamma M (D - 1) < 0$
  for all $D \le d \le T$ (since $D - 1 \ge 3 + 8(s + 1)/(\gamma M)$).
- Gate (ii): $\mathcal{R} = D W^{D - 1} < Q \cdot Q^{D - 1} = Q^D \le Q^{2 D}$
  (even $D \le T \le Q$, so $\mathcal{R} \le Q^{2 D}$), hence
  $B \mathcal{R} \le Q^{2 D + 1} < Q^{T - 1}$ (as $T = A D \ge 6 D > 2 D + 2$).
- Gate (iii): since $\log_2(Q^D) = \ell M D \ge 8(\ell/\gamma)(s + 1) > s + 1$,
  $X + E \le 2^{s + 1} \le Q^D$, so $(X + E)\alpha^{D - 1}\mathcal{R} \le Q^{4 D} < Q^{T - 1}$.
- Gate (iv): $E \mathcal{R} Q^{D - 1} \le Q^{4 D} < \alpha^{(A - 1) D} \le \alpha^{T - 1}$
  since $\alpha^{A - 1} = (P/q_0)^{M(A - 1)} > q_0^{4 M} = Q^4$.

At entrance time $N$, $y_N \le (y_0 + c_{\max}/(P - q_0))(P/q_0)^N$ gives
$s = O(N + M)$. For $a/M \ge \tau_H + \eta$, picking $0 < \gamma < \eta \log_2 P$
and $K \log_2 N \le M = O(\log N)$ with $K > 2/\gamma$ satisfies
$T = O(N/M) \le 2^{\gamma M / 2}$ eventually, and $2 T M = O_{\eta, P, q_0}(N)$.
For any common cyclic contiguous interval, shifting the block grid to its right
endpoint loses at most one block. More generally, any reference $t$ and odd
$g \mid (c_w - t)$ gives $C = (L - Q) g, b = (c_w - t)/g$ (checking $Z \ge 1$
if $b$ is signed). Conversely, flipping free binary position $h$ changes $c_w$
by $9^{M - 1 - h} 8^h$ (odd part $9^{M - 1 - h}$), so two suffixes differing in
the last bit ($h = M - 1$) destroy any universal factor $3$, and an alternating
fixed/free mask fixes half the digits with longest cyclic fixed run $1$.

### Part (a3): Near-linear $9/8$ exceedance window, improved margin, and symbolic obstruction

**1. Sparse lag-$p$ certificate.** Suppose $2 T$ aligned $m$-blocks consist of
at most $h + 1$ pieces each periodic of period dividing $p$ (with arbitrary
phase changes at the $\le h$ cuts). A pair $(b_i, b_{i - p})$ can differ only
if one of the $\le h$ cuts lies in $(i - p, i]$, which happens for at most
$h p$ indices $i$ across the entire interval. Since $b_i \in \{-1, 1\}$,
$|b_i - b_{i - p}| \le 2$, while the first $p$ entries of any row have square
sum $\le p$; thus every lag-$p$-differenced row of width $\le T$ in $A_d$ or
$U$ satisfies $W^2 \le p + 4 h p$. Take $m \ge 16$, $s \ge 4 m$,
$D = \lceil s/m \rceil + 3$, $T = 64 D$, $L = 9^m$, $Q = 8^m$, $X = 2^s$,
$E = B = 1$, and suppose $(1 + 4 h) p \le 2^{2 m}$ (so $W \le 2^m$). From
$9^4 = 6561 < 8192 = 2 \cdot 8^4$ and $9^8 = 43{,}046{,}721 > 33{,}554{,}432 = 2 \cdot 8^8$,
we have $2^{m/8} < \alpha = (9/8)^m < 2^{m/4}$. Thus $\alpha W / Q < 2^{-7 m / 4}$,
and using $\frac{1}{2} \log_2 d < d$ (which eliminates any upper bound on $T$
relative to $2^{2 m}$):

- Gate (i): $\log_2(2\sqrt{d}(2^s + 1)(\alpha W / Q)^{d - 1}) < 2 + s + d - \frac{7}{4} m(d - 1) < 0$
  for $D \le d \le T$, since $s \le m(d - 3)$ and $m \ge 16$.
- Gate (ii): $\mathcal{R} = 2 D W^{D - 1} \le 2 D \cdot 2^{m(D - 1)} \le 2^{(m + 1) D} \le 2^{5 m D / 4}$
  (using $2 D \le 2^D \cdot 2$ and $m \ge 16$, in fact $2 D \le 2^{m + D} \le 2^{(m/4) D}$
  for $D \ge 7$), so $B \mathcal{R} < 2^{3 m(T - 1)} = Q^{T - 1}$.
- Gate (iii): $\log_2((2^s + 1)\alpha^{D - 1}\mathcal{R}) < (s + 1) + \frac{m}{4}(D - 1) + \frac{5 m D}{4} < 3 m D < 3 m(T - 1) = \log_2(Q^{T - 1})$.
- Gate (iv): $\log_2(\alpha^{T - 1}) > m(64 D - 1)/8 > (3 + 5/4) m D \ge \log_2(E \mathcal{R} Q^{D - 1})$.

Hence (a1) excludes the $2 T$ blocks.

**2. Inlined finite rounding, endpoint desubstitution, and pairing lemma.**
Assume toward contradiction that $\|\theta\lambda^i\| \le B_D + \delta_N$ for
all $i \in [N, U]$, where $N \ge 2^{16}$, $16\theta\lambda^N \ge 4$,
$16\theta \le \lambda^N$, and $\delta_N = P(r) r^{3 M} / 288$ (note
$B_D + \delta_N < 1/16$). For each $i \in [N, U]$, let $n_i$ be the nearest
integer to $\theta\lambda^i$, $e_i := \theta\lambda^i - n_i \in (-1/16, 1/16)$,
$d_i := \mathbf{1}_{e_i < 0}$, and $a_i := 1 - 2 d_i \in \{-1, 1\}$. Then
$9 e_i - 8 e_{i+1} = 8 n_{i+1} - 9 n_i \in \mathbb{Z}$ has magnitude strictly
less than $17/16 < 2$. If $e_i, e_{i+1}$ have the same sign (including $0$),
$|9 e_i - 8 e_{i+1}| < 9/16 < 1$ forces $9 e_i - 8 e_{i+1} = 0 = d_{i+1} - d_i$
(and if $e_i = 0$ then $e_{i+1} = 0$ too, and conversely). If they have
strictly opposite signs, $9 e_i - 8 e_{i+1}$ has the sign of $e_i$ and
magnitude in $(0, 2)$, forcing $9 e_i - 8 e_{i+1} = \pm 1 = d_{i+1} - d_i$.
Setting $H_i := 16 n_i + a_i = 16 n_i - 2 d_i + 1$ and
$E_i := H_i - 16\theta\lambda^i = a_i - 16 e_i$, we obtain

$$
8 H_{i+1} = 9 H_i - a_i, \qquad |E_i| \le 1, \qquad a_i E_i = 1 - 16 |e_i|.
$$

From $16\theta\lambda^N \ge 4$ and $|E_i| \le 1$, $H_i > 1$ increases strictly
on $[N, U]$, and from $16\theta \le \lambda^N$ we have
$H_j \le 1 + \lambda^{2 j} \le 2^{j/2}$ (since $\lambda^5 < 2$ and $j \ge 16$),
so $\log_2 H_j \le j/2$.

For dyadic $m = 2^j$, define the Thue–Morse signs
$t_h := (-1)^{\operatorname{popcount}(h)}$ and
$c_m := \sum_{h = 0}^{m - 1} t_h r^h = \prod_{u = 0}^{j - 1} (1 - r^{2^u})$.
On an aligned interval of complete $m$-blocks of signs
$b_i(t_0, \dots, t_{m - 1})$ ($b_i \in \{-1, 1\}$), set $x := r^m$ and
$W_i := 9 E_i / c_m$. Summing $8 E_{i+1} = 9 E_i - a_i$ across one $m$-block
gives $E_i = \frac{1}{9} b_i c_m + r^m E_{i + m}$, i.e.
$W_i = b_i + x W_{i + m}$, and at block start $i$ (where $a_i = b_i$) the
radius hypothesis $16 |e_i| \le 16(B_D + \delta_N) = 1 - (1 - \eta) P(r)/9$
with $\eta := 144 \delta_N / P(r) = r^{3 M}/2$ and $P(r) = c_m P(x)$ yields

$$
W_i = b_i + x W_{i + m}, \qquad b_i W_i \ge (1 - \eta) P(x).
$$

For every $x \in (0, 1)$, the normalized Thue–Morse suffix sum
$F_h^{\mathrm{TM}}(x) := t_h \sum_{u \ge 0} t_{h + u} x^u$ satisfies
$F_h^{\mathrm{TM}}(x) \ge P(x)$: at even $h = 2 q$, pairing $t_{2 u + 1} = -t_{2 u}$
gives $F_{2 q}^{\mathrm{TM}}(x) = (1 - x) F_q^{\mathrm{TM}}(x^2)$; at odd
$h = 2 q + 1$, pairing every subsequent even-odd block gives
$F_{2 q + 1}^{\mathrm{TM}}(x) \ge 1 - (1 - x)\sum_{u \ge 0} x^{2 u + 1} = \frac{1}{1 + x} > P(x)$
(since $P(x) = \frac{1 - x}{1 + x}(1 + x)(1 - x^2)\cdots < \frac{1}{1 + x}$).
Iterating the even reduction proves $F_h^{\mathrm{TM}}(x) \ge P(x)$ for all
$h \ge 0$.

Now let $m \le M/2$, so $\eta = r^{3 M}/2 < (r^m)^6 = x^6$. If a normalized
block-sign prefix starting at $i$ agrees with $t_0, \dots, t_{h - 1}$ ($h \le 6$)
and has $-1$ where $t_h = +1$, then comparing $b_i W_i$ to $P(x) = \sum_{u \ge 0} t_u x^u$
up to index $h$ yields

$$
P(x) - b_i W_i = x^h \bigl(F_h^{\mathrm{TM}}(x) + b_{i + h m} W_{i + h m}\bigr)
\ge x^h (2 - \eta) P(x) > \eta P(x),
$$

contradicting $b_i W_i \ge (1 - \eta) P(x)$. Consequently, the three normalized
patterns $+---$ ($h = 3$), $+--+--$ ($h = 5$), and $+--+-+-$ ($h = 6$) are
forbidden anywhere inside the supplied complete $m$-blocks.

*Pairing lemma.* On an interval $[v, R)$ of complete $m$-blocks, let $l \ge 1$
be the length of the initial constant block-sign run. Then starts $v$ and
$v + m$ have $(l - 1) m$ identical underlying signs, so subtracting the
recurrence $8 H_{i+1} = 9 H_i - a_i$ gives $8^{(l - 1) m} \mid (H_{v + m} - H_v)$;
since $0 < H_{v + m} - H_v < H_{v + m} \le 2^{(v + m)/2}$, we obtain
$3(l - 1) m \le (v + m)/2$. Thus whenever $R - v > v/6 + 3 m$, the initial run
cannot fill $[v, R)$. Immediately after the initial run, if an equal adjacent
block-sign pair occurs, its first occurrence is preceded by the opposite sign
(forming normalized $+--$). Applying the three forbidden patterns repeatedly
forces the next equal adjacent pair (whenever $6$ subsequent blocks lie inside
$[v, R)$) to start either $2$ or $4$ positions later (after $+--+$, $+--+-+$,
or $+--+--$ forbidden, etc.), again preceded by its opposite sign and at the
same parity! Hence all equal adjacent pairs up to the last $8$ discarded
$m$-blocks have the same starting parity. Starting at $v' \in \{v + l m, v + (l + 1) m\}$
(discarding at most $10 m$ macro digits on the right, including any incomplete
final pair) pairs opposite signs into complete $2 m$-blocks on $[v', R')$ with
$v' \le v + (l + 1) m \le \frac{7}{6} v + 3 m$ and $R' \ge R - 10 m$.

**3. Milestone charging for the near-linear window and improved margin.**
Start at $[N, U]$. Running $4$ ordinary pairing steps reaches scale $m = 16$ at
start $s_0 \le (7/6)^4 N + 64 < 3 N$, with right-end loss $< 10 M$ across all
levels up to $M$. Now iterate milestones $m \mapsto m' = \min(2^m, M) = m p$
($p$ dyadic, $m p \le 2^m$) for $g = g(N) = O(\log^*\!\log N)$ groups. In a
group starting at $s$ with scale $m$, each intermediate pairing at scale
$t = 2^r m$ ($1 \le 2^r < p$) discards an initial run of identical $t$-blocks
plus at most one extra $t$-block; viewed as $m$-blocks, every discarded prefix
is a piece of period dividing $t/m \mid p$ (and stays on the $m$-grid). If the
cumulative starts within the group reach $s + 2 T m$ (with $D = \lceil s/m \rceil + 3$,
$T = 64 D$), stop at the first crossing; the $2 T$ initial $m$-blocks contain
at most $2 \log_2 p$ pieces (at most $2$ per intermediate scale), so taking
$h := 2 \log_2 p$ gives
$(1 + 4 h) p \le (1 + 8 m) 2^m / m \le 2^{2 m}$ for all $m \ge 16$,
contradicting the sparse certificate above! Therefore the group exits at start
$s' < s + 2 T m \le s + 128(s + 4 m) \le 257 s < 300 s$. Across $j < g$
groups, $s \le 3 N \cdot 300^j$ and $R - v > v/6 + 3 t$ holds throughout.

At scale $M$, the start satisfies $s \le 3 N \cdot 300^g$, and the block
recurrence has $L = 9^M, Q = 8^M$, odd
$C = -\sum_{h = 0}^{M - 1} 9^{M - 1 - h} 8^h t_h$, $Z = 16\theta\lambda^s \in [1, 2^s]$,
and $|E_j| \le 1$:

- *Standard margin ($2^M \ge 1024 N$, $U = 1000 \cdot 300^g (3 N + 100 M)$):*
  Applying (a1) with $\kappa = 1$, $D_A = \lceil s/M \rceil + 2$, $T_A = 64 D_A$
  ($2 T_A M \le 128(s + 3 M) < U - 10 M - s$), $W_d = \sqrt{d}$, and
  $T_A \le 2^{2 M}$ yields the contradiction, proving an exceedance in $[N, U]$.
  Chaining windows starting one index past each endpoint increases $\log$ time
  by $O(1 + g(X))$ per step, giving $\gg_\theta \frac{\log X}{1 + \log^*\!\log X}$
  exceedances in $[1, X]$.
- *Improved margin ($N > 2^{36}$, $2^{9 M} \ge N^2$, $U' = 3000 \cdot 300^g (3 N + 100 M)$):*
  Because $N > 2^{36}$, $N^2 > 2^{72} = 2^{9 \cdot 8}$, so the least power of
  $2$ with $2^{9 M} \ge N^2$ satisfies $M \ge 16$ AND $2^{9(M/2)} < N^2$, i.e.
  strictly $M < \frac{4}{9} \log_2 N$, which gives
  $r^{3 M} > r^{(4/3)\log_2 N} = N^{-(4/3)\log_2(9/8)}$. All sparse milestone
  steps are unchanged (using $M \ge 16$ and $4 M \le N$). At the final scale
  $M$, take $\kappa = 1$, $D = 4 + \lceil 8(s + 1)/M \rceil$, $T = 64 D$,
  $W = \sqrt{T}$, $B = E = 1$, $X = 2^s$, under $\log_2 T \le 5 M$ (which
  holds eventually since $\log_2 T \le \log_2 N + O(1 + g) \le \frac{9}{2} M + o(M)$)
  and $2 T M \le 1024(s + 1) + 640 M < U' - 10 M - s$. Then
  $\alpha W / Q < 2^{M/4 + 5 M/2 - 3 M} = 2^{-M/4}$; gate (i) has log
  $\le (s + 1) + \frac{5}{2} M - \frac{1}{4} M(D - 1) < 0$ (using $s \ge 4 M$
  and $D - 1 \ge 3 + 8(s + 1)/M$); $\mathcal{R} = D W^{D - 1} \le 2^{3 M D}$
  (as $D \le 2^{M/2 D}$ and $W \le 2^{5 M/2}$), giving $B \mathcal{R} < Q^{T - 1}$,
  $(2^s + 1)\alpha^{D - 1}\mathcal{R} < 2^{4 M D} < Q^{T - 1}$, and
  $\alpha^{T - 1} > 2^{(64 D - 1) M / 8} > 2^{6 M D} \ge E \mathcal{R} Q^{D - 1}$.
  All four gates of (a1) close, proving the improved exceedance.

**4. Symbolic fixed-radius obstruction.** For any infinite sign tape
$a \in \{+1, -1\}^{\mathbb{N}}$, $F_i(x) = a_i \sum_{j \ge 0} a_{i + j} x^j$
and $e_i := a_i(9 - F_i(r))/144$ obey the exact bounded solution of
$9 e_i - 8 e_{i + 1} = (a_i - a_{i + 1})/2 = d_{i + 1} - d_i$ (where
$d_i = \mathbf{1}_{a_i = -1}$): indeed
$9 e_i - 8 e_{i + 1} = \frac{1}{16}(9 a_i - 8 a_{i + 1} - a_i F_i(r) + r a_{i + 1} F_{i + 1}(r)) = \frac{1}{16}(9 a_i - 8 a_{i + 1} - a_i) = \frac{a_i - a_{i + 1}}{2} = d_{i + 1} - d_i$.
On $\{+-, -+\}^\infty$, every even start has
$F_{2 i}(r) = (1 - r) F_i^{\mathrm{block}}(r^2) \ge (1 - r)(1 - \sum_{k \ge 1} r^{2 k}) = (1 - r)\frac{1 - 2 r^2}{1 - r^2} = -\frac{47}{153}$,
and every odd start has $F_{2 i + 1}(r) \ge \frac{1}{1 + r} = \frac{9}{17}$,
giving $|e_i| \le \frac{9 + 47/153}{144} = \frac{89}{1377} = 0.064633260711692... < \frac{7}{100} < \frac{1}{8} < \frac{1}{2}$.
Even at sites where $F_i(r) < 0$ (so $|e_i| > 1/16$), we still have
$|e_i| < 1/8 < 1/2$ and $\operatorname{sgn}(e_i) = a_i$, so $9 e_i - 8 e_{i + 1} = d_{i + 1} - d_i$
remains valid with nearest-integer rounding. More generally, for any $B > B_D$
and dyadic $m$ with $r^m/(1 - r^m) < 144(B - B_D)$, arbitrary signs on
Thue–Morse $m$-blocks give $F_{k m}(r) \ge c_m(1 - r^m/(1 - r^m)) \ge P(r) - r^m/(1 - r^m)$
at block starts and $F_i(r) \ge P(r)$ at every non-block start (applying the
even reduction until the first odd start, where $1/(1 + x) > P(x)$). Finally,
for each of $+---, +--+--, +--+-+-$ and each radius $B \in \{7/100, 8/100, 9/100, 10/100\}$,
backward propagation $e_i = (8 e_{i+1} + d_{i+1} - d_i)/9$ from terminal error
$-3/50$ (or midpoint of the exact propagated interval) yields valid signs with
$|e_i| < B$, and lifting $n_0 \equiv -9^{-h} c_{\Delta d} \pmod{8^h}$ gives an
explicit rational $\theta = n_0 + e_0 > 0$.

### Part (a4): Bounded-bank regular finite-prime counterexamples, denominator bound, and ESS bound

**1. Construction of bounded-bank regular cycles.** Fix $m_* > 1$ coprime to
$6$, let $h := \operatorname{ord}_{m_*}(2) \ge 2$, $e_p := v_p(2^h - 1) \ge v_p(m_*)$
for $p \mid m_*$, and $D_* := \prod_{p \mid m_*} p^{e_p + 1}$. Choose an
integer $E_* \ge 2$ divisible by $\operatorname{ord}_{D_*}(2)$ and
$\operatorname{ord}_{D_*}(3)$. Set $b := 64\log_2(3/2) \in (37, 37.5)$, take
$J := E_*^t$ (large $t$), and choose $S \equiv 1 \pmod{E_*}$ in the interval
$\frac{2^{-64}}{35} \le \Delta_0 := \frac{S}{J} - b \le \frac{2^{-64}}{34}$
(which contains arbitrarily many such $S$ as $t \to \infty$, with $\gcd(J, S) = 1$).
Form the mechanical gap word $g_i := \lfloor (i + 1) S/J \rfloor - \lfloor i S/J \rfloor \in \{37, 38\}$
($0 \le i < J$). Since $S/J - 37 \in (0, 1/2)$, all $38$s are isolated and the
count of internal $37, 38$ pairs is $S - 37 J - O(1) \to \infty$.

Allowing at most one swap $37, 38 \mapsto 38, 37$ per $J$-block raises at most
one prefix sum by $1$, keeping prefix discrepancy in $(-1, 1]$ and any
$t$-block interval gap-sum discrepancy in $(-2, 2)$. Writing
$x_i = 2^{64} m_i - 1$ at each anchor, the block $1^{64} 0^g$ acts on banks by
$m_{i+1} = A_g m_i + d_g$ with $A_g = 3^{64}/2^{64 + g}$ and
$d_g = 2^{-64}(1 - 2^{-g})$. Every product of $t$ consecutive slopes lies in
$(\frac{1}{4} 2^{-t\Delta_0}, 4 \cdot 2^{-t\Delta_0})$, so the full cycle
slope is $< 1$ and the convergent backward sum gives

$$
\frac{2^{-64}(1 - 2^{-37})}{4(1 - 2^{-\Delta_0})}
\le m_i \le \frac{4 \cdot 2^{-64}}{1 - 2^{-\Delta_0}}.
$$

Using $(3/5) x < 1 - 2^{-x} < (3/4) x$ for $0 < x \le 1/10$ (from
$2/3 < \ln 2 < 3/4$ and $y - y^2/2 \le 1 - e^{-y} \le y$), we obtain
$10 < \frac{34}{3}(1 - 2^{-37}) \le m_i \le \frac{700}{3} < 256$. Reducing
$2^{64 + g} m_{i+1} = 3^{64} m_i + 2^g - 1$ modulo $2^{37}$ gives
$3^{64} m_i \equiv 1 \pmod{2^{37}}$ (hence $m_i \equiv 1 \pmod{256}$ in
$\mathbb{Z}_{(2)}$), verifying all $64$ odd steps, exact even valuation $g_i$,
depth $64$, present-dominance of every anchor, and exit clearances
$192 - 2 g_i \in \{116, 118\}$.

Because $E_*$ divides $J$ and $S \equiv 1 \pmod{E_*}$, every single-swap
$J$-word has the same full slope $A = 3^{64 J}/2^{64 J + S} \equiv 2^{-1} \pmod{D_*}$.
Hence $1 - A$ is a unit mod $D_*$ and $v_p(1 - A^h) = v_p(2^h - 1) = e_p$
exactly for every $p \mid m_*$. For large $t$, pigeonhole over the $D_*$
residue classes mod $D_*$ supplies two distinct single-swap words $W, V$ with
the same translation $B \pmod{D_*}$. On the cyclic concatenation $W^{h - 1} V$,
the total translation is congruent modulo $D_*$ to $B(1 - A^h)/(1 - A)$, which
is divisible by $p^{e_p}$ for every $p \mid m_*$; dividing by $1 - A^h$
cancels $p^{e_p}$ completely and yields a $p$-integral fixed bank (and hence
all states are $p$-integral, so $p \nmid q$), while the full conductor
$2^{n} - 3^{K}$ has exact $p$-adic valuation $e_p \ge v_p(m_*)$. Finally, if
$W^{h - 1} V$ were a $u$-th power ($u > 1$), then $u \mid \gcd(h J, h S) = h$,
so its shorter block period $h J/u$ would be a multiple of $J$, impossible
because $W^{h - 1} V$ contains exactly one $V$ and $h - 1$ copies of $W$.
Because maximal odd-run starts are intrinsic to the shortcut word, the cycle
is primitive with $J_{\mathrm{prim}} = h J$ distinct anchors.

**2. General denominator bound and `L13737` specialization.** On any primitive
positive rational $T$-cycle of reduced odd denominator $q$ with
$J_{\mathrm{prim}}$ anchors all of depth $64$, all banks $m_i \in (10, 256)$,
and all exit gaps $g_i \ge 37$, determinism and primitivity make the
$J_{\mathrm{prim}}$ anchor banks $m_i$ pairwise distinct. Because
$m_i = (x_i + 1)/2^{64}$ is $2$-adically integral and $q$ is constant along
the cycle, the $J_{\mathrm{prim}}$ integers $u_i := q m_i$ are pairwise
distinct, lie strictly inside $(10 q, 256 q)$, and all satisfy
$u_i \equiv 3^{-64} q \pmod{2^{37}}$. The span of $J_{\mathrm{prim}}$ distinct
integers in one residue class mod $2^{37}$ is at least
$2^{37}(J_{\mathrm{prim}} - 1)$, while $256 q - 10 q = 246 q$ is strictly
larger than that span; hence $q > 2^{37}(J_{\mathrm{prim}} - 1)/246$.

On [[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|L13737(a1)]],
$J = 2^{70}$ and $S = \lceil 64 \log_2(3/2) \cdot 2^{70} \rceil + 1$.
Evaluating $64\log_2(3/2) \cdot 2^{70}$ in certified 256-bit `flint.arb` gives
$\lfloor 64\log_2(3/2) \cdot 2^{70} \rfloor = 44{,}198{,}516{,}914{,}259{,}177{,}896{,}448$,
so $S = 44{,}198{,}516{,}914{,}259{,}177{,}896{,}450 \equiv 2 \pmod 8$,
$\gcd(J, S) = 2$, and the mechanical word of length $J$ repeats its first half
twice, giving primitive anchor count $J_{\mathrm{prim}} = J / \gcd(J, S) = 2^{69}$
exactly. Substituting into the general bound yields
$q > 2^{37}(2^{69} - 1)/246 > 2^{98}$ (since
$2^{37}(2^{69} - 1) > 246 \cdot 2^{98}$).

**3. Variable-depth `L611` bound.** On any primitive positive rational
$T$-cycle of odd denominator $q$ where every maximal odd-run anchor (depth
$d_i \ge 1$, exit gap $g_i \ge 1$) has bank $m_i \in (10, 256)$, the hop
identity $3^{d_i} m_i - 1 = 2^{g_i}(2^{d_{i+1}} m_{i+1} - 1)$ rearranges to

$$
m_i \cdot 3^{d_i} + 1 \cdot 2^{g_i} + (-m_{i+1}) \cdot 2^{g_i + d_{i+1}} = 1.
$$

For each fixed pair $(m_i, m_{i+1}) \in ((10, 256) \cap q^{-1}\mathbb{Z})^2$
(at most $(246 q - 1)^2$ pairs), the unknown tuple
$(3^{d_i}, 2^{g_i}, 2^{g_i + d_{i+1}})$ lies in the rank-$3$ multiplicative
group $\Gamma = \langle (3, 1, 1), (1, 2, 1), (1, 1, 2) \rangle \le (\mathbb{Q}^*)^3$.
Every nonempty subsum is nonzero: singletons are nonzero; the first two terms
are both positive; $m_i 3^{d_i} - m_{i+1} 2^{g_i + d_{i+1}} = 0$ would force
$2^{g_i} = 1$, contradicting $g_i \ge 1$; $2^{g_i} - m_{i+1} 2^{g_i + d_{i+1}} = 0$
would force $m_{i+1} 2^{d_{i+1}} = 1$, contradicting $m_{i+1} > 10$; and the
full sum equals $1 \neq 0$. By
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (importing
Evertse–Schlickewei–Schmidt 2002, Theorem 1.1), each pair $(m_i, m_{i+1})$
admits at most $A(3, 3) = \exp(4 \cdot 18^9)$ solutions $(d_i, g_i, d_{i+1})$.
Since $(m_i, d_i)$ determines the anchor state $x_i = 2^{d_i} m_i - 1$ uniquely
and a primitive cycle never repeats an anchor state, we obtain
$J_{\mathrm{prim}} \le \exp(4 \cdot 18^9)(246 q - 1)^2 < \exp(4 \cdot 18^9)(246 q)^2$.

---

## Proof of (b)

### Part (b1): Fixed-$q$ bounded-depth `(F)`, formal depth-$2$ tail, and direct Subspace wall

**1. Fixed-$q$ bounded-depth `(F)`.** On a divergent positive orbit with fixed
odd denominator $q$ and odd-run depth $\le D$, write $u_t = q x_t \in \mathbb{N}$.
For each $j \ge 1$, every admissible $j$-bit parity word fixes a unique
numerator class modulo $2^j$ (as $3$ and $q$ are odd). Breaking a $j$-bit word
into $\lfloor j/(D + 1) \rfloor$ disjoint blocks of length $D + 1$, none can
equal $1^{D + 1}$, so the number of admissible $j$-bit words is at most
$2^j (1 - 2^{-(D + 1)})^{\lfloor j/(D + 1) \rfloor}$. Because the orbit is
divergent, its numerators $u_t$ are pairwise distinct, so the dyadic shell
$[2^{j - 1}, 2^j)$ contains at most one visit per admissible $j$-bit residue
class. Summing $1/x_t = q/u_t \le q \cdot 2^{1 - j}$ over all shells $j \ge 1$
gives $\sum_t 1/x_t \le 2 q \sum_{j \ge 1} (1 - 2^{-(D + 1)})^{\lfloor j/(D + 1) \rfloor} < \infty$,
proving `(F)` without `L683`.

**2. Unbounded formal depth-$2$ tail.** Set $P_t := 3^{k_t}/2^t$,
$A_t := x_t/P_t = x_0 + \sum_{j < t,\, w_j = 1} \frac{1}{3 P_j} \uparrow \theta < \infty$,
and $R_t := P_t(\theta - A_t) = \sum_{j \ge t,\, w_j = 1} \frac{P_t}{3 P_j}$.
Then $R_t$ obeys the backward rules $R_t = 2 R_{t + 1}$ on bit `0` and
$R_t = (1 + 2 R_{t + 1})/3$ on bit `1`; on any tail with infinitely many ones,
$R_t \ge \sum_{i \ge 0} 2^i / 3^{i + 1} = 1$ (attained on $1^\infty$). On the
formal depth-$2$ word $\prod_{j \ge 1} (110)^{12 j} 0^j$, stage $j$ has length
$37 j$ and multiplier $((9/8)^{12}/2)^j$ with $9^{12} > 2 \cdot 8^{12}$, while
within-stage log fluctuations are $O(j)$ against elapsed time $\Theta(j^2)$;
thus $\lim_{t \to \infty} (\log_2 P_t)/t = \rho = \log_2((9/8)^{12}/2)/37 = 0.028083784251560... > 0$.
Yet immediately before the `0^j` block at the end of stage $j$, $R \ge 2^j$,
and stepping backward through the preceding `110` gives
$R_t = \frac{1}{3} + \frac{2}{9} + \frac{8}{9} R \ge \frac{5}{9} + \frac{8}{9} 2^j \to \infty$
(and every finite prefix lifts to a positive integer cylinder).

**3. Direct Subspace Theorem $H^{-2}$ wall.** On an ordinary orbit, put
$X := 2^t x_t$, $Y := 3^{k_t}$ (coprime once $k_t \ge 1$, since $3 \nmid x_t$
after an odd step). Consider the six linear forms $L_{\infty, 1} = X - \theta Y$,
$L_{\infty, 2} = Y$ at $\infty$, and coordinate forms $X, Y$ at $p = 2, 3$.
Since $X - \theta Y = -2^t R_t$, $|Y|_\infty = 3^{k_t}$, $|X|_2 = 2^{-t - v_2(x_t)}$,
$|Y|_2 = |X|_3 = 1$, and $|Y|_3 = 3^{-k_t}$, the product of all six absolute
values is identically
$(2^t R_t)(3^{k_t})(2^{-t - v_2(x_t)})(1)(1)(3^{-k_t}) = 2^{-v_2(x_t)} R_t = R_{t + v_2(x_t)} \ge 1$.
Dividing by $\prod_{v \in \{\infty, 2, 3\}} \|(X, Y)\|_v^2 = H(X, Y)^2$ yields a
normalized product $\ge H(X, Y)^{-2}$, missing the $H(X, Y)^{-2 - \varepsilon}$
ceiling required by Evertse–Ferretti (2013) Theorem 3.1 regardless of how fast
$Y$ grows (and without knowing algebraicity of $\theta$).

### Part (b2): Evertse window theorem and global periodic-stretch coverage ceiling

**1. Window theorem (`L683`-free under `(F)`).** Fix $C > 1$,
$M_{\mathrm{pieces}} \ge 1$, a positive odd-denominator orbit $x_t = u_t/q$
with $x_t \to \infty$ and `(F)`, and a sequence $d_N = o(N)$ with
$3^{d_N}/\min_{N \le t \le \lfloor C N \rfloor} x_t \to 0$. Consider any
partition of $[N, \lfloor C N \rfloor)$ (length $L$) into at most
$M_{\mathrm{pieces}}$ pieces, each either an unrestricted word $W$ (total
length $B$) or an exact power $G^m$ with $1 \le |G| \le d_N$.

For a word $w$ of length $l$ and odd weight $k$, its carry is
$c_w = \sum_{i < l,\, w_i = 1} 2^i 3^{k - k_{i + 1}}$, obeying
$0 \le c_w \le 3^l - 2^l$. Writing $K_s$ for the number of ones before offset
$s$, $K := K_L$, and $V_s := 2^s 3^{K - K_s}$, iterating the affine block maps
across the partition expands $2^L u_{N + L}$ as a sum of at most
$1 + 2 M_{\mathrm{pieces}}$ rational terms:

- the source term $3^K u_N$;
- for each unrestricted piece $W$ on $[s, e)$, the nonnegative integer term
  $q 2^s 3^{K - K_e} c_W$;
- for each periodic power $G^m$ on $[s, e)$, summing the geometric series gives
  the two signed endpoint terms $q b_G V_s$ and $-q b_G V_e$, where
  $b_G := c_G / (3^{|G|_1} - 2^{|G|})$ (nonzero denominator by parity, even for
  all-zero $G$, with $|b_G| \le 3^{|G|} \le 3^{d_N}$).

Relative to the source $3^K u_N$, each signed endpoint term at cut $s$ has
ratio

$$
\frac{q |b_G| V_s}{3^K u_N} = \frac{|b_G|}{x_N (3^{K_s}/2^s)}
= \frac{|b_G|}{x_{N + s}} \prod_{N \le j < N + s,\, w_j = 1} \left(1 + \frac{1}{3 x_j}\right)
\le \frac{3^{d_N}}{\min_{N \le t \le \lfloor C N \rfloor} x_t} \exp\!\left(\frac{1}{3}\sum_{j \ge N,\, w_j = 1} \frac{1}{x_j}\right),
$$

which tends to $0$ as $N \to \infty$ **uniformly over all partitions** into at
most $M_{\mathrm{pieces}}$ pieces with $|G| \le d_N$! Hence for all
sufficiently large $N$ (uniformly in the partition), the sum of all negative
endpoint terms has magnitude strictly smaller than the positive source
$3^K u_N$, so no vanishing subsum can include the source. Delete zero terms and
minimal vanishing subsums until every nonempty subsum of the remaining terms is
nonzero, preserving the source term.

Multiply through by $M := \prod_{G^m} |3^{|G|_1} - 2^{|G|}|$ (so
$\log_2 M = O_{M_{\mathrm{pieces}}}(d_N + 1)$). The resulting nonzero integer
tuple $(Z_0, \dots, Z_{h - 1})$ has bounded arity
$1 \le h \le 1 + 2 M_{\mathrm{pieces}}$, contains $Z_0 = M 3^K u_N$, has no
vanishing nonempty subsum, and sums to $M 2^L u_{N + L}$. Write
$\operatorname{rough}(z) := |z| |z|_2 |z|_3$ (the prime-to-$6$ part of $z$).
Apply
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
(p. 228, read with $c_{\varepsilon, h} > 0$, claims checked, proof not
verified in the corpus, ineffective) over $\mathbb{Q}$ with
$S = \{\infty, 2, 3\}$ and $T = \{2\}$ (the $h = 1$ case holds trivially with
$c_{\varepsilon, 1} = 1$): for every $\varepsilon > 0$, taking
$c_\varepsilon := \min_{1 \le h \le 1 + 2 M_{\mathrm{pieces}}} c_{\varepsilon, h} > 0$,

$$
\left(\prod_{i = 0}^{h - 1} \operatorname{rough}(Z_i)\right)
\left|\sum_{i = 0}^{h - 1} Z_i\right|_2
\ge c_\varepsilon \max_i |Z_i|_2 \cdot (\max_i |Z_i|)^{-\varepsilon}.
$$

Now bound each factor:

- $\operatorname{rough}(Z_0) \le M u_N \cdot |M u_N|_2$, while
  $\max_i |Z_i|_2 \ge |Z_0|_2 = |M u_N|_2$, so $|M u_N|_2$ cancels identically;
- $|\sum_i Z_i|_2 = |M 2^L u_{N + L}|_2 \le 2^{-L}$;
- each surviving endpoint coordinate has rough part $\le M q 3^{d_N}$;
- each surviving unrestricted piece $W$ has rough part $\le M q \max(1, c_W)$;
- since $x_t + 1 \le (3/2)^t (x_0 + 1)$,
  $\log_2 \max_i |Z_i| = O_{C, M_{\mathrm{pieces}}}(N + d_N + \log(2 + q + u_0))$.

Taking base-$2$ logarithms yields, uniformly over all valid partitions,

$$
L \le \log_2 u_N + \sum_W \log_2 \max(1, c_W) + O_{M_{\mathrm{pieces}}}(d_N + \log(2 q)) + \varepsilon O_{C, M_{\mathrm{pieces}}}(N) + O_{\varepsilon, M_{\mathrm{pieces}}}(1).
$$

For unrestricted words, $c_W \le 3^{|W|} = 2^{U_\infty |W|}$. For depth-$\le D$
words ($D \ge 2$), every suffix of length $m$ contains at most $p_D m + D$
ones, so the $i$-th summand in $c_W$ is at most
$2^i 3^{p_D(|W| - i) + D} = 3^D 2^{U_D |W|} 2^{-(U_D - 1) i}$; since
$U_D > 1$, summing over $i \ge 0$ gives $c_W \le c(D) 2^{U_D |W|}$. Dividing by
$N$, taking the uniform limsup, and letting $\varepsilon \downarrow 0$ proves
$L \le \log_2 u_N + U B + o(N)$ uniformly over all valid partitions.

**2. Consequences, table rows, and `L683`-free specializations.**
If $\log_2 u_N \le g N + O(1)$, then dividing $L \le g N + U B + o(N)$ by
$L = (C - 1) N + O(1)$ gives $\liminf B/L \ge \max\{0, (1 - g/(C - 1))/U\}$.

- *Row 1 (`L683`-free):* on a globally depth-$D$ divergent fixed-denominator
  orbit, `(F)` holds by (b1), and the suffix bound gives
  $\log_2 u_N \le g_D N + O_{D, u_0, q}(1)$. At $D = 2, C = 2$,
  $(1 - g_2)/U_2 = (2 - U_2)/U_2 = 2/U_2 - 1 = 3\log_3 2 - 1 = 0.892789260714372...$,
  so periodic stretches cover at most $(2 - 3\log_3 2 + o(1)) N = (0.107210739285627... + o(1)) N$.
  If all defective macros $1^a 0$ ($a < D$) in $[N, C N)$ could be covered by
  $r$ intervals of total length below the bound by a fixed margin, their
  complement would be at most $r + 1$ powers of $G = 1^D 0$ (up to $O_D(r)$
  boundary bits), contradicting the bound. In particular, for $C > 1 + g_D$,
  the number of defective macros in $[N, C N)$ tends to $\infty$; summing over
  disjoint doubling windows ($g_D < \log_2(3/2) < 1$) gives
  $\#\{\text{defects} \le N\}/\log N \to \infty$.
- *Rows 2 and 3 (consumes [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]):*
  on an unbounded-depth divergent ordinary integer orbit, `L683` supplies `(F)`
  and $\log_2 u_N \le g_\infty N + O(1)$, giving at $C = 2$:
  $(1 - g_\infty)/U_2 = 3\log_3 2 - 3/2 = 0.392789260714372...$ (depth $\le 2$
  inside $[N, 2 N)$) and $(1 - g_\infty)/U_\infty = 2\log_3 2 - 1 = 0.261859507142914...$
  (uncapped).
- *Subexponential regime and `(F)`-free finite-path version (`L683`-free):*
  if $\log_2 u_N / N \to 0$ on a subsequence, set $g = 0$ there; if
  $\log x_t = o(t)$ along the whole orbit, then on any $G^m$ starting at $s$,
  $2^{|G| m} \mid (3^{|G|_1} - 2^{|G|}) u_s + q c_G \neq 0$ (nonzero by
  divergence), giving $|G| m \le O(|G| + \log u_s) = o(N)$ for $|G| = o(N)$.
  Finally, for $G = 1^D 0$, setting $A := 3^D - 2^{D + 1} > 0$,
  $b := 3^D - 2^D$, and $Y := A u + b q$, every zero-clock macro $1^a 0$
  ($0 \le a \le D$) obeys $2^{a + 1} Y' = 3^a Y + q b_a$ with
  $b_a := 2^a 3^D - 2^D 3^a \ge 0$ and $b_D = 0$, and concatenation obeys
  $b_{U V} = 3^{k_V} b_U + 2^{|U|} b_V \ge 0$. Because every term in the
  expansion of $2^L Y_{N + L}$ is nonnegative, no subsum can vanish at all, so
  Evertse Theorem 2 applies directly to finite paths of $G$-powers separated by
  fixedly many depth-$D$ groups without `(F)` or `L683`.

### Part (b3): Combinatorial depth-$D$ density census and positive rational cycle ceiling

Splitting a length-$n$ binary word with $k$ ones and $z = n - k$ zeros at its
zeros produces $z + 1$ odd runs of lengths in $\{0, \dots, D\}$ whose sum is
$k$, giving exact count $[y^k](1 + y + \dots + y^D)^{z + 1}$. On complete
zero-clock macros $1^a 0$ ($0 \le a \le D$) with multiplicities $m_a$,
$z = \sum m_a$, $k = \sum a m_a$, $n = z + k$, so
$D z - k = \sum_{a = 0}^D (D - a) m_a = D n - (D + 1) k = (D + 1) n (p_D - k/n)$.
At $D = 2$ (counts $a, b, c$ of $0, 10, 110$), $z = a + b + c$, $k = b + 2 c$,
$n = a + 2 b + 3 c$, and $2 n - 3 k = 2 a + b$, hence
$(a + b)/n \le (2 a + b)/n = 2 - 3 p$ (giving $2 - 3 p_* = 0.107210739285627...$
at $p_* = \log_3 2$) and $c = k - z + a \ge 2 k - n$, so
$c/z \ge (2 p - 1)/(1 - p)$ (with equality iff $a = 0$), giving the sharp
floor $(2\log_3 2 - 1)/(1 - \log_3 2) = 0.709511291351454...$ at $p = p_*$.

For any $D \ge 2$ and large $n$, put $k := \lfloor p_* n \rfloor$, $z := n - k$;
then $z \le k \le 2 z$ and $3^k < 2^n$, so the depth-$2$ cyclic word
$w = (110)^{k - z}(10)^{2 z - k}$ has length $n$, weight $k$, and positive
odd-denominator rational cycle start $x = c_w / (2^n - 3^k)$ whose parity word
is $w^\infty$. Its asymptotic odd density is $k/n \to \log_3 2$ from below,
while every positive rational cycle obeys $3^k < 2^n$ (hence $k/n < \log_3 2$)
by $x = c_w / (2^n - 3^k) > 0$. Thus $\inf(p_D - k/n) = p_D - \log_3 2$ over
positive rational cycles, proving $0 \le \delta_D \le p_D - \log_3 2$ for any
rational-uniform deficit floor. At $D = 1$, the cycle $1 \leftrightarrow 2$
realizes $(10)^\infty$ with deficit $0$, while no divergent depth-$1$ positive
orbit exists since $(3 x + 1)/4 < x$ for odd $x > 1$.

### Part (b4): Moving-window Väänänen–Wallisser quadratic defect exclusion

Fix $D \ge 2$, $0 \le a < D$, $h \ge 0$, $g \ge 1$, $G = 1^D 0$, $B = 1^a 0$,
$R = 2^{D + 1}/3^D$, $V = 2^{a + 1}/3^a$, $Q = R^{-g} = 3^{D g}/2^{(D + 1) g}$,
and $Y = (3^D - 2^{D + 1}) u + (3^D - 2^D) q$. From $2^{a + 1} Y' = 3^a Y + q b_a$
with $b_a = 2^a 3^D - 2^D 3^a > 0$ ($a < D$) and $b_D = 0$, inverting stage $j$
of $G^{h + g j} B$ yields $Y_j = R^{h + g j}(V Y_{j + 1} - q b_a / 3^a)$.
Unrolling in $\mathbb{Q}_2$ (where $|R|_2 = 2^{-(D + 1)} < 1$) gives the
unique centered $2$-adic seed

$$
Y_* = -q \frac{b_a}{3^a} \sum_{j \ge 0} V^j R^{(j + 1) h + g j(j + 1)/2}
= -q \frac{b_a}{3^a} R^h f_Q(V R^h), \qquad
f_Q(X) = \sum_{j \ge 0} Q^{-j(j + 1)/2} X^j,
$$

and for any $L$-bit matching prefix from $(u, q)$, parity injectivity and
oddness of $A = 3^D - 2^{D + 1}$ yield $Y - Y_* \in 2^L \mathbb{Z}_2$, i.e.
$|Y + q(b_a/3^a) R^h f_Q(V R^h)|_2 \le 2^{-L}$.

Apply
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), SATZ]]
(pp. 200–201; read status: claims checked on pp. 200–201, proof not read in
the corpus; constant $\Lambda$ effective in principle, not computed here) with
$p = 2$, $l = 1$, $\sigma = 0$, $q_{\mathrm{VW}} = Q = 3^{D g}/2^{(D + 1) g}$
(coprime numerator $r_{\mathrm{VW}} = 3^{D g} > 2^{(D + 1) g} = s_{\mathrm{VW}}$
for $D \ge 2$, so $h(Q) = 3^{D g}$), and single nonzero rational point
$\alpha_1 = V R^h \in \mathbb{Q}^\times$ (no pair-ratio condition at $l = 1$).
The window parameter is

$$
\gamma_D = 1 + \frac{\log |2^{(D + 1) g}|_2}{\log(3^{D g})}
= 1 - \frac{D + 1}{D \log_2 3}
< 1 - \frac{1}{\log_2 3} < \frac{3}{8} < \frac{3 - \sqrt{5}}{2} = \Gamma(1, 0)
$$

(using $3^5 = 243 < 256 = 2^8$ and $\sqrt{5} < 9/4$). Clearing the fixed odd
denominator $3^{a + D h}$ of the linear form
$L_{\mathrm{VW}} = Y f_Q(0) + q(b_a/3^a) R^h f_Q(V R^h)$ gives nonzero integer
coefficients of height $O_{D, a, h, g}(\max(u, q))$ and preserves the $2$-adic
absolute value. Since $\delta(2) = 1$, SATZ yields
$2^{-L} \ge |L_{\mathrm{VW}}|_2 > \Lambda_{D, a, h, g, \varepsilon} \max(u, q)^{-(\mu_D + \varepsilon)}$
with $\mu_D := 1 + \theta(1, 0, \gamma_D) = 1 + \frac{1 + \sqrt{5}}{2 - \gamma_D(3 + \sqrt{5})}$,
giving $L \le (\mu_D + \varepsilon)\log_2 \max(u, q) + O_{D, a, h, g, \varepsilon}(1)$.
On a globally depth-$2$ positive fixed-denominator orbit,
$\log_2 u_N \le g_2 N + O(1)$ with $g_2 = \frac{2}{3}\log_2 3 - 1 = 0.056641667147437...$,
$\gamma_2 = 1 - \frac{3}{2\log_2 3} = 0.053605369642813...$,
$\mu_2 = 2.882180476090808...$, and
$\mu_2 g_2 = 0.163251507185578... \in (0.16, 0.17)$, so arbitrarily late
matching windows of length $(\mu_2 g_2 + \eta) N$ are impossible for every
$\eta > 0$. (Unlike `L13593`, which treats expanding two-block pairs
zero-import via `L13592`, this covers contracting minority blocks $1^a 0$ with
$0 \le a < D$ and delivers the sharper moving-window ceiling via $\mu_D$.)

### Part (b5): Aligned `L10265` depth-$2$ exhaustion and two-place match bound

In $\{A_0 = 110, A_1 = 101\}^\infty$, the junction $A_1 A_0 = 101110$ contains
`111`, whereas $A_0 A_0, A_0 A_1, A_1 A_1$ avoid `111`. Thus every depth-$\le 2$
concatenation avoids the factor $10$ in macro labels and is eventually constant
($110^\infty$ or $101^\infty$). Their fixed points are $-5$ and $-7$ (both
negative), so repetition forces $8^m \mid (u + 5 q)$ or $8^m \mid (u + 7 q)$
for all $m$, impossible for any positive odd-denominator rational.

For any two distinct cuts $i, j$ of a divergent positive odd-denominator orbit
sharing an identical past word of weight $k$ and identical future word of
length $m$, the past affine identity $2^l u_t = 3^k u_{t - l} + q c_{\mathrm{past}}$
gives $3^k \mid (u_i - u_j)$, while future parity injectivity gives
$2^m \mid (u_i - u_j)$. Divergence ensures $u_i \neq u_j$, so
$2^m 3^k \le |u_i - u_j|$. Starting two lifts of a combined word of length
$l + m$ at seeds differing by $2^{l + m}$ yields exact center difference
$2^m 3^k$, proving sharpness. $\blacksquare$
