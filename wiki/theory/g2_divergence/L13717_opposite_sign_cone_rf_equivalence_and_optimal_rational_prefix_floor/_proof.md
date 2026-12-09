---
name: theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_proof
desc: |
  Proof of L13717: Minkowski lattice duality for opposite-sign-cone (RF_c),
  Folner-box equivalence classes + Schlickewei (1977) for the Minkowski-optimal
  rational prefix floor, elementary 3-run elimination and sharp 2-run cap,
  L13555(a) tube polynomial floor, and 3-row column-sum-1 positive-cone bound.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_proof

[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|..]]

***

## Proof of Clause (a): Opposite-sign-cone equivalence, concatenation failure, and entropy peak

### Part (a1): Equivalence for `(RF_c)`

**($\Leftarrow$)** Let reduced $a/q > 0$ ($q$ odd) realize $w \in \{0, 1\}^t$,
so $a \equiv r(w) q \pmod M$ ($M = 2^t$). Let $(b, d) \in \mathbb{Z}_{\ge 0}^2 \setminus \{(0, 0)\}$
attain $L(w)$ with $b + r(w) d \equiv 0 \pmod M$. Then
$a d + b q \equiv q(b + r(w) d) \equiv 0 \pmod M$. Because $a, q > 0$ and
$b, d \ge 0$ are not both zero, $a d + b q > 0$ strictly, forcing
$M \le a d + b q \le H(a/q)(b + d) = H(a/q) L(w)$, i.e., $S(w) \le H(a/q)$.
Thus $c t - E(w) \le C(1 + \log_2 S(w))$ implies `(RF_c)` with $B = C$.

**($\Rightarrow$)** Assume `(RF_c)` with constant $B \ge c$. If
$L(w) \le 2\sqrt{M}$, then $1 + \log_2 S(w) \ge t/2$, so
$c t - E(w) \le c t \le 2 c(1 + \log_2 S(w))$. Otherwise $L(w) > 2\sqrt{M}$.
In the determinant-$M$ lattice
$\Lambda_w = \{(u, v) \in \mathbb{Z}^2 : u \equiv r(w) v \pmod M\}$, Minkowski's
theorem gives a primitive nonzero vector $(u, v) \in \Lambda_w$ with
$\max(|u|, |v|) \le \sqrt{M}$. If $u v \le 0$, orienting $(-b, d) = \pm(u, v)$
with $b, d \ge 0$ would give $b + d \le 2\sqrt{M} < L(w)$, contradiction.
Hence $u v > 0$; orient so $u, v > 0$.

- If $u \ge v$, pick $(x, y) \in \Lambda_w$ with $u y - v x = M$ and shift by
  multiples of $(u, v)$ so $-u < x \le 0$. Then $y = (M + v x)/u \in (0, M/u]$,
  so $(b, d) = (-x, y)$ obeys $b + r(w) d \equiv 0 \pmod M$ and
  $L(w) \le b + d < u + M/u \le 2 M / u$, giving $u < 2 S(w)$.
- If $v > u$, pick $(x, y) \in \Lambda_w$ with $v x - u y = M$ and shift so
  $-v < y \le 0$; then $x = (M + u y)/v \in (0, M/v]$, and $(b, d) = (x, -y)$
  gives $L(w) \le b + d < M/v + v \le 2 M/v$, hence $v < 2 S(w)$.

Thus $\max(u, v) < 2 S(w)$. Put $g = \gcd(u, v) = 2^k g_{\mathrm{odd}}$,
$a = u/g$, $q = v/g$. For $t \ge 1$, $v \le \sqrt{M} < M$ implies $v_2(v) < t$;
from $u \equiv r(w) v \pmod{2^t}$ we get $v_2(u) \ge v_2(v)$, so $k = v_2(v) < t$
and $q = v/g$ is automatically odd. Dividing by $g$ gives
$a \equiv r(w) q \pmod{2^{t - k}}$, so reduced $a/q > 0$ realizes the prefix
$w'$ of length $t - k$ with $H(a/q) = \max(u, v)/g < 2^{1 - k} S(w)$. Applying
`(RF_c)` to $w'$ (using $E(w') \le E(w)$ and $B \ge c$) gives

$$
c t - E(w) \le c k + c(t - k) - E(w') \le c k + B\bigl(2 - k + \log_2 S(w)\bigr) \le 2 B\bigl(1 + \log_2 S(w)\bigr).
$$

### Part (a2): Concatenation failure

For $m \ge 3$, $P_0 = 2^m$ undergoes $m$ odd steps to $3^m$, then one even
step to $(3^m + q)/2 = (3^m + 2^m - (3^m \bmod 2^m))/2 \equiv 0 \pmod{2^{m - 1}}$,
producing $U V = 1^m 0 1^{m - 1}$ with $H(a_0/q) < 2^m$. Since $x = -1$
realizes $U$ ($b = 1, d = 1 \implies L(U) \le 2$) and $x = -2$ realizes $V$
($b = 2, d = 1 \implies L(V) \le 3$), we have $S(U) \ge 2^{m - 1}$ and
$S(V) \ge 2^m / 3$, while $S(U V) \le H(a_0/q) < 2^m$.

### Part (a3): Random-entropy defect peak

At $\theta = 1/4$, $H_2(1/4) = 2 - \frac{3}{4}\alpha$, so
$1 - H_2(1/4) = \frac{3}{4}\alpha - 1 = \alpha(c_0 - 1/4)$ and
$f(1/4) = 2/\alpha$. Because $H_2'(\theta) = \log_2((1 - \theta)/\theta)$ is
strictly decreasing with $H_2'(1/4) = \alpha$, the function
$g(\theta) := \alpha(c_0 - \theta) - (1 - H_2(\theta))$ is strictly concave
with $g(1/4) = g'(1/4) = 0$, so $f(\theta) \le 2/\alpha$ with unique equality
at $\theta = 1/4$.

## Proof of Clause (b): Minkowski-optimal rational prefix floor

For $e = 0$, $2^N \mid P \implies P q \ge 2^N$. Assume $e \ge 1$ and let
$0 \le p_0 < \dots < p_{e - 1} < N$ be the even positions ($0$-indexed) and
$z = 2/3$. In normalized coordinates $W_i = 2^i 3^{-O_i} y_i$, odd steps
preserve $W_i$ and the $j$-th even step adds $3^j z^{p_j}$. Setting
$U := \sum_{j = 0}^{e - 1} 3^j z^{p_j} > 0$ gives

$$
F := \frac{P}{q} + U = \frac{2^N}{3^{N - e}}\bigl(T^N(a/q) + 1\bigr),
\qquad F > 1, \qquad v_2(F) \ge N.
$$

Suppose counterexamples $P q \le 2^{(1 - \varepsilon) N}$ exist with
$N \to \infty$. For $t \in \mathbb{Z}_{\ge 0}^e$, put
$u(t) = \sum_{j = 0}^{e - 1} t_j p_j$. Passing to a diagonal subsequence along
which every difference $u(t) - u(t')$ is eventually constant ($t \sim t'$) or
tends to $\pm\infty$, let $r_b$ be the number of $\sim$-classes meeting
$\{0, \dots, b\}^e$. Since $r_0 = 1$ and $r_b \le (b + 1)^e$, some finite $b$
satisfies $r_{b + 1} \le (1 + \varepsilon/2) r_b$. Choose class
representatives $I \subseteq J$ for $\{0, \dots, b\}^e$ and
$\{0, \dots, b + 1\}^e$, with $r = |I|, s = |J|, D = r + s \ge 2$. After
dropping finitely many terms, every $u \in I$ and $j < e$ obeys
$u + p_j = v(u, j) + \Delta(u, j)$ for a unique $v(u, j) \in J$ and constant
$\Delta(u, j) \in \mathbb{Z}$.

Form $X := ((P z^u)_{u \in I}, (q z^v)_{v \in J}) \in \mathbb{Q}^D$. Take
coordinate forms at $\infty$ and $3$; at $2$, keep the $s$ $q$-coordinates
and replace each $P z^u$ by
$L_{2, u}(X) := X_{P, u} + \sum_{j = 0}^{e - 1} 3^j z^{\Delta(u, j)} X_{q, v(u, j)} = q z^u F$
(block unitriangular, determinant $1$). Since $|z|_\infty |z|_2 |z|_3 = 1$,
all powers of $z$ cancel, leaving

$$
\mathcal{P}(X)
:= \prod_{w \in \{\infty, 2, 3\}} \prod_{i = 1}^D |L_{w, i}(X)|_w
\le P^r q^s 2^{-r N}
\le (P q)^s 2^{-r N}
\le 2^{-\varepsilon r N / 2}.
$$

Clearing denominators via $X' = 3^{\max J} X \in \mathbb{Z}^D$ and dividing by
$g = \gcd(X')$ yields primitive $X'' \in \mathbb{Z}^D$ with
$\mathcal{P}(X'') \le 2^{-\varepsilon r N / 2}$ and
$\|X''\|_\infty \le 2^{C N}$ ($C := 1 + e(b + 1)\alpha$). By Schlickewei
(1977, *Arch. Math.* 29, 267–270), infinitely many $X''$ satisfy a single
nonzero rational linear relation $P A + q B = 0$, where
$A = \sum_{u \in I} a_u z^u$ and $B = \sum_{v \in J} b_v z^v$ are both
eventually nonzero (since $I, J$ contain distinct $\sim$-classes).

For any fixed finite sum $D_0 = \sum c_i z^{u_i}$ of exponents from $\{u(t)\}$,
grouping by $\sim$-classes leaves either $0$ or a unique least surviving class
$u_*$ with $\log_2 |D_0| = -(\alpha - 1) u_* + O(1)$ and
$v_2(D_0) = u_* + O(1)$. Applying this to $A U - B$ (nonzero since $F > 1$)
and $A$ in $F = (A U - B)/A$ cancels $u_1 - u_2$ identically:
$\log_2 |F| + (\alpha - 1) v_2(F) = O(1)$, contradicting $\log_2 |F| > 0$ and
$v_2(F) \ge N \to \infty$. For the multi-run corollary at fixed $G \ge 1$, fix
any integer $r \ge 1$ and apply the fixed-$e$ bound (with $e = (r - 1) G$) to
the prefix covering the first $r \le k$ odd runs (length $\ge r m$): since
$P q \le 2 H(a/q)^2$, this gives
$\log_2 H(a/q) \ge \frac{1 - \varepsilon}{2} r m - O_{r, G, \varepsilon}(1)$,
hence $\liminf_{k, m \to \infty} (\log_2 H(a/q))/m \ge \frac{1 - \varepsilon}{2} r$;
sending $r \to \infty$ yields $+\infty$.

## Proof of Clause (c): Golden-ratio third-run prohibition and sharp 2-run cap

Write $P_i = 2^{d_i} u_i$ and $b_i = 3^{d_i} u_i = (3/2)^{d_i} P_i$. The gap
equations $2^g P_1 = b_0 + (2^g - 1) q$ and $2^h P_2 = b_1 + (2^h - 1) q$
eliminate $q$ identically:

$$
D := (2^g - 1) b_1 - (2^h - 1) b_0 = (2^g - 1) 2^h P_2 - (2^h - 1) 2^g P_1.
$$

Then $3^s \mid D$ ($s := \min(d_0, d_1)$) and
$2^{\min(g + d_1, h + d_2)} \mid D$, with $\min(g + d_1, h + d_2) \ge m + 1$.
Since $P_1 > b_0 / 2^g$ and $(3/2)^m \ge 2 K$ ($K = 2^G - 1$),
$b_1 / b_0 > (3/2)^m / 2^g \ge (2^h - 1)/(2^g - 1)$, so $D > 0$ strictly.
Also $P_1 < b_0 = (3/2)^{d_0} P_0 \le P_0^\alpha$, giving
$2^{m + 1} \le D / 3^s < K b_1 / 3^s$:

- If $d_1 \le d_0$: $b_1 / 3^{d_1} = P_1 / 2^{d_1} < P_0^\alpha 2^{-m}$,
  yielding $\log_2 P_0 > (2 m + 1 - \log_2 K)/\alpha$, which exceeds the
  stated bound.
- If $d_1 \ge d_0$: $b_1 \le P_1^\alpha < (3/2)^{\alpha d_0} P_0^\alpha$
  gives $b_1 / 3^{d_0} < P_0^\alpha 2^{-\alpha(2 - \alpha) m}$, so
  $2^{m + 1} < K P_0^\alpha 2^{-\alpha(2 - \alpha) m}$, rearranging to
  $\log_2 P_0 > (2 - \alpha + 1/\alpha) m + (1 - \log_2 K)/\alpha$.

On Clause (a2)'s family $P_0 = 2^m, q = 2^m - (3^m \bmod 2^m)$ with $m \ge 3$
($g = 1$ automatic, $d_0 = m, d_1 \ge m - 1$) and explicit hypothesis $h = 1$,
$b_1 / b_0 > \frac{1}{2}(3/2)^{m - 1} \ge 9/8 > 1$ forces $D = b_1 - b_0 > 0$.
If $d_1 \ge m$, $2^{1 + \min(d_1, d_2)} < b_1 / 3^m < 2^{\alpha(\alpha - 1) m}$
and $d_1 + 1 > \alpha(\alpha - 1) m$ force $d_2 + 1 < \alpha(\alpha - 1) m$.
If $d_1 = m - 1$, $b_1 / 3^{m - 1} < 2(3/2)^m = 2^{1 + (\alpha - 1) m}$ gives
$d_2 < (\alpha - 1) m$, whence $d_2 + 1 < (\alpha - 1) m + 1 < \alpha(\alpha - 1) m$
for all $m \ge 3$ (since $1/(\alpha - 1)^2 = 2.922... < 3$).

## Proof of Clause (d): Growing-$(m, D)$ linear tube floor via `L13555(a)`

At time $T = p_m + 1 = m D + m + s_m \ge m D$, multiplying the positive prefix
identity of Clause (b) (with $1$-indexed $p_j$) by $6^m$ and setting
$X = (2/3)^D$ gives

$$
Z + A(X) \in 2^{m D} \mathbb{Z}_{(2)},
\qquad Z := \frac{6^m P}{q} > 1,
\qquad A(X) := \sum_{j = 1}^m 2^{m + j - 1 + s_j} 3^{m - s_j} X^j.
$$

Because $|s_j| \le m$, every exponent is a nonnegative integer and every
coefficient of $A(X)$ is a positive integer with
$\log_2(\text{coeff}) \le (1 + 2\alpha) m - 1 < 5 m =: \beta$, with
$Z + A(X) > Z$ ($\kappa = 0$). In
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a)]],
$K = \lceil m(5 m + \log_2(2 m + 2)) + 1 \rceil$ obeys
$K + 5 m + \log_2(4(m + 1)) + 2 \le 6 m^2 < 10^{-4} m D$ for all $m \ge 100$
and $D \ge 65536 m$. If $\log_2 P \le 0.00334 m D$, then
$\log_2 q < \log_2 P \le 0.00334 m D$ and
$\log_2(q Z) = \log_2 P + m \log_2 6 < 0.1984 m D$, contradicting `L13555(a)`'s
second branch; hence $\log_2 H(a/q) \ge \log_2 P - 1 > 0.00334 m D - 1$. At
$q = 1$, `L13555(a)`'s first branch similarly rules out $\log_2 P \le 0.2 m D$.

## Proof of Clause (e): Nonperiodic `{110, 101}^\infty` positive-cone certificate

Encode `110` by $0$ and `101` by $1$, so each macro obeys
$8 x_{i + 1} = 9 x_i + 5 + 2 s_i$. For $n \le 2$, $S(w) \ge 1 > 2^{2/6}/24$.
For $n \ge 3$, let $D = 2^k$ be the last completed stage, with its three rows
starting at $i_1 = 3 D - 3$, $i_2 = 4 D - 3$, and $i_3 = J := 5 D - 3$
($6 D - 3 \le n < 12 D$). Setting $Y_t := x_{i_1 + t} + x_{i_2 + t} + x_{i_3 + t}$
($0 \le t \le D$), column sum $1$ gives $8 Y_{t + 1} = 9 Y_t + 17$, whence
$8^D(Y_D + 17) = 9^D(Y_0 + 17)$ and $Y_0 + 17 \in 8^D \mathbb{Z}_{(2)}$.

Writing $8^i x_i = 9^i x_0 + R_i$ (inductively $0 \le R_i \le 7(9^i - 8^i)$)
and multiplying by $8^J$ yields $A x_0 + B \in 8^{J + D} \mathbb{Z}_{(2)}$
where $A := \sum_{r = 1}^3 8^{J - i_r} 9^{i_r} > 0$,
$B := 17 \cdot 8^J + \sum_{r = 1}^3 8^{J - i_r} R_{i_r} > 0$, and
$A + B < 24 \cdot 9^J$. Setting $(b, d) := 8^{n - J - D}(B, A)$ gives
$b + r(w) d \equiv 0 \pmod{8^n}$ with $b, d > 0$, certifying

$$
H(a/q) \ge S(w) \ge \frac{8^{J + D}}{24 \cdot 9^J}
= \frac{(9/8)^3}{24}\left(\frac{262144}{59049}\right)^D
> \frac{4^D}{24} > \frac{2^{n / 6}}{24}.
$$
