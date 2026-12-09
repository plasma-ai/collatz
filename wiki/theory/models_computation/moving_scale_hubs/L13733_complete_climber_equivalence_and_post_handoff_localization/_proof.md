---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof
desc: |
  Complete proof of L13733: complete climber asymptotics A_theta(R) = R^theta u(R) + o(R^(1 + theta))
  and L5975 => L529 <=> cofinal A(R) = o(R^(7/4)), pre/post-handoff
  decomposition, critical cell moment t_* = 0.90291408909774520724... (b = 1..4)
  and alpha_* = 1.436116553606429884... post-handoff localization, optional
  R^1.48 occupation refinement, and 398-step shadow-word proof of
  (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|..]]

***

## Proof of (a): complete climber asymptotics and relaxed `L529` equivalence

**Step 1: Uniform bounded-label estimate $N(R, R g(R)) = u(R) + o(R)$.**
For any fixed threshold $B \ge 2$ and any $0 < \eta < 1 - H_2(1/\sigma)$, the
fraction of starts $1 \le n < R$ that cross height $Z$ before first visiting
$[1, B]$ is $O_\eta(B^{-\eta} + R/Z)$ (from the mean-one martingale
$3^{O_i} 2^{-i}$ on parity periods up to the first drop below $B$, combined
with the entropy bound on heavy descent windows). Meanwhile, the finite set of
bounded starts in $[1, B]$ has a finite common future maximum $K(B) < \infty$.
Once $Z > K(B)$, any bounded start $n < R$ that reaches $Z$ must cross $Z$
before its first visit to $[1, B]$. Setting $Z = R g(R)$ with $g(R) \to \infty$
and letting $R \to \infty$ first and then $B \to \infty$ yields

$$
N(R, R g(R)) = u(R) + o(R).
$$

**Step 2: Identity $A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta})$.**
Fix $0 < \theta \le 1$ and put $s = \theta/3$, $H = R^3$. At every cut $j$ of
the
[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
schedule:

- The $u(R)$ unbounded starts contribute at most $H^s u(R) = R^\theta u(R)$.
- By Step 1 with $g(R) = R$, only $o(R)$ bounded starts ever reach $R^2$;
  their combined contribution is $o(R H^s) = o(R^{1 + \theta})$, while all
  remaining bounded starts stay below $R^2$ and contribute together at most
  $R \cdot (R^2)^s = R^{1 + 2 s} = o(R^{1 + \theta})$.
- At the final cut, every unbounded start has exited $H$ and deposited
  $H^s = R^\theta$.
- At cut $1$, first-block parity coding and concavity give
  $Q_1^{(s)} \le (1 + 3^s)^k \le R^{1 + s} = o(R^{1 + \theta})$.

Combining upper and lower bounds uniformly across cuts proves
$A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta})$; setting $\theta = 3/4$
($s = 1/4$) gives $A(R) = R^{3/4} u(R) + o(R^{7/4})$.

**Step 3: Vandehey-free boxed predecessor floor $u(R) \gg_w R$ and relation to `L5975`/`L529`.**
If `L529` fails, an unbounded orbit exists and therefore contains a fixed
fertile odd target $w$ ($3 \nmid w$). Route $w$ to a nonperiodic fertile odd
parent $p = (2^e w - 1)/3 < 22 w$ using the two exponents
$1 \le e_1 < e_2 \le 6$ with $2^{e_i} w \equiv 4, 7 \pmod 9$
($\operatorname{ord}_9(2) = 6$). By the Vandehey-free entropy-route sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
[[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]],
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
(Eq. 41), and subsections `s14.1`–`s14.3` (Eqs. 72–83, strictly before
Vandehey enters in `s14.4`) of
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]],
there is a fixed depth $q$ and favorable residue class $y \bmod 3^q$ enjoying
the uniform fixed-length lower bound $\mathcal{R}_n^{(n, s)}(r) \ge \kappa' \pi_n(s)$.
Since $2$ is a primitive root modulo $3^{q+1}$, one exponent
$e' \in [1, 2 \cdot 3^q]$ gives
$t_0 = (2^{e'} p - 1)/3 \equiv y \pmod{3^q}$ with $t_0 = O(w)$. Summing over
the central depth window produces $\gg_w R$ distinct starts in $[1, R)$
reaching $t_0$ (hence $w$) within $K_* \log_2 R + O_w(1)$ shortcuts while
staying in the box $[1, R]$. Every such start has an unbounded orbit, so
$u(R) \gg_w R$ for every sufficiently large $R$.

Consequently:

- If `L529` holds, then $u(R) = 0$ for all $R$, so $A(R) = o(R^{7/4})$ along
  all dyadic $R$ (in particular along a cofinal dyadic sequence).
- Conversely, if there is a cofinal dyadic sequence $R_j \to \infty$ with
  $A(R_j) = o(R_j^{7/4})$, then $u(R_j) = o(R_j)$, contradicting
  $u(R) \gg_w R$ and proving `L529`.
- Since literal
  [[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|L5975]]
  asserts a cofinal dyadic sequence with $A(R_j) = o(R_j^{45/32})$ and
  $45/32 < 7/4$ (a gap of $11/32$), we have
  $\mathrm{L5975} \Longrightarrow \mathrm{L529} \Longleftrightarrow [\exists\text{ dyadic } R_j \to \infty : A(R_j) = o(R_j^{7/4})]$.

**Step 4: Pre-handoff bound $D_{\mathrm{pre}} = O(R^{5/4})$ and post-handoff charge $D_{\mathrm{post}} = \Omega_w(R^{7/4})$.**
Up to the handoff (first visit to $\le B = 2^{\lfloor k/4 \rfloor}$ or
completion of a heavy descent head), successful heads shrink geometrically in
bit length, so only $O(1)$ high residual blocks can start before handoff
(including a straddler). On inspected head windows, the mean-one martingale
$3^{O_i} 2^{-i}$ and successful-prefix packing yield at most $O(R^2 / Z)$
labels hitting peak $Z \ge C R$; integrating against $s Z^{s - 1}$ at
$s = 1/4$ yields $D_{\mathrm{pre}} = O(R^{5/4})$. For low starts
$v \le B$, each $2^h \le v < 2^{h+1}$ is visited at most once per label and
has $T^h(v) < 2 \cdot 3^o$, so positive gain requires $o \ge (h - 1)/\sigma$
and Stirling's bound gives total low-positive payment
$L_+ = O(R B^{H_2(1/\sigma) + 1/4} / \sqrt{\ln(2 B)}) = o(R^{7/4})$. Since
extracted `L5444` cells have nonpositive aggregate quarter-power change,
telescoping yields $Q_{\mathrm{final}} - Q_1 = D_{\mathrm{pre}} + D_{\mathrm{post}} + L_+ - \mathcal{S}$,
where $\mathcal{S} \ge 0$ is the magnitude of all negative component changes
after the first block. Using $Q_{\mathrm{final}} = R^{3/4} N(R, R^3) \ge R^{3/4} u(R)$
and Step 2 yields $D_{\mathrm{post}} - \mathcal{S} = R^{3/4} u(R) + o(R^{7/4})$,
hence $D_{\mathrm{post}} = \Omega_w(R^{7/4})$ whenever `L529` fails.

---

## Proof of (b): critical cell moment $t_*$ and post-handoff localization

On an extracted `L5444` cell of points $a + j M$ ($0 \le j < n = 2^b$,
$b \in \{1, 2, 3, 4\}$, $M$ a power of $3$), put $Q := (500/493)^4$,
$z := M/a \in [0, U_b]$ with $U_b := (Q^b - 1)/(2^b - 1)$, $o_j$ the odd count
of the $j$-th $b$-step parity word, and $c_j := 3^{o_j}/2^b$. Up to $O(1/a)$,
the normalized cell drift at moment $t$ is $D(t)/2^b$, where

$$
D(t) := \sum_{j < 2^b} (1 + j z)^t (c_j^t - 1).
$$

1. *Part (b1):* For every $b \in \{1, 2, 3, 4\}$, $D(0) = 0$ and $D''(t) > 0$
   on $[0, 1]$: the positive all-odd term in $D''(t)$ is at least $b^2/9$,
   whereas the sum of all subtracted terms is at most
   $21 (2 b / 35)^2 < b^2/9$ (using $2^b Q^b < 21$ and $\ln Q < 2/35$).
   - At $b = 1$, maximizing places the odd multiplier on the larger point at
     $z = Q - 1$, giving $D(t) = 2^{-t} + (3 Q / 2)^t - 1 - Q^t$. Exact
     directed integer-power and rational-interval evaluations certify opposite
     strict signs at $9029/10000$ vs. $903/1000$ and at
     $t_* \pm 10^{-20}$ with $t_* = 0.90291408909774520724...$. Hence for
     $b = 1$, $D(t) < 0$ on $(0, t_*)$ and $D(t_*) \le 0$ (equality at the
     extremal cell $z = Q - 1$).
   - At $b = 2$, rearrangement orders the multipliers $1, 3, 3, 9$ divided by
     $4$, with $z$-derivative $\ge 3 t [((9/4)^t - 1)/Q^2 + (3/4)^t - 1] > 0$
     at $t = 903/1000$; directed evaluation at $U_2$ gives
     $10^{18} D(903/1000) \le -588{,}546{,}347{,}746{,}238 < 0$.
   - At $b \in \{3, 4\}$, using $1 + C_b t j z \le (1 + j z)^t \le 1 + t j z$
     with $C_b = \lfloor 10^9 Q^{-b(1-t)} \rfloor / 10^9$, exhaustive replay
     over all $a \bmod 2^b$, odd $M \bmod 2^b$, and carries $\{1, -1, 5\}$ at
     $t = 903/1000$ (run live in `evidence/main.py`) gives upper-bound
     maxima $\le -55927 \cdot 10^{-7}$ ($b = 3$) and
     $\le -78579 \cdot 10^{-7}$ ($b = 4$). Since $903/1000 > t_*$ and
     $D'' > 0$, convexity forces $D(t) < 0$ on $(0, t_*]$ for all
     $b \in \{2, 3, 4\}$.
   - Conversely, for $3x + 1$ the explicit residue classes
     $(a, M) \bmod 2^b = (0, 1), (0, 1), (2, 3), (0, 1)$ ($b = 1, 2, 3, 4$)
     as $z \to U_b^-$ produce strictly positive limiting mean drift at all
     three exponents $t \in \{19/20, 49/50, 99/100\}$ (all 12 exact integer
     lower bounds live-verified in `evidence/main.py`).

2. *Part (b2):* Take $t = t_* - 1/k$. Strict convexity at $t_*$ gives a
   length-1 drift saving $\gg 1/k$, absorbing the affine $O(1/B)$ error, while
   $b \in \{2, 3, 4\}$ have fixed negative slack. By Step 3 of Part (a), a
   fixed fertile unbounded target $w$ yields $\gg_w R$ upper-exiting labels
   arriving at $w$ within $K_* \log_2 R + O_w(1)$ shortcuts.
   - *Height localization:* For small residual starts $v \le Y$ with
     $(Y + 1)^\sigma = o(H)$, each label visits $v$ at most once; summing
     $2^l \le v < 2^{l+1}$ over all $l$-bit parity words ($T^l(v) < 2 \cdot 3^o$)
     bounds all small-start positive $t$-payments by $C R Y^{\log_2(1 + 3^t)}$.
     Since $H^t = H^{t_*} / 8$, taking $Y = c_w R^{\alpha_*}$ with
     $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$
     and sufficiently small $c_w > 0$ makes small-start payments less than a
     quarter of the mandatory exit moment $\gg_w R H^t$. First-block
     payments cost at most $(1 + 3^t)^k \le R^{1 + t} = o(R H^t)$ by
     first-block parity coding and concavity, as in Step 2 of Part (a). A
     pre-handoff block may end after handoff, so its endpoint is not bounded
     by the inspected window; instead, pre-handoff blocks starting at
     $v \le Y$ are already paid by the small-start bound, while a pre-handoff
     start $v > Y$ forces an inspected head peak above $Y$. By the
     $O(R^2 / Z)$ peak bound this occurs for $O(R^2 / Y) = o(R)$ labels
     (as $\alpha_* > 1$), each with $O(1)$ such blocks costing at most $H^t$
     apiece, so these blocks cost $o(R H^t)$.
   - *Time localization ($\tau_* = K_* + 3/(\sigma - 1)$):* Fix $\tau < \tau_*$
     and set $\eta := \tau_* - \tau > 0$. We show directly from the elementary
     parity bijection on $\mathbb{Z}/2^m\mathbb{Z}$ (without using the arrival
     upper bound of Step 3) that for every sufficiently small $\varepsilon > 0$
     (depending only on $\eta$), all starts $1 \le n < R = 2^k$ outside an
     exceptional set of size $o(R)$ obey
     $\max_{0 \le j \le \tau k} T^j(n) \le R^{3 - \delta'}$ with
     $\delta' := \min\{1, \frac{1}{2}(\sigma - 1)\eta\} > 0$, so that
     $3 - \delta' \ge 2$ for every fixed $0 < \tau < \tau_*$. Discard the
     $< R \cdot 2^{-\varepsilon k} = o(R)$ starts with $n < 2^{(1 - \varepsilon) k}$
     and the $\le R \cdot 2^{-\varepsilon k} = o(R)$ starts with
     $v_2(n) > \varepsilon k$; every remaining start writes $n = 2^e x$ with
     $0 \le e \le \varepsilon k$ and $x$ odd of bit length
     $B := \lfloor \log_2 x \rfloor + 1 \in [(1 - 2\varepsilon) k, k]$.
     Along the odd Syracuse iterates $y_0 = x$,
     $y_{i+1} = S(y_i) = (3 y_i + 1)/2^{e_i}$ ($e_i = v_2(3 y_i + 1) \ge 1$),
     each step consumes $e_i$ shortcuts (one odd, $e_i - 1$ even), so
     $y_m = T^{s_m}(x)$ at shortcut time $s_m = \sum_{i < m} e_i$ with exact
     identity $y_m = x \cdot 3^m 2^{-s_m} \prod_{i < m}(1 + 1/(3 y_i))$.
     Call an odd $h$-bit start $v$ ($2^{h-1} \le v < 2^h$) *good* if for
     $r := \lfloor h/8 \rfloor$, every $1 \le l \le r$ obeys
     $|\sum_{i < l} e_i - 2 l| \le \varepsilon h$. For $\varepsilon \le 1/100$
     and large $h$, every good word uses
     $1 + \sum_{i < r} e_i \le 0.26 h + 1 \le h - 1$ shortcut parity bits, so
     by the parity bijection on the $2^{h-2}$ odd integers in $[2^{h-1}, 2^h)$
     (since $T^m(u + 2^m) = T^m(u) + 3^{o_m(u)}$ preserves the first $m$
     parities and maps $\mathbb{Z}/2^m\mathbb{Z}$ bijectively onto $\{0,1\}^m$; the parity-vector residue bijection and affine shift law of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]] and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], attribution only),
     the bad fraction equals the i.i.d. $\mathrm{Geom}(1/2)$ tail probability
     $O_\varepsilon(2^{-c_\varepsilon h})$ ($c_\varepsilon > 0$ by Chernoff on
     $\mathbb{E}[e^{u(e_1 - 2)}] = e^{-u}/(2 - e^u)$). On a good block from
     $v$, $y_l \ge 2^{h - 1 - (2 - \sigma) r - \varepsilon h} \ge 2^{0.8 h}$
     keeps $\prod_{i < l}(1 + 1/(3 y_i)) \le 2$, every intermediate shortcut
     state stays $\le 4 v \cdot 2^{\varepsilon h}$, and stopping at
     $v' = \min_{0 \le l \le r} y_l$ drops bit length to
     $h' \le (1 - 1/40) h$ (using $(2 - \sigma)/8 > 0.0518$ and
     $\varepsilon \le 1/100$ for large $h$). Iterating good blocks from
     $v_0 = x$ until bit length $\le 2\varepsilon B$ gives
     $\sum_q h_q \le 40 B$, hence at most $i \le 5 B$ odd steps and shortcut
     time $s \le B + 2 i \le 11 B$ (as $3 y + 1 \le 4 y$) before any first
     failed block at an $h$-bit running minimum $v$ ($h > 2\varepsilon B$).
     Since every earlier odd iterate is $\ge v \ge 2^{h - 1}$, the exact
     identity encloses $0 \le 2^s v / 3^i - x \le 2^B(e^{i/(3 v)} - 1) \le 10 B \cdot 2^{B - h}$,
     leaving $O(B \cdot 2^{B - h})$ integers $x$ per triple $(i, s, v)$.
     Multiplying by $O_\varepsilon(2^{(1 - c_\varepsilon) h})$ bad $v$'s and
     summing over $i \le 5 B$, $s \le 11 B$, $h > 2\varepsilon B$, and
     $e \le \varepsilon k$ bounds all exceptional starts in $[1, R)$ by
     $O_\varepsilon(k^3 R \cdot 2^{-2\varepsilon c_\varepsilon (1 - 2\varepsilon) k}) = o(R)$.
     On every surviving start $n = 2^e x$, summing the block deviations yields
     $|s_{p_0} - 2 p_0| \le 40\varepsilon B$ at the stopping iterate
     $y_{p_0} < 2^{2\varepsilon B}$ (shortcut time $t_0 := e + s_{p_0}$).
     Using $x \ge 2^{B - 1}$, $y_{p_0} < 2^{2\varepsilon B}$, and
     $p_0 \ge \frac{1}{2} s_{p_0} - 20\varepsilon B$ in
     $2^{s_{p_0}} \ge x \cdot 3^{p_0} / y_{p_0}$ gives the **lower bound**
     $s_{p_0} \ge (1 - 2\varepsilon) B - 1 + \frac{\sigma}{2} s_{p_0} - 20\sigma\varepsilon B$,
     whence $t_0 \ge s_{p_0} \ge K_*(1 - (2 + 20\sigma)\varepsilon) B - K_*$.
     Before $t_0$, every state satisfies $T^j(n) \le 4 R^{1 + \varepsilon} < R^2$.
     After $t_0$, the universal one-step bound $T(z) + 1 \le \frac{3}{2}(z + 1)$
     (exact at odd $z$ and strict at even $z \ge 2$) yields, for every
     $t_0 \le j \le \tau k$,
     $\log_2(T^j(n) + 1) \le (\sigma - 1)(\tau k - t_0) + 2\varepsilon k + 1 \le (3 - (\sigma - 1)\eta + C_0 \varepsilon) k + O(1)$
     with an explicit absolute constant $C_0 > 0$ (using $B \ge (1 - 2\varepsilon) k$
     and $\tau = K_* + 3/(\sigma - 1) - \eta$). Choosing $\varepsilon > 0$ so
     that $C_0 \varepsilon < \frac{1}{2}(\sigma - 1)\eta$ bounds the post-stop
     states by $R^{3 - \frac{1}{2}(\sigma - 1)\eta}$ for all large $k$, while the
     pre-stop states obey $4 R^{1 + \varepsilon} < R^2 \le R^{3 - \delta'}$.
     Together these ensure
     $\max_{0 \le j \le \tau k} T^j(n) \le R^{3 - \delta'} < H$ for all large
     $k$ on every non-exceptional start $n \in [1, R)$. Finally, realize
     `L5444`'s integer mass splitting by tracking each original source
     $n \in [1, R)$ along its own shortcut clock: every non-terminal high
     residual block starting at $v > c_w R^{\alpha_*}$ advances its source's
     clock by $\lfloor \log_2 v \rfloor \ge \alpha_* k - O_w(1)$ steps, and
     each source has at most one terminal stop, so any source completes at most
     $1 + \lfloor \tau k / (\alpha_* k - O_w(1)) \rfloor = O_\tau(1)$ high
     residual blocks by its own shortcut time $\tau k$. Across the $o(R)$
     exceptional starts these pay at most $o(R) \cdot O_\tau(1) \cdot H^t = o(R H^t)$;
     across the $\le R$ non-exceptional starts every such block ends at
     $F \le R^{3 - \delta'}$ and pays at most
     $R \cdot O_\tau(1) \cdot R^{(3 - \delta') t} = O_\tau(R^{-\delta' t} R H^t) = o(R H^t)$.
     Hence all high residual blocks finishing at or before shortcut time
     $\tau \log_2 R$ contribute $o(R H^t)$.
   - Converting the remaining $\Omega_w(R H^t)$ positive $t$-payments to
     quarter-power charge via
     $F^t - v^t \le 4 t H^{t - 1/4} (F^{1/4} - v^{1/4})$ proves that an
     $\Omega_w(R^{7/4})$ amount of positive post-handoff quarter-power charge
     lies in blocks starting above $c_w R^{\alpha_*}$ and finishing after
     $\tau \log_2 R$ shortcuts.
   - On a modified schedule imposing $k^2 (W - a) \le a$, taking $t = 1 - 1/k$
     gives homogeneous saving $\gg 1/k$ while width and affine errors are
     $O(k^{-2} + B^{-1})$ (since $\sum_j (c_j - 1) = 0$), $H^t = H/8$, and
     small starts cost $O(R Y^2)$, lifting the starting height to
     $Y = c_w R^{3/2}$.

3. *Part (b3):* Under occupation $O(V^{1 - \eta})$ with $\eta \ge 81410/10^6$,
   summing $O(R Y^{0.918590 + 9/10} R^{9/1250})$ over dyadic shells
   $Y \le R^{37/25}$ with $F/v \le R^{1/125}$ at $t = 9/10$ gives exponent
   $(37/25)(0.918590 + 9/10) + 9/1250 = 6746783/2500000 < 27/10$, bounding
   the total contribution by $O(R^{1 + 6746783/2500000}) = o(R H^{9/10})$.

---

## Proof of (c): zero-import all-scale tilted-root constant

Recall $U$ is the set of starts with unbounded $T$-orbit,
$F(z) = \min_{j \ge 0} T^j(z)$,
$\mathcal{R}_c = \{\text{odd } z \ge 1 : T^j(z) \ge 2^{-c j} z \text{ for all } j \ge 0\}$,
and $S_c^U(B; \infty) = \sum_{z \in \mathcal{R}_c \cap U,\ 3 \nmid z,\ F(z) > B} 1/z$.
On an unbounded $3x + 1$ orbit, let $z_0 \le B < z_1 < \dots$ be the
successive tail minima (eventually odd ternary units in $\mathcal{R}_c \cap U$
with $F(z_i) = z_i > B$ for $i \ge 1$, and $z_{i+1} + 1 \le \frac{3}{2}(z_i + 1)$,
giving baseline reciprocal sum $\ge 2/(B + 1)$). Set $L := 237$.

- *Case 1 (some gap $0 \le i < L$ is indirect, $u = T(z_i) > z_{i+1} = m$):*
  Then $u$ is an odd ternary unit with $u \in U$ and $F(u) = m > B$ (an even
  $u$ would force $T^2(z_i) < z_i$). If $m \ge 2^{-1/16} u$, then
  $u \in \mathcal{R}_{1/16} \cap U$ is an additional tilted root with
  $F(u) > B$ and $1/u > \frac{1}{3 \cdot 2^{161}(B + 1)}$. Otherwise
  $m < 2^{-1/16} u$; since $50^{16} < 2 \cdot 49^{16}$, we have
  $m + 1 < \frac{99}{100}\cdot\frac{3}{2}(z_i + 1)$ for all sufficiently
  large $B$, which increases the reciprocal tail sum by at least
  $(2/3)^{237}/(99(B + 1)) > \frac{1}{3\cdot 2^{161}(B + 1)}$.
- *Case 2 (all $L = 237$ gaps are direct):* Then $3^{237} \mid Z + 1$ where
  $Z := z_{237}$. Set $A := 2^{398}/3^{236}$ ($\lfloor A \rfloor = 16{,}192{,}807$)
  and $x := -16{,}635{,}905 + A(Z + 1)$. Then $x$ is odd, $3 \nmid x$, and
  $x \equiv -16{,}635{,}905 \pmod{2^{398}}$. Because the $3y - 1$ shortcut
  orbit takes `16635905` to `1` in `398` steps with `236` odd steps and
  $3^{16 \cdot \mathrm{odd}_i} > 2^{15 i}$ at every $1 \le i \le 398$ (checked
  live in `evidence/main.py`), the $3x + 1$ trajectory of $x$ reaches $Z$ in
  `398` steps (so $x \in U$) while positive carry keeps
  $T^i(x) > 2^{-i/16} x > B$ for all $1 \le i \le 398$ and
  $T^i(x) \ge Z > \max(B, 2^{-398/16} x)$ thereafter (so $F(x) > B$ and
  $x \in \mathcal{R}_{1/16} \cap U$). Moreover
  $x < A(3/2)^{237}(B + 1) = 3 \cdot 2^{161}(B + 1)$, yielding
  $(B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}$.
  $\blacksquare$
