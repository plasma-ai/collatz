---
name: theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_proof
desc: |
  Complete proof of L13723: joint-limit Rauzy short-cycle power
  decomposition and countable-weight Hilbert polynomial contradiction with
  Schlickewei K-span upgrade, fixed-macro {110, 101}^infty superlinear
  complexity and exponentially growing morphic exclusion via 8 h_(i+1) =
  9 h_i + s_i and Schlickewei (1977), growing-hole Toeplitz floor >=
  log_9 8, Cauchy-Binet Hankel exclusion of 0^1 1^2 0^3 1^4..., phase-rank
  block-Toeplitz exclusion through J = 100 / J = 50, and cyclotomic
  Phi_b(9, 8) exclusion of 19 distinct slopes plus Theta(L^(1 + 1/j))
  morphic families.
tags: []
sources: []
created: 2026-12-08T14:50:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_proof

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|..]]

***

## Proof of (a): joint-limit linear complexity and exponentially growing morphisms

Put $z := 2/3$, $\alpha := \log_2 3$, $\delta := \alpha - 1$,
$P := a + q$, and $H := \max(a, q)$. For any tile $v$ of $m$ true gaps
with physical length $D_v$, tile sum $U_v$, and multiplier
$g_v := 3^m z^{D_v}$, we have $U_{a b} = U_a + g_a U_b$ and
$g_{a b} = g_a g_b$. Throughout Clause (a), we work in the joint limit
$d, e \to \infty$ (where each true gap has length $d + r_i$ with
bounded offset $r_i = O(1)$, so the odd-step count satisfies
$\ell = O(N/d) = o(N)$).

### Step 1: short-cycle power decomposition

Under $p_w(n) \le C n$, averaging selects $m / 2 \le n \le m$ with
$p_w(n + 1) - p_w(n) = O_C(1)$. In the length-$n$ Rauzy factor graph,
mark the initial vertex and all right-branching vertices ($b = O_C(1)$
marks) and compress forced paths between marks. Call edges of length
$< n / (3 b)$ *short*. Every strongly connected component of short
edges is a simple cycle or an acyclic singleton (two distinct simple
return cycles of lengths $u, v < n / 3$ at an $n$-word $w'$ give
periods $u, v$, forcing $w'[n - u] = w'[n - u - v] = w'[n - v]$,
contradiction). Hence any path of length $O(T m)$ crosses
$O_C(T + 1)$ long edges and visits each short component at most once
between crossings, decomposing the prefix into $O_{C, T}(1)$ powers
$v^a$ from a dictionary of $O_C(1)$ words of length $O_C(m)$. Putting
$u_v := U_v / (1 - g_v)$ gives $U_{v^a} = (1 - g_v^a) u_v$, where
each $u_v$ has real size $\Theta(1)$, $v_2(u_v) = 0$, and
$3$-denominator log size $O_C(D)$ ($D := d m$), since $d \to \infty$
forces $g_v \to 0$.

Under exponential coded growth $\liminf M_j^{1/j} > 1$ for a
prolongable morphism $\sigma$ and coding $\psi$, Jordan decomposition
of the incidence matrix, Vandermonde inversion on dominant unit-modulus
phases, and monotonicity of $M_j$ yield $M_j \asymp j^u \lambda^j$
($\lambda > 1$), expressing any $T M_j$-prefix in $O_T(1)$ level-$j$
tiles of lengths $O(M_j)$ with the exact same finite-dictionary
representation.

### Step 2: zero-import positive height slope

Suppose $\log H = o(N)$ along a sequence with $d, e \to \infty$.
Choose $m$ with $\log H = o(D)$, $D = o(N)$, $m \to \infty$, and pass
to a diagonal subsequence stabilizing polynomial identities,
normalized endpoint positions, and the two normalized valuations
$\nu_2 = \lim v_2 / D$ and $\nu_\infty = \lim -\log_2 |\cdot| / (\delta D)$.
Form the subfield $K_0$ from $P / q$, $3^\ell$, and ratios of
equal-weight endpoint monomials (every nonzero element of $K_0$ has
logarithmic height $o(D)$ because $\ell = O_T(m) = o(D)$), and form
$K$ from finite $K_0$-sums of lifted endpoint monomials; least
surviving weight dominates at both places, giving one common
completion $\widehat{K}$. The parsed prefix defines
$\mathcal{F} = P / q + \sum_v f_v u_v$ over $\widehat{K}$ with
$\mathcal{F}_2 = 0$ and $\nu_\infty(\mathcal{F}_\infty) = 0$, so the
global and local degree-$h$ monomial span dimensions obey
$r_2(h) + r_\infty(h - 1) \le r(h)$.

To kill weights $< S$ in the transition series from a global basis to
a local basis, only finitely many transition weights occur; let
$\Gamma$ be the finitely generated group they generate with $1$, let
$l \le 1$ generate $\Gamma \cap \mathbb{Q}$, extend $l$ to a
$\mathbb{Z}$-basis of $\Gamma$, and restrict transverse coordinates to
$[-B, B]$. For $S / k < r(h) / r_v(h)$, taking $k$ then $B$ large
yields a nonzero $K_0$-combination $W$ of valuation $\ge S$ and
denominator $\le 3^{(k + O_C(h)) D} 2^{o(D)}$; comparing at
$v = 2, \infty$ forces $r_2(h) \ge r(h) / \alpha$ and
$r_\infty(h) \ge \delta r(h) / \alpha$. By Dickson's lemma, all three
functions are eventually rational polynomials in $h$, squeezing the
rational limit $\lim r_2(h) / r(h)$ to $1 / \alpha$, contradicting
$\alpha \notin \mathbb{Q}$.

### Step 3: Schlickewei product-slope upgrade

Suppose $\log_2(P q) < (1 - \varepsilon) N$. Choose $m \asymp e / B$
($B$ large fixed), stopping at the last compressed endpoint before the
end, retaining length $n = N - O_C(N / B)$ and dictionary denominator
log size $D_0 = O_C(n / B)$. Construct the sequence field $K$ as in
Step 2, normalized by $n$ and **omitting $P/q$ from $K_0$**. Because
each endpoint monomial $3^\ell z^p$ satisfies
$\log_2 |3^\ell z^p| + \delta v_2(3^\ell z^p) = \ell \log_2 3 = o(n)$
(as $d \to \infty$) and every nonzero element of $K_0$ has log height
$o(n)$, every nonzero scalar in $K^\times$ satisfies
$\log_2 |\cdot| + \delta v_2(\cdot) = o(n)$.

Let $V_h$ be the **$K$-span** of degree-$\le h$ tile monomials
(dimension $r = r(h)$ over $K$). We claim every nonzero $W \in V_h$
obeys

$$\bigl|\log_2 |W| + \delta v_2(W)\bigr| \;\le\; 4 r h D_0 + o(n).$$

Indeed, multiply $W$ by a scalar in $K^\times$ (shifting the left-hand
side by $o(n)$) to clear $K$-denominators, shift the least normalized
exponent to $0$, and set one coefficient at exponent $0$ equal to $1$;
then every term has $v_2 \ge -o(n)$ and real magnitude $\le 2^{o(n)}$
(so all coefficient heights over $K_0$ are $2^{o(n)}$, ruling out
unbounded $2$-power rescalings outside $K$). Take coordinates
$t^a g u_i$ where $u_i$ is a $K$-monomial basis of $V_h$, $t^a$ ranges
over a large lattice cube of endpoint $S$-units, and $g$ ranges over a
monomial basis of a degree layer in the finitely many small-height
$K_0$-coefficients of $W$. Multiplying by $W$ enlarges cube and layer
by fixed amounts (ratio $\le 2$). Replacing $M$ interior cube-layer
pivots in the designated $u_i$-block by $t^a g W$ at the tested place
gives independent forms (coefficient $1$ on the least-exponent pivot).
Clearing the common tile denominator to power $h$ costs at most
$4 r M h D_0 + o(n)$ bits across the product ($t^a$ are $S$-units and
$K_0$-denominators cost $o(n)$); any excess cancellation $> 4 r h D_0 + o(n)$
at either place triggers published **Schlickewei (1977, *Arch. Math.*
29, 267–270)** (journal-only), contradicting $\mathbb{Q}$-independence
of the coordinates.

Choose $h$ (independent of $B$, since $r(h) \le \binom{h + k}{k}$)
with $s = r(h + 1) \le (1 + \eta) r(h)$ ($\eta = \varepsilon / 30$).
If $(P / q) V_h \cap V_{h + 1} \ne 0$, write $P / q = E / A$ with
$E \in V_{h + 1}$ and $A \in V_h \setminus \{0\}$. Since the retained
prefix sum $U$ is $K$-linear in degree-$1$ tiles, both $A$ and
$E + U A$ are nonzero elements of the $K$-span $V_{h + 1}$, yet their
quotient $(E + U A) / A = P / q + U \ge 1$ has $v_2 \ge n$, giving
imbalance $\ge \delta n$, contradicting $8 s (h + 1) D_0 + o(n)$ for
large $B$. Hence $P V_h$ and $q V_{h + 1}$ are linearly independent
over $\mathbb{Q}$. Enlarging cube and layer with ratio $\le 1 + \eta$
and replacing interior first-block pivots at $v = 2$ by multiples of
$P + q U$ (dropping old pivot $2$-adic factors to handle $2 \mid P$)
yields per-pivot three-place log product
$\le (1 + \eta)^3 \log_2(P q) - n + O_C((h + 1) D_0) + o(n) < 0$,
contradicting Schlickewei. Since $P q \le 2 H^2$,
$\liminf \log_2 H / N \ge 1 / 2$.

---

## Proof of (b): fixed-macro `{110, 101}^infty` complexity, morphic, and Toeplitz exclusions

Throughout Clause (b), set $\lambda := 9/8$, $r := 8/9$,
$h_n := (x_n + 5)/2$, and $V(u) := \frac{1}{9}\sum_{j < |u|} u_j r^j$.
For any positive odd-denominator rational follower $x_0 = a / q > 0$
of $\{110, 101\}^\infty$ ($q$ odd, first bit $1 \implies a$ odd),
$q h_n \in \mathbb{Z}_{> 0}$ for all $n \ge 0$ and the exact macro
recurrence $8 h_{n + 1} = 9 h_n + s_n$ ($s_n \in \{0, 1\}$) iterates
along any length-$J$ prefix $w$ to

$$R_w := h_0 + V(w) = r^J h_J, \qquad R_w \ge h_0 > 0, \qquad |R_w|_2 \le 8^{-J}. \tag{1}$$

### Part (1): fixed-macro superlinear complexity and exponentially growing morphic exclusion

**Prefix obstruction.** Suppose along infinitely many scales $n$, a
prefix $w$ of length $J \ge 10(d + 2) M$ ($J = O(n)$) is a bounded
concatenation of powers $u_i^e$ (unbounded $e$ allowed) of at most $d$
nonempty dictionary words $u_i$ of length $\le M = C n$. Pass to a
diagonal subsequence fixing the ordered concatenation type list so
that every $\mathbb{Z}$-combination of exponent sequences (word
lengths, chunk lengths, and starting positions, all $O(n)$) is
eventually constant or tends to $\pm\infty$, and every rational
polynomial in the associated powers of $r$ and $g_i := V(u_i)$ is
eventually zero or nonzero. Modulo eventually constant sequences, lift
a $\mathbb{Z}$-basis of the torsion-free exponent group to Laurent
variables $z_1, \dots, z_k$ ($k \ge 1$ since $J \to \infty$). Because
$|r^e|_\infty = (8/9)^e$ and $|r^e|_2 = 8^{-e}$ **both** decrease as
$e \to +\infty$, every nonzero Laurent polynomial has the **same**
unique least-exponent dominant monomial at both $\infty$ and $2$.

Put $F := \mathbb{Q}(z_1, \dots, z_k)$ and pick an $F$-basis
$b_1, \dots, b_s$ of $\operatorname{span}_F\{1, g_1, \dots, g_d\}$
with $1 \in \{b_j\}$ ($s \le d + 1$). Since $h_0 \in \mathbb{Q} \subseteq F$
and $V(u v) = V(u) + r^{|u|} V(v)$,
$V(u^e) = V(u)(1 - r^{e |u|}) / (1 - r^{|u|})$, clearing denominators
gives fixed-coefficient Laurent polynomials $D \ne 0$ and $A_j$ with

$$D(z) R_w = \sum_{j = 1}^s A_j(z) b_j. \tag{2}$$

Choose a least-exponent monomial $z^v$ across all $A_j$, occurring in
slot $j_0$. Since $|b_j|_\infty \le 1$ and $R_w \ge h_0 > 0$, the real
comparison $|D(z)|_\infty h_0 \le |D(z) R_w|_\infty \ll (8/9)^{e(v)}$
forces $e(v) - e_{\mathrm{dom}}(D)$ to be bounded above, hence

$$|D|_2 / |z^v|_2 = O(1). \tag{3}$$

Fix a large box $B = [-b, b]^k \cap \mathbb{Z}^k$ and form the vector
with coordinates $z^t b_j$ ($t \in B, 1 \le j \le s$), which are
$\mathbb{Q}$-linearly independent as sequences (dimension $s |B| \ge 2$).
At $\infty$ and $3$, take coordinate forms; at $2$, for every $t$
whose shifted supports in (2) stay inside $B$ (at least $|B|/2$
indices for large $b$), replace coordinate $(t + v, j_0)$ by the
fixed-coefficient linear form $z^t D R_w$. Ordering replaced slots by
the exponent order makes the replaced block upper-triangular with
nonzero constant diagonal $[z^v] A_{j_0}$, hence independent. Each
unmodified coordinate has $3$-place product
$|b_j|_\infty |b_j|_2 |b_j|_3 \le 9^M$ (as $b_j \in \mathbb{Z}_2$ has
denominator dividing $9^M$). Each replaced coordinate uses
$|z^{t + v}|_\infty |z^{t + v}|_3 |z^t|_2 = |z^v|_2^{-1}$, so by (1)
and (3) its $3$-place product is at most
$(|D|_2 / |z^v|_2) |R_w|_2 |b_{j_0}|_\infty |b_{j_0}|_3 = O(8^{-J} 9^M)$.
Multiplying across all coordinates gives total $3$-place product at
most $(9^{s M} O(8^{-J/2}))^{|B|} \le \exp(-c n)$ (since
$J \ge 10(d + 2) M$ and $s \le d + 1$), with rational height
$\exp(O_B(n))$ after clearing $S$-unit denominators. Published
**Schlickewei (1977)** forces an infinite subsequence into a fixed
proper rational hyperplane, contradicting diagonal extraction.

**Superlinear complexity.** An eventually periodic macro tail of
period $p$ forces its initial state to equal
$-U(w)/(9^p - 8^p) \in [-1, 0]$, contradicting positivity $h_t > 0$. If
$p_s(N) \le C N$ for unbounded $N$, averaging on $[\lfloor N/2 \rfloor, N]$
yields unbounded $n$ with $p_s(n) = O_C(n)$ and
$p_s(n + 1) - p_s(n) = O_C(1)$. Marking the initial vertex and all
right-branching vertices in the length-$n$ Rauzy graph ($D_0 = O_C(1)$
marks) and compressing forced paths ($\le 2 D_0$ edges, each length
$\le p_s(n) + 1$), every strongly connected component of short edges
(length $< n / (3 D_0)$) is a simple cycle or acyclic singleton (two
distinct simple return cycles of lengths $p, q < n / 3$ at an $n$-word
$v$ contradict $v[n - p] = v[n - p - q] = v[n - q]$). Fixing large $T$
and tracing to the first compressed endpoint past $T n$ bits expresses
the prefix as a bounded concatenation of powers from a dictionary of
$\le 3 D_0 + 1$ words of length $O_C(n)$ (both independent of $T$),
triggering the prefix obstruction and proving
$\lim_{L \to \infty} p_s(L)/L = \infty$.

**Exponentially growing morphic exclusion.** Suppose $s = \psi(\sigma^\infty(a))$
for a prolongable morphism $\sigma$ on a finite alphabet $\Sigma$ and
coding $\psi$ (possibly erasing) whose coded prefix lengths
$M_t := |\psi(\sigma^t(a))|$ satisfy $\liminf M_t^{1/t} > \beta > 1$.
Fix an integer $k \ge 1$ with $\beta^k \ge 10(|\Sigma| + 2)$.
Minimizing $M_r / \beta^r$ over tails yields arbitrarily large
$r = n + |\Sigma|$ with $M_{r + k} \ge \beta^k M_r$. Every letter $b$
accessible from $a$ occurs in $\sigma^{|\Sigma|}(a)$, so each coded
level-$n$ tile $\psi(\sigma^n(b))$ is a subword of $\psi(\sigma^r(a))$
and has length $\le M := M_r$. Meanwhile
$\psi(\sigma^{r + k}(a)) = \psi(\sigma^n(\sigma^{|\Sigma| + k}(a)))$
is a concatenation of at most $|\sigma^{|\Sigma| + k}(a)| = O_k(1)$
nonempty level-$n$ tiles from a dictionary of size $\le |\Sigma|$,
with total length $J = M_{r + k}$ obeying
$10(|\Sigma| + 2) M \le J \le |\sigma^{|\Sigma| + k}(a)| M = O_k(M)$,
triggering the prefix obstruction and yielding a contradiction.

### Part (2): growing-hole Toeplitz floor $\ge \log_9 8$

Fix $t \ge 1$ and put $J := t P$. Comparing macro blocks at $0$ and
$P$ through length $J$, mismatches lie in a fixed number of intervals
of total width $\le t W_P + O(1)$. Trim every nonempty mismatch
interval to its **first and last actual mismatch**, so its leading
difference coefficient is $\pm 1$, giving $Y_i = r^{e_i} G_i(r)$ with
$v_2(Y_i) = 3 e_i$, $|G_i(r)|_\infty \le 9$, $|G_i(r)|_2 = 1$, and
$|G_i(r)|_3 \le 9^{\mathrm{width}_i}$. Passing to a subsequence, merge
any neighboring intervals whose starts stay at bounded distance
(adding $O(1)$ total width) and re-trim, so remaining starts $e_i$
diverge pairwise. Putting $\Delta := q(h_P - h_0) \asymp \lambda^P$
gives the exact identity

$$9 \Delta + q \sum_i Y_i = 9 q r^J (h_{P + J} - h_J).$$

If the mismatch set is empty, then $8^J \mid 9 \Delta \asymp \lambda^P$,
impossible for large $P$. Otherwise use coordinate forms at $\infty, 3$
and the left-hand side at $2$; each $Y_i$ has
$|r^{e_i}|_\infty |r^{e_i}|_2 |r^{e_i}|_3 = 1$, giving $3$-place
product $O_{q, t}(\lambda^P 8^{-t P} 9^{t W_P})$ and height
$\exp(O_{q, t}(P))$. If this decays exponentially, published
**Schlickewei (1977)** forces a fixed rational hyperplane; real growth
kills the $\Delta$-coefficient, and pairwise diverging valuations
$v_2(Y_i) = 3 e_i$ kill the first surviving $Y_i$ at $v = 2$. Hence
$W_P / P \ge \log_9 8 - t^{-1}\log_9 \lambda - o(1)$; sending
$t \to \infty$ gives $\liminf W_P / P \ge \log_9 8 = 0.946394\dots$.

### Part (3): zero-import exclusion of $0^1 1^2 0^3 1^4 \cdots$

Put $T_i := i(i + 1)/2$. The jumps of $s = 0^1 1^2 0^3 1^4 \cdots$
obey $(1 - r) S(r) = 1 - \sum_{i \ge 0} (-1)^i r^{T_i}$. If this sum
equaled $A / B \in \mathbb{Q}$ in $\mathbb{Q}_2$ ($B$ odd), then
$X_t := (-1)^t B r^{-T_t}(A / B - \sum_{i < t} (-1)^i r^{T_i}) \in \mathbb{Z}$
with $|X_t|_\infty \le C \lambda^{T_t}$. By Cauchy–Binet on
$\det(X_{i + j})_{0 \le i, j < k}$, the $(j_0 < \dots < j_{k - 1})$
summand has $v_2 / 3 = \sum_{i < k}(T_{j_i} + 2(k - 1 - i) j_i)$,
uniquely minimized at $j_i = i$, so the determinant is a nonzero
integer divisible by $8^{\sum_{i < k} T_i}$ while
$|\det| \le k! C^k \lambda^{k T_{2 k - 2}}$. Comparing cubic
exponents contradicts $9^{12} < 8^{13}$ for large $k$.

---

## Proof of (c): block-Toeplitz Cauchy–Binet through $J = 100$ / $J = 50$

Suppose $F = \sum_{b \ge 0} r^{N(b)} = -9 h_0 \in \mathbb{Q}_2$ is
rational with denominator $B > 0$. Then
$X_b := B \lambda^{N(b)}(F - \sum_{j < b} r^{N(j)}) \in \mathbb{Z}$
obeys $X_b = C \lambda^{N(b)} + O(1)$ ($C < 0$). Choose phase width
$h \ge 1$ ($2 h - 2 < J$), put $D := J + (h - 1)^2$ (equal slopes) or
$D := J + 2 h(h - 1)$ (single exceptional slope), $K := h n$,
$T := \lceil K / D \rceil + 2$, and form the $K \times K$ block matrix
$H_{(i, s), (j, c)} := X_{J(T + i + j) + s + c}$ ($i, j < n$;
$s, c < h$).

- **Real nonvanishing:** Dividing out positive row/column factors
  leaves $C g_{s c}(i - j) + o(1/K)$ with
  $g_{s c}(u) = r^{a u^2 / 2 + d u (s - c)}$. Its Laurent symbol
  $G(z)$ has $G(1)_{s c} = \sum_u r^{a u^2 / 2} x_u^s x_u^{-c}$
  ($x_u = r^{d u}$ strictly decreasing); by Cauchy–Binet every term of
  $\det G(1)$ has the identical nonzero sign $(-1)^{\binom{h}{2}}$, so
  $\det G(1) \ne 0$, guaranteeing a nonzero minor of $H$ of order
  $K - o(K)$.
- **Phase-matrix rank mass:** For equal slopes, each mode $d m$ has
  phase matrix $r^{d(s + c - b)_+}$ ($b = J - (m \bmod J)$) of rank
  $\le 1 + \max(0, \min(b, 2 h - 2 - b))$, summing over one period to
  $D = J + (h - 1)^2$. For $(d, \dots, d, e)$, interior masks have
  rank $1$ and edge staircase masks have rank
  $\le \min(b + 1, 2 h - 1 - b)$, summing to $D = J + 2 h(h - 1)$.
- **Cauchy–Binet comparison:** Applying Cauchy–Binet at $2$ (forward)
  and $3$ (backward) against the real upper bound yields the exact
  integer contradiction test

$$8^{4 D^2 + 8 h D + 7 h^2} \;>\; 9^{(2 D + h)^2},$$

verified in [evidence/main.py](evidence/main.py) for every
$1 \le J \le 100$ (equal slopes, $h = 10, D = 181$ at $J = 100$) and
every $1 \le J \le 50$ (single exceptional slope, $h = 5, D = 90$ at
$J = 50$).

---

## Proof of (d): 19 distinct slopes via $\Phi_b(9, 8)$ and $\Theta(L^{1 + 1/j})$ families

### Part (1): 19 distinct slopes $d(1, 2, \dots, 18, 39)$

Scaling by $d$ replaces $\Phi_b(9, 8)$ by $\Phi_b(9^d, 8^d)$,
multiplying all cubic log coefficients by $d$, so take $d = 1$. Here
$J = 19$, $a = 210 = 2 \cdot 3 \cdot 5 \cdot 7$,
$U = \{i(i + 1)/2 : 0 \le i < 19\}$, and the epoch Hankel matrix at
$T = 0$ has normalized $2$-adic, $3$-adic, and real cubic coefficients
$a V_2, a V_3, a A \log\lambda$ where
$V_2 = \frac{1}{3 J} + \frac{1}{6 J^2}$,
$V_3 = \frac{1}{3 J} - \frac{1}{6 J^2}$, $A = 2/3$. Replacing
$\lambda$ by an indeterminate $z$ gives
$Y_{t + 1} = A_0 z^{a t} Y_t - B A_0 \sum_i c_i z^{(a - u_i) t}$. At
a primitive $b$-th root of unity $\zeta$ ($g = \gcd(b, a)$,
$p = b / g$, $m_g = |U \bmod g|$), expanding $z = \zeta(1 + w)$ yields
$\Phi_b$-order $\ge \sum_{e \ge 1}(k - p[e + m_g \lceil e / 2 \rceil])_+$.
Multiplying distinct monic cyclotomic specializations $\Phi_b(9, 8)$
(all coprime to $6$, with log size $\varphi(b)\log 9 + O(1)$)
contributes an extra cubic divisor $L \log 9$ where

$$L \;=\; \sum_{g \mid 210} P_g g^2 \max\!\left\{\frac{1}{6(m_g + 1)^2},\; \frac{1}{3(m_g + 2)^2}\right\}, \qquad P_g := \prod_{p \mid 210} \frac{\mathbf{1}_{p \mid g} + p\,\mathbf{1}_{p \nmid g}}{p + 1}.$$

Exact rational arithmetic confirms $8^{93} > 9^{88}$ and
$(A + V_2)\cdot 88 > (A - V_3 - L / 210)\cdot 93$, contradicting
integrality of the nonzero Hankel determinant.

### Part (2): $\Theta(L^{1 + 1/j})$ morphic families ($j \ge 2$)

Epoch $n$ is $0^{32^n} 1 0^{g(n)} 1$ with
$g(n) = \sum_{i = 0}^j \binom{n}{i} = \Theta(n^j)$. At the start
$t_n = 32^n / 31 + O(n^{j + 1})$ of the zero run,
$8^{32^n} \mid q h_{t_n} > 0$, contradicting
$q h_{t_n} \ll (9/8)^{t_n}$ since $8^{32} > 9$. Past epoch
$\lceil \log_{32} L \rceil$, a length-$L$ window hits at most one
marker pair, yielding $\Theta(L)$ placements for each of
$\Theta(L^{1/j})$ visible gap lengths $g(n) \le L/2$, so the factor
complexity is $\Theta(L^{1 + 1/j})$. $\blacksquare$
