---
name: theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof
desc: |
  Proof of L13712: fixed-dimensional Corvaja-Zannier (2005) separation,
  fractional-order pinned subspace inequality via two-list Cauchy-Schwarz and
  weighted geometric-mean Holder, paired two-path dyadic and ternary transfer
  operators, Wu-Wang (2014) / L13505(b) cycle conversion, return-tile Kac
  frequencies for binary spread-256, depth-8 unrestricted binary and raw CRT
  spectral rows, direct forward ternary caps, and four zero-import structural
  obstructions.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|..]]

***

## Foundations: Multiplicity, Corvaja–Zannier Separation, Fractional Pinning, and Spectral Transfer

For a backward odd-step word $w = (e_1, \dots, e_n)$ (most recent letter first,
cumulative valuations $E_j = e_1 + \dots + e_j$), set
$r(w) = \sum_{j = 1}^n 3^{j - 1} 2^{-E_j} \pmod{3^n}$. All residue functions
$G$ are nonnegative masses summing over word fibers (no injectivity assumed).
For every real $1 \le h < \infty$, define

$$
C_u(f; d) := \sum_x f(x) f(u x + d),
\qquad B_h(f) := \sum_d C_1(f; d)^h,
\qquad U_h(f) := \max_{u \in (\mathbb{Z}/3^n\mathbb{Z})^\times} \sum_d C_u(f; d)^h.
$$

### Lemma 1 (Real-order twisted multiplicity submultiplicativity)

For summable nonnegative laws on two consecutive blocks with product law
$G_{12}$ on their concatenation, $U_h(G_{12}) \le U_h(G_1)\, U_h(G_2)$ for all
real $1 \le h < \infty$, and $U_h = B_h$ whenever $h \in \mathbb{Z}_{\ge 1}$.

*Proof.* Put $Q = 3^{n_1}$. From
$r(w w') = \tilde{r}(w) + Q(c(w) + 2^{-E(w)} r(w')) \pmod{Q Q_2}$, we obtain
$G_{12}(a + Q b) = \sum_{w : r(w) = a} W(w) f_w(b)$, where $f_w$ is an affine
unit image of $G_2$. Fixing a full unit $u$ and splitting $d = d_1 + Q d_2$,
the inner correlation $C_u(G_{12}; d_1 + Q d_2)$ is a sum over low word pairs
$(w, w')$ ($r(w) = a, r(w') = (u a + d_1) \bmod Q$) of $W(w) W(w')$ times an
affine permutation of $C_{u'}(G_2; \cdot)$ with $u' = 2^{E(w') - E(w)} u$. By
Minkowski's inequality in $\ell^h(d_2)$,
$\|C_u(G_{12}; d_1 + Q\cdot)\|_{\ell^h(d_2)} \le U_h(G_2)^{1/h} C_{u \bmod Q}(G_1; d_1)$.
Raising to $h$, summing over $d_1$, and maximizing over $u$ gives the bound.
For integral $h$, expanding $C_u(f; d)^h$ via
$D_f(o) = \sum_y \prod_{i = 1}^h f(y + o_i)$ ($o_1 = 0$) and applying
Cauchy–Schwarz gives $\sum_d (\sum_x f(x) g(x + d))^h \le B_h(f)^{1/2} B_h(g)^{1/2}$,
hence $U_h = B_h$. Monotone truncation extends the bound to infinite alphabets. $\square$

### Lemma 2 (Fixed-dimensional separation via Corvaja–Zannier 2005)

Fix $d \ge 1$ and constants $C, c > 0$. For $d$ free pieces with odd-step
starts $s_1 < \dots < s_d < s_{d + 1} = n$, cumulative end valuations
$0 = F_0 < F_1 < \dots < F_d$, and phases
$\phi_i(w) = ((2^{-F_i} \bmod 3^{n - s_i}) w / 3^{n - s_i}) \bmod 1$, suppose

$$
3^n 2^{F_d} \le X^C,
\qquad \prod_{i = 1}^d Y_i \le M X^{-c},
\qquad 1 \le Y_i \le X^{-c} \min\bigl(3^{s_{i + 1} - s_i},\; 2^{F_i - F_{i - 1}}\bigr)
\quad (1 \le i \le d).
$$

Then for every sufficiently large $X$ (ineffective, depending only on
$d, C, c$), any integer tuple $(w_1, \dots, w_d)$ satisfying $|w_i| \le Y_i$ and
$\|\sum_{i = 1}^d \phi_i(w_i)\|_{\mathbb{R}/\mathbb{Z}} \le 2 / M$ must satisfy
$w_1 = \dots = w_d = 0$.

*Proof.* Set $P = 3^{n - s_1}$, $D = 2^{F_d}$, $R_i = 3^{s_i - s_1}$ ($R_1 = 1$),
and $V_i = 2^{F_d - F_i}$ ($V_d = 1$). Clearing the fractional congruence gives
integers $u, v$ with $|u| \le 2 P / M$ such that
$D u = P v + \sum_{i = 1}^d V_i R_i w_i$. Consider the integer vector
$x = (x_0, \dots, x_d) = (D u, P v, V_1 R_1 w_1, \dots, V_{d - 1} R_{d - 1} w_{d - 1}) \in \mathbb{Z}^{d + 1}$
and the linear form $y = x_0 - x_1 - \dots - x_d = R_d w_d$. Use three
fixed linearly independent systems of $d + 1$ rational linear forms:
$(x_0, x_2, \dots, x_d, y)$ at $\infty$, $(x_1, x_2, \dots, x_d, y)$ at $3$, and
$(x_0, x_1, x_2, \dots, x_d)$ at $2$. Every factor of $D$, $V_i$, and $R_i$
cancels between $\infty$ and $\{2, 3\}$, giving

$$
\prod_{v \in \{\infty, 2, 3\}} \prod_{j = 1}^{d + 1} |L_{j, v}(x)|_v
\le \frac{|u|}{P} \prod_{i = 1}^d |w_i|
\le \frac{2}{M} \prod_{i = 1}^d Y_i \le 2 X^{-c}.
$$

Since $|x_0| \le 2 D P$, $|x_{i + 1}| = V_i R_i |w_i| \le D P$ (as
$V_i |w_i| \le 2^{F_d - F_{i - 1}} \le D$ and $R_i \le P$), and
$|y| = R_d |w_d| \le P$, we have $\|x\|_\infty \le (d + 2) D P \le (d + 2) X^C$.
Setting $\delta = c / (2 C)$, we obtain $2 X^{-c} \le \|x\|_\infty^{-\delta}$
for large $X$. By
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005, p. 741)]]
(which requires no primitivity hypothesis), all nonzero vectors $x$ lie in
finitely many fixed proper rational hyperplanes $\sum_{i = 0}^d \beta_i x_i = 0$
($\beta_i \in \mathbb{Z}$ fixed, not all zero):

- If $\beta_1 \ne 0$, substitute $x_1 = x_0 - \sum_{i = 2}^d x_i - y$: since
  $2^{F_d - F_{d - 1}}$ divides $x_0, x_2, \dots, x_d$, reduction modulo
  $2^{F_d - F_{d - 1}}$ gives $2^{F_d - F_{d - 1}} \mid \beta_1 R_d w_d$, hence
  $2^{F_d - F_{d - 1}} \mid \beta_1 w_d$. Because
  $|\beta_1 w_d| \le |\beta_1| Y_d \le |\beta_1| X^{-c} 2^{F_d - F_{d - 1}}$,
  this forces $w_d = 0$ for large $X$.
- If $\beta_1 = 0$ and some $\beta_{j + 1} \ne 0$ ($1 \le j \le d - 1$), take
  the largest such $j$, divide the hyperplane relation by $V_j$, and reduce
  modulo $2^{F_j - F_{j - 1}}$ (dividing $D / V_j$ and $V_i / V_j$ for $i < j$);
  since $|\beta_{j + 1} w_j| < 2^{F_j - F_{j - 1}}$ for large $X$, this forces
  $w_j = 0$.
- If $\beta_1 = \dots = \beta_d = 0$, then $\beta_0 \ne 0$ forces $u = 0$, so
  $P v + \sum_{i = 1}^d V_i R_i w_i = 0$. Since $3^{s_2 - s_1}$ divides $P$ and
  $R_2, \dots, R_d$ while $R_1 = 1$, reduction modulo $3^{s_2 - s_1}$ forces
  $w_1 = 0$ for large $X$.

Deleting a zero coordinate $w_k = 0$ widens the adjacent gaps, preserves
$\prod_{i \ne k} Y_i \le \prod_{i = 1}^d Y_i \le M X^{-c}$ (since $Y_k \ge 1$),
and lowers $d$ to $d - 1$ (with the $d = 1$ base case using $x = (D u, P v)$
and $y = x_0 - x_1 = w_1$), so induction forces $w_1 = \dots = w_d = 0$.
Swapping the roles of places $2$ and $3$ gives the identical forward dyadic
separation lemma for phases
$-(3^{-j_i} \bmod 2^{n - a_i}) w_i / 2^{n - a_i} \pmod 1$ under
$2^n 3^{j_d} \le X^C$, $\prod_{i = 1}^d Y_i \le M X^{-c}$, and
$1 \le Y_i \le X^{-c}\min(2^{a_{i + 1} - a_i}, 3^{j_i - j_{i - 1}})$. $\square$

### Lemma 3 (Fractional-order pinned subspace inequality for all real $h \ge 1$)

Let small blocks of length $b \le B$ and valuation sum $E$ have cost
$g = \max(b L, E l)$. On a piece of length $\ell$ with total cost
$G_i = \sum g$, the integer carry
$C_i = \sum_{j = s_i + 1}^{t_i} 3^{j - s_i - 1} 2^{E_{t_i} - E_j}$ obeys
$0 < C_i \le n 3^B e^{G_i}$ (even with arbitrarily large individual valuations,
since only the split block pays both powers, costing at most $3^B$). Split a
length-$n$ word into $J^2$ equal pieces of length $\ell = B\lfloor n / (B J^2)\rfloor$
arranged in $J$ groups of $J$; freeze the initial guard piece (piece $1$,
contributing $O(n / J^2)$ frozen bits) and the end guard of each group,
alternate interior pieces between two lists $A$ and $B$, and greedily swap
lists per group to balance free budget costs $(1 - 1/h'_i) G_i$ up to
$O(n / J)$. Here each real order $h_i \ge 1$ in the fixed finite menu is
replaced by a fixed rational approximation $h'_i = m_i / a_i \ge h_i$
satisfying $1/h_i - 1/h'_i \le \delta / (4 \ln 3)$ (so
$\sum_{i \in A \cup B} (\kappa'_i - \kappa_i) G_i \le (\delta / 4) n$, since
the single-piece gaps give $\sum_{i \in A} G_i, \sum_{i \in B} G_i \le n \ln 3$,
where $\kappa_i := (1 - 1 / h_i) / 2$ and $\kappa'_i := (1 - 1 / h'_i) / 2$).
Within each list, sort pieces of order $h'_i$ by $G_i$ into batches of $m_i$
(freezing $< m_i$ leftovers) and let $\nu_A$ (resp. $\nu_B$) choose uniformly
an $a_i$-subset to pin in each batch.

Then every non-frozen piece $i$ is pinned with marginal probability
$\Pr_{S \sim \nu}[i \in S] = 1 / h'_i$, and every selection $S \in \operatorname{supp}(\nu_A)$
leaves free cost in List $A$ at most
$\sum_{\text{all } i} \kappa'_i G_i + O(n / J) \le \sum_{\text{all } i} \kappa_i G_i + (\delta / 4) n + O(n / J)$
(and likewise for List $B$). Suppose the endpoint arc has inverse length $M$
satisfying $\ln M \ge \sum_{\text{all } i} \kappa_i G_i + \delta n$ and every
non-frozen piece meets the single-piece gaps of Lemma 2 with
$Y_i = 2 n 3^B e^{G_i} \ge 1$ ($X = 3^n$, or $2^n$ in the dyadic swap). Then
for each fixed branch/cost record and frozen exterior (charging
$O(n / J^2)$ bits for the initial guard alongside $O(n / J)$ for the group end
guards and $O(1)$ leftovers), the weighted count of words landing in the arc is
bounded by

$$
O(1) \prod_i \|c_i\|_{\ell^{h_i}(\mathbb{Z})}^{1/2}
\le O(1) \prod_i U_{h_i}(G_{\mathrm{piece},\, i})^{1/(2 h_i)},
$$

where $c_i(d)$ is the weighted count of piece pairs $(w_i, w'_i)$ with integer
carry difference $C_i(w_i) - C_i(w'_i) = d$.

*Proof.* Partition $\mathbb{R}/\mathbb{Z}$ into $M$ phase bins of width $1/M$.
Each List-$A$ bin interacts with $O(1)$ List-$B$ bins to hit the target arc of
width $1/M$, so Cauchy–Schwarz across bins bounds the weighted word count by
$O(1) S_A^{1/2} S_B^{1/2}$, where
$S_A = \sum_{d \in \mathcal{R}_A} \prod_{i \in A} c_i(d_i)$ sums over List-$A$
integer difference tuples $d = (d_i)_{i \in A}$ whose phase sum lies in
$[-1/M, 1/M]$. For every selection $S \in \operatorname{supp}(\nu_A)$, any two
tuples $d, d' \in \mathcal{R}_A$ sharing the same pinned coordinates
$(d_i)_{i \in S}$ have difference $d - d'$ supported on $A \setminus S$ with
phase sum in $[-2/M, 2/M]$ and widths $\le 2 Y_i$; by Lemma 2 (for large $J$
absorbing $O(n / J)$ into $(\delta / 4) n$, leaving at least $(\delta / 2) n$
slack), $d = d'$. Thus the projection
$\pi_S : \mathcal{R}_A \to \mathbb{Z}^{|S|}$ is **strictly injective**.
Because $\sum_{S : i \in S} h'_i \nu_A(S) = 1$ for every $i \in A$ and
$\sum_S \nu_A(S) = 1$, Hölder's inequality with exponents $1 / \nu_A(S)$ and
discrete $\ell^p$-norm monotonicity $\|c_i\|_{\ell^{h'_i}(\mathbb{Z})} \le \|c_i\|_{\ell^{h_i}(\mathbb{Z})}$
(since $h'_i \ge h_i \ge 1$) give

$$
S_A = \sum_{d \in \mathcal{R}_A} \prod_S \left(\prod_{i \in S} c_i(d_i)^{h'_i}\right)^{\nu_A(S)}
\le \prod_S \left(\sum_{d \in \mathcal{R}_A} \prod_{i \in S} c_i(d_i)^{h'_i}\right)^{\nu_A(S)}
\le \prod_S \left(\prod_{i \in S} \|c_i\|_{\ell^{h'_i}(\mathbb{Z})}^{h'_i}\right)^{\nu_A(S)}
= \prod_{i \in A} \|c_i\|_{\ell^{h'_i}(\mathbb{Z})}
\le \prod_{i \in A} \|c_i\|_{\ell^{h_i}(\mathbb{Z})}.
$$

Applying the same estimate to $S_B$ yields $O(1)\prod_i \|c_i\|_{\ell^{h_i}(\mathbb{Z})}^{1/2}$.
Finally, since $c_i(d) \ge 0$ and $h_i \ge 1$, grouping integer differences
modulo $3^\ell$ (or $2^\ell$) only increases the $\ell^{h_i}$ norm
($\sum_d c_i(d)^h \le \sum_r (\sum_{d \equiv r} c_i(d))^h$). Because the piece
valuation sum $E_i$ is fixed by the record, reducing $C_i$ modulo $3^\ell$ is a
unit permutation of $r_i(w_i)$, giving
$\|c_i\|_{\ell^{h_i}(\mathbb{Z})} \le B_{h_i}(G_{\mathrm{piece},\, i})^{1/h_i} \le U_{h_i}(G_{\mathrm{piece},\, i})^{1/h_i}$.
(With the initial guard piece frozen as well, every non-frozen piece is
preceded and followed by a full piece of length $\ell$: for good backward
pieces, $G_i \le \ell\ln(3/2) + E_i l$ gives $2$-adic gap slack
$\ge \ell\ln(4/3)$ across the intervening opposite-list piece or guard;
for cap $3$, $G_i \le 3 \ell l$ gives $3$-adic slack $\ge \ell\ln(9/8)$; for
caps $\ge 4$, bad pieces with $G_i \ge (2 - \gamma)\ell L$ are frozen separately.) $\square$

### Lemma 4 (Finite-support real-order spectral transfer)

For finite letter weights $w_e$ ($1 \le e \le E$), depth $d \ge 1$, $Q = 3^d$,
and $P = 2 Q = \operatorname{ord}_{3 Q}(2)$, define for $c \in \{0, 1, 2\}$

$$
(M_c v)(r, w) := \sum_{e, e' = 1}^E w_e w_{e'}\, \mathbf{1}_{3 \mid N}\,
v\bigl(\Delta' \bmod P,\, (N / 3) \bmod Q\bigr),
\qquad \Delta' = r + e' - e,
\quad N = 2^{\Delta'} - 1 + 2^{e'}(w + c Q) \pmod{3 Q}.
$$

If $v(r, w) > 0$ satisfies $\sum_{c = 0}^2 (M_c v)^h \le (\Lambda v)^h$
entrywise ($1 \le h < \infty$), then
$\limsup_{n \to \infty} \frac{\log U_h(G_n)}{2 h n} \le \frac{1}{2} \log \Lambda$.

*Proof.* Stripping first letters $e, e'$ from
$r(w') - 2^\Delta r(w) \equiv x \pmod{3^n}$ multiplies by $2^{e'}$ to give
$3(r(\tilde{w}') - 2^{\Delta'} r(\tilde{w})) \equiv 2^{\Delta'} - 1 + 2^{e'} x \pmod{3^n}$.
Letting $V_n(r, w) = \max_{\Delta \equiv r \bmod P} (\sum_{x \equiv w \bmod Q} H_n(\Delta, x)^h)^{1/h}$,
splitting into the three lifts $x \equiv w + c Q \pmod{3 Q}$ (on each of which
$x \mapsto N/3$ bijects higher shifts onto the suffix fiber), and applying
Minkowski in $\ell^h$ gives $V_n^h \le \sum_{c = 0}^2 (M_c V_{n - 1})^h$. Since
powers of $2$ exhaust $(\mathbb{Z}/3^n\mathbb{Z})^\times$, induction from
$n = d + 1$ proves the claim. $\square$

***

## Proof of Clause (a): Paired two-path forward shortcut transfer

On a cycle with odd minimum $z$ and odd maximum $\le R z$, every shortcut
state (odd or even) is $\ge z$ (halving an even state $< z$ would reach an
odd state $< z$), every odd state is $\le R z$, and every even state is
$\le (3 R z + 1)/2$. Starting from odd $x \in (Y/2, Y]$, $z > Y/(2 R)$ makes
$\prod_{i < t,\, y_i\text{ odd}}(1 + \frac{1}{3 y_i}) = 1 + O_R(t / Y)$ for
$t = O(\log Y)$, so for any fixed $R' > R$ there exists $v \in [1, 3)$ with
dynamics $v \mapsto \operatorname{fold}_3(2 v)$ such that permitted odd-count
levels $j_t$ at shortcut time $t$ obey

$$
v 2^t \le 3^{j_t} \le \tfrac{3}{2} R' v 2^t,
\qquad 3^{j_t} \le R' v 2^t \quad (\text{whenever bit } i_t = 1).
$$

### Zero-import paired two-path dyadic transfer

A shortcut word starting with bit $i \in \{0, 1\}$ satisfies
$r = A_i + 2 \cdot 3^{-i} r_{\mathrm{next}}$ ($A_0 = 0, A_1 = -1/3$).
Tracking two starting levels $(u, v)$ (next levels $k = u + i, k' = v + j$)
and their normalized dyadic difference $x = r_v - 3^{v - u} r_u$ gives the
exact recurrence

$$
x_{\mathrm{next}} = 3^j \, \frac{x + 3^{v - u} A_i - A_j}{2}.
$$

At resolution $Q = 2^D$, split $x \bmod Q$ into lifts $x + c Q \bmod 2 Q$
($c \in \{0, 1\}$), keep legal edge pairs with even numerator, and let $M_c$
sum the next-state vector at $((k, k'), x_{\mathrm{next}} \bmod Q)$. Letting
$V_n(u, v, x)$ be the $\ell^h$ norm ($h \ge 1$) of the length-$n$ pair
correlation over shifts reducing to $x \bmod Q$, Minkowski in $\ell^h$ bounds
each fiber norm by $M_c V_{n - 1}$, and summing the two disjoint lift fibers
yields $V_n \le T(V_{n - 1}) := ((M_0 V_{n - 1})^h + (M_1 V_{n - 1})^h)^{1/h}$
for every real $h \ge 1$.

### Separation, pinning, and certified spread rows

Unrolling a shortcut piece $[a, b)$ of length $\ell = b - a$ with recorded odd
count gives integer carry
$C = \sum_{a \le t < b,\, i_t = 1} 2^{t - a} 3^{j_b - j_{t + 1}} \ll_R \ell 2^\ell$,
contributing $-2^a 3^{-j_b} C \bmod 2^n$ to the starting residue. Because
Lemma 3 freezes the initial guard piece $[0, \ell)$ (costing $O_R(n / J^2)$
bits, absorbed into $\delta n$ for large $J$) as well as every group end guard,
every free piece $[a_i, a_i + \ell)$ in either list has $a_1 \ge \ell$,
$n - a_d \ge 2\ell$, and $a_{i + 1} - a_i \ge 2\ell$; hence both $2$-adic and
$3$-adic modulus gaps obey $2^{a_{i + 1} - a_i} \ge 2^{2\ell}$ and
$3^{j_i - j_{i - 1}} \gg_R 2^{2\ell}$ (including $i = 1$, where
$3^{j_1 - j_0} \ge v 2^{a_1 + \ell} \ge 2^{2\ell}$). Thus
$1 \le Y_i \asymp_R \ell 2^\ell \le (2^n)^{-c}\min(2^{a_{i + 1} - a_i}, 3^{j_i - j_{i - 1}})$
for $c = \min(\delta / (4 l), 1 / (2 J^2))$ and large $n$, so the
$2 \leftrightarrow 3$ swapped version of Lemma 2 and Lemma 3
($\kappa = (1 - 1/h)/2$) apply whenever
$\log(2^n / Y) > \kappa n l + \delta n$. For each fixed piece endpoint record,
the reduced $\ell^h$ norm is the $u = v$ diagonal of the paired transfer. If
positive phase-cell vectors $w(v)$ satisfy
$\sum_{c = 0}^1 (M_c w(\operatorname{fold}_3(2 v)))^h \le U(v) w(v)^h$ across
all refined successor-cut cells, telescoping along the irrational rotation
gives $F_R(Y) \ll Y^s$ for every

$$
s > d_* := \frac{1}{(h + 1) l L} \int_1^3 \log U(v) \, \frac{dv}{v}.
$$

Exact overflow-guarded integer-matrix + integer $B$-th-root lookup
certification (archived in `evidence/main.py --all-heavy`) yields:

- $R' = 78901/1000, D = 15, h = 15/2, H_0 = 76$: $\lfloor 10^8 d_* \rfloor = 78180071 < 78180100$;
- $R' = 8871/1000, D = 17, h = 59/16, H_0 = 72$: $\lfloor 10^8 d_* \rfloor = 58632085 < 58632100$;
- $R' = 67001/1000, D = 14, h = 59/8, H_0 = 72$: $\lfloor 10^8 d_* \rfloor = 77404629 < 77404700$;
- $R' = 8501/1000, D = 16, h = 59/16, H_0 = 68$: $\lfloor 10^8 d_* \rfloor = 58004379 < 58004400$.

By [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]],
$z \le u / (3 l (a - u\theta)) \ll_\varepsilon u^{\mu + \varepsilon}$ (or
$O(u^{31/6})$ under
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]). Every
state on a cycle with $H/2 < K \le H$ is $O_{R, \varepsilon}(H^{\mu + \varepsilon})$
while each cycle supplies $> H/2$ distinct odd states, giving
$N_R(H) \ll_\varepsilon H^{\mu s - 1 + \varepsilon}$ (`2.9999324434851` at
$R = 78.9$ and `1.9997971225371` at $R = 8.87$; choosing
$\varepsilon < 0.0000675565149$ and $\varepsilon < 0.0002028774629$ yields
$o(H^3)$ and $o(H^2)$, and similarly at $R = 67, 8.5$ under `L13505(b)`).

## Proof of Clause (b): Binary spread-256 dual-wall crossing

In backward odd time, $v 3^t \le 2^{E_t} \le R' v 3^t$
($R' = 256000001/10^6$). Setting $z = \operatorname{fold}_2(v 3^t)$, level
indices $0 \le a < \lfloor \log_2(R' z) \rfloor$, baseline advance
$s = \lfloor \log_2(3 z) \rfloor$, next indices $t = a + e - s$,
$u = b + e' - s$ ($e, e' \in \{1, 2\}$), and normalized shift
$X = 2^{-b}(r' - 2^{b - a} r)$ yields from $2^e r = 1 + 3 r_{\mathrm{next}}$
the exact ternary paired recurrence

$$
3 X_{\mathrm{next}} = 2^s X + 2^{-t} - 2^{-u}.
$$

At $Q = 3^9$, splitting $X \bmod Q$ into lifts $X + c Q \bmod 3 Q$ and
applying Minkowski in $\ell^h$ gives the paired ternary transfer. Partitioning
first returns of $z \mapsto \operatorname{fold}_2(3 z)$ to
$I = [6/5, 303/250)$ produces five exact return tiles of lengths
$(53, 147, 147, 147, 94)$. Exact integer certification at $h = 21/8$ (archived
in `evidence/main.py --all-heavy`) certifies return-tile operator bounds
$2^n g / 2^{20}$ with $g = (459470, 99037, 99482, 99031, 234482)$, giving
$\lfloor 10^8 d_* \rfloor = 44649731 < 44649800$ via Kac tile frequencies
$\sum_{\text{tiles}} (\ln(b/a)/l)\ln(2^n g / 2^{20}) / ((1 + 1/h) L)$ and
Lemmas 2–3 on the $q$ translated arcs ($\gcd(q, 3) = 1$), proving (b1).
For (b2), pushing forward $k$ steps is injective on binary words (the incoming
valuation $1$ or $2$ is fixed by the endpoint modulo $3$) and produces an
endpoint $\le 2 R \cdot 3^k$ with $2 k$ backward steps in the strip, exceeding
the required stopping length $\lceil (1 + \delta)\ln Y / ((1 - \kappa) L) \rceil$.

## Proof of Clauses (c), (d), and (e): Unrestricted binary, raw CRT, and forward caps

1. **Clause (c) (unrestricted binary cycles below $H^{1.90}$):** At
   $h = 11/4$ ($\kappa = 7/22$) and tilts $t_1 = 29/25, t_2 = 9/7$
   ($t_2 \ge t_1 2^{s \kappa}$), exact depth-8 integer certification via
   Lemma 4 (`evidence/main.py --all-heavy`) certifies
   $\Lambda_1 = \frac{23717}{10000}(\frac{9987253}{10^7})^{4/11}$ and
   $\Lambda_2 = \frac{26752}{10000}(\frac{9993409}{10^7})^{4/11}$, giving
   charges $(\frac{1}{2}\ln\Lambda_i - p\ln t_i)/((1 - \kappa) L)$ equal to
   `0.460249230021...` and `0.460424423944... < s = 920849/2000000`. Adaptive
   backward stopping on $n L - \kappa G \ge \ln Y + \delta n$ with Lemmas 1–4,
   partial summation against Wu–Wang (2014) (or `L13505(b)`), and period
   balancing on convergent multiples yield $F_q^{\mathrm{bin}}(Y) \ll q Y^s$,
   $\sum_{K \le H} N_{K, Q}^{\mathrm{bin}} \ll_\varepsilon Q^2 H^{s A + \varepsilon} = Q^2 H^{1.89524771751495 + \varepsilon}$
   (and $Q^2 H^{920849/480000}$ under `L13505(b)`), and
   $D_{\mathrm{bin}}(H) \ll_\varepsilon H^{s A / (1 + s A + s) + \varepsilon} = H^{37904954350299/67113444350299 + \varepsilon}$.
2. **Clause (d) (sub-$1/2$ raw canonical CRT and $3^{k/36}$-spread crossing):**
   For (d1), push $x \in [1, 2 \cdot 3^k)$ forward $m \le k$ binary steps
   (injective for fixed $m$; normalized arc width $\le 3 \cdot 2^{-E_f}$). Stop
   at the first forward block boundary with
   $E_f l - \kappa_p G_p - \kappa_f G_f \ge \delta k$, where
   $h_p = 14/5$ ($\kappa_p = 9/28$) and $h_f = 8/3$ ($\kappa_f = 5/16$). Weight
   by $e^{u(\kappa_p G_p + \kappa_f G_f - E_f l)}$ with $r = 2^u = 1470717/10^6$
   ($u = \ln r / l$). Since each correlation is a positive linear combination of
   monomials in the tilt, Hölder on word pairs and shifts (preserved by
   maximizing over unit twists) implies that $\log U_h(G_n)$ is convex in the
   log-tilt. Four certified binary spectral rows via Lemma 4 ($10^4 \Lambda$:
   past low $(14/5, 1, d = 8) \to 20181$; past high $(14/5, 17/15, 6) \to 23145$;
   future low $(8/3, 36/53, 8) \to 14749$; future high $(8/3, 10/13, 6) \to 16227$)
   define $a_i := \frac{1}{2}\log\Lambda_i$ ($i = 1, 2, 3, 4$). Setting
   $\eta := \frac{\log(1/(r \cdot 36/53))}{\log((10/13)/(36/53))} \in (0, 1)$
   and $a_* := (1 - \eta) a_3 + \eta a_4$ (with $17/15 \ge r^{\kappa_p}$ and
   $10/13 \ge r^{\kappa_f - 1}$), the past and future block charges are

   $$
   P := \max\bigl(a_1 + u \kappa_p L,\; a_2 + u \kappa_p l\bigr),
   \qquad
   J := \max\bigl(a_* + u(\kappa_f L - l),\; a_4 - u(1 - \kappa_f) l\bigr).
   $$

   Direct interval evaluation gives $J < 0$ and
   $(P + \max(0, J)) / L = P / L = 0.4984465042714\dots < 0.498447 < 1/2$.
   If the early stop fails, take $m = k$ and order $h = 2$ ($\kappa = 1/4$) on
   both sides: the geometric budget holds automatically since
   $E_f l - (G_p + G_f)/4 \ge \frac{k}{4}\ln(4/3) - O(B)$, while failure of the
   stop gives $E_f l - (G_p + G_f)/3 < \delta k + O(B)$. Weighting by
   $e^{u_0((G_p + G_f)/3 - E_f l)}$ with $r_0 = 2^{u_0} = (17/10)^3$ at the four
   tilts $(1, 17/10, (17/10)^{-3}, (17/10)^{-2})$, four depth-4 Lemma-4
   certificates ($10^8\Lambda = (235018218, 434929641, 106006430, 117216743)$,
   live-verified in `evidence/main.py`) yield
   $(P_{\mathrm{fail}} + J_{\mathrm{fail}})/L = 0.49751693\dots < 0.49752$.
   For (d2), pushing forward $k$ steps to $y \le Y = 2 \cdot 3^k R_k$
   ($R_k = 3^{k/36}$) satisfies $2(1 - \kappa \ln 4 / L) > 1 + 1/36$, so
   Clause (c)'s backward stop finishes within $2 k$ steps with stop weight
   $\gg Y^{-s} R_k^{-\log_2(29/25)} e^{-s\delta n}$, giving exponent
   $s + (s + \log_2(29/25))/36 = 0.479161980704\dots < 0.479162 < 12/25$.
3. **Clause (e) (direct forward shortcut ternary caps):** Run forward shortcut
   steps from odd periodic $x \le Y$ and stop at step $m$ (possibly inside the
   final valuation) when $m l - \kappa G \ge \ln(2 Y) + \delta m$; visits below
   $Y^{9/10}$ or with $m - \theta n > \delta m$ charge to $O(\ln Y) F(Y^{1 - \xi})$
   by fixed-time injectivity. Weighting blocks by
   $e^{-s(E l - \kappa g)} t^{j - p b}$ ($t = r_1 2^s \le 1$, $r_2 \ge r_1 2^{s\kappa}$),
   exact depth-6 Lemma-4 spectral certificates (live-verified in default
   `evidence/main.py`) for cap 3 ($h = 15/4$, $r = 24/49, 29/48$,
   $10^8\Lambda = 135352599, 173523575$), cap 4 ($h = 3$,
   $r = 391/1000, 483/1000$, $10^6\Lambda = 1256319, 1610002$), cap 5 ($h = 2$,
   $r = 73/200, 43/100$, $10^6\Lambda = 1424675, 1727510$), and unrestricted
   alphabet ($h = 2$, $r = 7/20, 4121/10000$, normalized $(1 - r) r^{e - 1}$
   32-term doubling plus tail bound, $10^8\Lambda = 58315259, 57824000$)
   satisfy both pressure inequalities and the bad-piece freezing inequality
   $-s(1 - \kappa) L - \frac{99}{200} L + \max_{t \in \{r_1, \sqrt{2} r_2\}}(\ln Z_E(t) - p \ln t) < 0$
   for caps $4, 5, \infty$ (freezing pieces with $G_i \ge 1.99 \ell L$ restores
   Lemma 2's $3$-adic gap on all remaining pieces).

## Proof of Clause (f): Four zero-import structural obstructions

1. **(f1) Multi-list Young floors:** Applying Young's convolution inequality
   with $p_m = m/(m - 1)$ and $\|c\|_{p_m} \le \|c\|_1^{1 - 2/m} \|c\|_2^{2/m}$
   to $m \ge 2$ equal homogeneous lists of dimension $d$ yields diagonal/Jensen
   minimax $\inf_{R > 1} \max(d R (m - 1)/m, d R - R + 1) = d(m - 1)/(m - d)$,
   which is strictly increasing in $m \ge 2$ (and similarly
   $(l/L)(m - 1)/(m - \ln\varphi / l)$ on raw CRT).
2. **(f2) Failure of scalar fractional strip continuation at $h = 3/2$:** On
   $\mathbb{Z}/3$, direct enumeration of $f = (4, 1, 1)$ and $g = (0, 3, 3)$
   gives self-correlations $(18, 9, 9)$ for both, while their cross-correlation
   is $(6, 15, 15)$ with $6\sqrt{6} + 30\sqrt{15} = 130.886\dots > 130.367\dots = 18\sqrt{18} + 54$.
   Lifting $F(1 + 3 t) = f(t), F(2 + 3 t) = g(t), F(3 t) = 0$ on
   $\mathbb{Z}/9$ therefore violates $B_{3/2}(F) \le (2^{3/2} + 2) B_{3/2}(f)$.
3. **(f3) Depth-independent binary two-tilt floor:** Mixing the low-branch
   Jensen bound at Bernoulli type $a = 539/1000$ and high-branch diagonal
   bound at $b = (p - v a)/(1 - v)$ ($v = s_0 / (1 - (p - a) s_0 l / L)$)
   makes $s_0 L - v L + (1 - v)(b - p) s_0 l = 0$ identically and yields
   strictly positive excess
   $(v H(a) + (1 - v) H(b) / 2) / L - s_0 = 1.31406457456795\dots \times 10^{-8} > 0$
   at $s_0 = 901191/2000000 = 0.4505955$ at every depth.
4. **(f4) Cap-3 homogeneous floor:** Optimizing $\sum_{e = 1}^3 r^{e - 1}$ at
   mean valuation $\theta = p + 1$ solves $(2 - p) r^2 + (1 - p) r - p = 0$,
   giving $d_3 = (\ln(1 + r + r^2) - p \ln r)/L$ and
   $d_3 / (2 - d_3) = 0.783005081433\dots > 4/\mu = 0.781814204160733\dots$.
