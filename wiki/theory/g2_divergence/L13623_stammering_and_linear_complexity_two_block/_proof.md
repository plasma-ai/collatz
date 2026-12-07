---
name: theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_proof
desc: |
  Proof of L13623: backward convexity of inverse affine block maps on
  [x_min, x_max], exact integer divisibility vs Archimedean height bound
  for stammering prefixes, pigeonhole repetition yielding linear-complexity
  thresholds and effective height floors, named word verifications, and
  distinct-values harmonic bound for arbitrary divergent orbits.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_proof

[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|..]]

***

## Proof of (a): backward convexity and stammering approximation

For each $a \in \{0, 1\}$, $B_a(x) = (3^{O_a} x + C_a)/2^{L_a}$ has
fixed point $x^*_a = -C_a / (3^{O_a} - 2^{L_a})$ and contraction factor
$r_a = 2^{L_a} / 3^{O_a} \in (0, 1)$, so its inverse is the strict
convex combination

$$B_a^{-1}(y) = \frac{2^{L_a} y - C_a}{3^{O_a}} = r_a y + (1 - r_a) x^*_a.$$

Put $x_{\min} := \min(x^*_0, x^*_1)$, $x_{\max} := \max(x^*_0, x^*_1)$,
and $I := [x_{\min}, x_{\max}]$. Both $B_0^{-1}$ and $B_1^{-1}$ map
$I$ into itself. For any finite block words $U \in \{0, 1\}^*$ and
$V \in \{0, 1\}^+$, the composition
$V^{-1}(y) = r(V) y + (1 - r(V)) x^*(V)$ ($r(V) = 2^{L(V)}/3^{O(V)} \in (0, 1)$)
contracts $I$ into $I$, so its unique fixed point
$x^*(V) = -C(V)/(3^{O(V)} - 2^{L(V)})$ belongs to $I$, and therefore

$$x(U V^\infty) = U^{-1}\bigl(x^*(V)\bigr) = \frac{-2^{L(U)} C(V) - C(U)(3^{O(V)} - 2^{L(V)})}{3^{O(U)}(3^{O(V)} - 2^{L(V)})} \in [x_{\min}, x_{\max}].$$

In particular $|x(U V^\infty)| \le \gamma := \max(|x_{\min}|, |x_{\max}|)$
always, and $x(U V^\infty) \le x_{\max} < 0$ whenever $x^*_0, x^*_1 < 0$.

Now suppose $x_0 = A/B \in \mathbb{Q}$ ($B \ge 1$ odd, $\gcd(A, B) = 1$)
follows a prefix $U V V'$ of $c$, where $V'$ is a prefix of $V^\infty$.
Define

$$M := B \cdot 3^{O(U)}\bigl(3^{O(V)} - 2^{L(V)}\bigr)\bigl(x_0 - x(U V^\infty)\bigr) \in \mathbb{Z}.$$

Because $x_0$ and $x(U V^\infty)$ share the first
$L(U) + L(V) + L(V')$ shortcut-$T$ parity bits,
$v_2(x_0 - x(U V^\infty)) \ge L(U) + L(V) + L(V')$. Since $B$,
$3^{O(U)}$, and $3^{O(V)} - 2^{L(V)}$ are odd,
$2^{L(U) + L(V) + L(V')} \mid M$. Meanwhile,

$$|M| \le B \cdot 3^{O(U) + O(V)} (|x_0| + \gamma) = (|A| + B\gamma)\, 3^{O(U) + O(V)}.$$

- If $x_0 = x(c)$ with $c$ not eventually periodic, then
  $c \ne U_n V_n^\infty$. Because $\{B_0, B_1\}$ is prefix-free, the map
  $c \mapsto B_{c_0} B_{c_1} \dots$ is injective on $\{0, 1\}^{\mathbb{N}}$,
  so the binary parity words of $c$ and $U_n V_n^\infty$ differ, whence
  $x(c) \ne x(U_n V_n^\infty)$ and $M_n \ne 0$. Hence
  $2^{L(U_n) + L(V_n) + L(V'_n)} \le |M_n| \le (|A| + B\gamma)\, 3^{O(U_n) + O(V_n)}$;
  taking base-2 logarithms gives
  $L(V'_n) - G(U_n) - G(V_n) \le \log_2(|A| + B\gamma)$ for all $n$,
  contradicting $\limsup_{n \to \infty}(L(V'_n) - G(U_n) - G(V_n)) = +\infty$.
- If $x^*_0, x^*_1 < 0$ and $x_0 \ge 1$ is a positive integer ($B = 1$),
  then $x_0 - x(U V^\infty) > x_0 > 0$, so $M > 0$ automatically (even
  if $c$ is eventually periodic), and
  $2^{L(U) + L(V) + L(V')} \le M \le (x_0 + \gamma)\, 3^{O(U) + O(V)}$
  gives $\log_2(x_0 + \gamma) \ge L(V') - G(U) - G(V)$.

---

## Proof of (b): linear factor-complexity threshold and named families

For any $n \ge 1$, among the $p_c(n) + 1$ length-$n$ factors
$c[0 : n], c[1 : n + 1], \dots, c[p_c(n) : p_c(n) + n]$, the pigeonhole
principle yields indices $0 \le u < j \le p_c(n)$ with
$c[u : u + n] = c[j : j + n]$. Set $U := c[0 : u]$, $V := c[u : j]$
($v = j - u \ge 1$), and $V' := c[j : j + n]$. Induction on
$t \in [0, j + n)$ shows $c[t] = (U V^\infty)[t]$: for $j \le t < j + n$,
writing $t = j + r$ gives
$c[j + r] = c[u + r] = (U V^\infty)[u + r] = (U V^\infty)[j + r]$. Thus
$V'$ is a length-$n$ prefix of $V^\infty$ with $u + v = j \le p_c(n)$,
so

$$L(V') - G(U) - G(V) \ge L_{\min} n - g_{\max}(u + v) \ge L_{\min} n - g_{\max} p_c(n).$$

If $\liminf_{n \to \infty} p_c(n)/n < L_{\min} / g_{\max}$, the
right-hand side tends to $+\infty$ along a subsequence $n_k \to \infty$,
giving $x(c) \notin \mathbb{Q}$ by clause (a). If $x^*_0, x^*_1 < 0$
and $p_c(n) \le \kappa n + C_0$ for all $n \ge 1$ with
$\kappa \in [0, L_{\min} / g_{\max})$, then for any positive integer
$x_0 \ge 1$ following the first $N \ge C_0 + \kappa + 1$ blocks, setting
$n := \lfloor (N - C_0)/(\kappa + 1) \rfloor \ge 1$ guarantees
$u + v + n \le p_c(n) + n \le (\kappa + 1) n + C_0 \le N$, so clause (a)
gives

$$\log_2(x_0 + \gamma) \ge (L_{\min} - g_{\max}\kappa) n - g_{\max} C_0 \ge \frac{L_{\min} - g_{\max}\kappa}{\kappa + 1}\, N - \left(\frac{L_{\min} + g_{\max}}{\kappa + 1} C_0 + L_{\min} - g_{\max}\kappa\right).$$

For the three canonical prefix-free pairs (`x^*_0, x^*_1 < 0`),
256-bit `flint.arb` evaluation certifies:

- `L1206` ($B_0 = (110)^5 10, B_1 = (110)^6 10$):
  $L_{\min} / g_{\max} = 17 / (13\log_2 3 - 20) = 28.12183\dots$;
- `L9960` ($B_0 = 110, B_1 = 101$):
  $L / g = 3 / (2\log_2 3 - 3) = 17.65484\dots$;
- `L9400` ($B_0 = 1110110, B_1 = 1101110$):
  $L / g = 7 / (5\log_2 3 - 7) = 7.56910\dots$.

Every letter-to-letter binary coding of a word on a larger alphabet can
only decrease factor complexity. Hence all three thresholds strictly
exceed $\liminf p_c(n)/n$ for: Sturmian words ($p_c(n) = n + 1$,
automatically non-periodic), non-eventually-periodic binary codings of
ternary Arnoux-Rauzy or episturmian words ($p_c(n) \le 2n + 1$),
Thue-Morse ($p_c(n) \le \frac{10}{3} n$, also $U_k = P_k$,
$V_k = V'_k = \overline{P_k}$ of length $2^k$), Regular Paperfolding
($p_c(n) = 4n$ for $n \ge 7$), Period-Doubling
($p_c(n) \le \frac{5}{3} n + 1$, $\liminf p_c(n)/n = 3/2$), and
non-eventually-periodic binary codings of $k$-interval exchange words
($p_c(n) \le (k - 1)n + 1$) with $k \le 8$ (`L9400`), $k \le 18$
(`L9960`), or $k \le 29$ (`L1206`).

Two additional named sequences satisfy clause (a) directly:

- **Rudin-Shapiro:** Fixed point of $\sigma: a \mapsto ab, b \mapsto ac, c \mapsto db, d \mapsto dc$
  coded $a, b \mapsto 0$, $c, d \mapsto 1$, equivalently
  $a_n = (1 - r_n)/2$ with $r_n = (-1)^{\#\text{overlapping } 11 \text{ in binary}(n)}$.
  Since $\sigma^{k+2}(a) = \sigma^k(a)\sigma^k(b)\sigma^k(a)\sigma^k(c)$,
  taking $U_k = \epsilon$, $V_k = \sigma^k(a)\sigma^k(b)$ (length
  $2^{k+1}$), and $V'_k = \sigma^k(a)$ (length $2^k$) gives
  $L(V'_k) - G(V_k) \ge (L_{\min} - 2 g_{\max}) 2^k \to +\infty$
  because $L_{\min} / g_{\max} > 7.56 > 2$ on all three targets. For
  non-periodicity, the relations $r_{2n} = r_n$, $r_{4n+1} = r_n$, and
  $r_{4n+3} = -r_{2n+1}$ reduce any eventual period $P = 2^a q$ ($q$
  odd) via $r_{2n} = r_n$ and $r_{2^m + t} = r_t$ ($0 \le t < 2^{m-1}$,
  since leading `10` adds no `11` pair) to pure odd period
  $q = 2s + 1$, yielding
  $r_0 = r_1 = r_{1 + 2q} = r_{4s + 3} = -r_{2s + 1} = -r_q = -r_0$,
  contradiction.
- **Baum-Sweet:** $b_n = 1$ iff the binary expansion of $n$ contains no
  maximal block of $0$s of odd length. Every
  $n \in [5 \cdot 2^m, 6 \cdot 2^m)$ ($m \ge 1$) has top three bits
  `101` (an isolated single `0`), so $b_n = 0$ on all $2^m$ indices in
  $[5 \cdot 2^m, 6 \cdot 2^m)$, whereas $b_{2^{2m} - 1} = 1$ infinitely
  often (so $b$ is not eventually periodic). Taking
  $U_m = b[0 : 5 \cdot 2^m]$, $V_m = 0$, $V'_m = 0^{2^m - 1}$ gives
  $L(V'_m) - G(U_m) - G(V_m) \ge (L_{\min} - 5 g_{\max}) 2^m - O(1) \to +\infty$
  because $L_{\min} / g_{\max} > 7.56 > 5$ on all three targets.

---

## Proof of (c): universal upper-density complexity floor for divergent orbits

Let $n \ge 1$ have a divergent shortcut-$T$ orbit $(x_k)_{k \ge 0}$
with binary parity word $w \in \{0, 1\}^{\mathbb{N}}$, odd count
$O(k) = \sum_{t < k} w_t$, and upper odd density
$\overline{\theta} := \limsup_{k \to \infty} O(k)/k$.

Fix $m \ge 1$. Pigeonhole on the $p_w(m) + 1$ length-$m$ factors
$w[0 : m], \dots, w[p_w(m) : p_w(m) + m]$ yields
$0 \le u < j \le p_w(m)$ with $w[u : u + m] = w[j : j + m]$. Since the
first $m$ shortcut-$T$ parity bits determine an integer modulo $2^m$,
$x_j \equiv x_u \pmod{2^m}$. Because the orbit diverges, its terms are
pairwise distinct positive integers, so $x_j \ne x_u$, giving

$$2^m \le |x_j - x_u| < \max(x_u, x_j) =: x_{k^*}, \qquad k^* \in \{u, j\} \subseteq [0, p_w(m)].$$

For any $k \ge 0$, write $s := O(k) \le k$ and sort the pairwise
distinct odd positive integers $\{x_r : 0 \le r < k,\, w_r = 1\}$ in
increasing order as $x_{r_{(1)}} < \dots < x_{r_{(s)}}$, so
$x_{r_{(i)}} \ge 2i - 1$ for $1 \le i \le s$. For $s \ge 1$,
$\sum_{i=1}^s \frac{1}{2i - 1} \le 1 + \int_1^s \frac{dt}{2t - 1} = 1 + \frac{1}{2}\ln(2s - 1)$,
so $1 + y \le e^y$ applied to the exact telescoping step product yields

$$x_k = n \cdot \frac{3^{O(k)}}{2^k} \prod_{\substack{0 \le r < k \\ w_r = 1}} \left(1 + \frac{1}{3 x_r}\right) \le n \cdot e^{1/3} (2k + 1)^{1/6} \cdot \frac{3^{O(k)}}{2^k} \qquad (\forall\, k \ge 0). \tag{1}$$

First, $\overline{\theta} \ge 1/\log_2 3$: if $\overline{\theta} < 1/\log_2 3$,
then (1) would force $x_k \to 0$, contradicting $x_k \ge 1$. Next,
taking base-2 logarithms of $2^m < x_{k^*}$ via (1) gives

$$m < O(k^*)\log_2 3 - k^* + \frac{1}{6}\log_2(2 k^* + 1) + \log_2 n + \frac{1}{3\ln 2}.$$

Since $O(k^*) \le k^*$, we have $k^* \to +\infty$ and hence
$p_w(m) \ge k^* \to +\infty$ as $m \to \infty$. Given any
$\varepsilon > 0$, for all sufficiently large $m$ we have
$O(k^*) \le (\overline{\theta} + \varepsilon) k^*$, whence
$m \le ((\overline{\theta} + \varepsilon)\log_2 3 - 1) p_w(m) + o(p_w(m))$.
Dividing by $p_w(m)$, letting $m \to \infty$, then letting
$\varepsilon \to 0^+$ yields
$\limsup_{m \to \infty} m / p_w(m) \le \overline{\theta}\log_2 3 - 1$.
Taking reciprocals gives clause (c), including
$\liminf_{m \to \infty} p_w(m)/m = +\infty$ when
$\overline{\theta} = 1/\log_2 3$. Finally, on any orbit with bounded
depth $a_t \le B$, no run of ones exceeds length $B$ before an even
step, so $\overline{\theta} \le B/(B + 1)$, giving
$1/(2\log_2 3 / 3 - 1) = 17.65484\dots$ at $B = 2$ and
$1/(3\log_2 3 / 4 - 1) = 5.29880\dots$ at $B = 3$. $\blacksquare$
