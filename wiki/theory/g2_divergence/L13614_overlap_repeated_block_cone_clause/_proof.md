---
name: theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_proof
desc: |
  Complete proof of L13614: inline carry-distinctness lemma via L328,
  unconditional elimination of L_0 = 0 for all r >= 3 across all three block
  geometries, sharp all-v and v >= 1 bounds, term-level local carry-restart,
  and piecewise-periodic s-block recurrence.
tags: []
sources: []
created: 2026-12-07T10:35:00Z
updated: 2026-12-07T10:35:00Z
---

# theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_proof

[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|..]]

***

This page gives the complete proof of
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]],
depending solely on
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].

## Lemma 1: Positive integer carries and pairwise distinctness

Fix $0 < w \le 1/10$, integers $d, d', M \ge 100$ with $M \le 5 d' \le w d$
(so $d \ge 5000$, $\beta = w d \le d/10$, $P = d M \le d^2$), an integer
modulus $P' \ge 1$, an integer $Z \ge 1$, and a polynomial
$S(X, Y) = \sum c_j X^{l_j} Y^{u_j}$ with integers $0 < c_j \le 2^\beta$,
nondecreasing $0 \le l_j \le M$, strictly increasing $u_j \ge 0$, and
$Z + S(q^d, 2^{d'}) \in 2^{P'} \mathbb{Z}_{(2)}$. Remove all terms of weight
$\ge P'$ from $S$, and number the remaining columns $1, \dots, R$ in order
($R \le M + 1 \le d + 1$). For column $i \in \{1, \dots, R\}$, let
$A_i := d l_i \le d^2$, $W_i < P'$ be its least weight, $C_i \ge 1$ be its
reduced sum (so column $i$ has value $C_i 2^{W_i} / 3^{A_i}$), and $\Sigma_i$
be $Z$ plus the values of columns $1, \dots, i$. Put $A_0 := 0$,
$\Sigma_0 := Z$, $H_0 := Z / 2^{W_1}$, and
$H_i := 3^{A_i} \Sigma_i / 2^{W_{i+1}}$ for $1 \le i < R$. Then
$H_0, \dots, H_{R-1}$ are **pairwise distinct positive integers**.

*Proof.* Every term in columns $i + 1, \dots, R$ has weight $\ge W_{i+1}$,
and $W_{i+1} < P'$, so $\Sigma_i \in 2^{W_{i+1}} \mathbb{Z}_{(2)}$ and
$H_i = 3^{A_i} \Sigma_i / 2^{W_{i+1}} \in \mathbb{Z}_{\ge 1}$, satisfying
$3^{A_i - A_{i-1}} H_{i-1} + C_i = 2^{W_{i+1} - W_i} H_i$ for $1 \le i < R$.
Letting $\Delta u_i := u_{\min}(i + 1) - u_{\min}(i) \ge 1$, strict increase
of second exponents gives
$C_i \le 2^\beta \sum_{j=0}^{\Delta u_i - 1} 2^{d' j} < 2^{\beta + d' \Delta u_i}$,
while $W_{i+1} - W_i = (A_{i+1} - A_i) + d' \Delta u_i \ge d + d' \Delta u_i$
and $H_i \ge 1$. Hence
$\varepsilon_i := C_i / (2^{W_{i+1} - W_i} H_i) \in (0, 2^{\beta - d}) \subseteq (0, 2^{-9 d / 10})$.
Multiplying $3^{A_i - A_{i-1}} H_{i-1} = 2^{W_{i+1} - W_i} H_i (1 - \varepsilon_i)$
over $a' < i \le b'$ yields, for every $0 \le a' < b' < R$,

$$
\frac{3^{A_{b'} - A_{a'}} H_{a'}}{2^{W_{b'+1} - W_{a'+1}} H_{b'}}
= \prod_{i=a'+1}^{b'} (1 - \varepsilon_i) =: 1 - \varepsilon_{a', b'},
\qquad
0 < \varepsilon_{a', b'} < (d + 1) 2^{-9 d / 10}.
$$

Suppose $H_{a'} = H_{b'}$ for some $0 \le a' < b' < R$, and put
$k_0 := A_{b'} - A_{a'} \ge 0$ and $s_0 := W_{b'+1} - W_{a'+1} \ge 1$. If
$k_0 = 0$ (which occurs only when $a' = 0$, $b' = 1$, and $l_1 = 0$), then
$1 - \varepsilon_{0, 1} = 2^{-s_0} \le 1/2$, so $\varepsilon_{0, 1} \ge 1/2$,
contradicting $(d + 1) 2^{-9 d / 10} < 1/2$ for $d \ge 5000$. For all other
pairs $0 \le a' < b' < R$, we have $k_0 \in [d, d^2]$, so `L328` gives
$\lambda := s_0 - \alpha k_0 > \frac{1}{360 k_0^{13.3}} \ge \frac{1}{360 d^{26.6}}$,
whence
$\varepsilon_{a', b'} = 1 - 2^{-\lambda} \ge \min\bigl(1/2, \lambda/2\bigr) \ge \min\bigl(1/2, \frac{1}{720 d^{26.6}}\bigr)$.
At $d = 5000$, $720(d + 1) d^{26.6} < 2^{349} \ll 2^{4500}$, and
$\frac{d}{d x}\bigl(\frac{9 \ln 2}{10} x - 27.6 \ln x\bigr) > 0.61 > 0$ for
all $x \ge 5000$, contradicting $\varepsilon_{a', b'} < (d + 1) 2^{-9 d / 10}$.
$\square$

## Proof of clause (a)

Put $W := A + s + (r - 1)(k + t)$. Because copy $r - 1$ contains a term of
weight $< P'$ and every term of copy $r - 1$ has weight $\ge W$, we have
$A + s < W < P'$ automatically. Since every term of $S$ has weight
$\ge A + s$, $2^{A + s} \mid Z$ and therefore $A + s \le z$. Moreover, every
term of copies $0, 1, \dots, r - 2$ has first exponent $\le a + (r - 1) f$
and second exponent $\le u + (r - 1) q' - 1$, hence weight
$\le W - d' < W < P'$. Removing all terms of weight $\ge P'$ from $S$ thus
leaves every term of copies $0, \dots, r - 2$ intact, and leaves the shifted
leading term $(a_{\min} + 2 f, u_{\min} + 2 q')$ of copy $2$ intact
(directly by hypothesis when $r = 3$, and because copy $2$ is a full copy
when $r \ge 4$).

Each column has value $< 2^{\beta + 1} Z$ (by the cone condition and geometric
summation on $u_j$) and $S$ has at most $M + 1$ columns, so
$U < (M + 1) 2^{\beta + 1} Z$ (where $U$ is the value of $\mathcal{B}$) and
$Z + S(q^d, 2^{d'}) < (M + 2) 2^{\beta + 1} Z \le 2^{B'} Z$. Clearing
$3^{A + r k}$ (all first exponents $\le a + r f$) gives

$$
P' \le z + B' + \alpha(A + r k). \tag{1}
$$

Put $L_0 := Z(1 - v) + U$. Multiplying
$Z + S(q^d, 2^{d'}) \in 2^{P'} \mathbb{Z}_{(2)}$ by the $2$-adic unit $1 - v$
cancels copies $0, \dots, r - 2$ and leaves only $L_0$ plus terms of copy
$r - 1$ (all of weight $\ge W$). Hence
$L_0 \in 2^{\min(P', W)} \mathbb{Z}_{(2)} = 2^W \mathbb{Z}_{(2)}$, and
clearing $3^{A + k}$ produces an integer $3^{A + k} L_0$ obeying

$$
\log_2 |3^{A + k} L_0| < z + \alpha(A + k) + \max(0, t - \delta k) + B'. \tag{2}
$$

### Unconditional elimination of $L_0 = 0$ (all $r \ge 3$)

Suppose $L_0 = 0$, so $Z + U = Z v$ and $v > 1$. Remove all terms of weight
$\ge P'$ from $S$, leaving columns $1, \dots, R$ and the pairwise distinct
positive integer carries $H_0, \dots, H_{R-1}$ of Lemma 1.

- **Subcase 1 ($\mathcal{B}$ has $1$ column, $a_{\max} = a_{\min}$).**
  Write $U = C 2^s q^A$ with $1 \le C < 2^{\beta + t}$. Then $L_0 = 0$ gives
  $C 2^{A + s} 3^k = Z 3^A (2^{k + t} - 3^k)$. Because
  $\gcd(2^{k + t} - 3^k, 6) = 1$, $J_1 := 2^{k + t} - 3^k \mid C$, forcing
  $0 < 1 - 3^k / 2^{k + t} = J_1 / 2^{k + t} < 2^{\beta - k} \le 2^{-9 k / 10}$.
  By `L328`, $1 - 3^k / 2^{k + t} \ge \min\bigl(1/2, \frac{1}{720 k^{13.3}}\bigr)$,
  contradicting $k \ge d \ge 5000$.

- **Subcase 2 ($\mathcal{B}$ has $\ge 2$ columns and $a_{\max} < a_{\min} + f$).**
  Copies $0, 1, 2$ are pairwise column-disjoint. Copy $0$ ends at column
  $a_{\max}$ ($\Sigma_{\mathrm{end}(a_{\max})} = Z + U = Z v$), immediately
  followed by copy $1$'s first column $a_{\min} + f$ of least weight
  $W_{\mathrm{next}}^{(0)} = A + s + k + t < W < P'$. Copy $1$ ends at column
  $a_{\max} + f$ ($\Sigma_{\mathrm{end}(a_{\max} + f)} = Z v^2$), immediately
  followed by copy $2$'s first column $a_{\min} + 2 f$, which is present among
  columns $1, \dots, R$ with least weight
  $W_{\mathrm{next}}^{(1)} = A + s + 2(k + t) \le W < P'$ (by hypothesis at
  $r = 3$, and because copy $2$ is full at $r \ge 4$). Using $3^k v = 2^{k + t}$
  gives $H_{\mathrm{end}(a_{\max} + f)} = H_{\mathrm{end}(a_{\max})}$,
  contradicting Lemma 1.

- **Subcase 3 ($\mathcal{B}$ has $\ge 2$ columns and $a_{\max} = a_{\min} + f$).**
  Column $a_{\min}$ belongs solely to copy $0$ (value $U_{\min}$), while
  column $a_{\min} + f$ holds the last column of copy $0$ and the first column
  of copy $1$ (and no terms of copy $2$, since $a_{\min} + 2 f > a_{\min} + f$).
  Thus $\Sigma_{\mathrm{end}(a_{\min})} = Z + U_{\min}$ and
  $\Sigma_{\mathrm{end}(a_{\min} + f)} = (Z + U) + v U_{\min} = v \Sigma_{\mathrm{end}(a_{\min})}$.
  Let $a_1 \in (a_{\min}, a_{\min} + f]$ be the second distinct column of
  $\mathcal{B}$ and $u_1 \in (u_{\min}, u_{\min} + q')$ be its least second
  exponent in $\mathcal{B}$. Even if $a_1 = a_{\min} + f$, copy $0$'s
  $u_1 < u_{\min} + q'$ lies strictly below copy $1$'s second exponents in
  column $a_{\min} + f$, and copy $1$'s $u_1 + q' < u_{\min} + 2 q'$ lies
  strictly below copy $2$'s second exponents in column $a_{\min} + 2 f$.
  Hence the column immediately after $a_{\min}$ has least weight
  $W_{\mathrm{next}}^{(0)} = d a_1 + d' u_1 \le A + s + k + t - d'$, and
  the column immediately after $a_{\min} + f$ is $a_1 + f$ with least weight
  $W_{\mathrm{next}}^{(1)} = W_{\mathrm{next}}^{(0)} + k + t \le A + s + 2(k + t) - d' < W < P'$
  (so $a_1 + f$ is present among columns $1, \dots, R$). Again
  $3^k v = 2^{k + t}$ forces
  $H_{\mathrm{end}(a_{\min} + f)} = H_{\mathrm{end}(a_{\min})}$,
  contradicting Lemma 1.

### Deduction of the height inequalities

Hence $L_0 \ne 0$. Since $2^W \mid 3^{A + k} L_0$, (2) yields
$A + s + (r - 1)(k + t) < z + \alpha(A + k) + \max(0, t - \delta k) + B'$.
Subtracting $A + s$ (with $\alpha A - A = \delta A$ and $-s \le 0$):

$$
(r - 1)(k + t) - \alpha k - \max(0, t - \delta k) < z + \delta A + B'. \tag{3}
$$

- **If $v \ge 1$ ($t \ge \delta k$, so $k + t \ge \alpha k$).** Using
  $\alpha - \delta = 1$, the left-hand side of (3) equals
  $(r - 2)(k + t) \ge (r - 2) \alpha k$, giving
  $\alpha k < (z + \delta A + B') / (r - 2)$. Substituting into (1) gives

  $$
  P' < \left(1 + \frac{r}{r - 2}\right)(z + B') +
  \left(\alpha + \frac{r \delta}{r - 2}\right) A.
  $$

  Setting $A = 0$ yields $P' < c_0^+(r)(z + B')$; using $A \le z$ and
  $1 + \delta = \alpha < \alpha_+$ yields $P' < c_1^+(r) z + c_0^+(r) B'$.

- **If $v < 1$ ($t < \delta k$).** Here $\max(0, t - \delta k) = 0$, and the
  left-hand side of (3) is at least $(r - 1 - \alpha) k > (r - 1 - \alpha_+) k$
  (strictly positive for every $r \ge 3$, as $2 - \alpha_+ = 127/306 > 0$).
  Substituting $k < (z + \delta_+ A + B') / (r - 1 - \alpha_+)$ into (1)
  yields

  $$
  P' < \left(1 + \frac{\alpha_+ r}{r - 1 - \alpha_+}\right)(z + B') +
  \alpha_+ \left(1 + \frac{\delta_+ r}{r - 1 - \alpha_+}\right) A,
  $$

  which gives $P' < c_0(r)(z + B')$ for $A = 0$ and
  $P' < c_1(r) z + c_0(r) B'$ for $A \le z$. Because
  $\alpha_+(r - 2) - (r - 1 - \alpha_+) = \delta_+(r - 1) > 0$, we have
  $c_0(r) > c_0^+(r)$ and $c_1(r) > c_1^+(r)$ for every $r \ge 3$, so the
  all-$v$ bounds cover both regimes. Dividing by $P$ with
  $B'/P \le 11/10000$ certifies every table entry via exact rational
  arithmetic.

## Proof of clause (b)

Every term $j < t_0$ has $l_j \le l_{t_0}$ (first exponents are
nondecreasing), so $3^{d l_{t_0}} \Sigma_{\mathrm{before}} \in \mathbb{Z}_{>0}$;
every term $j \ge t_0$ has weight $\ge W_0$ (with $W_0 < P$), so
$\Sigma_{\mathrm{before}} \in 2^{W_0} \mathbb{Z}_{(2)}$. Hence
$\widetilde{Z} = 3^{d l_{t_0}} \Sigma_{\mathrm{before}} / 2^{W_0} \in \mathbb{Z}_{\ge 1}$.
Since
$Z \le \Sigma_{\mathrm{before}} \le Z + S(q^d, 2^{d'}) < (M + 2) 2^{\beta + 1} Z \le 2^{B'} Z$,
taking $\log_2$ of
$\widetilde{Z} = 2^{\delta d l_{t_0} - d' u_{t_0}} \Sigma_{\mathrm{before}}$
gives

$$
z + \delta d l_{t_0} - d' u_{t_0}
\le \log_2 \widetilde{Z}
< z + \delta d l_{t_0} - d' u_{t_0} + B'.
$$

Every term $j > t_1$ has weight $\ge W_{\mathrm{after}}$, so multiplying
$\Sigma_{\mathrm{before}} + \sum_{j=t_0}^{t_1} c_j q^{d l_j} 2^{d' u_j} \in 2^{W_{\mathrm{after}}} \mathbb{Z}_{(2)}$
by $3^{d l_{t_0}} / 2^{W_0}$ yields
$\widetilde{Z} + \widetilde{S}(q^d, 2^{d'}) \in 2^\Delta \mathbb{Z}_{(2)}$.
For every $t_0 \le j \le t_1$, $0 \le l_j - l_{t_0} \le M$, second exponents
$u_j - u_{t_0} \ge 0$ increase strictly, shifted weights satisfy
$(d l_j + d' u_j) - W_0 < W_{\mathrm{after}} - W_0 = \Delta$ (since
$t_1 < K \implies l_{t_1 + 1} \ge l_{t_1}$ and $u_{t_1 + 1} \ge u_{t_1} + 1$,
so $d l_{t_1 + 1} + d' u_{t_1 + 1} \ge d l_{t_1} + d' u_{t_1} + d' > d l_{t_1} + d' u_{t_1}$),
and the cone condition transfers directly:

$$
d'(u_j - u_{t_0}) - \delta d(l_j - l_{t_0})
= (d' u_j - \delta d l_j) + (\delta d l_{t_0} - d' u_{t_0})
\le z + \delta d l_{t_0} - d' u_{t_0}
\le \log_2 \widetilde{Z}.
$$

Applying clause (a) at $A' = s' = 0$ and modulus $\Delta$ yields
$\Delta < c_0(\log_2 \widetilde{Z} + B') < c_0(z + \delta d l_{t_0} - d' u_{t_0}) + 2 c_0 B'$.

## Proof of clause (c)

Put $W^{(0)} := 0$, $W^{(s)} := P$, and let segment $m \in \{1, \dots, s\}$
start at term $t_0^{(m)}$ of weight $W^{(m - 1)}$ (for $m \ge 2$) and cover
$\Delta_m = W^{(m)} - W^{(m - 1)}$. For $m = 1$, clause (a) at modulus
$W^{(1)}$ gives $W^{(1)} < c_1 z + c_0 B'$. For $m \ge 2$, clause (b) gives
$\Delta_m < c_0 z + 2 c_0 B'$ under critical segment boundaries
($\delta d l_{t_0^{(m)}} \le d' u_{t_0^{(m)}}$), and
$\Delta_m < c_0(z + \delta_+ W^{(m - 1)}) + 2 c_0 B'$ in general (since
$\delta d l_{t_0^{(m)}} - d' u_{t_0^{(m)}} \le \delta_+ W^{(m - 1)}$).
Solving the linear recurrence
$W^{(m)} < \lambda W^{(m - 1)} + c_0 z + 2 c_0 B'$ ($\lambda = 1 + c_0 \delta_+$)
from $m = 1$ to $m = s$ gives both closed forms and the certified numerical
floors at $s = 2$. $\blacksquare$
