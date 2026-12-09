---
name: theory/spine_potential/L13630_base2_spectral_transfer_operator/_proof
desc: |
  Proof of L13630: parity splitting of the Base-2 shift-autocorrelation
  into an exact 2-term recurrence, exact block-L^k Minkowski contraction
  into the finite-rank Collatz-Wielandt operator on Z/(2^(d-1))Z x Z/2^d Z,
  asymptotic rate bound, and zero-float integer certification criterion.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13630_base2_spectral_transfer_operator/_proof

[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|..]]

***

## Setup and notation

Let $T(x) = x/2$ for even $x$ and $T(x) = (3x + 1)/2$ for odd $x$. For
every integer $b \ge 1$, the first $b$ parity bits of an integer $x$ depend
only on $x \bmod 2^b$, so the odd-step count
$a_b(x) = \sum_{j=0}^{b-1} (T^j(x) \bmod 2)$ is well-defined on
$\mathbb{Z}/2^b\mathbb{Z}$ and satisfies the one-step identities (for
$b \ge 2$ and $u \in \mathbb{Z}/2^{b-1}\mathbb{Z}$)

$$
T(2u) \equiv u \pmod{2^{b-1}},
\qquad
T(2u + 1) \equiv 3u + 2 \pmod{2^{b-1}},
$$

$$
a_b(2u) = a_{b-1}(u),
\qquad
a_b(2u + 1) = 1 + a_{b-1}(3u + 2).
$$

For $z > 0$, $b \ge 1$, $\Delta \in \mathbb{Z}$, and
$d \in \mathbb{Z}/2^b\mathbb{Z}$, put

$$
\Gamma_{b,\Delta}(d; z)
:= \sum_{y \in \mathbb{Z}/2^b\mathbb{Z}} z^{a_b(y) + a_b(3^\Delta y + d)},
$$

where $3^\Delta$ denotes the invertible residue class of $3^\Delta$ in
$(\mathbb{Z}/2^b\mathbb{Z})^\times$. At $\Delta = 0$,
$\Gamma_{b,0}(d; z) = \sum_{y \bmod 2^b} z^{a_b(y) + a_b(y + d)}$, so
$A_{k,b}(z) = \sum_{d \bmod 2^b} \Gamma_{b,0}(d; z)^k$.

## Proof of clause (a): exact 2-term Base-2 recurrence

Fix $b \ge 2$, $\Delta \in \mathbb{Z}$, $z > 0$, and
$d \in \mathbb{Z}/2^b\mathbb{Z}$, and write $d = 2q + \varepsilon$ with
$q \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ and $\varepsilon \in \{0, 1\}$.
Choose representatives $t_0, t_{-1} \in \{1, 3, \dots, 2^b - 1\}$ with
$t_0 \equiv 3^\Delta \pmod{2^b}$ and $t_{-1} \equiv 3^{\Delta - 1} \pmod{2^b}$,
so that $s_e(\Delta) \equiv (t_0 - 1)/2 \pmod{2^{b-1}}$ and
$s_o(\Delta) \equiv (1 - t_{-1})/2 \pmod{2^{b-1}}$ satisfy
$t_0 \equiv 1 + 2 s_e(\Delta) \pmod{2^b}$ and
$3 t_{-1} \equiv t_0 \pmod{2^b}$.

Partition the summation variable $y \in \mathbb{Z}/2^b\mathbb{Z}$ into
even residues $y = 2u$ and odd residues $y = 2u + 1$ as $u$ ranges over
$\mathbb{Z}/2^{b-1}\mathbb{Z}$.

**Case 1: $d = 2q$ is even ($\varepsilon = 0$).**

- *Even branch $y = 2u$:* we have $t_0(2u) + 2q = 2(t_0 u + q)$, which is
  even, so $a_b(y) = a_{b-1}(u)$ and
  $a_b(t_0 y + 2q) = a_{b-1}(t_0 u + q) = a_{b-1}(3^\Delta u + q)$. Summing
  over $u \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ produces $\Gamma_{b-1,\Delta}(q; z)$.

- *Odd branch $y = 2u + 1$:* since $t_0 = 1 + 2 s_e(\Delta) \pmod{2^b}$,
  $$
  t_0(2u + 1) + 2q \equiv 2\bigl(t_0 u + q + s_e(\Delta)\bigr) + 1 \pmod{2^b},
  $$
  which is odd. Hence $a_b(y) = 1 + a_{b-1}(3u + 2)$ and
  $a_b(t_0 y + 2q) = 1 + a_{b-1}\bigl(3 t_0 u + 3q + 3 s_e(\Delta) + 2\bigr)$.
  Put $v := 3u + 2 \in \mathbb{Z}/2^{b-1}\mathbb{Z}$; as $u$ runs over
  $\mathbb{Z}/2^{b-1}\mathbb{Z}$, $v$ also runs bijectively over
  $\mathbb{Z}/2^{b-1}\mathbb{Z}$. Substituting $3 t_0 u = t_0 v - 2 t_0$
  yields, modulo $2^{b-1}$,
  $$
  3 t_0 u + 3q + 3 s_e(\Delta) + 2
  \equiv t_0 v + 3q + 3 s_e(\Delta) + 2 - 2\bigl(1 + 2 s_e(\Delta)\bigr)
  \equiv 3^\Delta v + 3q - s_e(\Delta).
  $$
  Summing $z^{2 + a_{b-1}(v) + a_{b-1}(3^\Delta v + 3q - s_e(\Delta))}$ over
  $v \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ gives
  $z^2 \Gamma_{b-1,\Delta}(3q - s_e(\Delta); z)$.

Adding the two branches establishes the even-$d$ identity of clause (a).

**Case 2: $d = 2q + 1$ is odd ($\varepsilon = 1$).**

- *Even branch $y = 2u$:* we have $t_0(2u) + 2q + 1 = 2(t_0 u + q) + 1$,
  which is odd, so $a_b(y) = a_{b-1}(u)$ and
  $a_b(t_0 y + 2q + 1) = 1 + a_{b-1}(3 t_0 u + 3q + 2) = 1 + a_{b-1}(3^{\Delta+1} u + 3q + 2)$.
  Summing over $u \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ gives
  $z \Gamma_{b-1,\Delta+1}(3q + 2; z)$.

- *Odd branch $y = 2u + 1$:* since $t_0$ is odd,
  $t_0(2u + 1) + 2q + 1 = 2\bigl(t_0 u + q + (t_0 + 1)/2\bigr)$ is even, so
  $a_b(y) = 1 + a_{b-1}(3u + 2)$ and
  $a_b(t_0 y + 2q + 1) = a_{b-1}\bigl(t_0 u + q + (t_0 + 1)/2\bigr)$.
  Set $v := 3u + 2 \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ (a bijection on
  $\mathbb{Z}/2^{b-1}\mathbb{Z}$). Since $t_0 \equiv 3 t_{-1} \pmod{2^b}$,
  we have $t_0 u \equiv t_{-1}(3u) = t_{-1} v - 2 t_{-1} \pmod{2^{b-1}}$,
  and hence modulo $2^{b-1}$,
  $$
  t_0 u + q + \frac{t_0 + 1}{2}
  \equiv t_{-1} v + q + \frac{t_0 + 1 - 4 t_{-1}}{2}
  \equiv 3^{\Delta - 1} v + q + \frac{1 - t_{-1}}{2}
  \equiv 3^{\Delta - 1} v + q + s_o(\Delta).
  $$
  Summing $z^{1 + a_{b-1}(v) + a_{b-1}(3^{\Delta-1} v + q + s_o(\Delta))}$
  over $v \in \mathbb{Z}/2^{b-1}\mathbb{Z}$ gives
  $z \Gamma_{b-1,\Delta-1}(q + s_o(\Delta); z)$.

Adding the two branches establishes the odd-$d$ identity of clause (a).

## Proof of clause (b): finite-rank Collatz–Wielandt operator

Fix $d \ge 2$ and set $P_d := 2^{d-1}$. By lifting the exponent on
$3^2 - 1 = 8$ (for $d = 2$, $3^2 \equiv 1 \pmod 8$; by induction,
$v_2(3^{2^{d-1}} - 1) = d + 1$ for every $d \ge 2$), the multiplicative
order of $3$ modulo $2^{d+1}$ is exactly $P_d = 2^{d-1}$. Hence
$3^\Delta \bmod 2^{d+1}$ and $3^{\Delta - 1} \bmod 2^{d+1}$, and therefore
both $s_e(\Delta) \bmod 2^d$ and $s_o(\Delta) \bmod 2^d$, depend only on
$r := \Delta \bmod P_d \in \mathbb{Z}/P_d\mathbb{Z}$. Moreover, for every
$b \ge d$, $3^\Delta \bmod 2^b$ is periodic in $\Delta$ with period
$\mathrm{ord}_{2^b}(3)$ (equal to $2$ for $b = 2$ and $2^{b - 2}$ for
$b \ge 3$), so the maximum defining
$\overline{W}_b^{(d)}(r, w)$ is over a finite set and is attained.

### Step 1: exact contraction for $b \ge d + 1$

Fix $b \ge d + 1$, $r \in \mathbb{Z}/P_d\mathbb{Z}$, $\Delta \equiv r \pmod{P_d}$,
and $w \in \mathbb{Z}/2^d\mathbb{Z}$. As $x$ runs over
$C_b(w) := \{x \in \mathbb{Z}/2^b\mathbb{Z} : x \equiv w \pmod{2^d}\}$,
the quotient $q = \lfloor x/2 \rfloor$ runs bijectively over the disjoint
union of the two residue classes in $\mathbb{Z}/2^{b-1}\mathbb{Z}$ modulo
$2^d$ indexed by $c \in \{0, 1\}$,

$$
C_{b-1}\bigl(q_c(w)\bigr)
:= \bigl\{q \in \mathbb{Z}/2^{b-1}\mathbb{Z} : q \equiv q_c(w) \pmod{2^d}\bigr\},
\qquad
q_c(w) := \lfloor w/2 \rfloor + c \cdot 2^{d-1} \in \mathbb{Z}/2^d\mathbb{Z}.
$$

Therefore

$$
\sum_{x \in C_b(w)} \Gamma_{b,\Delta}(x; z)^k
= \sum_{c \in \{0, 1\}} \sum_{q \in C_{b-1}(q_c(w))}
\Gamma_{b,\Delta}\bigl(2q + (w \bmod 2); z\bigr)^k.
$$

For each fixed $c \in \{0, 1\}$, apply clause (a) and Minkowski's triangle
inequality in $\ell^k(C_{b-1}(q_c(w)))$ (valid for every integer $k \ge 1$).

- *If $w$ is even:* the affine map $q \mapsto 3q - s_e(\Delta) \pmod{2^{b-1}}$
  is a bijection on $\mathbb{Z}/2^{b-1}\mathbb{Z}$ (since $3$ is odd) that
  maps $C_{b-1}(q_c(w))$ bijectively onto
  $C_{b-1}\bigl((3 q_c(w) - s_e(r)) \bmod 2^d\bigr)$, because $b - 1 \ge d$
  and $s_e(\Delta) \equiv s_e(r) \pmod{2^d}$. Hence
  $$
  \begin{aligned}
  &\left(\sum_{q \in C_{b-1}(q_c(w))} \Gamma_{b,\Delta}(2q; z)^k\right)^{1/k} \\
  &\quad \le \left(\sum_{q \in C_{b-1}(q_c(w))} \Gamma_{b-1,\Delta}(q; z)^k\right)^{1/k}
    + z^2 \left(\sum_{q' \in C_{b-1}(3 q_c(w) - s_e(r))} \Gamma_{b-1,\Delta}(q'; z)^k\right)^{1/k} \\
  &\quad \le \overline{W}_{b-1}^{(d)}\bigl(r, q_c(w)\bigr)
    + z^2 \overline{W}_{b-1}^{(d)}\bigl(r, 3 q_c(w) - s_e(r)\bigr)
  = \bigl(M_c \overline{W}_{b-1}^{(d)}\bigr)(r, w).
  \end{aligned}
  $$

- *If $w$ is odd:* the affine maps $q \mapsto 3q + 2 \pmod{2^{b-1}}$ and
  $q \mapsto q + s_o(\Delta) \pmod{2^{b-1}}$ map $C_{b-1}(q_c(w))$
  bijectively onto $C_{b-1}\bigl((3 q_c(w) + 2) \bmod 2^d\bigr)$ and
  $C_{b-1}\bigl((q_c(w) + s_o(r)) \bmod 2^d\bigr)$ respectively, and
  $\Delta \pm 1 \equiv r \pm 1 \pmod{P_d}$. Minkowski's inequality gives
  $$
  \begin{aligned}
  &\left(\sum_{q \in C_{b-1}(q_c(w))} \Gamma_{b,\Delta}(2q + 1; z)^k\right)^{1/k} \\
  &\quad \le z \overline{W}_{b-1}^{(d)}\bigl(r + 1, 3 q_c(w) + 2\bigr)
    + z \overline{W}_{b-1}^{(d)}\bigl(r - 1, q_c(w) + s_o(r)\bigr)
  = \bigl(M_c \overline{W}_{b-1}^{(d)}\bigr)(r, w).
  \end{aligned}
  $$

Raising each $c \in \{0, 1\}$ bound to the $k$-th power, summing over
$c \in \{0, 1\}$, taking the $k$-th root, and maximizing over
$\Delta \equiv r \pmod{P_d}$ proves
$\overline{W}_b^{(d)}(r, w) \le \bigl(\mathcal{T}_{d,z,k}^{(2)} \overline{W}_{b-1}^{(d)}\bigr)(r, w)$,
which is clause (b.1).

### Step 2: Collatz–Wielandt asymptotic rate bound

Both $M_0$ and $M_1$ have nonnegative entries, so $\mathcal{T}_{d,z,k}^{(2)}$
is order-preserving ($U \le V \implies \mathcal{T}_{d,z,k}^{(2)}(U) \le \mathcal{T}_{d,z,k}^{(2)}(V)$)
and positively homogeneous of degree $1$
($\mathcal{T}_{d,z,k}^{(2)}(c V) = c\, \mathcal{T}_{d,z,k}^{(2)}(V)$ for
$c \ge 0$). Let $V \in \mathbb{R}_{>0}^{P_d \times 2^d}$ and $\lambda > 0$
satisfy $\mathcal{T}_{d,z,k}^{(2)}(V) \le \lambda V$ entrywise, and set

$$
C_0 := \max_{(r, w) \in \mathbb{Z}/P_d\mathbb{Z} \times \mathbb{Z}/2^d\mathbb{Z}}
\frac{\overline{W}_d^{(d)}(r, w)}{V(r, w)} < \infty.
$$

Then $\overline{W}_d^{(d)} \le C_0 V$. Assuming $\overline{W}_{b-1}^{(d)} \le C_0 \lambda^{b - 1 - d} V$
for some $b \ge d + 1$, clause (b.1) together with monotonicity and
homogeneity yields

$$
\overline{W}_b^{(d)}
\le \mathcal{T}_{d,z,k}^{(2)}\bigl(\overline{W}_{b-1}^{(d)}\bigr)
\le \mathcal{T}_{d,z,k}^{(2)}\bigl(C_0 \lambda^{b - 1 - d} V\bigr)
= C_0 \lambda^{b - 1 - d} \mathcal{T}_{d,z,k}^{(2)}(V)
\le C_0 \lambda^{b - d} V.
$$

Hence for every $b \ge d$,

$$
A_{k,b}(z)
= \sum_{w \in \mathbb{Z}/2^d\mathbb{Z}} \sum_{x \in C_b(w)} \Gamma_{b,0}(x; z)^k
\le \sum_{w \in \mathbb{Z}/2^d\mathbb{Z}} \overline{W}_b^{(d)}(0, w)^k
\le C_0^k \lambda^{k(b - d)} \sum_{w \in \mathbb{Z}/2^d\mathbb{Z}} V(0, w)^k.
$$

Taking $\frac{1}{2 k b} \log_2(\cdot)$ gives

$$
F_{k,b}(z) \le \frac{1}{2}\log_2 \lambda +
\frac{\log_2\!\bigl(C_0^k \lambda^{-k d} \sum_{w \bmod 2^d} V(0, w)^k\bigr)}{2 k b}.
$$

As $b \to \infty$ the second term vanishes, giving
$\limsup_{b \to \infty} F_{k,b}(z) \le \frac{1}{2}\log_2 \lambda$. For any
$\varepsilon > 0$, choosing $b_0 \ge d$ large enough that the second term is
strictly below $\varepsilon$ gives $F_{k,b}(z) < \frac{1}{2}\log_2 \lambda + \varepsilon$
for every $b \ge b_0$. This proves clause (b.2).

## Proof of clause (c): zero-float exact integer certification

Let $z = u/v > 0$ with $u, v \in \mathbb{Z}_{\ge 1}$,
$V \in \mathbb{Z}_{\ge 1}^{P_d \times 2^d}$, and $p_R, q_R \in \mathbb{Z}_{\ge 1}$.
Multiplying $(M_c V)(r, w)$ by $v^2$ yields exact positive integers

$$
A_c(r, w) := v^2 (M_c V)(r, w) = \begin{cases}
v^2 V(r, q_c(w)) + u^2 V\bigl(r, 3 q_c(w) - s_e(r)\bigr), & w \text{ even}, \\
u v \Bigl(V\bigl(r + 1, 3 q_c(w) + 2\bigr) + V\bigl(r - 1, q_c(w) + s_o(r)\bigr)\Bigr), & w \text{ odd}.
\end{cases}
$$

Dividing the assumed exact integer inequality
$q_R^k (A_0(r, w)^k + A_1(r, w)^k) \le (p_R V(r, w))^k$ by $(v^2 q_R)^k > 0$
and taking the positive $k$-th root gives

$$
\bigl(\mathcal{T}_{d,z,k}^{(2)} V\bigr)(r, w)
= \bigl((M_0 V)(r, w)^k + (M_1 V)(r, w)^k\bigr)^{1/k}
\le \frac{p_R}{v^2 q_R} V(r, w)
$$

for every $(r, w) \in \mathbb{Z}/P_d\mathbb{Z} \times \mathbb{Z}/2^d\mathbb{Z}$.
Applying clause (b.2) with $\lambda = p_R / (v^2 q_R)$ completes the proof.
$\square$
