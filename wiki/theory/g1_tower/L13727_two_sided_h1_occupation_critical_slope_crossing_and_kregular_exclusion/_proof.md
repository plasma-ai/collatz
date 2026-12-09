---
name: theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_proof
desc: |
  Complete proof of L13727: 3-variable additive separation and
  qualitative Subspace Theorem giving H1 occupation O_orbit(X^0.588),
  zero-import strip-collision occupation O_orbit(X^0.6772), short-hop
  coalescing (< 1.488 with k_0 = (3 + 2 alpha)/5) and two-run/15-colored
  (< 0.794, < 1) critical 10/7 crossings via Evertse-Ferretti Thm 3.1,
  zero-import multi-plateau Hankel Pade and 4-species changing-intercept
  pure-ramp exclusions, and qualitative-Subspace exclusion of all unbounded
  k-regular valuation tapes at slope 10/7.
tags: []
sources: []
created: 2026-12-08T15:15:00Z
updated: 2026-12-08T21:50:00Z
---

# theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_proof

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|..]]

***

## Setup

Let $\alpha := \log_2 3$, $\sigma := \alpha - 1$, $v := 7\alpha / 10 - 1$,
and $\rho := 1/28$. For the standard shortcut Collatz map $T$ ($b = 1$),
odd steps send $x \mapsto (3 x + 1)/2$ and even steps send $x \mapsto x / 2$;
for the $3 x + b$ Syracuse map ($b \in \{1, -1, 5\}$), odd states obey
$y_{j + 1} = (3 y_j + b) / 2^{e_j}$ with $e_j := v_2(3 y_j + b)$ and
$S_j := \sum_{i < j} e_i$. The score is
$P_B := B - \frac{9}{4}\#\{j < B : e_j \ge 2\}$, and the crossing constant
in distinguished-run start index $r$ is
$\mathcal{C} := \limsup_r \frac{\ln r}{r}\max\{\ln c_r, \ln H_r\}$ where
$H_r := \max_{s \le c_r} \log_2(x_s + 1)$.

---

## Proof of (a): two-sided `H1` occupation `0.588` and elementary `0.6772`

### Common counting setup on a fixed divergent positive `H1` orbit of $T$

Set $L := \log_2 X$, normalize lengths by $L$, and suppress $o(1)$ in
exponents. Write $H_2$ for binary entropy in bits and
$S(x) := \log_2(1 + 2^x) = \max_{p \in [0, 1]}(H_2(p) + x p)$. For a
stretch visit $x_s \le X$, let $t, f$ be the normalized stretch lengths
before and after the visit, $v, w$ their odd fractions, and $d$ the
destination depth of the ensuing distinguished run. Shifting the preceding
last odd to its first even alters these data by $O(1/L)$. By `H1` clearance
$3 d - 2(t + f) \to \infty$, we have $d \ge 2(t + f)/3$. At the first even
$3^{d L} m - 1$ after the stretch, the destination mantissa obeys
$m \le 2^{B L + o(L)}$ with

$$
B := 1 + (\alpha w - 1) f - d.
$$

All lengths here are $O(L)$ in actual steps since $d \le 1 + \sigma f + o(1)$
and $2/3 > \sigma$. On $O(L)$-step segments, additive logarithmic corrections
cost $O(\log L)$ by distinctness; main-run visits charge to their smaller
run start with $O(L)$ multiplicity, and binning lengths, counts, and cut
positions costs $2^{o(L)}$.

A suffix of $r$ odd valuations ending at a distinguished last odd admits at
most $2^{\alpha D r + o(r)}$ words for $D := 29/50$: marking the $1$-valuations
inside distinguished runs costs $2^{o(r)}$ by diverging depths, and if $F_0$
is the sum of free valuations and $M_0$ their count, then
$2 F_0 \le 3(r - M_0) + o(r)$ (from $Q - 5 \ge 0$ per hop); weighting
$e \ge 1$ by $z^{2 e + 3}$ where $z^5 + z^2 = 1$ sums to $1$ and gives
$-3\log_3 z < 29/50 = D$ (verified in [evidence/main.py](evidence/main.py)
via $z = 8087/10000$, $z^5 + z^2 < 1$, $3^{29} z^{150} > 1$). Each such
history fixes the preceding last odd modulo $3^r$ by backward odd
composition, while the $t, f$ words and destination depth fix it modulo
$2^{(t + f + d) L + O(1)}$; its height is at most
$2^{[1 + (1 - \alpha v) t] L + o(L)}$. Filling the gap by CRT gives the
incoming count exponent

$$
I := t H_2(v) + f H_2(w) + D[1 - \alpha v t - f - d]_+. \tag{1}
$$

Visits whose history reaches before the orbit head contribute polynomially
many points. When the bracket in (1) is nonpositive,
$I \le \kappa(1 - B)$ for $\kappa := 1999/1000$ (from $2\kappa / 3 > 1$ and
$\log_2(1 + 3^\kappa) < 5\kappa / 3$), combining with the bank bound $B$
to give $\le 1999/2999 < 2/3$.

Reading the next $B L$ parity bits after the first even $3^{d L} m - 1$,
let $A$ be the normalized time of complete hops, $C \le 3 A / 5$ their free
time, $V$ the odds in that free time, and $u, j$ the free time and odds in
the final partial hop ($A + u \le B$). Parity cylinders and counting the
final destination mantissa (over the full final stretch $G \ge u$ with
depth $d' \ge 2 G / 3$) give respectively

$$
F := C H_2(V / C) + u H_2(j / u), \qquad
N := B + \alpha d + \sigma A - \alpha C + \alpha V + \alpha j - 5 u / 3. \tag{2}
$$

Finally, every even visit is $2^j$ times its future odd visit, so summing
geometrically over $X / 2^j$ transfers the odd-visit exponent to all
visits $\le X$.

### Part (i): `O_orbit(X^(147/250))` via 3-variable additive separation

Split the incoming stretch $t$ at the start of a suffix maximizing
$\alpha(\#\text{odds}) - \text{length}$ (including the empty suffix), with
lengths $t_1, t_2$ and odd fractions $v_1, v_2$, splitting the $t$-entropy
in (1) accordingly. The incoming first-even shifted value
$Z_0 := 3(z + 1)/2$ (from preceding last odd $z$) has bit exponent at most
$Z := 1 + (1 - \alpha v_1) t_1 + (1 - \alpha v_2) t_2$, and an $r$-valuation
history fixes $Z_0 \bmod 3^r$. Every additive carry inside $t + f$ is
followed by a suffix multiplier costing at most $(\alpha v_2 - 1) t_2 + \sigma w f$
in normalized bits, yielding incoming and outgoing carry savings

$$
s_1 := d - (\alpha v_2 - 1) t_2 - \sigma w f \ge (2/3 - \sigma)(t + f),
\qquad s_2 := 2 u / 3 - \sigma j \ge 0.
$$

**Additive separation lemma.** Suppose differences between three successive
binned quantities satisfy

$$
3^{e_1} q - 2^{k_1} v = c_1, \qquad
3^{e_2} v - 2^{k_2} w = c_2, \qquad
|c_i| \le 2^{k_i - S_i L + o(L)}
$$

with $S_1, S_2 > 0$ bounded away from $0$, $S_i L \le k_i + o(L)$, all
sizes $2^{O(L)}$, and nonzero integers $q, v, w$. Set
$X := 3^{e_1 + e_2} q$, $Y := 2^{k_1} 3^{e_2} v$, and
$Z' := 2^{k_1 + k_2} w$, so $X - Y = 3^{e_2} c_1$ and
$Y - Z' = 2^{k_1} c_2$. Applying the qualitative finite-place Subspace
Theorem at $S = \{2, 3, \infty\}$
([[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]])
to coordinate forms at $2, 3$ and unimodular forms $(X, X - Y, Y - Z')$ at
$\infty$ yields a $3$-place product $\le |q| 2^{-(S_1 + S_2) L + o(L)}$. If
$|q| \le 2^{(S_1 + S_2 - \varepsilon) L}$ infinitely often, the vectors
$(X, Y, Z')$ lie on finitely many proper rational planes
$\alpha_0 X + \beta_0 Y + \gamma_0 Z' = 0$. Because $|v|, |w| \ge 1$ and
$S_1, S_2 > 0$ are bounded away from $0$,
$|X - Y|/|Y| = |c_1|/(2^{k_1}|v|) \le 2^{-S_1 L + o(L)} \to 0$ and
$|Y - Z'|/|Z'| = |c_2|/(2^{k_2}|w|) \le 2^{-S_2 L + o(L)} \to 0$, so
$[X : Y : Z'] \to [1 : 1 : 1]$. Dividing by $Z'$ and sending $L \to \infty$
forces $\alpha_0 + \beta_0 + \gamma_0 = 0$, i.e. the plane has the exact
form $a(X - Y) + b(Y - Z') = 0$. If $a b \ne 0$, then
$a 3^{e_2} c_1 + b 2^{k_1} c_2 = 0$ gives $2^{k_1 - v_2(a)} \mid c_1$,
forcing $c_1 = 0$ (since $|c_1| \le 2^{k_1 - S_1 L + o(L)}$) and hence
$c_2 = 0$. Whenever $c_1 = 0$, writing $q = 2^{k_1} q_0, v = 3^{e_1} q_0$
and applying 2D separation (coordinate forms at $2, 3$ and $(X, X - Y)$ at
$\infty$, where $X/Y \to 1$ restricts lines to the diagonal $X = Y$) to the
second equation gives $|q| \ge 2^{k_1 + S_2 L - o(L)} \ge 2^{(S_1 + S_2) L - o(L)}$;
symmetrically $c_2 = 0$ gives $|q| \ge 2^{S_1 L + k_2 - o(L)}$. Thus
$|q| \ge 2^{(S_1 + S_2) L - o(L)}$ unconditionally.

Condition on an incoming $r$-valuation history and on the complete $A$-hop
word (entropy $\le 3 A / 5$). Two incoming values differ by $3^r q$, their
first destination mantissas differ by $2^{A L} v$, and after the fixed
$A$-word their shifted difference is $3^{d L + \#\mathrm{odds}_A} v$,
giving $k_1 = (t + f + d + A) L + O(1)$ with $S_1 = s_1 + A$ and
$k_2 = (G + d') L + O(1)$ with $S_2 = s_2$ (nonzero final difference by
nonrepetition). Put
$W := 1 + (1/3 - \alpha v_1) t_1 - 2 t_2 / 3 + (\sigma w - 2/3) f \ge Z - s_1$.
Taking $\alpha r / L = [W]_+ + o(1)$ (first equation alone, without
conditioning on $A$) and $\alpha r / L = [W - A - s_2]_+ + o(1)$ (coupled
equations) yields count exponents

$$
J_1 := D[W]_+, \qquad J_2 := 3 A / 5 + D[W - A - 2 u / 3 + \sigma j]_+. \tag{3}
$$

On the vanishing-saving boundaries: if $s_2 = o(1)$, the first equation
with the $A$-word fixed already gives $J_2 = 3 A / 5 + D[W - A]_+$; if
$s_1 + A = o(1)$, then $t + f + A = o(1)$ and ordinary ternary spacing
gives $J_1 \le D + o(1)$.

If $W \le 0$, $J_1 = 0$ suffices. If the bracket in $J_2$ is nonpositive,
split at $t = 1/25$: for $t \ge 1/25$, $d \ge 2/75$ gives
$3 A / 5 \le (3/5)(1 - 2/75) < 147/250$; for $t < 1/25$,
$J_1 \le D(1 + 1/75) < 147/250$. On all remaining branches, weight
$(I, J_1, J_2, F)$ by $(l, m, n, h)$ ($l + m + n + h = 1$) and add
$\eta(B - A - u) \ge 0$, with $P = D$ on the positive branch of (1) and
$P = 0$ otherwise, $c := (m + n) D$, and constant $T := l P + c + \eta$.
Maximizing each binary entropy and substituting $d \ge 2(t_1 + t_2 + f)/3$
and $C \le 3 A / 5$ bounds the coefficients of $t_1, t_2, f, A, u$ above by

$$
\begin{aligned}
&l S\bigl(-\alpha(P + c / l)\bigr) + c / 3 - 2(l P + \eta) / 3, \\
&l S(-\alpha P) - 2 c / 3 - 2(l P + \eta) / 3, \\
&l S\bigl((c\sigma + \eta\alpha) / l\bigr) - (5 l P + 2 c + 5\eta) / 3, \\
&n(3/5 - D) + 3 h / 5 - \eta, \\
&h S(n D\sigma / h) - 2 n D / 3 - \eta.
\end{aligned}
$$

Pure-`Fraction` verification in [evidence/main.py](evidence/main.py)
certifies all five coefficients strictly negative and $T < 147/250$ for
$(P, 1000(l, m, n, h), \eta) = (29/50, (292, 326, 247, 135), 69/800)$
($T = 11759/20000 = 0.58795$) and $(0, (160, 0, 504, 336), 235/1000)$
($T = 13183/25000 = 0.52732$), proving
$\#\{s : x_s \le X\} = O_{\mathrm{orbit}}(X^{147/250})$.

### Part (ii): zero-import strip-collision occupation `O_orbit(X^(1693/2500))`

Inside a fixed bin, the exact real map on destination mantissas is
$m' = \lambda m + c$ with $m \le M = 2^{B L + o(L)}$,
$\log_2\lambda / L \le N - B + o(1)$, and
$0 \le c \le \delta \le 2^{-s L + o(L)}$ where
$s := 2 u / 3 - \sigma(A - C + V + j)$.

**Strip dichotomy.** Either there are $O(1 + M\delta)$ points, or all
points lie on a single primitive line $(m, m') = (q k, p k)$ with coprime
positive odd $p, q$. Indeed, for $\delta < 1/4$: if no pair has
$m$-difference $\le 1/(4\delta)$, spacing gives $O(1 + M\delta)$ points.
Otherwise take a primitive difference $(q, p)$ ($0 < q \le 1/(4\delta)$)
and set $e := |q\lambda - p| \le 2\delta$. Every integer label
$\ell = q m' - p m$ lies within $q\delta \le 1/4$ of $(q\lambda - p) m$:
if $e M < 1/2$, every label is $0$ (single line $(q k, p k)$); otherwise
there are $O(1 + e M)$ lines and $O(1 + \delta / e)$ points per line,
product $O(1 + M\delta)$.

- *Strip alternative:* Count exponent is at most $[B - s]_+$. On the
  positive branch of (1), combining $(I, F, B - s)$ with weights
  $(722, 184, 94)/1000$ and slack $(151/1000)(B - A - u)$ gives constant
  $< 2/3$ with all variable coefficients negative (verified in pure
  `Fraction` arithmetic in [evidence/main.py](evidence/main.py)).
- *Primitive-line alternative:* Put $g := (\log_2 q)/L$. From
  $|q\lambda - p| \le 2\delta$ and $p \ge 1$, $B - g \le N + o(1)$. Because
  $q$ is odd, the first $(B - g) L$ outgoing parity bits determine $k$ up to
  subexponential multiplicity, omitting $r \ge [C + u - N]_+$ free bits.
  Put $b_0 := 3/10$, $\tau := 7/25$, $\beta := b_0 - \tau$,
  $K := \log_2(1 + 3^{b_0})$, $c_0 := K - \alpha b_0 > \tau$. Allowing
  every omitted bit to be odd bounds observed entropy plus $\alpha b_0$
  times free odds by $K(C + u) - c_0 r$; adding $\beta N = b_0 N - \tau N$
  gives
  $(1 + \beta) E \le b_0(B + \alpha d) + [b_0\sigma + 3(c_0 - \tau)/5] A + [K - 5 b_0 / 3 - \tau] u$,
  so $E \le a_0 B + k_0 d$ with
  $a_0 = [b_0 + \max(0, b_0\sigma + 3(c_0 - \tau)/5, K - 5 b_0 / 3 - \tau)]/(1 + \beta)$
  and $k_0 = \alpha b_0 / (1 + \beta)$. Mixing with (1) at weight $l_0 = 233/500$
  yields constant $< 1693/2500$ and negative coefficients of $t, f$, proving
  $\#\{s : x_s \le X\} = O_{\mathrm{orbit}}(X^{1693/2500})$.

---

## Proof of (b): critical `10/7` crossing bounds via Evertse–Ferretti (2013)

Put $f(z) := \ln(1 + z) + z\ln(1 + 1/z)$ ($f(0) = 0$) and let
$\mathscr{H}(h) := -h\ln h - (1 - h)\ln(1 - h)$ be binary entropy in nats.
A hop between successive first evens of $T$ has stretch $G_i$, destination
depth $d_i$, length $K_i := G_i + d_i$, even count $E_i$, interior extra
odds $V_i$, and excess valuation bits $Z_i$, obeying

$$
Q_i := 3 d_i - 2 G_i = 5 d_i - 2 K_i \to \infty, \qquad
10 E_i - 3 K_i = 5 - Q_i - 5 V_i + 5 Z_i, \qquad
\Delta P - \rho\,\Delta B = \frac{9}{28}(Q_i - 5 + 5 V_i + 2 Z_i).
$$

On a window crossing $[U, R U]$ (span $N \in [(R - 1) U, O_R(U)]$, $\le k$
hops), the odd mantissas $m_i$ at distinguished starts $2^{d_i} m_i - 1$
obey $2^{K_i} m_i = 3^{K_i + d_{i - 1} - d_i - E_i} m_{i - 1} + A_i$ with
$0 < A_i \le 2^{G_i + 1}(3/2)^{V_i}$ (propagating $Y = x + 1$ from $0$ by
pairing each interior run's last odd with its following even). With
$p_i := \sum_{j \le i} K_j$, $s_i := p_i / N$, and $q_i$ the suffix sum
of ternary exponents, the native coordinates $3^{q_0} m_0$ and
$2^{p_{i - 1}} 3^{q_i} A_i$ (divided by their odd gcd, primitive height
$H = 2^{\vartheta N}$) satisfy exact prefix sums $2^{p_i} 3^{q_i} m_i$.

### Part (i): short-hop coalescing (`< 186/125`), trade-off (`C >= 3/2`), slope-alone, and universal

Set $r_i := -\frac{\alpha}{N}\sum_{j > i}(E_j - 3 K_j / 10)$,
$a := 2\sigma / 5$, and $z := 3/5 - 3\alpha / 10 > 0$. Substituting
$d_i = (2 K_i + Q_i)/5$ and $G_i = (3 K_i - Q_i)/5$ into
$q_i = N - p_i + d_i - d_{\mathrm{end}} - \sum_{j > i} E_j$ yields, for a
native coordinate spanning $[s, t]$ ($s = s_{i - 1}, t = s_i$), lower bounds
on the normalized negative local logarithms (with common scalar $D$
absorbing the ternary constant and gcd):

$$
s \quad (v = 2), \qquad
D - \frac{2\alpha}{5} s - \frac{3\alpha}{10} t + r_i \quad (v = 3), \qquad
\vartheta - D + a s - z t - r_i - \epsilon_i \quad (v = \infty), \tag{4}
$$

where $\epsilon_i \le \sigma(Q_i / 5 + V_i)/N + O(1/N)$. Note that for each
interior clock $s_i$ (appearing as $t$ in coordinate $i$ and as $s$ in
coordinate $i + 1$), the positive coefficients sum to
$1 + a = (3 + 2\alpha)/5$ and the negative coefficients sum identically to
$2\alpha/5 + 3\alpha/10 + z = (3 + 2\alpha)/5$. Hence rounding $s_i$ to a
grid of mesh $\delta / n$ (down in positive terms, up in negative terms)
incurs total rounding debit **exactly $k_0 = (3 + 2\alpha)/5$** per unit
mesh.

Coalescing consecutive coordinates by addition preserves every retained
prefix sum. Retain every native hop longer than $\xi N / k$ ($h k$ long-hop
blocks, $m_j$ merged short hops before block $j$). After the last long hop,
if the remaining terminal string of individually short hops has total length
$< U / k^2$, drop it with $o(1)$ loss; if its total length is $\ge U / k^2$,
close that terminal string as one additional coalesced block ending at clock
$t = 1$ (adding at most $1$ coordinate, so $n \le h k + 1$, with $0$ extra
interior clocks and $m_{\mathrm{term}}$ merged short hops counted inside
$\sum m_j \le (1 - h) k$). Every coalesced block $j$ spanning $[s, t]$
(including any closed terminal block, where every merged hop has
$s_{i - 1} \le s + m_{\mathrm{term}}\xi / k$ and $s_i \le t = 1$) keeps $s$
on the $2$-adic row, loses at most $\frac{2\alpha}{5}\frac{m_j\xi}{k}$ in its
ternary row (since every merged hop has $s_{i - 1} \le s + m_j\xi/k$ and
$s_i \le t$), keeps $a s - z t$ intact on the real row (since $a, z > 0$
and $s \le s_{i - 1} < s_i \le t$), pays $\log_2(k + 1)$ bits for addition,
and pays $\le \mathrm{TV}(r)$ across all blocks to move $r_i$ to block ends.
Subtracting the deterministic linear ramp $\xi / k$ from the long-hop
increments leaves monotone clock span $\le 1 - h\xi + O(1/k)$, costing
$\exp(n f(b / \delta) + O(\ln n))$ profiles on mesh $\delta / n$. Using the
total sum at $v = 2$ for coordinate $0$ (where
$\log_2 m_0 \le (v + o(1)) U$) yields strict surplus
$S_{\mathrm{sur}} := 2/5 - v/(R - 1) - (2\alpha/5)\xi(1 - h) - (\text{clock rounding debit}) - o(1) > 0$
over $n\vartheta$.

To obtain **fixed** local exponents $d_{i, v} \le 0$ independent of the
point $x$ (as required by Evertse–Ferretti Theorem 3.1), note that since
$2^N \le \sum x_i \le n H \le n \cdot 2^N 3^{q_0} m_0$ with
$N \in [(R - 1) U, O_R(U)]$ and $q_0, \log_2 m_0 = O_R(N)$, both scalars
obey uniform bounds $\vartheta = (\log_2 H)/N \in [1/2, C_R]$ ($\vartheta \asymp_R 1$)
and $|D| \le C'_R$ ($D = O_R(1)$). Round both $D$ and $\vartheta$ outward on
mesh $k^{-2}$ to grid values $\widetilde{D} \le D \le \widetilde{D} + k^{-2}$
and $\widetilde{\vartheta} \le \vartheta \le \widetilde{\vartheta}_+ := \widetilde{\vartheta} + k^{-2}$;
this adds only $O_R(k^4) = \exp(O_R(\ln k)) = \exp(o(k))$ scalar profile
choices. Replacing $+D$ by $\widetilde{D}$ in the $v = 3$ row and
$\vartheta - D$ by $\widetilde{\vartheta} - (\widetilde{D} + k^{-2})$ in the
$v = \infty$ row loses at most $3 k^{-2}$ per coordinate (total $O(1/k)$
across all $n \le k + 1$ coordinates), and clamping each fixed rounded lower
bound at $0$ (valid since $|L_i^{(v)}(x)|_v \le \|x\|_v$ for all unimodular
integer coordinate/sum forms) gives fixed nonnegative bounds
$\widetilde{\ell}_{i, v} \ge 0$ with
$\sum_{v, i} \widetilde{\ell}_{i, v} \ge n\widetilde{\vartheta} + S_{\mathrm{sur}} - O(1/k) = n\widetilde{\vartheta}_+ + S_{\mathrm{sur}} - O(1/k)$.
Dividing by $\widetilde{\vartheta}_+ \ge \vartheta$ yields **fixed**
point-independent exponents $d_{i, v} := -\widetilde{\ell}_{i, v} / \widetilde{\vartheta}_+ \le 0$
satisfying $|L_i^{(v)}(x)|_v / \|x\|_v \le 2^{-\widetilde{\ell}_{i, v} N} \le H(x)^{d_{i, v}}$
and $\sum_{v, i} (-d_{i, v}) \ge n + (S_{\mathrm{sur}} - O(1/k)) / \widetilde{\vartheta}_+ > n + \varepsilon_0$
for a fixed $\varepsilon_0 \in (0, 1]$ (adjusting $d_{i, v} \le 0$ upward
toward $0$ if needed to hit exact equality $\sum_{v, i} d_{i, v} = -n - \varepsilon_0$).

Applying claims-checked **Evertse–Ferretti (2013, Theorem 3.1)**
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|library card]])
to each fixed rounded profile (including $\widetilde{D}, \widetilde{\vartheta}$;
at most $4^n n^{O_{\varepsilon_0}(1)}$ proper subspaces per fixed system;
splitting scales $U = R^j$ into $O_R(\ln(k + 2))$ classes with strictly
increasing retained increments forces the reverse permutation to uniquely
minimize the $2$-adic valuation of any $n \times n$ prefix-sum determinant,
leaving $\le n - 1$ windows per subspace per class) yields $\mathcal{C} \le b\ln R$
whenever total profile + EF count is $\exp(b k + o(k))$, giving

$$
\mathcal{C} \;\le\; \ln R \max_{0 \le h \le 1}\left\{\mathscr{H}(h) + h\left[\ln 4 + f\!\left(\frac{k_0(1 - \xi h)}{2/5 - v/(R - 1) - (2\alpha/5)\xi(1 - h)}\right)\right]\right\}, \qquad k_0 = \frac{3 + 2\alpha}{5}. \tag{5}
$$

Pure-`Fraction` 500-cell verification in [evidence/main.py](evidence/main.py)
certifies (5) strictly below $186/125 = 1.488$ at $R = 671/500, \xi = 1/8$.

For the velocity-free trade-off, assuming $\overline{\delta}_{\mathrm{pass}} \le p$
forces $P_B / B \le p + o(1)$, cumulative even fraction
$\ge l := (1 - p)/(13/4 - p) - o(1)$, entry cost
$(\alpha(1 - l) - 1)/(R - 1) + o(1)$, and
$N^{-1}\sum(Q_i + 5 V_i + 2 Z_i) \le W + o(1)$ with
$W := \frac{28}{9}(p - \rho)\frac{R}{R - 1}$, so $\mathrm{TV}(r) \le 2 W / 5 + o(1)$
and local real-row errors sum to $\le 2 W + o(1)$. Rounding these profiles
on mesh $\delta / k$ (together with the same terminal-block closure and
$k^{-2}$-mesh outward rounding of $D$ and $\vartheta$ to produce fixed
Evertse–Ferretti exponents at polynomial profile cost $O_R(k^4)$) adds
budget debit $2 W + 5\delta$ and entropy $2 f(2 W / (5\delta)) + f(2 W / \delta)$;
500-cell verification at $p = 1/28 + 10^{-8}, R = 67/50, \xi = 11/100, \delta = 1/5000$
certifies $\mathcal{C} < 3/2$.

For slope-alone ($< 4899/1000$) and universal `H1` ($< 133/5$), the general
carry cap $\log_2 A_i \le \alpha(K_i - d_i) - \sigma E_i + O(1)$ survives
merging; retaining the first endpoint in each occupied cell (with phase
chosen among $O(k)$ shifts to keep endpoints $\gg 1/k^2$ from boundaries)
uses monotone profiles $(3 s / 5 - e, e)$ with $x = 3/10$,
$M = 1 - 3\alpha/5 + \sigma x - v/(R - 1)$,
$a_1 = 2(5\alpha/3)(3/5 - x)/M$, $b_1 = 2(1 + 2\alpha/3) x / M$ to give
$\ln R[\ln 4 + f(a_1) + f(b_1) + \ln(1 - ((1 + a_1)(1 + b_1))^{-1})] < 4899/1000$
at $R = 8019/5000$, and clock-cell coalescing with
$a_2 = \alpha/(1 - 3\alpha/5 - \sigma/(R - 1))$, $b_2 = \alpha/\sigma$ to
give $\ln R[\ln 4 + f(a_2 - 1) + f(b_2)] < 133/5$ at $R = 67/4$.

### Part (ii): two-run (`< 0.794`) and `d`-colored monotone (`< 0.336`, `< 1`)

- **Two-run hops $2^{[q_i]} 1^{[h_i]}$:** Using $(y - 1)/2$ on $2$-runs and
  $(y + 1)/2$ on $1$-runs makes each bank evolve by pure multiplication with
  unit switch carries $\pm 1$ (zero proportional surplus loss). At
  saturation, $\sum|q_i - 3 K_i / 10| = o(T_r)$ and
  $\sum|h_i - 2 K_i / 5| = o(T_r)$, giving two coordinate rows per hop
  with bounds $(s,\; D - 0.7\alpha s,\; \vartheta - D + (0.7\alpha - 1) s)$
  and $(0.4 s + 0.6 t,\; D - \alpha(0.4 s + 0.3 t),\; \vartheta - D + 0.4\sigma s + (0.3\alpha - 0.6) t)$,
  total surplus $1 - v/(R - 1) - o(1)$, and exact clock rounding
  coefficient $3/5 + 11\alpha / 10$. Applying Evertse–Ferretti yields
  $\mathcal{C} \le \ln R[\ln 16 + f((3/5 + 11\alpha/10)/(1 - v/(R - 1)))] < 0.794$
  at $R = 1127/1000$.
- **$d$-colored nondecreasing hops:** Record the $d$ colors ($\ln d$ per
  coordinate) and the final $k_1 = \lfloor \sqrt{n} \rfloor$ increments of
  each color; partition remaining indices into blocks of width
  $w = \lfloor n^{1/8} \rfloor$ and record block-start sums and per-color
  min/max increments on mesh $n^{-3}$, bracketing every prefix with total
  width $O(d w^2 / k_1 + w / n^2) = o(1)$ and $\exp(o(n))$ records. Surplus
  $2/5 - v/(R - 1) > 0$ holds for every $R > 1 + 5 v / 2$, giving
  $\mathcal{C} \le \ln(4 d)\ln(1 + 5 v / 2)$ ($< 0.336$ for $d = 1$, $< 1$
  for $d \le 15$). For $k_i = \lfloor \exp(i/(2\ln(i + 2))) \rfloor$ with
  $q_i = 3 k_i - \lfloor \sqrt{k_i} \rfloor, h_i = 4 k_i - 1$ ($d = 1$,
  saturated), $k_r \ll c_r \ll r k_{r + 1}$ forces $\mathcal{C} \ge 1/2 > 0.336$,
  excluding it from $\mathbb{Z}_{> 0}$.

---

## Proof of (c): zero-import multi-plateau Hankel Padé and changing-intercept ramps

### Part (i): multi-plateau Hankel Padé (`b in {1, -1, 5}`)

Put $U := y + b$, $\eta := 3/4$, $q := 2^{10}/3^7$, $t := (4/3)^3$,
$e := H_J$, $h_i := H_{J + i} - e$, $T_i := \sum_{\ell < i} h_\ell$,
$D := \frac{3}{2}\eta^e q^J$, and $E := \eta^e t^J$. Reversing the two
runs gives $U_i = D q^i \eta^{h_i} U_{i + 1} + 2 b(1 - E t^i \eta^{h_i})$,
yielding one unified series across all plateau boundaries:

$$
c_i = 2 b D^i q^{\binom{i}{2}} \eta^{T_i}(1 - E t^i \eta^{h_i}), \qquad
V_i := v_2(c_i) = 1 + i\, v_2(D) + 10\binom{i}{2} - 2 T_i, \qquad
\Delta^2 V_i = 10 - 2(h_{i + 1} - h_i) \ge 8.
$$

Form the $n \times (n + 1)$ Hankel matrix $A_{i j} = c_{n + i - j}$
($0 \le i < n, 0 \le j \le n$) with signed maximal cofactors $Q_j$ and
$P := (Q F)_{< n}$. Strict convexity $\Delta^2 V_i \ge 8$ forces the
order-preserving permutation to uniquely minimize $2$-adic valuation in
every minor and bordered determinant: $v_2(Q_j) = j V_n + (n - j) V_{n - 1}$
and $v_2([X^k] Q F) = n V_n + V_{k - n}$ for $k \ge 2 n$, so the central
$n$ coefficients vanish, the unscaled residual at $U_0$ has valuation
$(n + 1) V_n$, and the truncation tail after $2 n + 1$ hops has strictly
higher valuation ($n V_{n - 1} + V_{2 n + 1} - 1 > (n + 1) V_n$).

Dividing both $Q$ and $P$ by the explicit scale
$(2 b)^n D^{n(n - 1)} q^{n\binom{n - 1}{2}}$ (whose $2$-adic valuation is
$n[1 + (n - 1) v_2(D) + 10\binom{n - 1}{2}]$) yields the **exact
scale-normalized residual valuation**

$$
1 + 2 n\, v_2(D) + 15 n(n - 1) - 2(n + 1) T_n \tag{6}
$$

(dividing instead by $Q_0$ of valuation $n V_{n - 1}$ adds $+2 n T_{n - 1}$
to (6); e.g. at $J = 15, \theta = 1/2, n = 3$, (6) gives $933$ and the
$Q_0$-normalized valuation is $939$; both are verified live in
[evidence/main.py](evidence/main.py)). By the opposite permutation, the
maximum normalized $q$-exponent is bounded by
$\sum_{i = 0}^{n - 1}\binom{1 + 2 i}{2} - n\binom{n - 1}{2} = \frac{n^3}{6} + O(n^2)$.
For $n = \lfloor g\sqrt{J} \rfloor$, $h_i = O(1 + n J^{\theta - 1})$, so
$\eta$ and $t$ factors cost $o(J^{3/2})$ bits; the ternary denominator from
$D$ costs $\le 7\alpha J n + o(J^{3/2})$ bits, the $n + 1$ factors in $E$
cost $\le 6 J n + o(J^{3/2})$ combined bits, and the $q$-exponent costs
$\le (7\alpha / 6) n^3 + o(J^{3/2})$ bits against $20 J n + o(J^{3/2})$
valuation bits from (6), giving
$\log_2(1 + y_J) \ge [(14 - 7\alpha) g - (7\alpha / 6) g^3 + o(1)] J^{3/2}$.
For canonical $H_i = \lfloor \sqrt{i} \rfloor$, exact cylinder composition
and inversion modulo $2^{126077}$ across the first 160 hops ($126{,}076$
shortcut bits, $88{,}718$ odd steps) yields residues $> 2^{126075}$ for all
$b \in \{1, -1, 5\}$ (verified live in [evidence/main.py](evidence/main.py)).

### Part (ii): changing-intercept pure-ramp exclusion (`b in {1, -1, 5}`)

On dyadic pair epoch $I \le l < 2 I$ with $H_{2 l} = H_0(I)$ and
$H_{2 l + 1} = H_1(I)$ ($H_0, H_1 \to \infty$, $o(I)$), set
$t := (4/3)^6$, $r := 2^{20}/3^{14}$, $q := r^2 = 2^{40}/3^{28}$,
$T_a := (4/3)^{3 a - H_a}$, $R_a := T_a(2/3)^{4 a - 1}$ ($a \in \{0, 1\}$),
and $Z := R_0 R_1 q^I$. Pairing hops $(2 l, 2 l + 1)$ yields the 4-species
series $F(X) = \sum_{k \ge 0} q^{\binom{k}{2}}\sum_\lambda a_\lambda z_\lambda^k X^k$
with $\lambda = (1, t, r, r t)$, $z_\lambda = Z\lambda$, and
$a_\lambda = 2 b(1, -T_0, R_0, -R_0 T_1)_\lambda \lambda^I$. Take
$n := \lfloor I / 5 \rfloor$ and define

$$
Q_j := q^{-\binom{j + 1}{2}} [X^j]\prod_\lambda \prod_{h = 4 n}^{5 n - 1}(1 - z_\lambda q^h X),
\qquad P := (Q F)_{< 4 n}.
$$

For $k \ge 4 n$, species $\lambda$ contributes
$a_\lambda z_\lambda^k q^{\binom{k}{2}}\prod_{\lambda', h}(1 - (z_{\lambda'}/z_\lambda) q^{h - k})$,
vanishing identically for $4 n \le k < 5 n$. At $k \ge 5 n$, the relative
offsets $0, 12, 20, 32$ span $< v_2(q) = 40$, so every inner monomial has
negative valuation, species with offset $u > 0$ exceed the first species by
$(I + k - 4 n) u + O(1 + H_0 + H_1) > 0$, and the first species strictly
increases thereafter. Summing factor valuations gives the exact residual
valuation

$$
v_2(Q(1) U_I - P(1)) = 420 n^2 - 116 n + 5 n\, v_2(Z) + 1 = 1420 n^2 + o(n^2),
$$

with $v_2(Q(1)) = 0$ and the $5 n$-pair window exceeding required precision
by $80 n^2 + 16 n - 1$ (checked exactly on $I = 8, n = 1$ and $I = 16, n = 3$
in [evidence/main.py](evidence/main.py)). Taking the largest $j$ levels
across four copies of $[4 n, 5 n)$ bounds the $q$-exponent in $P, Q$ by
$\le 10 n^2$ and $z$-degree by $\le 4 n$, so the common ternary denominator
costs $\le 28\alpha(10 n^2 + 4 I n) + o(n^2)$ bits, while the entry head
costs $\le (14\alpha - 20) I^2 + o(I^2)$ bits (since the normalized affine
series converges at full slope $10/7 < \alpha$). Thus the nonzero cleared
residual has $\le (1190\alpha - 500) n^2 + o(n^2)$ bits against
$1420 n^2 + o(n^2)$ valuation bits, contradicting $2^{1920} > 3^{1190}$.

---

## Proof of (d): exclusion of all unbounded $k$-regular valuation tapes at slope `10/7`

Suppose $(e_j)$ is $k$-regular ($k \ge 2$) on a nonrepeating positive
$3 x + b$ orbit ($b \in \{1, -1, 5\}$) with $S_j / j \to s := 10/7$. Choose
a $\mathbb{Q}$-basis $g_1, \dots, g_d$ of the $k$-kernel from actual
decimations of $(e_j)$. Each $g_i$ is positive with bounded Cesàro mean
(since $S_j = O(j)$): for any fixed threshold $T$, vectors with all
coordinates $\le T$ take finitely many values while coordinates $> T$ occur
at $O(N / T)$ indices in $[0, N)$, so letting $N \to \infty$ then
$T \to \infty$ gives $d_N = o(N)$ distinct vectors
$(g_1(j), \dots, g_d(j))$ across $0 \le j < N$.

Fix $N$ large enough that $\alpha d_N < s N$. For $t = k^a$, each aligned
block $(e_{j t}, \dots, e_{j t + t - 1})$ is completely determined by the
$k$-kernel basis tuple $(g_1(j), \dots, g_d(j))$ at $j$, tiling the
length-$N t$ prefix into $N$ ordered length-$t$ tiles drawn from at most
$d_N$ tile types (even when $(e_j)$ is unbounded). For any valuation word
$w$, set
$h(w) := 2^{S(w)} / 3^{|w|}$ and
$g(w) := b\sum_{j < |w|} 2^{S_j(w)} / 3^{j + 1}$, so
$g(u v) = g(u) + h(u) g(v)$. Because $N$ is fixed and $S_j / j \to 10/7$,
every subinterval $w$ of the prefix obeys $S(w) = s|w| + o(t)$ uniformly.
Since $s < \alpha$, every tile offset obeys $|g(w)|_\infty \le 2^{o(t)}$,
$v_2(g(w)) = 0$, and $3^t g(w) \in \mathbb{Z}$ ($|g(w)|_3 \le 2^{\alpha t}$).
Put $z := (2^{10}/3^7)^{\lfloor t / 7 \rfloor}$; then every normalized tile
multiplier $h(w) / z$ has rational logarithmic height $o(t)$ (even when
discrepancies $S(w) - s t$ grow sublinearly, e.g. $\Theta(t^{1/2})$). For
the full prefix,

$$
R := y_0 + g(\text{prefix}) = \frac{2^{S_{N t}} y_{N t}}{3^{N t}},
\qquad v_2(R) = S_{N t}, \qquad |R|_\infty \asymp 1.
$$

(To verify $|R|_\infty \asymp 1$ including $b = -1$: distinctness of
positive integers $(y_j)$ gives $\sum_{j < n} 1/y_j = O(\log n)$, so the
product identity $2^{S_n} y_n / 3^n = y_0\prod_{j < n}(1 + b / (3 y_j))$
with $1 + b / (3 y_j) \ge 2/3$ first yields exponential growth
$y_n = 2^{(\alpha - s - o(1)) n}$, which then makes $\sum 1/y_j < \infty$
and the infinite product converge to a strictly positive finite limit.)

Pass to a diagonal subsequence (over $a \to \infty$) along which every
expression in the countable $\mathbb{Q}$-algebra generated by $y_0$, the
$\le d_N$ tile offsets, $z^{\pm 1}$, and the $\le d_N$ multiplier ratios
$h(w) / z$ is either eventually identically zero or eventually never zero.
Let $K$ be the sequence field generated over $\mathbb{Q}$ by the ratios
$h(w) / z$; every nonzero element of $K$ has height $2^{o(t)}$, hence
$|\cdot|_\infty, |\cdot|_2, |\cdot|_3 \in [2^{-o(t)}, 2^{o(t)}]$. Distinct
integer powers of $z$ have exponentially separated sizes at both $2$ and
$\infty$ in the same order. Choose a $K(z)$-basis $\{b_1, \dots, b_s\}$
from $\{y_0\} \cup \{\text{tile offsets}\}$ ($s \le d_N + 1$). Clearing
denominators in the concatenation identity gives
$D(z) R = \sum_{j = 1}^s A_j(z) b_j$ with $D, A_j \in K[z^{\pm 1}]$,
$D \ne 0$. Normalize the coefficient of a least-degree monomial $z^v$ on
the right (in slot $j_0$) to $1$. Since $|b_j|_\infty \le 2^{o(t)}$ and
$|R|_\infty \asymp 1$, comparing real magnitudes forces the least degree of
$D$ to be $\ge v$, hence $|D(z) / z^v|_2 \le 2^{o(t)}$.

Let $T_m \subseteq K$ be the $\mathbb{Q}$-span of degree-$\le m$ monomials
in the finitely many coefficients of the $A_j$, and extend a
$\mathbb{Q}$-basis $\mathcal{B}_m$ of $T_m$ to a $\mathbb{Q}$-basis
$\mathcal{B}_{m + 1}$ of $T_{m + 1}$ ($\dim T_m / \dim T_{m + 1} > 1 - \varepsilon$
for large $m$ by polynomial growth). Form coordinates
$x_{a, i, j} := a z^i b_j$ ($a \in \mathcal{B}_{m + 1}$, $i \in [-L_0, L_0]$,
$1 \le j \le s$), which are $\mathbb{Q}$-linearly independent along every
infinite subsequence of our diagonal subsequence. Keep coordinate forms at
$v = 3, \infty$; at $v = 2$, replace each interior pivot
$x_{a, i + v, j_0}$ ($a \in \mathcal{B}_m$, $i$ interior) by the
**fixed-rational-coefficient** linear form
$a z^i D(z) R = \sum_{j = 1}^s a A_j(z) z^i b_j$ (fixed over $\mathbb{Q}$
because $a \cdot (\text{coeff of } A_j) \in T_{m + 1} = \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_{m + 1})$),
forming a unitriangular system at $v = 2$. Clearing denominators to a
primitive integer vector $\tilde{\mathbf{x}}$ costs $2^{o(t)}$ outside
$\{2, 3\}$ and satisfies $H(\tilde{\mathbf{x}}) \le 2^{O(t)}$. Since $z$ is
a $\{2, 3\}$-unit, each basis tile costs $\le \alpha t + o(t)$, $y_0$ costs
$O(1)$, and each replaced pivot saves $S_{N t} - o(t)$, the $\log_2$ of the
$3$-place product per pair $(a, i)$ is at most

$$
\alpha d_N t - (1 - \varepsilon) S_{N t} + o(t) < -c t \qquad (c > 0)
$$

for small $\varepsilon > 0$ and large $L_0, m$ (fixed dimension). In
dimension one the product formula already contradicts $v_2(R) = S_{N t} \to \infty$;
in higher dimension, the qualitative rational finite-place Subspace Theorem
at $S = \{2, 3, \infty\}$
([[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005)]])
forces an infinite subsequence into a single proper rational subspace,
contradicting diagonal independence. $\blacksquare$
