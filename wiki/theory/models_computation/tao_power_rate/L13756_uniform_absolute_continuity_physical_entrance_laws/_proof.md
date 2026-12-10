---
name: theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof
desc: |
  Proof of L13756: zero-import joint digit mixing (E2)-(E3), interval block
  replacement (E4), scale descent (E5), maximal-Hoeffding anti-concentration
  (E6)-(E8), and uniform absolute continuity (E1); pointwise ceilings (1)-(2),
  ternary descent (4), quinary nonentry (5), good-set/collision (E9)-(E11), and
  timed ceiling (E12); odd-part bijection, black-box L13709(c1) doubling (9) vs
  Step 3 odd-witness bound (E13), and timed converse (10) via Tao Prop. 1.11.
tags: []
sources:
  - Terence Tao, Almost all orbits of the Collatz map attain almost bounded
    values, Forum Math. Pi 10 (2022), e12 (arXiv:1909.03562v7), Proposition 1.11
    (library/tao_2019_almost_all_orbits/proposition_1_11).
created: 2026-12-10T01:17:45Z
updated: 2026-12-10T01:17:45Z
---

# theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|..]]

***

This proof covers all clauses of `L13756`. Clauses (a), (b), and (c1) are
completely self-contained (zero imports). Clause (c2) consumes
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
for the black-box doubling bound `(9)` and
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof|L13709/_proof.md]]
Part (c1) Step 3 (odd witnesses) for `(E13)`. Clause (c3) consumes
[[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao (2019), Proposition 1.11]].

Throughout, for $(a, c) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$, $T(x) = x/2$
for even $x$ and $T(x) = (a x + c)/2$ for odd $x$ on $\mathbb{Z}_{\ge 1}$.
Notice that for every odd $x \ge M + 1$ with $M \ge 1$,
$T(x) \ge (3(M + 1) - 1)/2 = \frac{3}{2} M + 1 > M$, so an odd input strictly
above $M$ never enters $[1, M]$; every positive-time first entrance occurs from
an even predecessor $2 z > M$ to $z \in I_M = (M/2, M] \cap \mathbb{Z}$.

## Proof of (a): Uniform absolute continuity of physical first-entrance laws

### Step 1: Self-contained joint digit mixing `(E2)`–`(E3)`

Let $g_1, g_2, \dots$ be i.i.d. geometric random variables with
$\Pr(g_i = e) = 2^{-e}$ ($e \ge 1$), and set
$L_n := \sum_{i=1}^n g_i$ and
$Y_n := \sum_{i=1}^n 3^{i-1} 2^{-L_i} \in \mathbb{Z}_3$. Every dyadic rational
reduces canonically modulo any power of $3$. For a probability vector
$p = (p_0, p_1, p_2)$ on $\mathbb{Z}/3\mathbb{Z}$, define its digit
chi-square information
$J(p) := 3 \sum_{i=0}^2 (p_i - 1/3)^2 \in [0, 2]$. Let $J_h(n)$ denote the
expectation of $J$ applied to the conditional law of the $h$-th base-$3$ digit
of $Y_n$ (indexing the units digit as $h = 1$) given $L_n$ and
$Y_n \bmod 3^{h-1}$.

1. *Convolution and monotonicity.* By Parseval's identity on
   $\mathbb{Z}/3\mathbb{Z}$, $J(p) = 2 |\hat{p}(1)|^2$ (since
   $\hat{p}(2) = \overline{\hat{p}(1)}$), whence for independent digits
   $p, p'$,
   $$
   J(p * p') = 2 |\hat{p}(1)|^2 |\hat{p}'(1)|^2 = \frac{1}{2} J(p) J(p').
   $$
   Because $J$ is convex in $p$ and invariant under affine bijections
   $x \mapsto u x + w \bmod 3$ ($3 \nmid u$), forgetting conditioning
   variables can only decrease $J$. Prepending one independent geometric gap
   $g$ maps $(L_n, Y_n) \mapsto (L_n + g,\, 2^{-g}(1 + 3 Y_n))$; conditional on
   $g$, digit $h + 1$ of $Y_{n+1}$ is an affine unit image of digit $h$ of
   $Y_n$, so merging over $g$ gives $J_{h+1}(n + 1) \le J_h(n)$ for all
   $h, n \ge 1$. Splitting off the first $r$ gaps yields
   $Y_n = Y_r + 3^r 2^{-L_r} Y'_{n-r}$ with $(L_r, Y_r)$ independent of
   $(L'_{n-r}, Y'_{n-r})$. Conditioning on
   $(L_r, Y_r \bmod 3^{h-1}, L'_{n-r}, Y'_{n-r} \bmod 3^{h-1-r})$ fixes the
   carry into digit $h$ deterministically and keeps digit $h$ of $Y_r$
   independent of digit $h - r$ of $Y'_{n-r}$ (multiplied by the unit
   $2^{-L_r}$); merging down to $(L_n, Y_n \bmod 3^{h-1})$ gives, for all
   $h > r$ and $n \ge r$,
   $$
   J_h(n) \le \frac{1}{2} J_h(r)\, J_{h-r}(n - r).
   $$
2. *Entropy budget.* Set $L = L_r$, $B = 2^L Y_r \in \mathbb{Z}_{\ge 1}$, and
   $N = \lceil L \log_3 2 \rceil$. The tuple $(L, r, B)$ determines the gap
   word $(g_1, \dots, g_r)$ uniquely: for $r > 1$,
   $B - 3^{r-1} = 2^{g_r} B'$ with $B'$ odd, recovering $g_r$ recursively and
   finally $g_1$ from $L$. Given $L$ and $Y_r \bmod 3^N$, the only remaining
   ambiguity in $B$ is $Q = \lfloor B / 3^N \rfloor$. Since $3^N \ge 2^L$, we
   have $Q \le Y_r$. Moreover,
   $$
   \mathbb{E}[\sqrt{Y_r}]
   \le \sum_{i=1}^r 3^{(i-1)/2} \bigl(\mathbb{E}[2^{-g_1/2}]\bigr)^i
   = \frac{1}{2\sqrt{2} - 1}\sum_{i=0}^{r-1} \left(\frac{\sqrt{3}}{2\sqrt{2} - 1}\right)^i
   = O(1),
   $$
   because $\sqrt{3}/(2\sqrt{2} - 1) = 0.94729004... < 1$. Comparing the law of
   $Q$ to the normalized distribution proportional to $e^{-\sqrt{q}}$ via
   Gibbs' inequality yields $H(Q) = O(1)$; comparing $L$ to a geometric
   distribution of mean $2 r$ gives $H(L) = O(\log(2 r))$. Since the gap word
   has entropy $\mathbb{E}[L]\ln 2 = 2 r \ln 2$ and
   $N \ln 3 \ge L \ln 2$, we obtain
   $$
   \mathbb{E}[N]\ln 3 - H(Y_r \bmod 3^N \mid L)
   \le \ln 3 + H(L) + H(Q) = O(\log(2 r)).
   $$
   For each retained digit, Pinsker's inequality gives
   $D_{\mathrm{KL}}(p \| U_3) \ge \frac{1}{2}\|p - U_3\|_1^2 \ge \frac{1}{2}\|p - U_3\|_2^2 = J(p)/6$.
   For $r = 10 v$ and $11 v < h \le 12 v$, since
   $12 \log_2 3 = 19.01955... < 20 = \mathbb{E}[L_{10 v}]$, Cramér's lower tail
   for the geometric sum gives $\Pr(N < h) \le e^{-c v}$ ($c > 0$ absolute).
   Bounding omitted digits by $J \le 2$ gives
   $\sum_{11 v < h \le 12 v} J_h(10 v) \ll \log(2 v) + v e^{-c v}$.
3. *Iteration with excess digits.* For integer $d \ge 0$, define
   $F_h^{(d)} := J_h(h - d)$ for $h \ge \max(1, d)$. Monotonicity
   $J_{h+1}(n+1) \le J_h(n)$ says that $h \mapsto F_h^{(d)}$ is nonincreasing.
   Applying the split bound at $r = 10 v$ and averaging over
   $11 v < h \le 12 v$ yields, for every $v \ge \max(1, d)$,
   $$
   F_{12 v}^{(d)}
   \le \frac{1}{v} \sum_{11 v < h \le 12 v} F_h^{(d)}
   \le \frac{1}{2 v}\left(\sum_{11 v < h \le 12 v} J_h(10 v)\right) F_v^{(d)}
   \ll \frac{\log(2 v)}{v}\, F_v^{(d)}.
   $$
   Given fixed $B, C > 0$, choose integer $p > B$ and start at
   $v_0 = \lfloor h / 12^p \rfloor$. For $0 \le d \le C\sqrt{h}$ and large $h$,
   $v_0 \ge \max(1, d)$ holds, and $p$ iterations from $F_{v_0}^{(d)} \le 2$
   give $F_h^{(d)} \ll_{B, C} h^{-B}$. Now for $h \le j$, $Y_j \bmod 3^h$
   depends only on the first $h$ gaps, and adding the independent tail
   $L_j - L_h$ can only reduce digit information, so $J_h(j) \le F_h^{(0)}$;
   for $j < h \le j + u$ ($u \le C\sqrt{j}$), set $d = h - j \le C\sqrt{h}$ to
   get $J_h(j) = F_h^{(d)} \ll_{B, C} h^{-B}$. By the KL chain rule and
   $D_{\mathrm{KL}}(p \| U_3) \le \chi^2(p \| U_3) = J(p)$,
   $$
   D_{\mathrm{KL}}\!\bigl(\mathcal{L}(L_j, Y_j \bmod 3^H) \,\big\|\, \mathcal{U}_{q, H}\mathcal{L}(L_j, Y_j \bmod 3^q)\bigr)
   \le \sum_{h = q + 1}^{j + u} J_h(j) \ll_{B, C} q^{-(B - 1)}.
   $$
   Pinsker's inequality (choosing $B = 2 A + 1$) proves `(E2)`. Forgetting
   $L_j$, setting $j = q$, and lifting from $m$ to $q$ gives `(E3)`.

### Step 2: Block replacement `(E4)`

Let the input be uniform on $[V, (1 + \omega) V) \cap (r + 3^u \mathbb{Z})$
with $0 < \omega \le 1$, real $V \ge 2$, $b_V := \log_2 V$,
$\omega V \ge V^\theta$ (fixed $0 < \theta \le 1$), $u \ll_\theta \sqrt{b_V}$,
$t \asymp_\theta b_V$ with $t \le \theta b_V / 5$, $W_j := V 3^j 2^{-t}$, and
$q \asymp_\theta \sqrt{b_V}$.

1. *Parity periodicity (all four maps).* By induction on $t$, adding $2^t$ to a
   start preserves its first $t$ parities and shifts its $t$-th state by the
   odd integer $a^{A_t}$: after $i$ steps the difference is an odd multiple of
   $2^{t - i}$. Hence every length-$t$ parity word corresponds bijectively to
   one residue class modulo $2^t$. Intersecting with $r \bmod 3^u$ on
   $[V, (1 + \omega) V)$ yields each word class with weight
   $2^{-t}(1 + O(2^t 3^u / (\omega V)))$.
2. *Affine lattice segment.* For a length-$t$ word with $j \ge 1$ odd steps at
   positions $0 \le i_1 < \dots < i_j \le t - 1$, reverse gaps from the right:
   $L_r = t - i_{j + 1 - r}$ ($1 \le r \le j$), so all gaps are $\ge 1$,
   $L_j \le t$, and $t - L_j$ counts initial leading zeros. Then
   $T^t(x) = 3^j 2^{-t} x + c Y_j$, mapping the word's inputs bijectively onto
   $$
   \bigl([W_j, (1 + \omega) W_j) + c Y_j\bigr)
   \cap \bigl((3^j 2^{-t} r + c Y_j) + 3^{j + u}\mathbb{Z}\bigr).
   $$
   By the affine recursion, $|c Y_j| \le 5 (3/2)^t$. Removing the real shift
   $c Y_j$ while retaining the residue class modulo $3^{j + u}$ incurs relative
   symmetric-difference error
   $$
   O\!\left(\frac{|c Y_j| + 3^{j + u}}{\omega W_j}\right)
   = O\!\left(\frac{3^t + 2^t 3^u}{\omega V}\right),
   $$
   since $3^j$ cancels in $3^{j + u}/W_j = 2^t 3^u / V$. Because
   $t \le \theta b_V / 5$ and $\omega V \ge V^\theta$, both
   $3^t/(\omega V) \le V^{-(1 - (\log_2 3)/5)\theta}$ and
   $2^t 3^u/(\omega V) \le V^{-4\theta/5 + o(1)}$ decay exponentially in $b_V$.
3. *Applying `(E2)`.* Every word of odd count $j$ now shares the real interval
   $[W_j, (1 + \omega) W_j)$ and has fair weight $2^{-t} = 2^{-(t - s)} 2^{-s}$
   where $s = L_j \le t$. Tilting each $s$-slice of `(E2)` by
   $2^{-(t - s)} \mathbf{1}_{s \le t} \le 1$, forgetting $s$, multiplying by
   the ternary unit $c$, and shifting by $3^j 2^{-t} r$ (which vanishes modulo
   $3^q$ once $q \le j$) commutes with $\mathcal{U}_{q, j + u}$. Thus the joint
   sublaw on $2 t / 5 \le j \le 3 t / 5$ lies within $O_{B, \theta}(b_V^{-B})$
   in total variation of the mixture assigning weight
   $$
   b_{t, j}(v) := \sum_{s \le t} 2^{-(t - s)} \Pr(L_j = s,\; c Y_j \equiv v \bmod 3^q) \tag{E4}
   $$
   to the uniform counting law on
   $[W_j, (1 + \omega) W_j) \cap (v + 3^q \mathbb{Z})$ (where fine-to-coarse
   mixing inside $[W_j, (1 + \omega) W_j)$ costs $O(3^{j + u}/(\omega W_j)) = O(2^t 3^u/(\omega V))$).
   By the binomial tail, mass outside $2 t / 5 \le j \le 3 t / 5$ is
   $O(e^{-c_\theta b_V})$, and $\sum_v b_{t, j}(v) = 2^{-t}\binom{t}{j}$.

### Step 3: Scale descent `(E5)`

Assume $\omega \ge M^{\theta - 1}$ (so $\omega V \ge V^\theta$ for all
$V \ge M$) and fix $\beta := \theta / 200$. While $V > M^{1 + 4\beta}$, apply
Step 2 with $t = \lfloor \beta \log_2 V \rfloor$ and
$q = \lfloor \sqrt{\log_2 V} \rfloor$, retaining $2 t / 5 \le j \le 3 t / 5$.
Because $\frac{3}{5}\log_2 3 = 0.950977... < 1$, every retained branch satisfies
$$
(1 - \beta)\log_2 V \le \log_2 W_j \le (1 - \eta_\theta)\log_2 V
$$
for a fixed $\eta_\theta > 0$ at large $M$, so
$u_{\mathrm{new}} = q \le 2\sqrt{\log_2 W_j}$ is preserved across stages. Since
$T(x) \ge x/2$ for all $x \ge 1$ on all three ternary maps (for $3x - 1$,
odd $x \ge 1$ has $(3x - 1)/2 \ge x$), every trajectory during a block stays at
or above $V 2^{-t} > M^{(1 + 4\beta)(1 - \beta)} > M$ (for small $\beta$ and
large $M$), so no physical crossing occurs during preliminary blocks. When the
loop stops, every terminal component satisfies
$$
M^{1 + 2\beta} \le V \le M^{1 + 4\beta}. \tag{E5}
$$
For any $S \subset I_M$, let $F_S(x) := \mathbf{1}_{\{1 \le \sigma_M(x) < \infty,\; T^{\sigma_M(x)}(x) \in S\}}$
for $x > M$ (and $F_S(x) = \mathbf{1}_S(x)$ for $x \le M$), and let
$P_{V, u, r}$ be the uniform progression law. Since $F_S(x) = F_S(T^t x)$ on
every preliminary block, Step 2 yields the sub-Markovian recursion
$$
P_{V, u, r} F_S = \sum_{\text{retained } j, v} b_{t, j}(v)\, P_{W_j, q, v} F_S + O_{B, \theta}(b_V^{-B}).
$$
Because $\sum b_{t, j}(v) \le 1$ and every root-to-leaf path visits each
factor-$2$ shell of $\log_2 V$ at most $O_\theta(1)$ times, summing backward
gives accumulated total error $O_{B, \theta}((\log M)^{-B})$ uniformly in the
initial scale $V_0$ and in $S$. For the physical dyadic source $\{1, \dots, R-1\}$,
discard $n < 2^{\lfloor k/2 \rfloor}$ (mass $O(2^{-k/2})$) and partition the
rest into dyadic intervals ($\omega = \theta = 1$).

### Step 4: Anti-concentration `(E6)`–`(E8)` and Theorem E `(E1)`

Set $b := \log_2 M$, $\lambda := \log_2 3$, $d := 1 - \lambda/2 = 0.20751874... > 0$,
and work on a single terminal component `(E5)` with $\omega = \theta = 1$,
$\beta = 1/200$, and $H := \lfloor 40 \beta b \rfloor = \lfloor b/5 \rfloor$.
Through $H$ steps, parity periodicity puts the word law within
$O(2^H 3^u / V) = O(M^{-4/5 + o(1)})$ in total variation of fair bits. For any
fixed $K \ge 1$, applying Doob's maximal inequality to the exponential
martingale $\exp(\alpha(A_l - l/2) - l\ln\cosh(\alpha/2))$ in both signs and
optimizing $\alpha$ removes any union-bound factor $H$ and shows that outside
an event of probability $O(e^{-c_0 K^2}) + o(1)$ (absolute $c_0 > 0$),
$|A_l - l/2| \le K\sqrt{b}$ for all $l \le H$.

Up to and including first entry into $I_M$, each odd step has log-size error
$O(1/M)$, so the total log-size error through $H$ steps is $O(H/M) = o(1)$. If
no crossing occurred by step $H$, then on the good event $\mathcal{G}_K$,
$$
\log_2\!\left(\frac{T^H n}{M}\right)
\le 4\beta b + 1 - d H + \lambda K\sqrt{b} + O(H/M) < 0
$$
for large $M$, because $40 d = 8.300750... > 4$. Hence on $\mathcal{G}_K$
crossing occurs at a time $l = \sigma_M(n) \le H$ satisfying
$$
\bigl|l - \log_2(V/M) / d\bigr| \le C(K\sqrt{b} + 1). \tag{E6}
$$
On `(E6)`, $l \asymp b$ and $l \le H < b_V / 5$, so Step 2 applies directly to
each $l$ in the window `(E6)` with $q = \lfloor \sqrt{b} \rfloor$ and
$2 l/5 \le j \le 3 l/5$. Union-bounding the stopped event
$\{\sigma_M = l,\; T^l n \in S\}$ by the unstopped event
$\{A_l \in [2 l/5, 3 l/5],\; T^l n \in S\}$ over all $l$ in `(E6)`, at most two
values of $j$ per $l$ satisfy $[W_j, 2 W_j) \cap I_M \neq \emptyset$ (since
$M/4 < W_j \le M$ and $W_{j + 1} = 3 W_j$).

In `(E4)`, split $L_j = L_q + L'_{j - q}$, where $L'_{j - q}$ is independent of
$(L_q, Y_q \bmod 3^q)$ and $Y_j \equiv Y_q \pmod{3^q}$. Since the negative
binomial point probabilities satisfy
$\max_m \Pr(L'_{j - q} = m) = \max_m \binom{m - 1}{j - q - 1} 2^{-m} \ll (j - q)^{-1/2} \asymp b^{-1/2}$
and $\sum_{s \le l} 2^{-(l - s)} \le 2$, we obtain
$$
b_{l, j}(v) \ll b^{-1/2} \Pr(c Y_q \equiv v \bmod 3^q). \tag{E7}
$$
Summing `(E7)` over the $O(K\sqrt{b} + 1)$ admissible times $l$ in `(E6)`
cancels $b^{-1/2}$. On every relevant progression $[W_j, 2 W_j) \cap (v + 3^q\mathbb{Z})$,
there are at least $W_j / (2 \cdot 3^q) \ge M / (8 \cdot 3^q)$ sites for large
$M$, so weighting each site in $S$ by its coarse-class density yields
$$
\mu^\infty(S)
\le C e^{-c_0 K^2} + \frac{C K}{M} \sum_{z \in S} \rho_q(c^{-1} z \bmod 3^q) + o_K(1), \tag{E8}
$$
with absolute constants $C, c_0 > 0$ (independent of $D$) and error $o_K(1)$
uniform over all terminal components `(E5)` and all $S \subset I_M$. Because
$3^q = o(M)$, every residue modulo $3^q$ occurs at most $M / 3^q + 1$ times in
$I_M$. Replacing $\rho_q$ by $\rho_m$ via `(E3)` incurs at most
$O_A(K m^{-A})$, and bounding $\rho_m \le 3^m$ yields
$$
\frac{C K}{M}\sum_{z \in S} \rho_m(c^{-1} z \bmod 3^m)
\le C K \cdot 3^m \frac{|S|}{M} \le C K \cdot 3^m \delta.
$$
Taking $\sup_{|S| \le \delta |I_M|}$ and $\limsup_{k \to \infty}$ proves
`(E1)`. Sending $\delta \downarrow 0$, then $m \to \infty$, then
$K \to \infty$ proves `(3)` for untimed $\mu^\infty$ (and hence $\mu$) on all
three ternary maps for every fixed $D > 0$. For $5x + 1$, Clause (b2) `(5)`
gives $\mu(I_M) \ll e^{-c_0 k} \to 0$, so `(3)` holds trivially for the timed
submeasure $\mu$ ($h = 5 k$) for every fixed $D > 0$.

## Proof of (b): Pointwise ceilings, descent/nonentry, good-set/collision, and timed maximum

### Part (b1): Elementary pointwise ceiling `(1)`–`(2)`

Fix any of the four maps, $R > M \ge 10 h$, $h \ge 1$, and $z \in I_M$. On any
positive-time trajectory $x_0 = n, x_1, \dots, x_t = z$ with $1 \le t \le h$
and $j$ odd steps, every pre-entry state exceeds $M$, and each odd update
multiplies by $(a/2)(1 + c/(a x_r))$. Because $|c/(a x_r)| \le 5/(3 M) \le 1/6$
uniformly across all four maps (including $3x - 1$),
$|\ln(1 + c/(a x_r))| \le C/M$, whence
$$
n = u_{t, j} e^{e_0}, \qquad u_{t, j} := \frac{z 2^t}{a^j}, \qquad |e_0| \le \frac{C h}{M} =: E = O(1).
$$
For fixed $(t, j)$, the interval $[u_{t, j} e^{-E}, u_{t, j} e^E]$ contains at
most $1 + C' (h/M) u_{t, j}$ integers and can meet $[1, R)$ only when
$u_{t, j} < e^E R$. For each fixed $j \in \{0, \dots, h\}$, the centers
$u_{t, j}$ double as $t$ increases, so their sum over all contributing $t$ is
$< 2 e^E R$. Summing the rounding term $1$ over all $O(h^2)$ pairs $(t, j)$ and
the length term over $j = 0, \dots, h$ gives
$\#\{1 \le n < R : 1 \le \sigma_M(n) \le h,\; T^{\sigma_M(n)}(n) = z\} \ll h^2 R / M + h^2$.
Dividing by $R$ proves `(1)`. Specializing to $h = 5 k$ and
$M = \lfloor k^D \rfloor$ ($D > 2$) yields `(2)`, since
$\sum_z \mu(z)^2 \le (\max_z \mu(z)) \mu(I_M) \le \max_z \mu(z)$.

### Part (b2): Ternary descent `(4)` and quinary exponential nonentry `(5)`

1. *Ternary descent `(4)`.* Fix $a = 3$, $c \in \{1, -1, 5\}$, $A > 0$,
   $1/5 < v < d = 1 - \frac{1}{2}\log_2 3$, and $0 < \eta < v/4$. Define the
   geometric ladder $b_0 = k$, $b_{i + 1} = \lfloor (1 - \eta) b_i \rfloor$,
   stopping at the first $s = O(\log k)$ with $2^{b_s} \le M = \lfloor k^D \rfloor$.
   Set $B_i := 2^{b_i}$ and $h_i := \lceil (b_i - b_{i + 1}) / v \rceil$. Then
   $h_i < b_i$ at every large scale and $\sum_{i=0}^{s-1} h_i \le k/v + s < 5 k$.
   If $y \in [1, B_i]$ fails to reach $B_{i + 1}$ within $h_i$ steps, the
   multiplicative log-size formula (with total error $O(h_i / B_{i + 1})$)
   gives $(\log_2 3) A_{h_i} - h_i \ge -(b_i - b_{i + 1}) - O(h_i / B_{i + 1})$,
   forcing $A_{h_i} \ge (1/2 + \epsilon) h_i$ for a fixed $\epsilon > 0$. Since
   $h_i < b_i$, $[1, B_i]$ is a union of complete $2^{h_i}$-periods, so parity
   periodicity and Chernoff's bound give at most $B_i e^{-c_1 h_i}$ bad starts
   $y \in [1, B_i]$. Under the physical source law on $[1, R)$, every
   departing level has $B_i > M \ge 50 k$ (for $D > 1$ and large $k$), so `(1)`
   at horizon $5 k$ plus $1/R$ for time zero weights each bad $y \in [1, B_i]$
   by $O(k^2 / B_i)$. Because every departing leg has
   $h_i \gg_\eta b_i > \log_2 M \asymp D \log k$, summing over $O(\log k)$
   legs bounds the nonentry mass by $O(k^2 (\log k) e^{-c_2 D \log k})$, which
   is $O_A(k^{-A})$ for $D \ge D_0(A)$.
2. *Quinary exponential nonentry `(5)`.* Fix $(a, c) = (5, 1)$ and any fixed
   $D > 0$. Set $J = 64$, $b_i = \lfloor (\frac{1}{2} - \frac{i}{4 J}) k \rfloor$,
   $B_i = 2^{b_i}$ ($0 \le i \le J$). Discard $n \le B_0$ (mass $\le 2^{-k/2}$).
   Any start $n > B_0$ reaching $M < B_J$ by step $5 k$ must cross all $J$
   levels; by telescoping first-entry times, at least one leg $i \to i + 1$
   takes $l \le L := \lceil 5 k / J \rceil$ steps from a head in
   $(B_i/2, B_i]$ to a state $\le B_{i + 1}$. Positivity of $c = +1$ gives
   $$
   (\log_2 5) A_l - l \le \log_2(2 B_{i + 1} / B_i) \le -\frac{k}{4 J} + 2,
   $$
   forcing $l \gg k$ and $A_l / l \le 1 / \log_2 5 = 0.430676... < 1/2$. Because
   $L < b_i - 1$ for large $k$, parity periodicity on $(B_i/2, B_i]$ and a
   binomial lower tail bound the fraction of band starts admitting such an $l$
   by $O(L e^{-c_3 k})$. Weighting by `(1)` at $B_i$ and summing over $J$ legs
   yields $O(k^{O(1)} e^{-c_3 k}) \ll e^{-c_0 k}$.

### Part (b3): Good-set ceiling `(E9)`–`(E11)` and reciprocal-sum tightness

1. *Good-set bounds `(E9)`–`(E11)`.* On the ternary ladder of Part (b2),
   choosing $D \ge D_0(A)$ and applying the maximal binomial inequality on each
   leg $h_i$ (deleting uniform fraction $O_A(k^{-A - 5})$ where
   $\max_{r \le h_i} |A_r - r/2| > C_A \sqrt{h_i \log k}$ and failure mass
   $O(e^{-c h_i})$), weighting by `(1)` at each $B_i$, and also deleting
   $n < R / k^{A + 1}$ deletes total mass $O_A(k^{-A})$. Up to the last ladder
   level $B = 2^{b_i} \ge k M$, all pre-entry states are $\ge B$, contributing
   $\le 5 k / B \le 5 / M$ to the reciprocal sum; since $\log B = O_D(\log k)$,
   the remaining scheduled legs take $O_D(\log k)$ steps, all strictly above
   $M$, giving $\sum_{r < \sigma_M} 1/T^r(n) \ll_D (\log k)/M$. Because the
   leg lengths $h_i$ decrease geometrically, the partial deviations sum to
   $O_A(\sqrt{k \log k})$, giving $j = t/2 + O_A(\sqrt{k \log k})$. Combining
   with $\log_2(n/z) = k - \log_2 M + O_A(\log k) = t - (\log_2 3) j + O_D((\log k)/M)$
   proves `(E9)`. On the retained submeasure $\mu_g$, each admissible $(t, j)$
   confines $n$ to an interval of relative width $O_D((\log k)/M)$ around
   $z 2^t / 3^j$; summing over doubling $t$ and the $O_{A, D}(\sqrt{k\log k})$
   admissible $j$'s gives `(E10)`. Splitting
   $\sum \mu^2 = \sum \mu \mu_g + \sum \mu(\mu - \mu_g)$ and applying `(E10)`
   to the first term and `(1)` (with $\|\mu - \mu_g\|_1 = O_A(k^{-A})$) to the
   second proves `(E11)`.
2. *Reciprocal-sum tightness in probability.* For any fixed $D > 0$ on the
   ternary maps, run Part (a) Steps 2–4 with $\theta = \omega = 1$. On every
   retained preliminary block, each step is $\ge V 2^{-t}$, contributing at
   most $t / (V 2^{-t})$; summing over the $O(1)$ visits to each factor-$2$
   shell of $\log_2 V$ gives total $O((\log M) M^{-(1 - \beta)(1 + 4\beta)}) = o(1/M)$.
   In the terminal window `(E5)` on $\mathcal{G}_K$, for each dyadic shell
   $2^s M < x_l \le 2^{s + 1} M$ ($0 \le s \le \lceil 2\log_2 b \rceil$), the
   log-size formula restricts $l$ to $O(K\sqrt{b} + 1)$ times around
   $(\log_2(V/M) - s)/d$ and at each such $l$ restricts $A_l$ to $O(1)$
   integers, each having probability $O(b^{-1/2})$ under the progression law.
   Hence the expected shell visit count is $O(K + 1)$, so weighting by
   $2^{-s}$ and summing (with states $> b^2 M$ contributing $O(H / (b^2 M)) = o(1/M)$)
   gives Markov tail $C e^{-c_0 K^2} + C(K + 1)/L + o(1)$ for
   $M\sum_{r < \sigma_M} 1/T^r(n) > L$. Choosing $K$ then $L$ proves tightness
   in probability. For $5x + 1$, tightness on timed entries is immediate from
   `(5)`.

### Part (b1) continued: Improved timed maximum `(E12)`

Fix $a = 3$, $c \in \{1, -1, 5\}$, $D > 1$, and $B > 0$. Take any uniform
interval $[V, (1 + \omega) V)$ with $\omega \ge M^{\theta - 1}$
($\theta := \min(1/2, 1/(2 D))$) and $V \ge R / (4 M^2) \gg M^{1 + 4\beta}$.
Running Part (a) Steps 2–3 yields an exceptional fraction
$O_{B, \theta}((\log M)^{-B})$; on every matched preliminary branch, the
deterministic bound from above gives preliminary reciprocal sum $o(1/M)$, and
from `(E5)` the terminal interval reaches $M$ by step $H$ except on fraction
$O_\theta(e^{-c_\theta b})$, contributing at most $H/M \ll_\theta (\log M)/M$.
Hence the fraction of starts in $[V, (1 + \omega) V)$ whose finite passage
costs $> C_\theta (\log M)/M$ in reciprocal sum is
$O_{B, \theta}((\log M)^{-B})$.

Now fix $z \in I_M$ and discard $n < R / M^2$ (mass $\le M^{-2}$). For each
$(t, j)$ ($1 \le t \le 5 k$), enlarge the candidate envelope from Part (b1) to
$[U e^{-2 E}, U e^{2 E})$ ($U = z 2^t / 3^j$, $E = C_0 k / M$). Its relative
width is $\asymp k / M \ge M^{\theta - 1}$ eventually (since $D > 1$ and
$\theta \le 1/(2 D)$), and every relevant center has $U \ge R / (2 M^2)$.
Applying the local exceptional fraction to each enlarged envelope and summing
the doubling centers over $t$ and $j$ bounds the exceptional inputs to $z$ by
$O_{B, D}(k^2 / (M (\log k)^B) + k^2 / R)$. All non-exceptional inputs have
reciprocal sum $\le C_\theta (\log M)/M$, shrinking their envelope width to
$O_D((\log M)/M)$ and contributing $O_D(k (\log M)/M + k^2 / R)$. Combining
with $M^{-2}$ proves `(E12)` for the timed submeasure $\mu$.

### Part (b4): Exact 96-row four-map census

All 96 distinct rows across $(a, c) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$,
$k \in \{14, 16, 18, 20, 22\}$, and $M \in \{k^2, k^3, 64, 256, 1024\}$ (note
$16^2 = 256$, accounting for 96 distinct rows rather than 100) are archived in
[evidence/assets/census_summary.json](evidence/assets/census_summary.json) and
checked exhaustively in [evidence/main.py](evidence/main.py) (alongside a live
exact Python integer and `Fraction` replay of all four maps at $k = 4, M = 8$
and $k = 14, M = 196$, including exact reciprocal sums $U$).

## Proof of (c): Odd-part bijection, cofinal band equivalence, and timed converse

### Part (c1): Zero-import identities

- *Odd-part bijection:* For every odd $u \in [1, M]$, there is a unique integer
  $e = \lfloor \log_2(M/u) \rfloor \ge 0$ such that $M/2 < 2^e u \le M$, so
  $b_M(u) = 2^e u \in I_M$ and taking the odd part of $z \in I_M$ is its exact
  two-sided inverse. Since every positive-time crossing from $n > M$ lands in
  $I_M$ via halving and continues halving to its odd part $u \le M$ without
  further odd steps (covering all-even initial descents as well), $u$ is the
  first odd vertex $\le M$, $z = b_M(u)$, and its shortcut time $s$ satisfies
  $t = s - v_2(b_M(u))$ identically.
- *Zero-residue formula:* Because every odd step produces an integer coprime to
  $a$ and halving preserves coprimality to $a$, any $z \in I_M$ with $a \mid z$
  can only be entered via pure-even prefixes $n = 2^t z$ with $1 \le t \le h$
  and $n < R$. Since $2 z > M$, every such prefix enters $I_M$ for the first
  time at $z$, giving exact count $\min(h, \lfloor \log_2((R - 1)/z) \rfloor)$.
- *Slow-suffix bound `(7)`:* Every source $1 \le n < R$ with $\sigma_M(n) \le 5 k$
  and $\tau_1(n) > 6 k$ either satisfies $n \le M$ (mass $\le M/R$) or enters
  $I_M$ at $z = T^{\sigma_M(n)}(n)$ with remaining clock $6 k - \sigma_M(n) \ge k$,
  forcing $\tau_1(z) > k$, i.e. $z \in S_k$. Thus $Q_k \le M/R + \mu(S_k)$. If
  $|S_{k_i}| / |I_{M_{k_i}}| \to 0$, then `(3)` forces $\mu(S_{k_i}) \to 0$ and
  hence $Q_{k_i} \to 0$.

### Part (c2): Cofinal band equivalence for $3x+1$ (conditional on `L13709`)

Suppose some positive $3x+1$ orbit never hits $1$. After its first odd step and
trailing halvings, it reaches an odd integer $w \ge 1$ with $3 \nmid w$ and
$\tau_1(w) = \infty$. Because $1 \leftrightarrow 2$ is closed under $T$, no
predecessor of $w$ can hit $1$.

1. *Black-box doubling bound `(9)` (statement of `L13709(c1)` only):* By
   `L13709(c1)`, for every $X \ge w$ at least $d_w X$ ($d_w := c_{\mathrm{ann}}/w > 0$)
   integers $n \in [1, X]$ reach $w$ and hence satisfy $\tau_1(n) = \infty$.
   Fix $J \ge 1$ with $2^{-J} \le d_w / 2$. For all large integer $M$, at least
   $d_w M / 2$ bad starts lie in $(M / 2^J, M]$. Partitioning $(M / 2^J, M]$
   into the $J$ subbands $(M / 2^{j + 1}, M / 2^j]$ ($0 \le j < J$) and
   multiplying each by $2^j$ injects its bad starts into
   $\{z \in I_M : \tau_1(z) = \infty\}$ (since doubling preserves
   $\tau_1 = \infty$). By pigeonhole/summation,
   $\#\{z \in I_M : \tau_1(z) = \infty\} \ge d_w M / (2 J)$, proving `(9)`.
2. *Sharpened odd-witness bound `(E13)` (`L13709/_proof.md` Part (c1) Step 3):*
   Step 3 of the proof of `L13709(c1)` constructs $\gg X / w$ **distinct odd**
   predecessors $n \le X$ of $w$ for every $X \ge C_3 w$ (by routing through a
   nonperiodic odd target $t_0 \ll w$). Applying the injection $n \mapsto b_X(n)$
   from Part (c1) maps all of these distinct odd starts injectively into
   $\{z \in I_X : \tau_1(z) = \infty\}$ (each $b_X(n)$ halves straight to $n$),
   yielding $\#\{z \in I_X : \tau_1(z) = \infty\} \gg X / w$ for $X \ge C_3 w$.

Either `(9)` or `(E13)` shows that a single orbit missing $1$ forces
$\liminf_{M \to \infty} \#\{z \in I_M : \tau_1(z) = \infty\} / |I_M| > 0$,
contradicting cofinal band density $1$ of eventual $1$-hitting. The converse
(universal $1$-hitting implies band density $1$ on every band) is immediate.

### Part (c3): Timed converse `(10)` for $3x+1$ (conditional on Tao 2019 Proposition 1.11)

Assume every positive $3x+1$ orbit hits $1$, and set $\alpha := 1.001$. For
real $x$, write $d := (\alpha - 1)\log_2 x$, let $N_y$ denote the logarithmic
probability law on odd integers in $[y, y^\alpha]$, and let $P_x$ denote the
odd first-passage map to $[1, x]$ (padded by $1$ on failure), as in
[[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao (2019), Proposition 1.11]].

1. *Local shortcut clock on $[y, y^\alpha]$ ($y \in \{x^\alpha, x^{\alpha^2}\}$):*
   By partial summation of odd residue counts modulo $2^{\lceil 30 d \rceil}$
   and parity periodicity, the first $\lceil 30 d \rceil$ shortcut parities of
   $N_y$ lie within $O(2^{\lceil 30 d \rceil} / y)$ in total variation of fair
   bits conditioned on an initial odd bit. By Chernoff's bound and a union
   bound over $O(d)$ starting positions, outside probability $O(x^{-c})$ every
   string of length $\lceil 5.3 d \rceil$ and the initial $\lceil 20 d \rceil$
   prefix have odd fraction $\le 0.505$, and there is no run of
   $\lceil 0.1 d \rceil$ consecutive zeros. Until crossing $x$, each odd step
   has log-size error $O(1/x)$, and since
   $1 - 0.505\log_2 3 = 0.199592... > 0.199$, an admissible string of length
   $h$ drops $\log_2$ by at least $0.199 h - O(d/x)$. Because
   $\log_2(N_y / x) \le (1 + \alpha + \alpha^2) d < 3.004 d$ and
   $20 \cdot 0.199 > 3.98 > 3.004$, $N_y$ crosses $x$ within $\lceil 20 d \rceil$
   steps and reaches its first odd state $v \le x^\alpha$ within $21 d$ steps
   (using the zero-run bound). From any odd $v \in (x, x^\alpha]$, the excess
   is at most $d$ and $5.3 \cdot 0.199 = 1.0547 > 1$, so the first odd state
   $\le x$ is reached within $\lfloor 5.5 d \rfloor$ shortcut steps.
2. *Telescoping via Tao Proposition 1.11:* Fix large integer $B$, set
   $x_i := B^{\alpha^i}$, $d_i := (\alpha - 1)\log_2 x_i$, and
   $\nu_i := \mathcal{L}(P_{x_i}(N_{x_{i + 1}}))$. Let $K_i$ apply odd
   passage from $[1, x_{i + 1}]$ to $[1, x_i]$, killing trajectories taking
   more than $\lfloor 5.5 d_i \rfloor$ shortcut steps. Nesting
   $P_{x_i} P_{x_{i + 1}} = P_{x_i}$, Step 1 applied to $N_{x_{i + 2}}$, and
   Tao Proposition 1.11 give
   $\|K_i \nu_{i + 1} - \nu_i\|_{\mathrm{TV}} \ll (\log x_i)^{-c'}$ for an
   absolute $c' > 0$. Starting from $N_{x_{J + 1}}$ (top passage to $x_J$ in
   $\le 21 d_J$ steps outside $O(x_J^{-c})$) and iterating the contractions
   $K_i$ down to $B$ incurs total lost mass
   $O(\sum_{i \ge 0} (\log x_i)^{-c'}) = O((\log B)^{-c'})$ uniformly in $J$,
   with total shortcut clock at most
   $$
   21 d_J + 5.5 \sum_{i = 0}^{J - 1} d_i
   \le \bigl(5.5 + 21(\alpha - 1)\bigr)\log_2 x_J
   = 5.521\log_2 x_J < 5.6\log_2 N_{x_{J + 1}}.
   $$
3. *Log-density zero and cofinal extraction:* Under universal $1$-hitting,
   $H_B := \max_{u \le B} \tau_1(u) < \infty$ is absorbed into $0.1\log_2 n$
   for all large $n$. Tiling large odd integers by the windows $[x_J, x_{J+1}]$
   shows that odd integers in $F = \{n : \tau_1(n) > 5.7\log_2 n\}$ have upper
   logarithmic density $O((\log B)^{-c'})$; letting $B \to \infty$ gives
   logarithmic density zero on odd integers. For even $n = 2^g v$ ($v$ odd),
   $v \notin F \implies \tau_1(n) \le g + 5.7\log_2 v \le 5.7\log_2 n$, so
   summing over fixed $g < G$ (each dyadic dilation preserves log-density zero)
   and bounding $2^G \mid n$ by logarithmic density $2^{-G} \to 0$ proves
   `(10)`. Finally, for any set $F$ of logarithmic density zero,
   $\sum_{j \le N} 2^{-j} |F \cap [1, 2^j)| \le 2\sum_{n \in F,\, n < 2^N} 1/n = o(N)$,
   producing cofinal dyadic prefixes and (via choosing $k_j$ nearest to
   $2^{j/D}$) cofinal power pools $M_j = \lfloor k_j^D \rfloor$ on which
   $F$ has density $o(1)$. Since $5.7\log_2 M_j < k_j$ and $5.7 k_j < 6 k_j$
   eventually, universal hitting implies both cofinal $Q_{k_j} \to 0$ and
   cofinal $|S_{k_j}|/|I_{M_{k_j}}| \to 0$.
