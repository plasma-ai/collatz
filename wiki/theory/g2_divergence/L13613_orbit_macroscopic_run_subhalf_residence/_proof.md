---
name: theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_proof
desc: |
  Complete proof of L13613: inline shift-invariance horizon extension and
  height-to-one-count bound, diagonalized block scale r_i, profile family
  construction with boundary trims and r_i-grid alignment, verification of
  L13588 (a) hypotheses (1)-(2), and W_max entropy bound via strict decrease
  of g.
tags: []
sources: []
created: 2026-12-07T10:30:00Z
updated: 2026-12-07T10:30:00Z
---

# theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_proof

[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|..]]

***

This page gives the complete proof of
[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]].

## Step 0: Inline preliminaries

**Horizon extension of the height hypothesis.** Let $(B_i, N_i)$ satisfy
$\liminf_{i \to \infty} (\log_2 N_i)/B_i > 0$ (so $B_i = o(N_i)$) and the
height hypothesis at horizon $L_{0,i} = B_i + \lfloor B_i/3 \rfloor$. For any
fixed real $L > 0$ and $\varepsilon > 0$, put $q_i := \lfloor L B_i \rfloor$.
If $L \le 4/3$, then $q_i \le L_{0,i}$ for all $B_i$, so every
$u \in [b_i, b_i + N_i - L_{0,i})$ has
$\max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u| \le \max_{0 \le k \le L_{0,i}} |\log_2 x_{u+k} - \log_2 x_u|$,
while the at most $L_{0,i} - q_i = O(B_i) = o(N_i)$ trailing indices in
$[b_i + N_i - L_{0,i}, b_i + N_i - q_i)$ contribute at most
$(L_{0,i} - q_i)/(N_i - q_i) \to 0$. If $L > 4/3$, then $q_i > L_{0,i}$ for
all sufficiently large $B_i$; put $M_i := \lceil q_i / L_{0,i} \rceil \ge 2$,
which satisfies $M_i \le M_{\max} := \lceil 3 L / 4 \rceil + 1$ for all large
$B_i$ (as $q_i / L_{0,i} \to 3 L / 4$). Cover $[0, q_i]$ by $M_i$ overlapping
segments $[t_m, t_m + L_{0,i}]$ ($0 \le m < M_i$) with $t_m := m L_{0,i}$ for
$0 \le m \le M_i - 2$ and $t_{M_i - 1} := q_i - L_{0,i}$. Because
$(M_i - 2) L_{0,i} < q_i - L_{0,i} \le (M_i - 1) L_{0,i}$, the endpoints
satisfy $0 = t_0 < \dots < t_{M_i - 2} < q_i - L_{0,i} = t_{M_i - 1}$ and
$0 < t_m - t_{m-1} \le L_{0,i}$ for every $1 \le m < M_i$. By the triangle
inequality, for every $u \in [b_i, b_i + N_i - q_i)$,

$$
\max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u|
\le \sum_{m=0}^{M_i - 1} \max_{0 \le j \le L_{0,i}}
|\log_2 x_{u + t_m + j} - \log_2 x_{u + t_m}|.
$$

Every shifted index $u' = u + t_m$ lies in $[b_i, b_i + N_i - L_{0,i})$. By
the union bound, shift invariance, and $M_i \le M_{\max}$,

$$
\mathbb{P}_u\!\left(\max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B_i\right)
\le M_{\max} \frac{N_i - L_{0,i}}{N_i - q_i}
\mathbb{P}_{u'}\!\left(\max_{0 \le j \le L_{0,i}} |\log_2 x_{u'+j} - \log_2 x_{u'}| > \frac{\varepsilon}{M_{\max}} B_i\right)
\to 0
$$

as $i \to \infty$, since $M_{\max}$ is fixed and
$(N_i - L_{0,i})/(N_i - q_i) = 1 + O(B_i / N_i) \to 1$.

**Height-to-one-count bound.** Along any row of pairwise distinct positive
integers $x_b, \dots, x_{b+N-1}$ under $T$, each even step gives
$\log_2 x_{t+1} - \log_2 x_t = -1$ and each odd step gives
$\log_2 x_{t+1} - \log_2 x_t = \alpha - 1 + \log_2(1 + 1/(3 x_t))$ with
$0 \le \log_2(1 + 1/(3 x_t)) \le 1 / (3 x_t \ln 2)$. Summing over any
sub-interval $[s_1, s_2) \subset [0, L_i]$ and using distinctness of the
positive integers $x_{u+t}$ ($\sum_{t=s_1}^{s_2-1} 1/x_{u+t} \le \sum_{m=1}^{s_2 - s_1} 1/m \le 1 + \ln(L_i + 1)$) gives

$$
\bigl|\alpha O_{W(x_u)}([s_1, s_2)) - (s_2 - s_1)\bigr|
\le |\log_2 x_{u+s_2} - \log_2 x_{u+s_1}| + \frac{1 + \ln(L_i + 1)}{3 \ln 2}.
$$

**Parenthetical implication in clause (b).** Suppose the row sequence
satisfies the depth condition at $2/5$: for every fixed $r \ge 1$,
$\liminf_{i \to \infty} \frac{1}{N_i} \#\{t \in [b_i, b_i + N_i) : 2^r \mid (x_t + 1)\} \ge 2/5$.
Let $A_r(u) := \frac{r}{L_i} \#\{0 \le m < \lfloor L_i/r \rfloor : W(x_u)|_{[m r, (m+1) r)} = 1^r\} \in [0, 1]$.
Because $W(x_u)|_{[m r, (m+1) r)} = 1^r$ holds if and only if
$2^r \mid (x_{u + m r} + 1)$, averaging $A_r(u)$ over $u \in U_i := [b_i, b_i + N_i - L_i)$
counts each index $t \in [b_i + L_i, b_i + N_i - L_i)$ exactly
$\lfloor L_i / r \rfloor$ times (missing at most $2 L_i = O(B_i) = o(N_i)$
boundary indices). Hence

$$
\mathbb{E}_{u \in U_i}[A_r(u)]
\ge \frac{r \lfloor L_i / r \rfloor}{L_i}
\left(\frac{2}{5} - o(1)\right) - O\!\left(\frac{B_i}{N_i}\right)
= \frac{2}{5} - o(1).
$$

By reverse Markov on $A_r(u) \in [0, 1]$, for every fixed $\zeta > 0$,
setting $S_\zeta := \{u \in U_i : A_r(u) \ge 2/5 - \zeta\}$,

$$
\frac{2}{5} - o(1)
\le \frac{|S_\zeta|}{|U_i|} \cdot 1 +
\left(1 - \frac{|S_\zeta|}{|U_i|}\right)\left(\frac{2}{5} - \zeta\right)
\implies \frac{|S_\zeta|}{|U_i|} \ge \frac{\zeta - o(1)}{3/5 + \zeta}
\ge \frac{\zeta}{2(1 + \zeta)}
$$

for all large $i$. Intersecting with a $(1 - o(1))$-share macroscopic-run set
leaves a share at least $c_0(\zeta) := \frac{\zeta}{4(1 + \zeta)} > 0$ for
all large $i$, independently of $r$.

## Proof of clauses (a) and (b) together

Pass to a subsequence attaining
$\sigma := \limsup_{i \to \infty} (\log_2 N_i)/B_i > 0$. Fix any small
$\zeta > 0$ (setting $\zeta = 0$ and $c_0(0) := c_0$ for clause (a)) and any
$\varepsilon \in (0, (1 - \beta)/64)$. Put $K' := K + 1$ and choose the
height tolerance $\varepsilon_h := \varepsilon / (10 K') > 0$. Define
$U_i := [b_i, b_i + N_i - L_i)$ and

$$
U_i^{\mathrm{flat}} := \left\{u \in U_i : \max_{0 \le k \le L_i}
|\log_2 x_{u+k} - \log_2 x_u| \le \varepsilon_h B_i\right\}.
$$

By Step 0 (horizon extension at $L = 2/(1 + \beta)$),
$|U_i^{\mathrm{flat}}| / |U_i| = 1 - o(1)$. For clause (a), set
$r_i := \lfloor \sqrt{B_i} \rfloor$. For clause (b), construct $r_i \to \infty$
with $r_i \le \sqrt{B_i} = o(B_i)$ explicitly by diagonalization: by
hypothesis, for each integer $r \ge 1$ there exists $I(r)$ such that for all
$i \ge I(r)$, $B_i \ge r^2$ and at least a share $c_0(\zeta)$ of $u \in U_i$
satisfy both the macroscopic-run condition and $A_r(u) \ge 2/5 - \zeta$.
Enforcing $I(1) < I(2) < \dots$ and setting
$r_i := \max\{r \ge 1 : I(r) \le i\}$ for $i \ge I(1)$ yields $r_i \to \infty$,
$r_i \le \sqrt{B_i} = o(B_i)$, and at least a share $c_0(\zeta)$ of
$u \in U_i$ meeting both conditions at block length $r_i$.

Let $U_i^* \subset U_i^{\mathrm{flat}}$ be the subset of height-flat times
satisfying the macroscopic-run hypothesis (and, in clause (b),
$A_{r_i}(u) \ge 2/5 - \zeta$). For all sufficiently large $i$,
$|U_i^*| \ge \frac{c_0(\zeta)}{2} |U_i| = \Omega_\zeta(N_i)$.

### Step 1: Profile construction and boundary trims

Set $T_1 := \lceil 4 \varepsilon B_i \rceil$,
$T_2 := \lceil 4 \varepsilon B_i \rceil$, $c_{\mathrm{start}} := T_1$, and
$c_{\mathrm{end}} := L_i - T_2$. For each $u \in U_i^*$, let
$R_1, \dots, R_m \subset [0, L_i)$ ($1 \le m \le K$) be the at most $K$
disjoint runs of ones of $W(x_u)$ with $\sum_{j=1}^m |R_j| \ge \beta L_i$.
Put

$$
V_0 := [T_1, L_i - T_2) \setminus \bigcup_{j=1}^m R_j.
$$

Then $V_0$ is a union of at most $K + 1 = K'$ disjoint intervals inside
$[T_1, L_i - T_2)$ of total length
$|V_0| \le L_i - \sum_{j=1}^m |R_j| \le (1 - \beta) L_i$. If
$|V_0| > (1 - \beta - 16 \varepsilon) L_i$, put
$s_{\mathrm{trim}} := |V_0| - \lfloor (1 - \beta - 16 \varepsilon) L_i \rfloor \le \lceil 16 \varepsilon L_i \rceil$
and let $V_{\mathrm{trim}}$ be the rightmost $s_{\mathrm{trim}}$ indices of
$V_0$; otherwise put $s_{\mathrm{trim}} := 0$ and
$V_{\mathrm{trim}} := \emptyset$. Setting $V_1 := V_0 \setminus V_{\mathrm{trim}}$
deletes some rightmost intervals of $V_0$ and trims the right end of at most
one interval, leaving a union of $k_1 \le K'$ disjoint intervals inside
$[c_{\mathrm{start}}, c_{\mathrm{end}})$ of total length at most
$(1 - \beta - 16 \varepsilon) L_i$.

To align every free interval with the global $r_i$-grid
$\{m r_i : m \in \mathbb{Z}\}$, remove from the left end of each interval of
$V_1$ the fewer than $r_i$ positions preceding its first multiple of $r_i$
(collecting them into a set $V_{\mathrm{align}}$ of size at most
$K' r_i = o(B_i)$ and dropping any interval of $V_1$ lying strictly inside one
$r_i$-block). The surviving free set

$$
V := V_1 \setminus V_{\mathrm{align}}
= \bigcup_{\nu=1}^{k'} J_\nu \subset [c_{\mathrm{start}}, c_{\mathrm{end}})
$$

is a union of $k' \le K' = K + 1$ disjoint free intervals of total length
$F = |V| \le (1 - \beta - 16 \varepsilon) L_i$. Each $J_\nu$ starts at an
exact multiple of $r_i$ and therefore partitions into complete global
$r_i$-blocks plus at most one incomplete end sub-block of length $< r_i$,
matching the profile structure of
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (a)]]
verbatim.

Define the profile of $W(x_u)$ in $\mathcal{F}_{B_i}$ by recording:

- $m$, the endpoints of $R_1, \dots, R_m$, and $s_{\mathrm{trim}}$: at most
  $K (L_i + 1)^{2 K + 1} = 2^{o(B_i)}$ choices;
- all binary letters on the non-run fixed positions
  $([0, T_1) \cup [L_i - T_2, L_i) \cup V_{\mathrm{trim}} \cup V_{\mathrm{align}}) \setminus \bigcup_{j=1}^m R_j$:
  because $\beta > 0$ gives $L_i < 2 B_i$, these number at most
  $T_1 + T_2 + \lceil 16 \varepsilon L_i \rceil + K' r_i \le 40 \varepsilon B_i + 3 + K' r_i$,
  yielding at most $2^{(40 \varepsilon + o(1)) B_i}$ choices;
- the one-count of every sub-block of every $J_\nu$: at most
  $(r_i + 1)^{L_i / r_i + K'} = 2^{o(B_i)}$ choices (since $r_i \to \infty$).

Thus $|\mathcal{F}_{B_i}| \le 2^{(40 \varepsilon + o(1)) B_i}$.

### Step 2: Verification of `L13588 (a)` hypotheses (1)–(2)

For every $u \in U_i^*$, height flatness
$\max_{0 \le k \le L_i} |\log_2 x_{u+k} - \log_2 x_u| \le \varepsilon_h B_i$
and Step 0's height-to-one-count bound imply that for every sub-interval
$[s_1, s_2) \subset [0, L_i]$,

$$
\bigl|\alpha O_{W(x_u)}([s_1, s_2)) - (s_2 - s_1)\bigr|
\le 2 \varepsilon_h B_i + \frac{1 + \ln(L_i + 1)}{3 \ln 2}
\le 3 \varepsilon_h B_i
$$

for all sufficiently large $B_i$. Every sub-block of every $J_\nu$ has length
at most $r_i = o(B_i)$ with its one-count fixed by the profile, and every
letter outside $\bigcup_{\nu=1}^{k'} J_\nu$ is fixed verbatim. Therefore
**every** word $w$ belonging to the profile of $W(x_u)$ agrees with $W(x_u)$
on all sub-block one-counts and hence satisfies
$|O_w([s_1, s_2)) - O_{W(x_u)}([s_1, s_2))| \le 2 r_i = o(B_i)$ for every
$[s_1, s_2) \subset [0, L_i]$. Consequently, for all sufficiently large $B_i$,

$$
\bigl|\alpha O_w([s_1, s_2)) - (s_2 - s_1)\bigr| \le 4 \varepsilon_h B_i
$$

holds uniformly across every word $w$ of every profile in $\mathcal{F}_{B_i}$,
preserving the product structure required by `L13588 (a)`. It follows
immediately that for every profile in $\mathcal{F}_{B_i}$ and every word $w$
in that profile:

- *Hypothesis (1):* For every free interval $J = [s, s + h)$ (after splitting
  at any sub-block boundary $c_{\mathrm{mid}}$),
  $R_w(J) \le 4 \varepsilon_h B_i = \frac{4 \varepsilon}{10 K'} B_i < \frac{\varepsilon B_i}{2 K'}$.
- *Hypothesis (2):* Since $c_t \ge c_{\mathrm{start}} \ge 4 \varepsilon B_i$
  and $L_i - d_t \ge L_i - c_{\mathrm{end}} \ge 4 \varepsilon B_i$, for every
  integer $j \in [s_\nu, s_\nu + h_\nu]$ of every free interval $J_\nu$ in
  $I_t$ ($t \in \{1, 2\}$),

  $$
  j - \alpha O_w([0, j)) \le 4 \varepsilon_h B_i < 2 \varepsilon B_i \le c_t - 2 \varepsilon B_i,
  \qquad
  \alpha O_w([j, d_t)) - (d_t - j) \le 4 \varepsilon_h B_i < 2 \varepsilon B_i \le (L_i - d_t) - 2 \varepsilon B_i.
  $$

### Step 3: Bounding $W_{\max}$ and concluding

Fix any profile in $\mathcal{F}_{B_i}$, arising from some $u \in U_i^*$. Let
$U_1 \subset [0, L_i)$ be the union of $\bigcup_{j=1}^m R_j$ together with all
complete $r_i$-sub-blocks of $J_1, \dots, J_{k'}$ whose recorded one-count
equals $r_i$. Every position in $U_1$ is forced to be $1$. Put
$\rho := |U_1| / L_i$:

- In clause (a), $U_1 \supset \bigcup_{j=1}^m R_j$, so $\rho \ge \beta$.
- In clause (b), every aligned all-one block $[m r_i, (m + 1) r_i)$ of
  $W(x_u)$ that avoids $[0, T_1) \cup [L_i - T_2, L_i) \cup V_{\mathrm{trim}}$
  and all at most $2 K$ endpoints of $R_1, \dots, R_m$ lies either completely
  inside $\bigcup_{j=1}^m R_j$ or completely inside a $1^{r_i}$-sub-block of
  some $J_\nu$, hence inside $U_1$. Because $[0, T_1)$ and $[L_i - T_2, L_i)$
  are single intervals and $V_{\mathrm{trim}}$ (as the rightmost
  $s_{\mathrm{trim}}$ indices of the at most $K + 1$ intervals of $V_0$) is a
  union of at most $K + 1$ intervals, the aligned $r_i$-blocks meeting
  $[0, T_1) \cup [L_i - T_2, L_i) \cup V_{\mathrm{trim}}$ or the at most $2 K$
  run endpoints cover at most
  $(T_1 + T_2 + s_{\mathrm{trim}}) + (4 K + 6) r_i \le 40 \varepsilon B_i + 3 + (4 K + 6) r_i$
  positions. Dividing by $L_i \ge B_i$ gives
  $\rho \ge 2/5 - \zeta - 40 \varepsilon - o(1)$.

Let $\mathcal{B}_{\mathrm{var}}$ be the remaining sub-blocks of
$J_1, \dots, J_{k'}$ (outside $U_1$), with total length
$L_{\mathrm{var}} = \sum_{B \in \mathcal{B}_{\mathrm{var}}} |B|$ and total
ones $O_{\mathrm{var}} = \sum_{B \in \mathcal{B}_{\mathrm{var}}} O(B)$. Note
that $\rho = |U_1|/L_i \le O_{W(x_u)}([0, L_i))/L_i \le p_0 + 3 \varepsilon_h$;
put $\tilde{\rho} := \min(\rho, p_0) \in [0, p_0]$, so
$0 \le \rho - \tilde{\rho} \le 3 \varepsilon_h < \varepsilon$. Every position
of $[0, L_i)$ outside $U_1 \cup \bigcup \mathcal{B}_{\mathrm{var}}$ lies in
the at most $40 \varepsilon B_i + 3 + K' r_i$ non-run fixed positions, so for
all sufficiently large $B_i$,

$$
(1 - \rho) L_i - 40 \varepsilon B_i - 3 - K' r_i \le L_{\mathrm{var}} \le (1 - \rho) L_i,
\qquad
\bigl|O_{\mathrm{var}} - (p_0 - \rho) L_i\bigr|
\le (40 \varepsilon + 4 \varepsilon_h) B_i + 3 + K' r_i.
$$

By concavity of $H_2$ and $\binom{n}{k} \le 2^{n H_2(k/n)}$, the word count
$W = \prod_{B \in \mathcal{B}_{\mathrm{var}}} \binom{|B|}{O(B)}$ of the
profile satisfies $\log_2 W \le L_{\mathrm{var}} H_2(O_{\mathrm{var}}/L_{\mathrm{var}})$.
Set $f(x) := -x \log_2 x$ ($f(0) = 0$) and $\eta(\delta) := \max(f(\delta), \delta \log_2(e/\delta))$
for $\delta \in (0, 1/e)$, so $|f(x) - f(y)| \le \eta(|x - y|)$ on $[0, 1]$.
Writing $u = L_{\mathrm{var}}/L_i$ and $v = O_{\mathrm{var}}/L_i$, since
$K' r_i = o(B_i)$ we have $|u - (1 - \tilde{\rho})| \le 41 \varepsilon$,
$|v - (p_0 - \tilde{\rho})| \le 42 \varepsilon$, and
$|(u - v) - (1 - p_0)| \le 42 \varepsilon$ for large $B_i$. Comparing the
three terms of $u H_2(v/u) = f(v) + f(u - v) - f(u)$ against
$g(\tilde{\rho}) = f(p_0 - \tilde{\rho}) + f(1 - p_0) - f(1 - \tilde{\rho})$
yields

$$
\frac{\log_2 W}{L_i} \le g(\tilde{\rho}) + 3 \eta(42 \varepsilon).
$$

Differentiating $g(\rho) = (1 - \rho) H_2\bigl((p_0 - \rho)/(1 - \rho)\bigr)$
gives

$$
g'(\rho) = \log_2\!\left(\frac{p_0 - \rho}{1 - \rho}\right) < 0
\qquad (\forall \rho \in [0, p_0)),
$$

since $0 < p_0 < 1$ implies $0 < p_0 - \rho < 1 - \rho$. Hence $g$ is strictly
decreasing on $[0, p_0]$. Putting $\rho_0 := \beta$ in clause (a) and
$\rho_0 := 2/5$ in clause (b), $\tilde{\rho} \ge \rho_0 - \zeta - 40 \varepsilon - o(1)$
gives $W_{\max} \le 2^{(g(\rho_0) + o_{\varepsilon, \zeta}(1)) L_i}$.

Since $\beta < p_0 < 1$, we have $L_i \ge B_i$ for all large $B_i$, so
pairwise distinct row values $x_u \in [1, 2^{B_i})$ ($u \in U_i^*$) have
distinct length-$L_i$ parity words in $\mathcal{F}_{B_i}$. Applying
`L13588 (a)` with $K' = K + 1$ (Subspace Theorem in dimension at most
$K' + 1 = K + 2$) yields

$$
\frac{c_0(\zeta)}{2} |U_i| \le |U_i^*| \le 8\,|\mathcal{F}_{B_i}|\,\sqrt{W_{\max}}
\le 2^{\left(\frac{g(\rho_0)}{1 + \beta} + 40 \varepsilon + o_{\varepsilon, \zeta}(1) + o(1)\right) B_i}.
$$

Taking $\frac{1}{B_i}\log_2$, sending $i \to \infty$, and then sending
$\varepsilon \to 0$ and $\zeta \to 0$ establishes
$\sigma \le g(\rho_0)/(1 + \beta)$ in both clauses (a) and (b). Since
$g(\beta)/(1 + \beta)$ is strictly decreasing on $[0, p_0)$ (both $g(\beta)$
and $1/(1 + \beta)$ are positive and strictly decreasing), the root $\beta_0$
of $g(\beta)/(1 + \beta) = 1/2$ is unique; certified 133-bit `flint.arb`
evaluation gives $\beta_0 \in (0.32999539, 0.32999540)$,
$2 s^* - 1 \in (0.1537013559, 0.1537013560)$, and
$\frac{5}{7} s^* \in (0.4120361985, 0.4120361986)$. $\blacksquare$
