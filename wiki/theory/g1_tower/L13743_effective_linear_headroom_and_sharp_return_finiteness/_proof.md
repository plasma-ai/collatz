---
name: theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_proof
desc: |
  Complete self-contained proof of L13743 given published Matveev (2000)
  Corollary 2.3, Bugeaud-Laurent (1996) Theorem 3, Evertse (1984) Theorem 2,
  and Vaananen-Wallisser (1989) Satz: weighted linear headroom on clearance
  stretches and all ordinary hops, two-stage 2-adic source bound and d' >= d/2
  floor, sharp W-hop return threshold c < log_2 3 via interlacing dyadic
  valuations, and W1-W4 exclusions.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_proof

[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|..]]

***

Throughout, $\sigma := \log_2 3 = 1.584962500721...$,
$\beta_0 := (5 - 3\sigma)/2 = 0.122556248918... > 3/25$, $\ln$ denotes the
natural logarithm, and $T(x) = x/2$ ($x$ even), $(3 x + 1)/2$ ($x$ odd) on
positive integers.

## Proof of (a): Effective weighted linear headroom and source-only floor

### 1. Stretch composition and clearance inequalities

At a maximal odd-run start $x$ with $x + 1 = 2^d m$ ($d \ge 1$, $m \ge 1$ odd),
write $y = x + 1$ so the odd branch is $y \mapsto \frac{3}{2} y$ and the even
branch is $y \mapsto \frac{1}{2}(y + 1)$. After the initial $d$ odd steps we
reach the even exit $y_e = 3^d m$ ($x_e = 3^d m - 1$ even). Apply a stretch of
$G \ge 1$ shortcut steps beginning with an even step and containing $o \ge 0$
odd steps, landing at an odd-run start $x'$ with $y' = x' + 1 = 2^{d'} m'$.
Writing the affine map of this $G$-step stretch as
$y \mapsto 2^{-G}(3^o y + C)$ gives

$$
2^A m' = 3^s m + C, \qquad A := G + d', \qquad s := d + o.
\tag{1}
$$

Here $C / 2^G$ is the value of the $G$-step stretch map at $y = 0$: the first
step is even and sends $0 \mapsto 1/2$, each even step preserves the upper bound
$\max(1, y)$, and each odd step multiplies by $3/2$. Thus
$0 < C \le 2^G (3/2)^o$, and because the first step is even (contributing $1$
to the numerator before any $2^j$ terms with $j \ge 1$, multiplied only by $3$s
on odd steps), $C$ is odd. On an ordinary hop ($o = 0$, $G = g = v_2(3^d m - 1) \ge 1$),
$g$ halvings of $x_e = 3^d m - 1$ give $y' = (3^d m - 1)/2^g + 1$, so
$C = 2^g - 1$.

Set $H := \log_2 m$, $H' := \log_2 m'$, $Z := \sigma d + H = \log_2(3^d m)$,
$h' := d' + H' = \log_2(2^{d'} m')$, $b_0 := \gcd(m, m')$, $u := m/b_0$,
$v := m'/b_0$, $L := \max(1, \ln \max(u, v))$, $\rho := C / (2^A m') \in (0, 1)$,
and

$$
\Lambda := A \ln 2 - s \ln 3 + \ln(v/u) = -\ln(1 - \rho) > 0.
$$

Define $E := d' + H' - (\sigma - 1) o$. Then (1) gives
$\rho = C/(2^{G + d'} m') \le (3/2)^o / (2^{d'} m') = 2^{-E}$. Suppose now that
the stretch obeys the clearance inequality $2 G \le 3 d'$. Since $o \le G - 1 < G$,
we have $o \le \frac{3}{2} d'$, so

$$
E = H' + d' - (\sigma - 1) o
\ge H' + \left(1 - \frac{3(\sigma - 1)}{2}\right) d'
= H' + \beta_0 d'.
$$

Because $C > 0$, $2^A m' > 3^s m$, which in $\log_2$ reads
$G + d' + H' > \sigma d + H + \sigma o = Z + \sigma o$, i.e.,
$Z < E + G - o$. Moreover, since $3(\sigma - 1)/2 < 1$, we have
$G - o \le \frac{3}{2} d' - o \le \frac{3}{2}(d' - (\sigma - 1) o) \le \frac{3}{2} E$.
Combining gives $Z < \frac{5}{2} E$, so

$$
E > \frac{2}{5} Z.
\tag{2}
$$

Starting from $y_e = 3^d m$, every even step decreases $y \ge 1$ and every odd
step multiplies $y$ by $3/2$, so
$h' = d' + H' \le Z + (\sigma - 1) o \le Z + (1 - \beta_0) d' \le Z + (1 - \beta_0) h'$.
Hence $h' \le Z / \beta_0$ and $d' \le Z / \beta_0$. Using
$\beta_0 > 3/25$ and $d \le Z / \sigma$, we obtain the explicit coefficient
bounds

$$
A = G + d' \le \frac{5}{2} d' \le \frac{5}{2 \beta_0} Z < 21 Z,
\qquad
s = d + o \le \frac{Z}{\sigma} + \frac{3}{2 \beta_0} Z < 14 Z.
$$

### 2. Proof of (a1): Weighted Matveev inversion on clearance stretches

Invoke
[[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]]
(displays (1.3), (2.4), and (2.6)) over $K = \mathbb{Q}$ ($D = 1$, $\kappa = 1$)
for $\Lambda = A \ln 2 - s \ln 3 + \ln(v/u) > 0$. Because $C > 0$, $\Lambda \ne 0$
(Corollary 2.3 requires only nonvanishing of the linear form, not
$\mathbb{Z}$-independence of all three logarithms).

- If $u \ne v$, take $n = 3$, $(\alpha_1, \alpha_2, \alpha_3) = (2, 3, v/u)$,
  coefficients $(b_1, b_2, b_3) = (A, -s, 1)$, and real height parameters
  $(A_1, A_2, A_3) = (\ln 2, \ln 3, L)$. Since $\gcd(u, v) = 1$,
  $h(v/u) = \ln \max(u, v) \le L$, $|\ln(v/u)| \le L$, and each $A_j \ge 0.16$.
  Display (1.3) gives
  $B = \max(1, A \ln 2 / L, s \ln 3 / L, 1) \le \max(1, 24 Z / L)$ (since
  $21 \ln 2 < 15$ and $14 \ln 3 < 16 < 24$). The second branch of display (2.6)
  gives $C_1(3, 1) \le 2^{6 \cdot 3 + 20} = 2^{38}$, and $\ln 2 \ln 3 < 1$,
  yielding

$$
-\ln \Lambda < 2^{38} L \ln\bigl(e \max(1, 24 Z / L)\bigr).
\tag{3}
$$

- If $u = v$, then $u = v = 1$ ($\ln(v/u) = 0$) and $L = 1$; drop the third
  logarithm and apply Corollary 2.3 with $n = 2$, bases $(2, 3)$, height
  parameters $(\ln 2, \ln 3)$, $C_1(2, 1) \le 2^{32}$, and
  $B^* = \max(A, s) \le 21 Z$, which also satisfies (3) with $L = 1$.

Now suppose for contradiction that $t := Z / L \ge 2^{48}$. Since $L \ge 1$,
$Z \ge 2^{48} \ge 10$, so by (2), $E > 2 Z / 5 \ge 4$ and $\rho \le 2^{-E} < 1/2$.
For $\rho \in (0, 1/2)$ we have $\Lambda = -\ln(1 - \rho) \le 2 \rho \le 2^{1 - E}$,
hence $-\ln \Lambda \ge (E - 1)\ln 2 > (2 Z / 5 - 1)\ln 2 > Z / 5$. Comparing
with (3) gives

$$
\frac{t}{5} < 2^{38}\bigl(1 + \ln(24 t)\bigr).
$$

Because $t \mapsto t / (1 + \ln(24 t))$ is strictly increasing for $t \ge 1$ and
at $t = 2^{48}$ we have
$5 \cdot 2^{38} (1 + \ln(24 \cdot 2^{48})) < 5 \cdot 2^{38} (1 + 5 + 48 \ln 2) < 5 \cdot 2^{38} \cdot 54 < 2^{48}$,
this is a contradiction. Therefore $L > 2^{-48} Z$. Finally,
$\max(1, H, H') \ge \max(1, \log_2 u, \log_2 v) \ge L$ (since $\log_2 x > \ln x$
for $x > 1$) and $Z \ge \beta_0 h' \ge \beta_0 d'$, proving (a1).

### 3. Proof of (a2): All ordinary hops without clearance

Let $(d, g, m) \to (d', m')$ be any ordinary hop ($o = 0$, $G = g = v_2(3^d m - 1) \ge 1$,
$C = 2^g - 1$). From $2^{g + d'} m' = 3^d m + 2^g - 1$ we have $2^g \le 3^d m - 1$,
so $g < Z$, $1 \le h' = Z - g + \log_2(1 + (2^g - 1)/(3^d m)) < Z$,
$A = g + d' \le g + h' < Z + 1 \le 2 Z < 21 Z$, and $s = d < Z < 14 Z$. Thus
Matveev's bound (3) still holds for every ordinary hop.

- **Case 1: $g \le Z / 2$.** Then $h' > Z - g \ge Z/2$, so
  $\rho = (2^g - 1)/(2^{g + d'} m') < 2^{-h'} < 2^{-Z/2}$. The exact inversion
  of Step 2 (now with $E = h' > Z/2 > 2 Z/5$) gives $L > 2^{-48} Z$, hence
  $\max(1, H, H') \ge L > 2^{-48} Z$.
- **Case 2: $g > Z / 2$.** Suppose for contradiction that
  $\max(1, H, H') \le 2^{-48} Z$. Set $\lambda := \ln \max(2, m)$. Since
  $\lambda \le \max(1, H)$ and $Z \ge 2^{48}$, we have $t := Z / \lambda \ge 2^{48}$.
  - *Independent face ($m$ is not a power of $3$):* Apply
    [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent (1996), Theorem 3]]
    at $p = 2$ with $\alpha_1 = 3$, $\alpha_2 = 1/m$ (multiplicatively
    independent rational $2$-adic units), $b_1 = d$, $b_2 = 1$. Then
    $K_v = \mathbb{Q}_2$, $f = D = g_{\mathrm{BL}} = 1$ (every odd rational is
    a principal unit in $\mathbb{Q}_2$), $\ln A_1 = \ln 3$,
    $\ln A_2 = l \ge \lambda = \max(h(1/m), \ln 2)$, and
    $b' = d/l + 1/\ln 3 \le Z / (\sigma \lambda) + 1/\ln 3$. Setting
    $P := \max(10, 2 + \ln(1 + d/\lambda))$, we have
    $\ln b' + \ln \ln 2 + 0.4 \le \ln(d/\lambda + 1) + \ln \ln 2 + 0.4 < 2 + \ln(1 + d/\lambda) \le P$,
    and $10 \ln 2 < 10 \le P$. Since $48 \ln 3 / (\ln 2)^4 < 300$, Theorem 3
    gives $g = v_2(3^d - m^{-1}) \le \frac{48 \ln 3}{(\ln 2)^4} \lambda P^2 < 300\,\lambda P^2$
    (equation (4)). With $d/\lambda \le Z / (\sigma \lambda) < t$,
    $P \le 2 + \ln t$ (since $t \ge 2^{48}$), so
    $g / Z < 300 (2 + \ln t)^2 / t \le 300 (2 + 48 \ln 2)^2 / 2^{48} < 1/2$,
    contradicting $g > Z/2$.
  - *Dependent face ($m = 3^j$, $j \ge 0$):* Lifting the exponent gives
    $g = v_2(3^{d + j} - 1) = 1$ if $d + j$ is odd and $2 + v_2(d + j)$ if
    $d + j$ is even, so $g \le 2 + \log_2(d + j) = 2 + \log_2(Z/\sigma) < Z/2$
    for $Z \ge 2^{48}$, again contradicting $g > Z/2$.

This proves $\max(1, H, H') > 2^{-48} Z$ for every ordinary hop.

Finally, suppose $L \le 2^{-104} Z$. Since $h' \ge 1$, $\rho < 2^{-h'} \le 1/2$
gives $\Lambda \le 2 \rho < 2^{1 - h'}$, so
$(h' - 1)\ln 2 < -\ln \Lambda < 2^{38} L \ln(e \max(1, 24 Z/L))$ by (3).
Dividing by $Z \ln 2$ and using monotonicity of $t \mapsto \ln(24 e t)/t$ for
$t = Z/L \ge 2^{104}$ (and $Z \ge 2^{104}$ since $L \ge 1$) yields

$$
\frac{h'}{Z}
< \frac{1}{Z} + \frac{2^{38}(1 + \ln(24 \cdot 2^{104}))}{2^{104} \ln 2}
< 2^{-55}.
$$

Consequently $H' \le h' < 2^{-55} Z$, and
$H \le H' + \log_2(u/v) \le H' + L / \ln 2 < (2^{-55} + 2^{-104}/\ln 2) Z < 2^{-48} Z$,
while $1 \le 2^{-104} Z < 2^{-48} Z$, contradicting $\max(1, H, H') > 2^{-48} Z$.
Thus $L > 2^{-104} Z$, proving (a2).

### 4. Proof of (a3): Two-stage 2-adic source bound and conditional linear floor

Fix an ordinary hop $(d, g, m) \to (d', m')$ with $\lambda = \ln \max(2, m)$
and $P = \max(10, 2 + \ln(1 + d/\lambda))$. First, $g \le 300\,\lambda P^2$:
on the independent face ($m \ne 3^j$) this is (4); on the dependent face
$m = 3^j$ ($j \ge 0$), $j = \ln m / \ln 3 \le \lambda$, so
$d + j \le \max(1, \lambda)(1 + d/\lambda) \le e^\lambda (1 + d/\lambda)$ and
$g \le 2 + \log_2(d + j) \le 2 + \frac{1}{\ln 2}(\lambda + \ln(1 + d/\lambda)) < 300\,\lambda P^2$.

Second, from $2^{g + d'} m' = 3^d m + (2^g - 1)$ with $m, m'$ odd, we have
$g + d' = v_2(3^d - (-(2^g - 1)/m))$. Set $\alpha_1 := 3$ and
$\alpha_2 := -(2^g - 1)/m$, both rational $2$-adic units (hence principal units
in $\mathbb{Q}_2$ with $g_{\mathrm{BL}} = 1$). Let $r_0 := \gcd(m, 2^g - 1)$;
then $h(\alpha_2) = \ln \max(m/r_0, (2^g - 1)/r_0) \le \max(\lambda, g \ln 2)$.
Put $l := \max(\lambda, g \ln 2) \ge \lambda$.

- *Independent face ($\alpha_2$ not $\pm 3^j$ for $j \in \mathbb{Z}$):* Apply
  [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent (1996), Theorem 3]]
  at $p = 2$ to $\alpha_1 = 3$, $\alpha_2 = -(2^g - 1)/m$ with $b_1 = d$,
  $b_2 = 1$, $\ln A_1 = \ln 3$, $\ln A_2 = l$. Since $l \ge \lambda$,
  $b' = d/l + 1/\ln 3 \le d/\lambda + 1/\ln 3$, so the logarithmic bracket does
  not increase and stays at most $P$. Using $l \le \max(\lambda, 300 \ln 2 \cdot \lambda P^2) \le 300\,\lambda P^2$,
  Theorem 3 gives

$$
g + d' \le 300\, l P^2 \le 90000\,\lambda P^4.
\tag{5}
$$

- *Dependent face ($|\alpha_2| = (2^g - 1)/m = 3^j$ for some $j \in \mathbb{Z}$,
  by unique factorization):* Then
  $g + d' = v_2(3^d + 3^j) = v_2(3^{|d - j|} + 1) \le 2$ (including $d = j$,
  where $v_2(2) = 1$, and $d \ne j$, since $3^k + 1 \equiv 2$ or $4 \pmod 8$),
  trivially below $90000\,\lambda P^4$.

Since $\lambda \ge \ln 2 > 1/2$, we have $1 + d/\lambda < 1 + 2 d \le 3 d$, so
$P \le \max(10, 2 + \ln(3 d)) \le 10(1 + \ln d)$, giving
$90000\,\lambda P^4 \le 9 \cdot 10^8\,\lambda (1 + \ln d)^4$.

Now assume $d' \ge \kappa d$ for fixed $\kappa > 0$. Setting $t := d / \lambda$,
(5) implies $\kappa t < (g + d')/\lambda \le 90000 \max(10, 2 + \ln(1 + t))^4$.
For $\kappa = 1/2$ this reads $t < 180000 \max(10, 2 + \ln(1 + t))^4$. For
$t \ge 2^{48}$, $t \mapsto t / (2 + \ln(1 + t))^4$ is strictly increasing and
at $t = 2^{48}$ we have $180000 (2 + \ln(1 + 2^{48}))^4 < 180000 (2 + 49 \ln 2)^4 < 2^{48}$,
contradiction. Hence $t < 2^{48}$, i.e., $\ln \max(2, m) > 2^{-48} d$ (for all
$d \ge 1$ and all odd $m \ge 1$, with no asymptotic cutoff). For general
$\kappa > 0$, the same monotonic inversion gives an explicit positive constant
$c(\kappa)$ with $\lambda > c(\kappa) d$.

*Necessity of the hypotheses:* At $m = 1$ and any odd $d \ge 2^{48} + 1$,
$3^d \equiv 3 \pmod 8$, so $g = v_2(3^d - 1) = 1$,
$(3^d - 1)/2 + 1 = (3^d + 1)/2 \equiv 2 \pmod 4$, hence $d' = 1$, $2 g = 2 < 3 = 3 d'$,
yet $\ln \max(2, m) = \ln 2 < 2^{-48} d$. Moreover, for every $n \ge 4$,
$v_2(9^{2^j} - 1) = j + 3$ implies that $9$ generates the subgroup
$\{r \equiv 1 \pmod 8\}$ modulo $2^n$; solving $9^e \equiv -7 \pmod{2^n}$ forces
$e$ odd (mod $16$: $9^e \equiv 9 \equiv -7 \pmod{16}$), and setting $d = 2 e$
(adding arbitrary multiples of $2^{n - 3}$ to $e$ makes $d$ arbitrarily large)
yields $m = 1$, $g = v_2(3^d - 1) = v_2(9^e - 1) = 3$, and
$d' = v_2(3^d + 7) - 3 \ge n - 3$ arbitrarily large.

---

## Proof of (b): Sharp fixed-distance return finiteness and `W1`–`W4` exclusions

### 1. Proof of (b1): Sharp common $W$-hop return threshold $c < \sigma$

Fix $W \ge 1$ and $\delta > 0$, and consider any positive integer chain of $W$
consecutive ordinary hops $(d_0, g_0, m_0) \to \dots \to (d_W, m_W)$. Set
$A_i := \sum_{j=0}^{i-1}(g_j + d_{j+1})$ ($A_0 = 0$), $A := A_W$,
$D_i := \sum_{j=i}^{W-1} d_j$ ($D_W = 0$), $D := D_0$, $I := D_1$ (with $I = 0$
at $W = 1$), $P_i := 2^{A_i} 3^{D_{i+1}}$, $N_i := 2^{g_i} P_i$,
$X := 3^D m_0$, $Y := 2^A m_W$, and $H_W := \log_2 m_W$. Unrolling the $W$
ordinary-hop identities $2^{g_i + d_{i+1}} m_{i+1} = 3^{d_i} m_i + (2^{g_i} - 1)$
by induction (matching
[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(a)]]'s
ordinary-hop bridge) gives the exact signed identity

$$
E := Y - X = \sum_{i=0}^{W-1}(N_i - P_i) > 0.
\tag{6}
$$

For each $0 \le i < W$, $A - (A_i + g_i) = d_{i+1} + \sum_{j=i+1}^{W-1}(g_j + d_{j+1}) \ge D_{i+1} + d_W$
and $D_{i+1} \le I$, so
$N_i / Y = 2^{A_i + g_i - A} 3^{D_{i+1}} / m_W \le 2^{-H_W - d_W + (\sigma - 1) D_{i+1}} \le 2^{-H_W - d_W + (\sigma - 1) I}$.
Summing over $i$ yields

$$
\frac{E}{Y} \le W\, 2^{-H_W - d_W + (\sigma - 1) I}.
\tag{7}
$$

Furthermore, on each hop $1 + (2^{g_i} - 1)/(3^{d_i} m_i) < 2$ (as
$2^{g_i} \le 3^{d_i} m_i - 1$), so multiplying over the $W$ hops gives
$Y / X < 2^W$. Setting $u := m_0 / \gcd(m_0, m_W)$, $v := m_W / \gcd(m_0, m_W)$,
$S := \log_2(u v)$, and $b_0 := \log_2(v 2^A)$, canceling $\gcd(m_0, m_W)$ gives

$$
b_0 = \log_2(v 2^A) < \sigma D + \log_2 u + W \le \sigma D + S + W.
\tag{8}
$$

Invoke
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
over $K = \mathbb{Q}$ with $S_{\mathrm{pl}} = \{\infty, 2, 3\}$ and a fixed
parameter $\eta \in (0, 1]$: for every tuple $(z_0, \dots, z_n) \in \mathbb{Z}^{n+1}$
with no vanishing nonempty subsum and every singleton $w \in S_{\mathrm{pl}}$,

$$
\left(\prod_{k=0}^{n} \operatorname{out}(z_k)\right) \frac{|\sum_k z_k|_w}{\max_k |z_k|_w}
\ge c_{n, \eta} \bigl(\max_k |z_k|\bigr)^{-\eta},
$$

where $\operatorname{out}(z) := |z| / (2^{v_2(z)} 3^{v_3(z)})$ and
$c_{n, \eta} > 0$ depends only on $n$ and $\eta$.

1. **Place $w = \infty$ on the reduced pair $(v 2^A, -u 3^D)$.** Both terms are
   nonzero and their sum $(v 2^A - u 3^D) = E / \gcd(m_0, m_W) > 0$ is nonzero,
   so no nonempty subsum vanishes. Here $\operatorname{out}(v 2^A)\operatorname{out}(-u 3^D) \le u v$,
   $\max(|v 2^A|, |u 3^D|) = v 2^A$, and the relative sum is $E / Y$. Applying
   Evertse Theorem 2 and taking $-\log_2$ with (7) gives

$$
H_W + d_W \le S + (\sigma - 1) I + \eta b_0 + C_1,
\tag{9}
$$

   where $C_1 = C_1(W, \eta)$.

2. **Place $w = 3$ on the expanded $(2 W + 1)$-tuple $(P_0, -N_0, \dots, P_{W-1}, -N_{W-1}, Y)$.**
   By (6), its sum is $Y - \sum(N_i - P_i) = X = 3^D m_0$. The exact $2$-adic
   valuations of its entries in the listed order are

$$
A_0 < A_0 + g_0 < A_1 < A_1 + g_1 < \dots < A_{W-1} < A_{W-1} + g_{W-1} < A_W = A
$$

   (since $g_i \ge 1$, $d_{i+1} \ge 1$, and $m_W$ is odd). Every nonempty
   subset therefore has a unique term of strictly smallest $2$-adic valuation,
   so no nonempty subsum can vanish. The maximum $3$-adic norm is $1$ (attained
   at $P_{W-1} = 2^{A_{W-1}}$ and $N_{W-1}$), the outside-$\{2, 3\}$ product is
   $\operatorname{out}(Y) = \operatorname{out}(m_W) \le m_W$ (all $P_i, N_i$
   are $\{2, 3\}$-units), and the archimedean maximum is at most $2 Y$ because
   $P_i < N_i = 2^{g_i} P_i \le 2(N_i - P_i) \le 2 E < 2 Y$. Since
   $|X|_3 \le 3^{-D} = 2^{-\sigma D}$, Evertse Theorem 2 at $w = 3$ gives

$$
\sigma D \le \sigma v_3(X) \le H_W + \eta(1 + A + H_W) + C_2.
\tag{10}
$$

3. **Eliminating $H_W$ and $A$.** Put $F := \sigma d_0 + I + d_W$. Because
   $\sigma D = \sigma d_0 + \sigma I$, substituting (9) into (10) cancels
   $H_W$ and $(\sigma - 1) I$ to give
   $F \le S + \eta(b_0 + 1 + A + H_W) + C_3$. Since $A \le b_0$,
   $b_0 \le \sigma D + S + W$ by (8), and
   $H_W \le S + (\sigma - 1) D + \eta b_0 + C_1 \le 2 S + (2\sigma - 1) D + C_1'$
   by (9) (using $\eta \le 1$ and $I \le D$), we obtain
   $b_0 + 1 + A + H_W \le (4\sigma - 1) D + 4 S + C_4' < 6 D + 4 S + C_4'$
   (as $4\sigma - 1 < 6$). Since $D \le F$, this gives
   $(1 - 6\eta) F \le (1 + 4\eta) S + C_5$. Choosing
   $0 < \eta < \min(1/10, \delta / 10)$ yields
   $(1 - 6\eta)/(1 + 4\eta) \ge 1 - \delta$, establishing

$$
S = \log_2(u v) \ge (1 - \delta)\left(\sigma d_0 + \sum_{j=1}^{W} d_j\right) - C_{W, \delta}.
$$

4. **Finiteness for $c < \sigma$ and sharpness at $c = \sigma$.** Fix
   $c < \sigma$ and pick $\delta \in (0, 1)$ with $(1 - \delta)\sigma > c$. If
   $S \le c d_0$, the inequality above bounds $d_0$, hence bounds $S$ and every
   $d_1, \dots, d_W$. Then (8) bounds $A$ (hence every $g_i$), and (9) bounds
   $H_W$ (hence $m_W$). For each of the finitely many tuples
   $(d_0, g_0, \dots, g_{W-1}, d_W, m_W)$, (6) determines $m_0$ uniquely.
   Thus only finitely many such chains exist.

   At $c = \sigma$ and $W = 1$, take $m_0 = 1$ and any odd $d_0 \ge 1$: then
   $3^{d_0} \equiv 3 \pmod 8$, so $g_0 = 1$, $d_1 = 1$, $u = 1$, and
   $v = m_1 = (3^{d_0} + 1)/4 < 3^{d_0}$, giving infinitely many chains with
   $S/d_0 = \log_2((3^{d_0} + 1)/4)/d_0 \to \sigma$ from below. Over positive
   odd-denominator rationals, for every $d \ge 1$, setting $g = d$ and
   $m = (2^d - 1)/(4^d - 3^d)$ yields $x = 2^d m - 1 = (3^d - 2^d)/(4^d - 3^d) > 0$
   with odd denominator $4^d - 3^d$: $v_2(x + 1) = d$,
   $3^d m - 1 = (3^d(2^d - 1) - (4^d - 3^d))/(4^d - 3^d) = 2^d x$, so $d$ odd
   steps followed by $d$ halvings return identically to $x$ with $u = v = 1$.

### 2. Proof of (b2): Exclusions of `W1`–`W4` and their tails

**1. `W1`, `W2`, and `W4` via Väänänen–Wallisser (1989), Satz.**
For `W1`, `W2`, and `W4` respectively, set $(p, k) = (2, 1)$, $(50, 29)$, and
$(1, 0)$, so that $d_i = d_0 + i$ and $g_{p n + j} = k n + e_j$ for
$0 \le j < p$ and $n \ge 0$ (after any finite initial deletion, $d_0$ and the
integers $e_j$ shift by constants, preserving $p$, $k$, and all second
differences). Put $P_i := \sum_{r=0}^{i-1} d_r$,
$A_i := \sum_{r=0}^{i-1}(g_r + d_{r+1})$, and $t_i := 2^{A_i} / 3^{P_{i+1}}$.
Dividing the $n$-hop ordinary bridge identity (6) by $3^{P_n}$ gives

$$
\frac{2^{A_n} m_n}{3^{P_n}} - m_0 = \sum_{i=0}^{n-1} (2^{g_i} - 1) t_i.
$$

If a fixed positive integer follows the infinite schedule, every $m_n$ is a
positive odd integer, so $v_2(2^{A_n} m_n / 3^{P_n}) = A_n \to \infty$; passing
to the $2$-adic limit in $\mathbb{Q}_2$ yields

$$
-m_0 = \sum_{i=0}^{\infty} (2^{g_i} - 1) t_i \in \mathbb{Q}_2.
\tag{11}
$$

Set $q_\theta := 3^{p^2} / 2^{p(p + k)}$. Advancing $i$ by $p$ increases each
of the next $p$ depths by $p$ and each gap by $k$, so
$A_{i + p} - A_i$ increases by $p(p + k)$ per increment of $n$, and
$P_{i + 1 + p} - P_{i + 1}$ increases by $p^2$ per increment of $n$. Hence the
second ratio $t_{p(n + 2) + j} t_{p n + j} / t_{p(n + 1) + j}^2$ equals
$q_\theta^{-1}$ identically. Writing $z_j := t_{p + j} / t_j \in \mathbb{Q}^\times$
gives $t_{p n + j} = t_j z_j^n q_\theta^{-\binom{n}{2}}$ for every $n \ge 0$
and $0 \le j < p$. Substituting into (11) produces, with
$T_{q_\theta}(z) := \sum_{n \ge 0} q_\theta^{-\binom{n}{2}} z^n = f(q_\theta z)$
(where $f(x) = \sum_{n \ge 0} q_\theta^{-\binom{n+1}{2}} x^n$ is the
Tschakaloff-type series of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz]]),

$$
-m_0 = \sum_{j=0}^{p-1} t_j \bigl(2^{e_j} T_{q_\theta}(2^k z_j) - T_{q_\theta}(z_j)\bigr).
\tag{12}
$$

Check every hypothesis of the Satz at $p_{\mathrm{prime}} = 2$ and derivative
order $\sigma_{\mathrm{VW}} = 0$:

- Write $q_\theta = r_\theta / s_\theta$ with $r_\theta = 3^{p^2}$ and
  $s_\theta = 2^{p(p + k)}$. Then $\gcd(r_\theta, s_\theta) = 1$,
  $r_\theta > s_\theta \ge 1$ (since $3 > 2^{3/2}$, $3^{50} > 2^{79}$, $3 > 2$),
  so $h(q_\theta) = 3^{p^2}$ and $|q_\theta|_2 = 2^{p(p + k)} > 1$.
- For `W1` ($p = 2, k = 1, \ell = 4$) and `W2` ($p = 50, k = 29, \ell = 100$),
  the $2 p$ evaluation points are $\{q_\theta z_j, q_\theta 2^k z_j : 0 \le j < p\}$.
  Since $v_3(z_j) = -(P_{p + j + 1} - P_{j + 1}) = -p d_0 - p j - p(p + 1)/2$,
  for $0 \le j \ne j' < p$ we have
  $0 < |v_3(z_j / z_{j'})| = p |j - j'| < p^2 = v_3(q_\theta)$, so no ratio
  between distinct phases can be an integral power of $q_\theta$. Within a
  fixed phase $j$, the ratio of the two points is $2^k \ne 1$, which has
  $v_3(2^k) = 0$ and is not $q_\theta^0 = 1$. Hence all $\ell = 2 p$ points are
  pairwise inequivalent modulo $q_\theta^\mathbb{Z}$, and all $2 p$ rational
  coefficients $t_j 2^{e_j}, -t_j$ in (12) are nonzero.
- For `W4` ($p = 1, k = 0, \ell = 1$), the two terms combine into the single
  nonzero term $t_0(2^{e_0} - 1) T_{q_\theta}(z_0) = t_0 T_{q_\theta}(z_0)$
  (as $e_0 = 1$).
- With $\delta(2) = 1$, $|s_\theta|_2 = 2^{-p(p + k)}$, and
  $h(q_\theta) = 3^{p^2}$, the window parameter is
  $\gamma_{\mathrm{VW}} = 1 - \frac{p(p + k)}{p^2 \sigma} = 1 - \frac{p + k}{\sigma p}$,
  which must satisfy
  $\gamma_{\mathrm{VW}} < \Gamma_\ell := \frac{2\ell + 1 - \sqrt{1 + 4\ell^2}}{2\ell}$.
  Using $19/12 < \sigma < 317/200$:
  - `W1` ($p = 2, k = 1, \ell = 4$):
    $\gamma_{\mathrm{VW}} = 1 - 3/(2\sigma) < 1 - 300/317 = 17/317 < 1/18$, and
    $(9 - 4/9)^2 = 5929/81 > 65 = 1 + 4 \cdot 4^2$, so $1/18 < \Gamma_4$.
  - `W2` ($p = 50, k = 29, \ell = 100$):
    $\gamma_{\mathrm{VW}} = 1 - 79/(50\sigma) < 1 - 7900/7925 = 1/317 < 1/300$,
    and $(201 - 2/3)^2 > 40001 = 1 + 4 \cdot 100^2$, so $1/300 < \Gamma_{100}$.
  - `W4` ($p = 1, k = 0, \ell = 1$):
    $\gamma_{\mathrm{VW}} = 1 - 1/\sigma < 1 - 200/317 = 117/317 < 3/8$, and
    $(3 - 3/4)^2 = 81/16 > 5 = 1 + 4 \cdot 1^2$, so $3/8 < \Gamma_1$.

By Väänänen–Wallisser (1989) Satz, $1 = f(0)$ and the $\ell$ series values in
(12) are linearly independent over $\mathbb{Q}$. Clearing denominators in (12)
contradicts $m_0 \in \mathbb{Q}$ (so no positive integer, nor any rational,
follows `W1`, `W2`, or `W4`, or any tail thereof).

**2. `W3` via elementary plateau divisibility.**
Consider `W3` with $d_i = 20 + \lfloor \log_2(i + 1) \rfloor$,
$g_i = \lfloor d_i/2 \rfloor$ (or any tail obtained by deleting the first $i_0$
hops; shifting the index changes only an intercept constant in the growth bound
below). For every integer $j \ge 1$ large enough that $s := 2^j - 1 \ge i_0$,
the plateau $\{i : s \le i \le 2 s\}$ consists of $2^j$ anchors all of constant
depth $d := 20 + j$ and gap $g := \lfloor d/2 \rfloor$, connected by $s$
internal constant-parameter hops. Put $a := 3^d$, $B := 2^{d + g}$, and
$c := 2^g - 1$. Since $g \le d/2$, we have $a = 3^d > 2^{3 d/2} \ge B$ and
$\gcd(a, B) = 1$. Each internal hop $B m_{i + 1} = a m_i + c$ rearranges to

$$
B\bigl((a - B) m_{i + 1} + c\bigr) = a\bigl((a - B) m_i + c\bigr)
\qquad (s \le i < 2 s).
$$

Iterating $s$ times gives
$B^s((a - B) m_{2 s} + c) = a^s((a - B) m_s + c)$. Because every $m_i$ is a
positive integer and $\gcd(a, B) = 1$, $B^s$ divides the strictly positive
integer $(a - B) m_s + c$. Thus $(a - B) m_s + c \ge B^s$, and using
$c < B < a$ gives $a m_s > (a - B) m_s + c - c \ge B^s - c > \frac{1}{2} B^s$
for $s \ge 1$. Taking $\log_2$ yields the plateau-entry lower bound

$$
H_s = \log_2 m_s > s(d + g) - \sigma d - 1.
\tag{13}
$$

On the other hand, across each ordinary hop before entry ($i_0 \le i < s$),
$m_{i + 1} = \frac{3^{d_i} m_i + 2^{g_i} - 1}{2^{g_i + d_{i+1}}} < 2 \cdot \frac{3^{d_i}}{2^{g_i + d_{i+1}}} m_i$,
so $H_{i + 1} - H_i < \sigma d_i - g_i - d_{i + 1} + 1$. Summing from $i_0$ to
$s - 1$ telescopes $d_{i_0} - d_s \le 0$ and uses $g_i \ge (d_i - 1)/2$ and
$d_i \le d$:

$$
H_s - H_{i_0}
\le (d_{i_0} - d_s) + \sum_{i=i_0}^{s-1}\bigl((\sigma - 1) d_i - g_i + 1\bigr)
\le \sum_{i=i_0}^{s-1}\left(\left(\sigma - \frac{3}{2}\right) d + \frac{3}{2}\right)
\le \left(\sigma - \frac{3}{2}\right) s d + \frac{3}{2} s.
$$

Comparing with (13) and using $d + g \ge \frac{3}{2} d - \frac{1}{2}$ gives

$$
H_{i_0} \ge (3 - \sigma) s d - 2 s - \sigma d - 1 \longrightarrow +\infty
\qquad (j \to \infty),
$$

because $3 - \sigma = 1.4150374992... > 0$. Thus no fixed positive integer can
follow `W3` or any of its tails. $\blacksquare$
