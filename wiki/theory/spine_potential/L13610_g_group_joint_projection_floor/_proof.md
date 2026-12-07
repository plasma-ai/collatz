---
name: theory/spine_potential/L13610_g_group_joint_projection_floor/_proof
desc: |
  Proof of L13610: exact integer support bound on sawtooth sublinear-run
  pieces, diagonal and flat Holder norm floors, convexity and Jensen
  minimization over horizons L > 1, monotonicity in G = 2m, unique root
  enclosure for a_inf*, and fixed-scale dispersion contrast.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/spine_potential/L13610_g_group_joint_projection_floor/_proof

[[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|..]]

***

## Setup

Put $\alpha := \log_2 3$, $p_0 := 1/\alpha = 0.6309297535\dots$,
$q_a := (p_0 - a)/(1 - a)$, and $g(a) := (1 - a) H_2(q_a)$ for
$a \in (0, p_0)$, with $s^* = g(2/5) = 0.5768506779\dots$. For every
$a \in (0, p_0)$, $0 < q_a < p_0 = 1/\alpha$, so $\alpha q_a < 1$
strictly.

Fix $a \in (0, p_0)$, an integer $m \ge 1$ ($G = 2m$), and a real
horizon $L > 1$. As $B \to \infty$, put $q := \lfloor L B \rfloor$ and
choose integer scales $\ell = \ell_B \to \infty$ with $\ell = o(B)$ and
$r = r_B \to \infty$ with $r = o(\ell)$ and
$r \le \ell_{\mathrm{free}} := \ell - \lfloor a\ell \rfloor$. Partition
$[0, q)$ into $\lfloor q/\ell \rfloor$ complete cells of length $\ell$
plus a trailing tail of length $< \ell$ fixed to $0$. Inside each
complete cell, fix the first $\lfloor a\ell \rfloor$ letters to $1$, and
partition the remaining free part of length $\ell_{\mathrm{free}}$ into
$\lfloor \ell_{\mathrm{free}}/r \rfloor$ sub-blocks of length $r$ (each
allowed to be any binary word with $\lfloor q_a r \rfloor$ ones) plus
any incomplete final sub-block of length $r' < r$ (allowed to be any
binary word with $\lfloor q_a r' \rfloor$ ones). Let
$\mathcal{W}_{\mathrm{saw}}(a; B, L) \subset \{0, 1\}^q$ be the
resulting set of words. Every word in $\mathcal{W}_{\mathrm{saw}}(a; B, L)$
has global ones density $p_0 + o(1)$, prefix ones count
$a_x = p_0 x + O(\ell + B/r) = p_0 x + o(B)$ uniformly for
$0 \le x \le q$ (height-flat), and aligned $1^{r_0}$-block fraction at
least $a - o(1)$ for every fixed $r_0 \ge 1$.

For any partition of $[0, q)$ into disjoint pieces $J_1, \dots, J_D$ of
lengths $u_j$ and exterior $E_{\mathrm{ext}} = [0, q) \setminus \bigcup_j J_j$,
write $\mathcal{W}_j := \{w|_{J_j} : w \in \mathcal{W}_{\mathrm{saw}}\}$,
$\mathcal{W}_{\mathrm{ext}} := \{w|_{E_{\mathrm{ext}}} : w \in \mathcal{W}_{\mathrm{saw}}\}$,
and define the exact integer $2m$-copy difference multiplicity on piece
$J_j$ by

$$c_j^{(m)}(x) := \#\left\{(w_1, \dots, w_m, w'_1, \dots, w'_m) \in \mathcal{W}_j^{2m} : \sum_{\nu=1}^m \big(C(w_\nu) - C(w'_\nu)\big) = x\right\} \qquad (x \in \mathbb{Z}),$$

where $C(w) = \sum_{i=0}^{u_j - 1} w_i 2^i 3^{O_w([i+1, u_j))}$ is the
piece numerator. For $k \in [1, \infty)$,
$\|c\|_k := (\sum_{x \in \mathbb{Z}} c(x)^k)^{1/k}$, and
$\|c\|_\infty := \max_{x \in \mathbb{Z}} c(x)$. Given orders
$k_j \in [1, \infty]$ satisfying the $G$-group admissibility budget

$$\sum_{j=1}^D \frac{u_j}{q}\left(1 - \frac{1}{k_j}\right) \le \min\!\left(1,\, 2m\left(1 - \frac{1}{L}\right)\right) + o(1), \tag{1}$$

set
$\mathcal{B}_{2m}(\{J_j, k_j\}) := |\mathcal{W}_{\mathrm{ext}}| \prod_{j=1}^D \|c_j^{(m)}\|_{k_j}^{1/(2m)}$.
Note that any modular reduction (such as grouping $x \in \mathbb{Z}$
into residue classes modulo $2^{u_j}$ or modulo $3^{a_j}$) can only
increase $\|c_j^{(m)}\|_{k_j}$ because $k_j \ge 1$ and
$\sum_i a_i^{k_j} \le (\sum_i a_i)^{k_j}$ for all $a_i \ge 0$.

---

## Proof of (a): universal lower floor

### Step 1: word count and exact integer support size on a piece

Let $J = [s, s + u) \subset [0, q)$ be any piece with $\ell = o(u)$.
Then $J$ decomposes into a (possibly empty) left partial cell $L_J$ of
length $< \ell$, $M_J = \lfloor u/\ell \rfloor + O(1)$ complete cells
$C_1, \dots, C_{M_J}$ of length $\ell$ (each with fixed $1$-prefix of
length $\lfloor a\ell \rfloor$, free part $F_c$ of length
$\ell_{\mathrm{free}}$, and identical total one-count
$o_{\mathrm{cell}} = \lfloor a\ell \rfloor + o_{\mathrm{free}}$), and a
(possibly empty) right partial cell $R_J$ of length $< \ell$ (or part of
the zero-fixed tail of length $< \ell$, which has one choice). Each
complete cell contains $\lfloor \ell_{\mathrm{free}}/r \rfloor$
sub-blocks of length $r$ with
$\binom{r}{\lfloor q_a r \rfloor} = 2^{(H_2(q_a) - \varepsilon_B) r}$
words each (with $\varepsilon_B \to 0$ uniformly, independent of $J$, as
$r \to \infty$ and $r = o(\ell)$), yielding

$$\frac{1}{u} \log_2 |\mathcal{W}_J| \ge g(a) - \delta_B - O\!\left(\frac{\ell}{u}\right) = g(a) - o(1),$$

with $\delta_B \to 0$ independent of $J$. Likewise, the exterior
$E_{\mathrm{ext}}$ of length $u_{\mathrm{ext}} := q - \sum_{j=1}^D u_j$
contains at least $u_{\mathrm{ext}}/\ell - 2(D + 1)$ complete cells, so
$|\mathcal{W}_{\mathrm{ext}}| \ge 2^{(g(a) - \delta_B) u_{\mathrm{ext}} - O(D\ell)} = 2^{(g(a) - o(1)) u_{\mathrm{ext}} - o(B)}$
since $D\ell = o(B)$.

Next bound $|\operatorname{supp}(c_J^{(m)})|$ over $\mathbb{Z}$. Inside
any complete free part $F$ of length $\ell_{\mathrm{free}}$, every
suffix $[i, \ell_{\mathrm{free}})$ cuts at most one sub-block on the
left and contains complete sub-blocks of $\lfloor q_a r \rfloor \le q_a r$
ones each, so
$O_w([i + 1, \ell_{\mathrm{free}})) \le q_a(\ell_{\mathrm{free}} - i) + r$.
Since $\alpha q_a < 1$, for every $0 \le i < \ell_{\mathrm{free}}$,

$$2^i 3^{O_w([i + 1, \ell_{\mathrm{free}}))} \le 2^{i + \alpha q_a(\ell_{\mathrm{free}} - i) + \alpha r} \le 2^{\ell_{\mathrm{free}} + \alpha r}.$$

Summing over $0 \le i < \ell_{\mathrm{free}}$ gives
$0 \le C(w|_F) \le \ell_{\mathrm{free}} 2^{\ell_{\mathrm{free}} + \alpha r}$.
Moreover, in the right partial cell $R_J$, every complete sub-block of
length $r$ and every fixed-$1$ entry has a fixed one-count independent
of $w$, and the right endpoint $s + u$ cuts at most one sub-block of
length $r$; hence

$$O_w(R_J) = O_0(R_J) + \delta(w), \qquad 0 \le \delta(w) \le r,$$

where $O_0(R_J)$ is independent of $w$ and $\delta(w)$ depends only on
$w|_{R_J}$. Expanding $C(w|_J)$ across $L_J$, $C_1, \dots, C_{M_J}$ via
$C(w|_{C_c}) = C(1^{\lfloor a\ell \rfloor}) 3^{o_{\mathrm{free}}} + 2^{\lfloor a\ell \rfloor} C(w|_{F_c})$,
and $R_J$ gives

$$C(w|_J) = \Phi_{\mathrm{bdry}}(w|_{L_J}, w|_{R_J}) + 2^{|L_J| + \lfloor a\ell \rfloor} 3^{O_0(R_J)} \sum_{c=1}^{M_J} 2^{(c - 1)\ell} 3^{(M_J - c) o_{\mathrm{cell}}} \cdot \big(3^{\delta(w)} C(w|_{F_c})\big),$$

where
$\Phi_{\mathrm{bdry}}(w|_{L_J}, w|_{R_J}) := C(w|_{L_J}) 3^{M_J o_{\mathrm{cell}} + O_w(R_J)} + 2^{|L_J| + M_J \ell} C(w|_{R_J}) + 3^{\delta(w)} K_{\mathrm{fix}}(J)$
depends solely on $(w|_{L_J}, w|_{R_J})$ (with
$K_{\mathrm{fix}}(J) := 2^{|L_J|} 3^{O_0(R_J) + o_{\mathrm{free}}} C(1^{\lfloor a\ell \rfloor}) \sum_{c=1}^{M_J} 2^{(c - 1)\ell} 3^{(M_J - c) o_{\mathrm{cell}}}$
independent of $w$). Therefore the difference sum
$\sum_{\nu=1}^m (C(w_\nu|_J) - C(w'_\nu|_J))$ is determined by:

1. the $2m$-tuple of boundary words
   $(w_\nu|_{L_J}, w_\nu|_{R_J}, w'_\nu|_{L_J}, w'_\nu|_{R_J})_{\nu=1}^m$,
   taking at most $(2^{2\ell})^{2m} = 2^{4m\ell}$ values; and
2. for each complete cell $c \in \{1, \dots, M_J\}$, the integer
   $\Delta_c := \sum_{\nu=1}^m (3^{\delta(w_\nu)} C(w_\nu|_{F_c}) - 3^{\delta(w'_\nu)} C(w'_\nu|_{F_c}))$,
   which satisfies
   $|\Delta_c| \le m \cdot 3^r \cdot \ell_{\mathrm{free}} 2^{\ell_{\mathrm{free}} + \alpha r} = m \ell_{\mathrm{free}} 2^{\ell_{\mathrm{free}} + 2\alpha r}$
   and hence takes at most
   $2 m \ell_{\mathrm{free}} 2^{\ell_{\mathrm{free}} + 2\alpha r} + 1$
   integer values.

Since $M_J \le u/\ell$, taking base-2 logarithms yields

$$\frac{1}{u} \log_2 |\operatorname{supp}(c_J^{(m)})| \le \frac{4 m \ell}{u} + \frac{\ell_{\mathrm{free}} + 2\alpha r + \log_2(2 m \ell_{\mathrm{free}} + 1)}{\ell} \le (1 - a) + \eta_B + \frac{4 m \ell}{u}, \tag{2}$$

with $\eta_B \to 0$ independent of $J$ (as $m$ is fixed, $r = o(\ell)$,
and $\ell \to \infty$). In Step 3, weighting the boundary error
$O(\ell / u_j)$ by $m_j = u_j / q$ and summing over $j = 1, \dots, D$
contributes only $O(D \ell / q) = O(D \ell / B) = o(1)$.

### Step 2: pointwise norm lower bound on a piece

Let $k \in [1, \infty]$.

- *Diagonal bound:* Taking $w'_\nu = w_\nu$ for $1 \le \nu \le m$ gives
  $c_J^{(m)}(0) \ge |\mathcal{W}_J|^m$, hence
  $\|c_J^{(m)}\|_k \ge c_J^{(m)}(0) \ge |\mathcal{W}_J|^m$ and
  $\|c_J^{(m)}\|_k^{1/(2m)} \ge |\mathcal{W}_J|^{1/2} = 2^{(g(a)/2 - o(1)) u}$.
- *Flat Holder bound:* Since
  $\sum_{x \in \operatorname{supp}(c_J^{(m)})} c_J^{(m)}(x) = |\mathcal{W}_J|^{2m}$,
  Holder's inequality for $1 \le k < \infty$ (and the mean-versus-max
  bound for $k = \infty$) gives
  $|\mathcal{W}_J|^{2m} \le |\operatorname{supp}(c_J^{(m)})|^{1 - 1/k} \|c_J^{(m)}\|_k$,
  so
  $\|c_J^{(m)}\|_k^{1/(2m)} \ge |\mathcal{W}_J| \cdot |\operatorname{supp}(c_J^{(m)})|^{-(1 - 1/k)/(2m)}$.
  Substituting Step 1 and (2) gives
  $\|c_J^{(m)}\|_k^{1/(2m)} \ge 2^{(g(a) - \frac{1 - a}{2m}(1 - 1/k) - o(1)) u}$.

Putting $f_m(w) := \max(g(a)/2,\, g(a) - \frac{1 - a}{2m} w)$, every
piece $J_j$ satisfies

$$\frac{1}{u_j} \log_2 \|c_j^{(m)}\|_{k_j}^{1/(2m)} \ge f_m\!\left(1 - \frac{1}{k_j}\right) - \gamma_B - O\!\left(\frac{\ell}{u_j}\right), \tag{3}$$

with $\gamma_B \to 0$ independent of $j$.

### Step 3: convexity, Jensen, and minimization over $L > 1$

Treat the exterior $E_{\mathrm{ext}}$ as index $j = 0$ with weight
$m_0 := u_{\mathrm{ext}}/q$ and order $k_0 = 1$ ($1 - 1/k_0 = 0$,
$f_m(0) = g(a)$), and set $m_j := u_j/q$ for $1 \le j \le D$. Then
$\sum_{j=0}^D m_j = 1$ and
$\sum_{j=0}^D m_j (1 - 1/k_j) \le \min(1, 2m(1 - 1/L)) + o(1)$ by (1).
Since $f_m$ is the maximum of two affine functions, it is convex and
non-increasing on $[0, 1]$. Summing (3) with weights $m_j$ and applying
Jensen's inequality yields

$$\frac{1}{q} \log_2 \mathcal{B}_{2m}(\{J_j, k_j\}) \ge \sum_{j=0}^D m_j f_m\!\left(1 - \frac{1}{k_j}\right) - o(1) \ge f_m\!\left(\min\!\left(1,\, 2m\left(1 - \frac{1}{L}\right)\right)\right) - o(1).$$

Multiplying by $q/B = L + O(1/B)$ gives the first inequality in (a):

$$\liminf_{B \to \infty} \frac{1}{B} \log_2 \mathcal{B}_{2m}(\{J_j, k_j\}) \ge L (1 - a) \max\!\left(\frac{1}{2} H_2(q_a),\; H_2(q_a) - \min\!\left(\frac{1}{2m},\, 1 - \frac{1}{L}\right)\right).$$

Put $x := 1 - 1/L \in (0, 1)$, so $L = (1 - x)^{-1}$, and recall
$\mu_m(a) = \min(1/(2m), H_2(q_a)/2) \in (0, 1/2]$:

- On $x \in (0, \mu_m(a)]$, the right-hand side equals
  $(1 - a)\frac{H_2(q_a) - x}{1 - x} = (1 - a)(1 - \frac{1 - H_2(q_a)}{1 - x})$,
  which is non-increasing in $x$ (strictly decreasing whenever
  $H_2(q_a) < 1$).
- On $x \in [\mu_m(a), 1)$, the right-hand side equals
  $(1 - a)\frac{H_2(q_a) - \mu_m(a)}{1 - x}$, which is strictly
  increasing in $x$ since $H_2(q_a) - \mu_m(a) \ge H_2(q_a)/2 > 0$.

Hence the global minimum over $L > 1$ is attained at $x = \mu_m(a)$,
i.e. $L^* = (1 - \mu_m(a))^{-1}$ (uniquely when $H_2(q_a) < 1$), and
equals $\mathrm{Floor}_{2m}(a)$.

---

## Proof of (b) and (c)

### Clause (b)

For fixed $a \in (0, p_0)$, $\mu_m(a) = \min(1/(2m), H_2(q_a)/2)$ is
non-increasing in $m$ and tends to $0$ as $m \to \infty$. Because
$\mu \mapsto 1 - \frac{1 - H_2(q_a)}{1 - \mu}$ is non-increasing on
$[0, 1/2]$ (strictly decreasing whenever $H_2(q_a) < 1$), we have
$\mathrm{Floor}_2(a) \le \mathrm{Floor}_{2m}(a) \le g(a)$ for all
$m \ge 1$. When $H_2(q_a) \in (1/2, 1)$, we have
$\mu_1(a) = H_2(q_a)/2 > 1/4 = \mu_2(a) > 1/6 = \mu_3(a) > \cdots \to 0$,
yielding strict monotonicity
$\mathrm{Floor}_2(a) < \mathrm{Floor}_4(a) < \mathrm{Floor}_6(a) < \cdots \uparrow g(a)$.
(At the unique point $a = 2p_0 - 1 = 0.26185950\dots$ where $q_a = 1/2$
and $H_2(q_a) = 1$, $\mathrm{Floor}_{2m}(a) = 1 - a$ identically for all
$m \ge 1$.)

At $a = 2/5$, $q_{2/5} = (p_0 - 2/5)/(3/5) = 0.38488292\dots$ has
$H_2(q_{2/5}) = 0.96141779\dots \in (1/2, 1)$, so
$\mu_1(2/5) = H_2(q_{2/5})/2$ gives
$\mathrm{Floor}_2(2/5) = s^*/(2 - H_2(q_{2/5}))$ and
$L^* = 2/(2 - H_2(q_{2/5}))$, while $\mu_m(2/5) = 1/(2m)$ for all
$m \ge 2$ gives $\mathrm{Floor}_{2m}(2/5) = (2m s^* - 3/5)/(2m - 1)$ at
$L^* = 2m/(2m - 1)$. Certified 133-bit `flint.arb` evaluation in
[the evidence script](evidence/main.py) verifies all four displayed
enclosures and strict inequalities.

### Clause (c)

Since $\mu_1(a) = H_2(q_a)/2$ for every $a \in [0, p_0]$, we have

$$\mathrm{Floor}_2(a) = \frac{(1 - a) H_2(q_a)}{2 - H_2(q_a)} < \frac{1}{2} \iff (3 - 2a) H_2(q_a) < 2.$$

Put $F(a) := (3 - 2a) H_2(q_a)$.

- On $[0, 2p_0 - 1]$, $q_a$ lies in $[1/2, p_0]$, so
  $H_2(q_a) \ge H_2(p_0)$ and $3 - 2a \ge 5 - 4p_0$, giving
  $F(a) \ge (5 - 4p_0) H_2(p_0) > 2.352 > 2$.
- On $[2p_0 - 1, p_0]$, $q_a = (p_0 - a)/(1 - a)$ decreases strictly
  from $1/2$ to $0$, so both $3 - 2a$ and $H_2(q_a)$ are continuous and
  strictly decreasing, carrying $F(a)$ strictly downward from
  $5 - 4p_0 > 2$ to $0$.

Therefore $F(a) = 2$ has a unique root $a_\infty^*$ on $[0, p_0]$,
lying in $(2p_0 - 1, p_0)$. Evaluating $F(0.4309109161) > 2$ and
$F(0.4309109162) < 2$ in 133-bit `flint.arb` certifies
$a_\infty^* \in (0.4309109161, 0.4309109162)$.

---

## Remark: fixed-scale dispersion versus sawtooth collapse

At fixed small block length $u = 12$ with $4$ fixed `1`s and $m = 3$
free ones ($56$ words), exact enumeration in
[the evidence script](evidence/main.py) shows that placing the $4$ fixed
`1`s in the suffix or interleaving them strictly increases the number of
distinct residue differences modulo $2^{12}$ (`1111FFFFFFFF`: $255$
differences, matching free `FFFFFFFF`; `FFFFFFFF1111`: $741$
differences, $-0.209$ bits at $k = 2$; `FFFF1111FFFF`: $1295$
differences, $-0.344$ bits; `FF11FF11FFFF`: $1353$ differences, $-0.372$
bits) because varying the one-count across free sub-blocks varies the
powers $3^O$ multiplying the interleaved fixed `1`s. Clause (a) shows
that this fixed-scale dispersion cannot survive as $\ell \to \infty$ on
$\mathcal{W}_{\mathrm{saw}}(a)$, where fixed per-cell one-counts
suppress the $3^O$ scrambling completely and enforce the universal floor
$\mathrm{Floor}_{2m}(a)$. $\blacksquare$
