---
name: theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_proof
desc: |
  Proof of L13711: subcritical block-marginal record lemma with Azuma-Hoeffding
  and 11-arc ternary inverse DP certificate + Wu-Wang 2014 non-repetition for
  corner (2, kappa), gapless progression joining for L1174 natural-density
  descent, uniform concentration induction and mirror-atom wall for pressure
  derivatives, and L1174/supermartingale EXC core-length frequency criterion.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:00:00Z
---

# theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_proof

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|..]]

***

## Notation

For $d \in \{1, -1, 5\}$, $b(y) := \lfloor \log_2 y \rfloor + 1$ for $y \ge 1$,
$G_i := \#\{0 \le k < i : e_k > 1\}$, and $R_i := i - 2 G_i$. At $A = 2$,
$q - i - 2(G_{q - 1} - G_i) = 1 + R_{q - 1} - R_i$, so the strict suffix
condition $q - i > 2(G_{q - 1} - G_i)$ for all $0 \le i < q$ is equivalent to
the running-record condition $R_{q - 1} \ge \max_{0 \le i \le q - 1} R_i$.

## Proof of Clause (a): Corner $(2, \kappa)$ resolution and right-side lower slope

### Step 1: Finite-stage block-marginal transfer via `L1174`

Starting from a uniform progression of odd stride $3^u$ ($u$ fixed) and taking
finitely many blocks of lengths $b_1, \dots, b_R$ proportional to $B$ with
$b_{j + 1} / b_j \to \lambda < \beta / 2$, smoothing the joint law of
$(a, \text{endpoint})$ to fixed ternary level $u_*$ via
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174]]
while carrying previous block odd counts as labels yields exact fairness on the
next $b_{j + 1}$ bits, with binomial lower-tail and incomplete-block errors
$o(1)$ and total smoothing error at most $R \sum_{r > u_*} J_{r, r} \to 0$ as
$u_* \to \infty$. Thus for each $1 \le j \le R$, the vector
$(a_1, \dots, a_{j - 1}, \text{word}_j)$ is within $o(1)$ in total variation of
its law under independent fair blocks.

### Step 2: Subcritical record lemma with exponentially large states

Fix $0 < \ell \le \kappa$ and small $\delta > 0$. Pick
$c_0 \in [2^{B - 1}, 2^{B - 1} + 6)$ odd with $c_0 \equiv 2 d \pmod 3$, and
form $y = c_0 + 6 z$ ($0 \le z < 2^{B - 4}$) inside $[2^{B - 1}, 2^B)$. One
odd step gives $T_d(y) = (3 c_0 + d)/2 + 9 z$, a uniform progression of stride
$3^2$ and length $2^{B - 4}$. Choose $\lambda < \beta / 2$ and fixed $R \ge 1$
with $\sum_{j = 0}^{R - 1} \lambda^j > 2(\ell - \delta)$ (possible since
$(1 - \beta/2)^{-1} = 2\kappa$), and scale $b_1, \dots, b_R$ (with
$b_1 < B - 4$, $b_R < \delta B$) so that
$T := \sum_{j = 1}^R b_j = 2(\ell - \delta) B + O(R)$.

For shortcut parity bits $w_i \in \{0, 1\}$, set
$f_i := w_i(2 w_{i + 1} - 1) \in \{-1, 0, +1\}$. Then
$S_s := \sum_{i = 0}^{s - 1} f_i$ equals $R_{O_s}$ at every shortcut time
$s \le T - 1$ up to $O(R)$ seam terms. On a uniform length-$b$ binary word
conditioned on having $a$ ones, each internal adjacent pair has exact mean
$m_a = \frac{a(2 a - b - 1)}{b(b - 1)}$. Condition block $j$ on the count band
$A_j := \{b_j/2 + C_j \sqrt{b_j} \le a_j \le b_j/2 + (C_j + 1)\sqrt{b_j}\}$,
which has limiting probability $p_j = p(C_j) > 0$ and satisfies
$m_{a_j} \ge C_j / (2\sqrt{b_j})$ for large $b_j$.

Sampling $l + 1$ coordinates without replacement from a word with $a$ ones, a
single transposition touches at most $4$ adjacent pairs and alters a length-$l$
sum $X$ by at most $8$. Azuma–Hoeffding gives
$\Pr(|X - l m_a| \ge x \mid a) \le 2\exp(-x^2 / (128(l + 1)))$. Decomposing
every suffix of length $r \le n$ into at most one dyadic interval per level
$j \ge 0$ with thresholds $x_j = (1 - 2^{-1/4}) 2^{-j/4} x$ gives a uniform
maximal suffix bound
$\Pr(\max_{1 \le r \le n} |(S_n - S_{n - r}) - r m_a| \ge x \mid a) \le F(x / \sqrt{n})$
with $F(t) \to 0$ as $t \to \infty$. Thus as $C_j \to \infty$, the good-block
event $B_j$ (block total score $> 3\sqrt{B}$ and endpoint within $\sqrt{B}$ of
its running maximum) has conditional probability $\to 1$.

Choosing $C_R, C_{R - 1}, \dots, C_1$ in reverse order so that
$\Pr_{\mathrm{ind}}(B_j^c \mid A_j) < \frac{1}{4 R} \prod_{l = j + 1}^R p_l$,
Step 1 transfers $\bigcap_{l = 1}^R A_l$ and each failure event
$F_j = (\bigcap_{l = 1}^j A_l) \cap B_j^c$ with $o(1)$ TV error, giving
$\Pr(\bigcap_l A_l \cap \bigcap_j B_j) \ge \frac{1}{2}\prod_{l = 1}^R p_l > 0$.
On this positive-fraction event, block $R$ overtakes every earlier maximum, so
$\max_{0 \le s \le T - 1} S_s \ge 2\sqrt{B} > 0 = S_0$. Let
$s^* \in \{1, \dots, T - 1\}$ be the least index maximizing $S_s$ on
$[0, T - 1]$. Then $S_{s^*} > S_{s^* - 1}$ forces $f_{s^* - 1} = +1$, hence
$w_{s^* - 1} = w_{s^*} = 1$, so $T_d^{s^*}(y)$ is an odd iterate $y_{q - 1}$
inside block $R$ with $R_{q - 1} = \max_{0 \le i \le q - 1} R_i \ge 2\sqrt{B}$
and $(\ell - 2\delta) B \le q \le (\ell - \delta/2) B$. Since $T < 2\kappa B$,
uniform prefix concentration keeps every iterate up to $y_{q - 1}$ above
$2^{c_\delta B}$.

### Step 3: Exact 11-arc ternary inverse certificate

Normalize an odd head $y \equiv 2 d \pmod 3$ by $v = y/d \in \mathbb{Z}_3$
($v \equiv 2 \pmod 3$). One reverse odd arc of exponent $e \ge 1$ sends
$v \mapsto v' = (2^e v - 1)/3$. Minimizing $\sum (e + \mathbf{1}_{e > 1})$ over
11 reverse arcs with $1 \le e \le 8$ and start/end $\equiv 2 \pmod 3$ across
all $3^{11} = 177{,}147$ classes modulo $3^{12}$ (`evidence/main.py`) gives
total valuation sum $3{,}809{,}872$ ($\max = 29$), total gap sum $967{,}328$,
$\mu = \frac{3809872}{11 \cdot 177147} = 1.95516717754... < 2$,
$g = \frac{967328}{11 \cdot 177147} = 0.49641771574... < 1/2$, and mean block
score $\mu_{\mathrm{sc}} = 11 - \frac{2 \cdot 967328}{177147} = \frac{13961}{177147} > 0$
with block score in $[-11, 11]$.

Under ternary Haar measure on $v \equiv 2 \pmod 3$, consecutive 11-arc blocks
are i.i.d.; on the finite progression $y = c_0 + 6 z$ ($0 \le z < 2^{B - 4}$),
the law of $m$ reverse arcs ($11 \mid m$) differs from i.i.d. Haar by at most
$3^m / 2^{B - 4} = o(1)$ whenever $m/B \to v_0 \in (0, 1/\beta)$. At
$\theta := 4\mu_{\mathrm{sc}} / 22^2$, Hoeffding's lemma gives
$\mathbb{E}[e^{-\theta X_{\mathrm{blk}}}] < 1$ (exact MGF $0.99994972...$),
so Ville's maximal inequality guarantees that with probability $1 - o(1)$,
every partial reverse path outward from $y$ has score $\ge -\sqrt{B}$ and total
valuation $\mu m + o(B)$. Intersecting this $1 - o(1)$ reverse event with Step
2's positive-fraction forward event requires no independence between forward
and reverse directions and produces an outer head $z$ with
$b(z) = B + c m + o(B)$ ($c = \mu - \beta = 0.37020467682...$).

### Step 4: Exact 2-arc bit-length alignment and Wu–Wang non-repetition

For any large odd ternary unit $z$ and integer $h \ge b(z) + 20$, set
$k := \lfloor \log_2(z / 9) \rfloor$ and $s := h - 1 - k \ge 22$. Among
$f \in \{5, 6, 7, 8, 9, 10\}$, the three values with $2^f z \equiv d \pmod 3$
give odd $z_1 = (2^f z - d)/3$ hitting all three residues mod $3$; choosing
the one with $2^{s - f} z_1 \equiv d \pmod 3$ yields odd
$x = (2^{s - f} z_1 - d)/3$ with $2^{h - 1} < x < 2^h$ ($b(x) = h$ exactly)
at score cost $\le 2$.

For $0 < L \le \kappa$, take $\ell = L$ in Step 2 and
$m = 11 \lfloor \frac{3\delta B}{11(1 - L c)} \rfloor$ (valid since
$1 - \kappa c = 0.10802113673... > 0$). Then
$Q := q + m + 2 \ge L b(z) + \delta B + o(B)$, so $h := \lfloor Q / L \rfloor$
gives $L h \le Q < L(h + 1)$, every suffix score is $\ge 0$, and distinct $y$
yield distinct $x$ via $S_d^{m + 2}(x) = y$.

Every odd state along the length-$O(B)$ path from $x$ through $y_{q - 1}$ is
exponentially large in $B$ (in particular $\ge B^8$). Any repeat would enclose
a cycle of shortcut length $s = O(B)$ and $a$ odd terms $\ge B^8$, forcing
$0 < |s \ln 2 - a \ln 3| \le \frac{2 |d| a}{3 B^8} = O(B^{-7})$, contradicting
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
($|s \ln 2 - a \ln 3| \ge \max(a, s)^{-4.6163051}$ for large height). Sending
$\delta \downarrow 0$ proves (a1) (decreasing $A \le 2$ only relaxes the suffix
condition). For (a2) ($\kappa < L < \frac{\kappa + 1/\beta}{1 + c/\beta}$),
taking $\ell = \kappa$, $\delta \downarrow 0$, and
$m/B \downarrow (L - \kappa)/(1 - L c) < 1/\beta$ gives
$h / B \to (1 - \kappa c)/(1 - L c)$ and lower exponent
$\ge (1 - L c)/(1 - \kappa c) = 1 - 3.4271503524...(L - \kappa)$.

## Proof of Clause (b): Natural-density descent and periodic part of `EXC`

1. **(b1) Gapless progression joining:** Maintain a uniform input progression
   $c + 3^u [0, N)$ starting at $c = u = 0, N = 2^h$. Set $x := \log_2 N$,
   $b := \lfloor x/2 \rfloor$, $J := \lfloor N / 2^b \rfloor$, and
   $v := \lfloor \log_3 b \rfloor$. Discarding the incomplete top block (mass
   $\le 2^{-b}$) and writing the index as $j 2^b + i$ ($0 \le j < J$,
   $0 \le i < 2^b$), the exact affine lift
   $T_d^b(c + 3^u(i + j 2^b)) = T_d^b(c + 3^u i) + j 3^{a + u}$ lets
   `L1174` one-stage smoothing at ternary level $v$ on $0 \le i < 2^b$ stitch
   all $J$ translated copies without gaps or overlaps into a single uniform
   progression of stride $3^v$ and length $N' := J 3^{a + u - v}$. Discarding
   words whose prefix odd count deviates at **any prefix** $1 \le r \le b$ by
   $|a_r(i) - r/2| > 2\sqrt{b\ln b}$ (cost $\le 2 b \cdot e^{-8\ln b} = 2 b^{-7}$
   by Hoeffding's inequality and a union bound over $1 \le r \le b$) guarantees
   that every suffix of length $k = b - r - 1$ has
   $a_b - a_{r + 1} \le k/2 + 4\sqrt{b\ln b}$, so the affine offset satisfies
   $|B_b(i)| \le \frac{|d|}{2}\sum_{k = 0}^{b - 1} (\sqrt{3}/2)^k 2^{4\beta\sqrt{b\ln b}} \le 4 |d|\, 2^{4\beta\sqrt{b\ln b}} \ll 3^{a + u}$,
   making boundary spillover $O_d(2^{-\Omega(b)})$ for all $d \in \{1, -1, 5\}$.
   Thus $0.8 x \le \log_2 N' \le 0.97 x$ with one-stage TV error
   $O_D((\ln b)^{-D})$ for every fixed $D$. Stopping at
   $x \le R := \min(h^{1/3}, \frac{1}{2}\log_2 f(h))$ gives cumulative TV error
   $O_D((\ln R)^{-D}) = o(1)$ and telescopes to
   $t = 2\kappa h + O(\sqrt{h\ln h})$,
   $\max_{i \le t}|a_i^{(d)}(n) - i/2| = O(\sqrt{h\ln h})$, and
   $T_d^t(n) \le f(h)$.
2. **(b2) Periodic part of $E_{A, L}^{(d)}$ and `EXC`:** For fixed $Y$, all
   eventually periodic heads $\le Y$ have a finite maximum time to repeat. Pick
   $f(h) \uparrow \infty$ slowly enough that this maximum is $\le h^{1/3}$ and
   discard $n < 2^h / h^2$. By (b1), $1 - o(1)$ of starts land $\le f(h)$ after
   $\kappa h + o(h)$ odd terms, so every eventually periodic start among them
   repeats after $\kappa h + o(h) < L b(n)$ odd terms whenever $L > \kappa$.
3. **(b3) `L13538(a)` symmetric difference:** Choose $Y = f(h) \uparrow \infty$
   slowly enough that $\log_2 f(h) = o(h)$ and the maximum shortcut time to
   reach $1$ among all converging integers $y \le f(h)$ is $o(h)$, and apply
   (b1) to this $f(h)$. For $1 - o(1)$ of starts $n \in [1, 2^h)$, the orbit
   lands at some $y = T^t(n) \le f(h)$ at time $t = 2\kappa h + O(\sqrt{h\ln h})$
   with $a_t(n) = \kappa h + O(\sqrt{h\ln h})$.
   - If $y$ reaches $1$, it enters $1 \leftrightarrow 2$ (odd frequency $1/2$)
     within $o(h)$ additional steps, giving
     $a_{\lfloor L h \rfloor}(n) = \frac{L}{2} h + o(h) < \tau h$ for large $h$.
   - If $y$ never reaches $1$, every subsequent iterate stays $\ge m$, so
     $T(x) \le \frac{3 + 1/m}{2} x$ on odd steps forces
     $a_r(y) \ge (r - \log_2 f(h))/\log_2(3 + 1/m)$ over the remaining
     $r = (L - 2\kappa) h + O(\sqrt{h\ln h})$ steps, giving
     $a_{\lfloor L h \rfloor}(n) \ge \bigl(\kappa + \frac{L - 2\kappa}{\log_2(3 + 1/m)}\bigr) h - o(h) > \tau h$
     for large $h$.
   Hence the two sets differ on $o(2^h)$ integers.

## Proof of Clause (c): Uniform pressure derivative and mirror `-1` wall

1. **(c1) Uniform concentration through $K < 2\kappa$:** Induct on $j$ for
   $K_1 = 1$, $K_{j + 1} = 1 + \lambda K_j$ ($\lambda < \beta/2$) to prove
   $\#\{n \in I : \max_{i \le K_j h}|a_i(n) - i/2| > \eta h\} \le C_j h^{C_j} 2^{(1 - c_j \eta^2) h}$
   uniformly over intervals $I$ of length $2^h$. Base $j = 1$ holds with
   $c_1 = 1$ by `L118` and Hoeffding's inequality. For $j \to j + 1$, cover $I$
   by $\le 2$ aligned blocks $2^h k + [0, 2^h)$ and write
   $T_d^h(2^h k + r) = 3^a k + 3^a 2^{-h} r + B_h(r)$. By subadditivity of
   $\sqrt{\cdot}$ and `L118`,
   $\mathbb{E}|B_h|^{1/2} \le \sqrt{|d|/2} \sum_{m \ge 0} \bigl(\frac{1 + \sqrt{3}}{2\sqrt{2}}\bigr)^m < \infty$
   (since $\frac{1 + \sqrt{3}}{2\sqrt{2}} = 0.9659258262... < 1$). Discarding
   $|B_h(r)| > 2^{\gamma h}$ and $|a_i(r) - i/2| > (\eta/3) h$, each remaining
   row $a$ maps into $\le 4$ intervals of length $2^b$ ($b = \lceil \beta a \rceil$)
   with preimage multiplicity $\le 5 \cdot 2^{h - b + \gamma h}$; choosing
   $\gamma = \lambda c_j \eta^2 / 8$ closes the induction with
   $c_{j + 1} = \min(1/10, \lambda c_j / 16)$.

   Charging typical starts through $K < \min(L, 2\kappa)$ and bounding
   remaining letters as odd gives
   $P_L^{\mathrm{unif}}(t) \le \max(t(L - K/2 + \eta), L t - c_K \eta^2)$,
   yielding upper right derivative $\le L - \frac{1}{2}\min(L, 2\kappa)$. For
   the matching lower bound: if $L \le 2\kappa$, averaging over a full parity
   period gives $P_L^{\mathrm{unif}}(t) \ge L D(2^t)$ (right derivative $L/2$).
   If $L > 2\kappa$, at $s = \lfloor K h \rfloor$ some pair $(a, y)$ has
   $\ge 2^{[(1 - \beta/2) K - O(\eta)] h - o(h)}$ preimages; choosing $J \ge 1$
   with $y + 3^a J \equiv -d \pmod{2^{\lfloor L h \rfloor - s}}$ forces all
   remaining $\lfloor L h \rfloor - s$ letters to be odd on that shifted fiber,
   giving $P_L^{\mathrm{unif}}(t) \ge (L - \kappa) t$ as $K \uparrow 2\kappa$.
2. **(c2) Unconditional upper bound for $P_L^+(t)$:** By
   [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]'s
   power-saving descent, outside an exponentially small fraction of $[0, 2^h)$
   each start lands at a head $v$ of $O(\xi h)$ bits after
   $2\kappa h + O(\xi h)$ steps ($\kappa h + O(\xi h)$ odds), after which the
   remaining $(L - 2\kappa + O(\xi)) h$ steps have odd fraction
   $\le \theta_* + \epsilon$. Small $t > 0$ absorbs the discarded power-saving
   set, giving $(P_L^+)'(0+) \le \kappa + (L - 2\kappa)\theta_*$, and
   $\theta_* < 1 \iff (\mathrm{LF})$ directly by definition.
3. **(c3) Unconditional mirror-atom wall:** If `(LF)` fails, there exist
   $v_j \ge 1$ and $s_j \to \infty$ with $b(v_j) = o(s_j)$ and
   $a_{s_j}(v_j) = s_j - o(s_j)$. Setting $h_j := \lceil s_j / L \rceil$ places
   $v_j \in [1, 2^{h_j})$, so the single atom $n = v_j$ contributes
   $2^{-h_j} 2^{t a_{\lfloor L h_j \rfloor}(v_j)} = 2^{(L t - 1 - o(1)) h_j}$
   to the normalized first-interval mixed mass, proving
   $P_L^+(t) \ge L t - 1$, equivalently (since $D(2^t) + g(2^t) = t$)
   $P_L^+(t) - L D(2^t) \ge L g(2^t) - 1$, unconditionally whenever `(LF)` fails.

## Proof of Clause (d): `EXC` positive lower-density frequency criterion

Assume $\liminf_H M_H(\mathrm{EXC})/H > 0$. Fix small $a > 0$ so that
$\mathrm{EXC} \cap [2^{a H}, 2^H)$ retains harmonic mass $\gg H$, and fix $Y$
so that
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]]'s
first-passage landing removes less than half of that mass, delivering a landing
at some odd $y \le Y$ with remaining core length
$j = (32 - \kappa) b(n) + O_Y(H^{0.6}) \in R_Y \cap [1, 33 H]$ and score
fraction $\ge s_c - O_{a, Y}(H^{-0.4})$.

Put $\lambda := a / 100$ and sum over odd cuts $\lambda H \le i \le 2\lambda H$
(total harmonic weight $\gg H^2$). Outside an exponentially small relative set,
the incoming exponent sum obeys $s \le 8\lambda H + O(1)$, so $v := S^i(n)$
precedes the landing with $2^{(a - 8\lambda) H - O(1)} \le v \le 2^{(1 + 2\lambda\beta) H + O(1)}$.
Letting $p(v)$ be the remaining first-passage clock of $v$, the relations
$q = i + p(v) + j$, $|b(n) - q/32| \le 1$, and
$\log_2 n = \log_2 v + s - \beta i + O(2^{-\Omega(H)})$ confine $s$ to the
union of width-$6$ intervals

$$
E(v, i) := \bigcup_{j \in R_Y \cap [1, 33 H]}
\left\{s \in \mathbb{Z} : \left|s - \left(\beta + \frac{1}{32}\right) i - \left(\frac{p(v) + j}{32} - \log_2 v\right)\right| \le 3\right\}.
$$

Per inverse exponent word of length $i$ and sum $s$, $1/n \le 2 \cdot 3^i 2^{-s} / v$
and $v$ lies in that word's unique Syracuse residue class modulo $3^i$.
Splitting the exact-size measure $\mu_i(r, s)$ into its level-$k$ smoothing
$\tilde\mu_i^{(k)}(r, s) \le 3^{k - i} \Pr(S_i = s)$ plus $|\mu_i - \tilde\mu_i^{(k)}|$
over $s \in E(v, i)$ counts each $s \in \mathbb{Z}$ at most once in the
smoothing error, giving total smoothing error $O(H^2 \eta_k)$ where
$\eta_k := \sum_{r > k} J_{r, r} \to 0$ by `L1174`.

On the smoothed mass, set $W_i := S_i - (\beta + 1/32) i$ for i.i.d.
$\mathrm{Geom}(1/2)$ steps $e$. Its exponential tilt satisfies

$$
\mathbb{E}\bigl[2^{-(W_{i + 1} - W_i)/2}\bigr]
= \frac{2^{(\beta + 1/32)/2}}{2\sqrt{2} - 1}
= 0.9576053541... < 0.958 < 1.
$$

From any visit to a width-$6$ interval, a next step $e \ge 13$ (probability
$2^{-12}$) jumps by $13 - (\beta + 1/32) - 6 = 5.38378749... > 5$ above the
upper edge, after which the supermartingale maximal inequality bounds the
return probability by $2^{-5/2}$. Thus every visit has conditional probability
$\ge 2^{-12}(1 - 2^{-5/2}) = 0.00020098... > 1/8192$ of being the last, so the
sum of window probabilities over $i$ is $< 8192$ for each fixed $(v, j)$.
Summing $2 \cdot 3^k / v$ over $v \le 2^{(1 + 2\lambda\beta) H + O(1)}$ (harmonic
sum $O(H)$) and $j \in R_Y \cap [1, 33 H]$ yields

$$
\Omega(H^2) \le O\bigl(H^2 \eta_k + 3^k H \, |R_Y \cap [1, 33 H]|\bigr).
$$

Fixing $k$ large enough that the $H^2 \eta_k$ term is below half the left side
and setting $H = \lfloor J / 33 \rfloor$ gives
$\liminf_{J \to \infty} |R_Y \cap [1, J]| / J > 0$.
