---
name: theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_proof
desc: |
  Complete proof of L13738: algebraic determinant and last-column inversion of
  the 4-run binary staircase Hankel matrix (odd h = 2m + 1 and even h = 2m)
  refuting (HS) with Theta(h^2) growth, and variable-depth wall/wallb x
  L13725(c) decoupling across gamma in (0, log_2 3 - 1) with exact 20-anchor
  (floor log_2 x_0 = 1001) integer Collatz replay.
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_proof

[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_index|..]]

***

## Proof of (a1): Odd staircase $w_m = 1^{m-3}\, 0\, 1^m\, 0^{m+1}\, 1^{m+1}$ ($h = 2 m + 1$, $m \ge 3$)

Write $w_m = \varepsilon_0 \dots \varepsilon_{4m - 1}$ of length
$2 h - 2 = 4 m$: $\varepsilon_k = 1$ on $[0, m - 4]$, $\varepsilon_{m-3} = 0$,
$\varepsilon_k = 1$ on $[m - 2, 2 m - 3]$, $\varepsilon_k = 0$ on
$[2 m - 2, 3 m - 2]$, and $\varepsilon_k = 1$ on $[3 m - 1, 4 m - 1]$.
Counting zeros at indices $\ge k$ gives the exact profile $Y_k = Z_{4m} - Z_k$
for $0 \le k \le 4 m$:

$$
Y_k = \begin{cases}
m + 2, & 0 \le k \le m - 3, \\
m + 1, & m - 2 \le k \le 2 m - 2, \\
3 m - 1 - k, & 2 m - 1 \le k \le 3 m - 1, \\
0, & 3 m - 1 \le k \le 4 m.
\end{cases}
$$

Recall $A_{i, j} = 2^{Y_{i + j}}$ for $0 \le i, j \le 2 m$. Note that
$2^{Y_k} - 2 \cdot 2^{Y_{k+1}} = 0$ whenever $\varepsilon_k = 0$ (as
$Y_k = Y_{k+1} + 1$) and equals $-2^{Y_k}$ whenever $\varepsilon_k = 1$ (as
$Y_k = Y_{k+1}$).

**1. Unit-determinant reduction to a 4-jump matrix $C$.**
Perform two sequences of unit upper-triangular row operations (each preserving
the determinant identically):
first set $B_i := R_i - 2 R_{i+1}$ for $0 \le i \le 2 m - 1$ (leaving
$B_{2m} := R_{2m}$), and then set $C_i := B_i - B_{i+1}$ for
$0 \le i \le 2 m - 2$ (leaving $C_{2m-1} := B_{2m-1}$ and $C_{2m} := R_{2m}$).
For $0 \le i \le 2 m - 1$, $B_{i, j} = f(i + j)$ where $f(k)$ is piecewise
constant: $-2^{m+2}$ on $[0, m - 4]$, $0$ at $m - 3$, $-2^{m+1}$ on
$[m - 2, 2 m - 3]$, $0$ on $[2 m - 2, 3 m - 2]$, and $-1$ on
$[3 m - 1, 4 m - 1]$. Therefore, for $0 \le i \le 2 m - 2$,
$C_{i, j} = \Delta(i + j) := f(i + j) - f(i + j + 1)$ vanishes identically
except at the four jump indices

$$
\Delta(m - 4) = -2^{m+2}, \qquad
\Delta(m - 3) = +2^{m+1}, \qquad
\Delta(2 m - 3) = -2^{m+1}, \qquad
\Delta(3 m - 2) = +1.
$$

Reading off all $2 m + 1$ rows of $C$ (column index $0 \le j \le 2 m$):

- Rows $0 \le i \le m - 4$: $-2^{m+2}$ at $j = m - 4 - i$, $+2^{m+1}$ at
  $j = m - 3 - i$, and $-2^{m+1}$ at $j = 2 m - 3 - i = (m + 1) + (m - 4 - i)$
  (all other entries $0$, since $3 m - 2 - i > 2 m$).
- Row $m - 3$: $+2^{m+1}$ at $j = 0$ and $-2^{m+1}$ at $j = m$.
- Rows $m - 2 \le i \le 2 m - 3$ ($m$ rows): putting $j = 2 m - 3 - i \in \{0, \dots, m - 1\}$,
  row $i$ is $-2^{m+1} \mathbf{e}_j^{\mathsf{T}} + \mathbf{e}_{m + 1 + j}^{\mathsf{T}}$.
- Row $2 m - 2$: $+\mathbf{e}_m^{\mathsf{T}}$.
- Row $2 m - 1$ ($= B_{2m-1}$): $0$ on $0 \le j \le m - 1$ and $-1$ on
  $m \le j \le 2 m$.
- Row $2 m$ ($= R_{2m}$): $2^{m - 1 - j}$ on $0 \le j \le m - 1$ and $1$ on
  $m \le j \le 2 m$.

**2. Exact determinant $\det(A) = (-1)^{m+1} 2^{m^2 - 1}$.**
Apply the $m$ determinant-$1$ column operations
$\mathrm{Col}_j \leftarrow \mathrm{Col}_j + 2^{m+1} \mathrm{Col}_{m + 1 + j}$
($0 \le j \le m - 1$) to $C$, yielding $C'$ with $\det(C') = \det(C) = \det(A)$.
In $C'$:

- Rows $m - 2, m - 1, \dots, 2 m - 2$ ($m + 1$ rows) have all entries $0$ on
  columns $0 \le j \le m - 1$ and equal
  $\mathbf{e}_{2m}^{\mathsf{T}}, \mathbf{e}_{2m-1}^{\mathsf{T}}, \dots, \mathbf{e}_m^{\mathsf{T}}$
  in reversed order on columns $m \le j \le 2 m$.
- On columns $0 \le j \le m - 1$, the remaining $m$ rows ordered as
  $(m - 3, m - 4, \dots, 0, 2 m - 1, 2 m)$ form a block lower-triangular
  $m \times m$ matrix $D$:
  - row $m - 3$ is $2^{m+1} \mathbf{e}_0^{\mathsf{T}}$;
  - row $m - 3 - t$ ($1 \le t \le m - 3$) has $-2^{m+1}(2^{m+1} + 2) = -2^{m+1} M$
    at column $t - 1$ and $+2^{m+1}$ at column $t$ (all other entries $0$);
  - row $2 m - 1$ has $-2^{m+1}$ in every column $0 \le j \le m - 1$;
  - row $2 m$ has $2^{m - 1 - j} + 2^{m+1}$ in column $0 \le j \le m - 1$.

Thus the top-left $(m - 2) \times (m - 2)$ block of $D$ is lower triangular
with every diagonal entry equal to $2^{m+1}$ (determinant $2^{(m+1)(m-2)}$),
and the bottom-right $2 \times 2$ block on columns $(m - 2, m - 1)$ is

$$
\begin{pmatrix} -2^{m+1} & -2^{m+1} \\ 2 + 2^{m+1} & 1 + 2^{m+1} \end{pmatrix},
$$

whose determinant is $(-2^{m+1})(1 - 2) = +2^{m+1}$. Hence
$\det(D) = 2^{(m+1)(m-2)} \cdot 2^{m+1} = 2^{(m+1)(m-1)} = 2^{m^2 - 1}$.

Track the exact row-permutation sign transforming $C'$ into the block-triangular
form with $D$ on top and $I_{m+1}$ on bottom:
(i) moving rows $2 m - 1, 2 m$ up past the $m + 1$ rows $m - 2, \dots, 2 m - 2$
uses $2(m + 1)$ adjacent swaps (even, sign $+1$);
(ii) reversing the $m - 2$ rows $0, \dots, m - 3$ multiplies by
$(-1)^{\binom{m-2}{2}}$;
(iii) reversing the $m + 1$ unit rows $\mathbf{e}_{2m}^{\mathsf{T}}, \dots, \mathbf{e}_m^{\mathsf{T}}$
to $I_{m+1}$ multiplies by $(-1)^{\binom{m+1}{2}}$.
Since
$\binom{m - 2}{2} + \binom{m + 1}{2} = \frac{(m - 2)(m - 3) + (m + 1) m}{2} = m^2 - 2 m + 3 \equiv m + 1 \pmod 2$,
we obtain $\det(A) = (-1)^{m+1} 2^{m^2 - 1} \ne 0$.

**3. Exact closed-form last column $x = A^{-1} \mathbf{e}_{2m}$.**
Applying the same row operations $A \mapsto B \mapsto C$ to the right-hand
side $\mathbf{e}_{2m}$ yields $B$-rhs $(0, \dots, 0, -2, 1)^{\mathsf{T}}$
(since $0 - 2 \cdot 1 = -2$ at row $2 m - 1$) and $C$-rhs
$(0, \dots, 0, +2, -2, 1)^{\mathsf{T}}$ (nonzero only at rows
$2 m - 2, 2 m - 1, 2 m$). Solving $C x = (0, \dots, 0, 2, -2, 1)^{\mathsf{T}}$
row by row:

- Row $2 m - 2$: $x_m = 2$.
- Rows $m - 2 \le i \le 2 m - 3$: $-2^{m+1} x_j + x_{m+1+j} = 0$, giving
  $x_{m+1+j} = 2^{m+1} x_j$ for all $0 \le j \le m - 1$.
- Row $m - 3$: $2^{m+1}(x_0 - x_m) = 0 \implies x_0 = x_m = 2$.
- Rows $i = m - 3 - t$ ($1 \le t \le m - 3$): substituting
  $x_{m+1+(t-1)} = 2^{m+1} x_{t-1}$ gives
  $-2^{m+1} M x_{t-1} + 2^{m+1} x_t = 0 \implies x_t = M x_{t-1}$, whence
  $x_j = 2 M^j$ for all $0 \le j \le m - 3$ (with $M = 2^{m+1} + 2$).
- Row $2 m - 1$: $-x_m - \sum_{j=0}^{m-1} x_{m+1+j} = -2 \implies -2 - 2^{m+1} \sum_{j=0}^{m-1} x_j = -2$,
  so $\sum_{j=0}^{m-1} x_j = 0$. Writing $G := \sum_{j=0}^{m-3} M^j = (M^{m-2} - 1)/(M - 1) \in \mathbb{Z}_{\ge 1}$,
  this gives $x_{m-2} + x_{m-1} = -2 G$.
- Row $2 m$: $\sum_{j=0}^{m-1} 2^{m - 1 - j} x_j + x_m + 2^{m+1} \sum_{j=0}^{m-1} x_j = 1$,
  so $\sum_{j=0}^{m-1} 2^{m - 1 - j} x_j = -1$. Expanding gives
  $2 x_{m-2} + x_{m-1} = -1 - \sum_{j=0}^{m-3} 2^{m - j} M^j = -1 - 2^m \sum_{j=0}^{m-3} (2^m + 1)^j = -1 - ((2^m + 1)^{m-2} - 1) = -(2^m + 1)^{m-2}$.
  Subtracting this from $2(x_{m-2} + x_{m-1}) = -4 G$ yields
  $x_{m-1} = (2^m + 1)^{m-2} - 4 G \in \mathbb{Z}$ and
  $x_{m-2} = -x_{m-1} - 2 G \in \mathbb{Z}$.

**4. Exact lower bound $S_{2m+1} > 3 \cdot 2^{m^2 - m}$ and $\Theta(h^2)$ asymptotic.**
Since $M = 2(2^m + 1)$ and $M - 1 = 2^{m+1} + 1 > 2^{m+1}$, for every integer
$m \ge 3$ we have

$$
G = \frac{M^{m-2} - 1}{M - 1}
< \frac{2^{m-2}(2^m + 1)^{m-2}}{2^{m+1}}
= \frac{1}{8}(2^m + 1)^{m-2}.
$$

Consequently, for every $m \ge 3$:
$x_{m-1} = (2^m + 1)^{m-2} - 4 G > \frac{1}{2}(2^m + 1)^{m-2} > \frac{1}{2} \cdot 2^{m(m-2)} > 0$,
$-x_{m-2} = (2^m + 1)^{m-2} - 2 G > \frac{3}{4}(2^m + 1)^{m-2} > \frac{3}{4} \cdot 2^{m(m-2)} > 0$, and
$x_{m-3} = 2 M^{m-3} = 2^{m-2}(2^m + 1)^{m-3} > \frac{1}{4} \cdot 2^{m(m-2)} > 0$.
Summing just the three leading entries $x_{2m-2}, x_{2m-1}, x_{2m}$ gives

$$
S_{2m+1} = \|x\|_1
> 2^{m+1}\bigl(x_{m-3} + (-x_{m-2}) + x_{m-1}\bigr)
> 2^{m+1}\left(\frac{1}{4} + \frac{3}{4} + \frac{1}{2}\right) 2^{m(m-2)}
= 3 \cdot 2^{m^2 - m}.
$$

For the matching upper asymptotic, $(2^m + 1)^{m-2} = (1 + O(m 2^{-m})) 2^{m^2 - 2m}$,
$G = (\frac{1}{8} + O(m 2^{-m})) 2^{m^2 - 2m}$, and all remaining coordinates
sum to $O(2^{-m} \cdot 2^{m^2 - m})$, so
$S_{2m+1} = (3 + O(m 2^{-m})) \cdot 2^{m^2 - m}$. Substituting $m = (h - 1)/2$
gives $m^2 - m = \frac{1}{4} h^2 - h + \frac{3}{4}$ and
$\log_2 S_h = \frac{1}{4} h^2 - h + \frac{3}{4} + \log_2 3 + O(h 2^{-h/2})$,
refuting `(HS)` for all $a, b \in \mathbb{R}$.

---

## Proof of (a2): Even companion $w_m^{\mathrm{even}} = 1^{m-4}\, 0\, 1^m\, 0^{m+1}\, 1^m$ ($h = 2 m$, $m \ge 4$)

Here $2 h - 2 = 4 m - 2$, and the identical determinant-$1$ row reductions
$B_i = R_i - 2 R_{i+1}$ ($0 \le i \le 2 m - 2$) and $C_i = B_i - B_{i+1}$
($0 \le i \le 2 m - 3$) produce four jump indices at
$m - 5$ ($-2^{m+2}$), $m - 4$ ($+2^{m+1}$), $2 m - 4$ ($-2^{m+1}$), and
$3 m - 3$ ($+1$). Applying $\mathrm{Col}_j \leftarrow \mathrm{Col}_j + 2^{m+1} \mathrm{Col}_{m + 1 + j}$
for $0 \le j \le m - 2$ turns rows $m - 2, \dots, 2 m - 3$ into the $m$
reversed unit vectors $\mathbf{e}_{2m-1}^{\mathsf{T}}, \dots, \mathbf{e}_m^{\mathsf{T}}$
(sign $(-1)^{\binom{m}{2}}$), leaves rows $m - 4, \dots, 0$ lower triangular
on columns $0, \dots, m - 4$ with diagonal $2^{m+1}$ (determinant
$2^{(m+1)(m-3)}$, sign $(-1)^{\binom{m-3}{2}}$), and leaves a bottom-right
$3 \times 3$ block on rows $(m - 3, 2 m - 2, 2 m - 1)$ and columns
$(m - 3, m - 2, m - 1)$:

$$
\begin{pmatrix}
0 & 0 & -2^{m+1} \\
-2^{m+1} & -2^{m+1} & 0 \\
4 + 2^{m+1} & 2 + 2^{m+1} & 1
\end{pmatrix},
$$

whose determinant is $(-2^{m+1}) \cdot (-2^{m+1})(2 - 4) = -2^{2m + 3}$.
Multiplying magnitudes gives $2^{(m+1)(m-3) + 2m + 3} = 2^{m^2}$, and the
total sign is $(-1)^{\binom{m-3}{2} + \binom{m}{2} + 1} = (-1)^{m^2 - 4m + 7} = (-1)^{m+1}$,
proving $\det(A) = (-1)^{m+1} 2^{m^2}$.

Solving $C x = (0, \dots, 0, 2, -2, 1)^{\mathsf{T}}$ yields $x_{m-1} = 0$
(from row $m - 3$), $x_m = 2$, $x_{m+1+j} = 2^{m+1} x_j$ ($0 \le j \le m - 2$),
$x_j = 2 M^j$ ($0 \le j \le m - 4$), $x_{m-3} + x_{m-2} = -2 G_{\mathrm{even}}$
(where $G_{\mathrm{even}} := (M^{m-3} - 1)/(M - 1)$), and
$4 x_{m-3} + 2 x_{m-2} = -(2^m + 1)^{m-3}$, giving
$x_{m-3} = 2 G_{\mathrm{even}} - \frac{1}{2}(2^m + 1)^{m-3}$ and
$x_{m-2} = \frac{1}{2}(2^m + 1)^{m-3} - 4 G_{\mathrm{even}}$. Using
$G_{\mathrm{even}} < \frac{1}{16}(2^m + 1)^{m-3}$ gives
$S_{2m} > 2^{m+1}(x_{m-4} + (-x_{m-3}) + x_{m-2}) > 2^{m+1}(\frac{1}{8} + \frac{3}{8} + \frac{1}{4}) 2^{m(m-3)} = 3 \cdot 2^{m^2 - 2m - 1}$
for every $m \ge 4$, and
$\log_2 S_{2m} = \frac{1}{4} h^2 - h - 1 + \log_2 3 + O(h 2^{-h/2}) = \Theta(h^2)$.

---

## Proof of (b): Variable-depth `wall/wallb` $\times$ `L13725(c)` decoupling and integer prefix

**1. Part (b1): Asymptotic decoupling across $\gamma \in (0, \alpha - 1)$.**
Let $(d_r, g_r, m_r)_{r \ge 0}$ satisfy
$2^{g_r + d_{r+1}} m_{r+1} = 3^{d_r} m_r + 2^{g_r} - 1$ (real banks $m_r \ge 1$,
$H_r = \log_2 m_r \ge 0$, $h_r = d_r + H_r$), with $d_r \to \infty$,
$d_{r+1}/d_r \to 1$, $d_r = o(\sum_{j < r} d_j)$, and
$g_r / d_r \to \gamma \in (0, \alpha - 1)$. Parts (i), (ii), and (iv) use only
these real-bank height estimates. Part (iii) additionally requires
$m_r \in \mathbb{Z}_{(2)}^\times$ for every $r$: for arbitrary real banks the
prescribed $g_r$ need not equal the actual even-stretch length, and the
valuations $v_2(m_r)$ can decrease without bound, so no parity or $2$-adic
valuation conclusion holds without this hypothesis.

- *(i) Clearances and headroom:* Since $d_{r+1}/d_r \to 1$ and
  $\gamma < \alpha - 1 < 1$, the anchor clearances
  $Q_r := 3 d_{r+1} - 2 g_r = (3 - 2\gamma + o(1)) d_r \to \infty$, and
  $B_{c_r} - B_{c_{r+1}} = 5 d_r - Q_r = (2 + 2\gamma + o(1)) d_r > 0$ for all
  large $r$. Hence $B_{c_r}$ is strictly decreasing along the tail, making
  every late $c_r$ a pd anchor with exact next pd anchor $c_{r+1}$ and
  clearance $Q_r$ (`L577`). From $2^{g_r + d_{r+1}} m_{r+1} > 3^{d_r} m_r$,
  $h_{r+1} - h_r > (\alpha - 1 - \gamma - o(1)) d_r > 0$, so
  $h_r \ge (\alpha - 1 - \gamma - o(1)) \sum_{j < r} d_j$ and
  $H_r = h_r - d_r \to \infty$ with $d_r / h_r \to 0$.
- *(ii) `L332`, `L334`, and `L336` with strict `UC-0` undercut-past:*
  Inside odd run $r$ ($a$ steps before exit $e_r = c_r + d_r$), the point
  $e_r - a$ has $B_{e_r - a} = 5 a - 2 e_r$ against future maximum
  $Q_r - 2 e_r$; hence the pd segment of run $r$ consists of depths
  $d_r, \dots, a_r := \lceil Q_r / 5 \rceil = (\frac{3 - 2\gamma}{5} + o(1)) d_r \in [2, d_r - 1]$.
  By `L336` Lemma `UC-1(a)`, $\Lambda = \log_2 \Phi_y$ decreases linearly at
  rate $39 - 24\alpha > 39/41$ per odd step along run $r$, so the minimum of
  $\Phi$ on run $r$'s pd segment is attained at its bottom $p_r = e_r - a_r$
  with $\Lambda(x_{p_r}) = 24 h_r + 24(\alpha - 1) d_r + (39 - 24\alpha) a_r$.
  Because $d_{r+1} - d_r = o(d_r)$ and $a_{r+1} - a_r = o(d_r)$, we have
  $\Lambda(x_{p_{r+1}}) - \Lambda(x_{p_r}) = (24(\alpha - 1 - \gamma) + o(1)) d_r \to +\infty$,
  while the `L336` pd bridge obeys $0 < \Lambda - \log_2 \Phi < 3$. Therefore
  $\Phi(x_{p_r}) < \Phi(x_{p_{r+1}}) < \Phi(x_{c_{r+1}})$ for all large $r$:
  $\{p_r\}$ are the exact free $\Phi$-anchors, every repay is
  $k^*_r = c_{r+1} < p_{r+1}$ (strict `UC-0` undercut-past), and `L332`
  `AW(i)`–`(ii)` and `L334` `DL-0`–`DL-5` hold.
  On each consecutive $\Phi$-anchor window $[p_r, p_{r+1}]$, we have
  $O_r = a_r + (d_{r+1} - a_{r+1}) = (1 + o(1)) d_r$,
  $E_r = g_r = (\gamma + o(1)) d_r$, and $\sum_{j=1}^{E_r} v'_j = d_{r+1}$
  (only the final even step lands on an odd point $c_{r+1}$). Thus `L336`
  `UC-2` has exact slack
  $615 \sum_{j=1}^{E_r} v'_j - (861 E_r + 39 O_r - 123) = (576 - 861\gamma + o(1)) d_r = 861(192/287 - \gamma + o(1)) d_r \to +\infty$
  because $\gamma < \alpha - 1 = 0.5849625... < 192/287 = 0.6689895...$.
  Similarly `UC-3`, `UC-4`, and `UC-5` hold with positive slack.
- *(iii) Exact `+7` germ ceiling $D_{3, 7}(x_t) \le 6$ (for $m_r \in \mathbb{Z}_{(2)}^\times$):*
  With every bank a $2$-adic unit, the recurrence forces
  $v_2(3^{d_r} m_r - 1) = g_r$ exactly (as $m_{r+1}$ is a unit and
  $d_{r+1} \ge 1$), so the stream is a genuine $2$-adic parity stream.
  Along any odd run $x_j = 2^{d_r - j} 3^j m_r - 1$ ($0 \le j \le d_r - 1$,
  $d_r \ge 2$, $m_r \in \mathbb{Z}_{(2)}^\times$): for every interior index $0 \le j \le d_r - 2$,
  $x_j \equiv -1 \pmod 4 \implies x_j + 7 \equiv 2 \pmod 4$, so
  $v_2(x_j + 7) = 1$; at the cash step $j = d_r - 1$,
  $x_{d_r - 1} + 7 = 2(3^{d_r - 1} m_r + 3) = 6(3^{d_r - 2} m_r + 1)$ gives
  $v_2(x_{d_r - 1} + 7) = 1 + v_2(3^{d_r - 2} m_r + 1)$. Whenever
  $g_r = v_2(3^{d_r} m_r - 1) \ge 2$, we have
  $3^{d_r - 2} m_r \equiv 3^{d_r} m_r \equiv 1 \pmod 4$ (as $3^2 \equiv 1 \pmod 4$),
  forcing $v_2(3^{d_r - 2} m_r + 1) = 1$ and $v_2(x_{d_r - 1} + 7) = 2$
  identically. At every even step, $x + 7$ is odd so $v_2(x + 7) = 0$.
  Consequently $v_2(x_t + 7) \in \{0, 1, 2\}$ and
  $D_{3, 7}(x_t) = \max_{k \ge 0}(3 v_2(x_{t+k} + 7) - 2 k) \le \max_{k \ge 0}(6 - 2 k) = 6$
  identically at every step (since $\gamma > 0$ and $d_r \to \infty$ ensure
  $g_r \ge 2$ for all large $r$).
- *(iv) `L13725(c)`, `L13632`, and `L13633`:*
  Hop length $K_r = g_r + d_{r+1} = (1 + \gamma + o(1)) d_r$ obeys
  $G_r / K_r = \frac{\gamma}{1 + \gamma} + o(1) < 1 - 1/\alpha < 3/5$. Because
  $d_r / h_r \to 0$ and $K_r / h_r \to 0$, for every fixed $k \ge 1$ the
  `L13725(c)` ratio $(d_r + \sum_{i=r}^{r+k-1} K_i) / \min_{r \le j \le r+k} h_j \to 0 \ll 49.8235426...$
  and $\sum_{i=r}^{r+k-1} |\ln(h_{i+1}/h_i)| \to 0$. Moreover, elapsed time
  $t_r = \sum_{j < r} (d_j + g_j) = O(h_r)$ while $\log_2 x_{c_r} = h_r$, so
  the orbit spends only $O(\log U)$ steps below height $U$, yielding
  occupation exponent $\lim_{U \to \infty} (\log_2 R(U))/\log_2 U = 0$, strictly
  below both `L13632` ($0.921835...$) and `L13633` ($0.5711$).

**2. Part (b2): Explicit `20`-anchor positive-integer Collatz prefix ($\lfloor \log_2 x_0 \rfloor = 1001$).**
Applying
[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(a)]]
to $W = 20$, $d_r = 20 + r$ ($0 \le r \le 20$), and
$g_r = \lfloor d_r / 2 \rfloor$ ($0 \le r \le 19$) fixes the unique odd
residue $m_0^{\min} \bmod 2^{A + 1}$ with
$A = \sum_{r=0}^{19} (g_r + d_{r+1}) = 290 + 610 = 900$. Taking $t = 2^{80}$,
$m_0 = m_0^{\min} + 2^{981}$, and $x_0 = 2^{20} m_0 - 1$
($\lfloor \log_2 x_0 \rfloor = 1001$, `1002` binary bits) yields
an exact `920`-step shortcut Collatz prefix executed and verified in exact
big-integer arithmetic in [the evidence script](evidence/main.py). The anchor
horizon is $K = k_{\mathrm{peak}} = 880$, the start of the last odd run, and
present-domination is read against the full future of $x_0$ through its first
visit to $1$ (step $6398$). The script certifies
all `21` $\Phi$-anchors, all `19` hops of `AW(i)`–`(ii)`, `DL-0`–`DL-5`, strict
`UC-0`, `UC-2` (minimum integer slack $+3{,}648$), `UC-4`, every interior `+7`
read $= 1$, cash-step `+7` read $= 2$ on the `20` runs with prescribed
following gaps $g_r \ge 2$ (the last run has no prescribed gap, and its cash
step has $x_{919} \equiv 1 \pmod{16}$, so $v_2(x_{919} + 7) = 3$), and
`L13725(c)` ratios
$0.0931$ ($k = 1$) and $0.9191$ (full $20$-hop window). $\blacksquare$
