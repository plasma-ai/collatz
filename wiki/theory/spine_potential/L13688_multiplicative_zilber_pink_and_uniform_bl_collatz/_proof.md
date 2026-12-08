---
name: theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_proof
desc: |
  Proof of L13688: explicit MixedShimura.Datum realizing G_m^d(C),
  uniform weight delta_w = 2 and divisor criterion on post-gap Collatz
  curves C'_d, complete 4-step L13676 existential-model height bridge,
  L13671 k = 2 Kummer lift over arbitrary Q(t), and 3 d^2 lines
  refuting L13671.Count for all k >= 3.
tags: []
sources: []
created: 2026-12-08T05:30:00Z
updated: 2026-12-08T05:30:00Z
---

# theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_proof

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_index|..]]

***

This page proves
[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_index|L13688]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/_index|L13675]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|L13676]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/_index|L13671]].

## 1. Proof of Clause (a) (concrete $\mathbb{G}_m^d \subset \mathrm{MixedShimura}$ and arbitrary-prime Collatz resonances)

### 1.1 Step 1: Verification of `MixedShimura.Datum (d + 1)` axioms

On $\mathbb{Z}^{d+1}$ with basis $e_0, e_1, \dots, e_d$, the structure
constants $c_{0, j}^j = 2$, $c_{j, 0}^j = -2$ ($1 \le j \le d$), and
all others $0$ are antisymmetric with $|c_{ijk}| \le 2$. For any basis
triple $(e_i, e_j, e_k)$:

- if none is $e_0$, all brackets vanish;
- if at least two are $e_0$, $[e_0, [e_0, e_k]] + [e_0, [e_k, e_0]] + [e_k, [e_0, e_0]] = 4 e_k - 4 e_k + 0 = 0$;
- if exactly one is $e_0$ (say $i = 0, j, k \ge 1$), $[e_0, [e_j, e_k]] + [e_j, [e_k, e_0]] + [e_k, [e_0, e_j]] = 0 + [e_j, -2 e_k] + [e_k, 2 e_j] = 0$.

Thus `LieLattice (d + 1)` holds, with `Small D (d + 1)` (since
$d + 1 \ge 2 = \max |c_{ijk}|$). Taking $w = e_0$,
$\operatorname{ad}(w) = \operatorname{diag}(0, 2, \dots, 2)$ satisfies
$\operatorname{ad}(w)(\operatorname{ad}(w) - 1)(\operatorname{ad}(w) - 2) = 0$
with $\mathfrak{g}_0 = \mathbb{Q} e_0$, $\mathfrak{g}_1 = 0$, and
$\mathfrak{g}_2 = \bigoplus_{j=1}^d \mathbb{Q} e_j$. Because
$\mathfrak{g}_0$ is 1-dimensional abelian, its Killing-orthogonal
complement is $\mathfrak{g}_0^{\perp_B} = 0$, so centrality on
$\mathfrak{g}_0^{\perp_B}$ and `Pure D 0` hold vacuously. With
$D.u = 0$, $J_0 = 0$, $\mu_0 = -e_0 / 2$, and any
$s = \sum_{j=1}^d s_j e_j \in \mathfrak{g}_{2, \mathbb{C}}$, we have
$[s, e_0] = -2 s$ and $\operatorname{ad}(s)^2 = 0$, whence

$$
\mu(s) = \bigl(1 + \operatorname{ad}(s)\bigr)\!\left(-\frac{e_0}{2}\right) = -\frac{e_0}{2} - \frac{1}{2}[s, e_0] = -\frac{e_0}{2} + s.
$$

### 1.2 Step 2: Arithmetic group, level-$2$ congruence, and torsion cosets

The inner automorphism group $\operatorname{Int}(\mathfrak{g}_{\mathbb{R}})^+$
consists of $\exp(\operatorname{ad}(t e_0)) \circ (I + \operatorname{ad}(u))$
($t \in \mathbb{R}, u \in \mathbb{R}^d$), with matrix
$\begin{pmatrix} 1 & 0 \\ -2 e^{2t} u & e^{2t} I_d \end{pmatrix}$.
Intersecting with $\mathrm{GL}_{d+1}(\mathbb{Z})$ forces $e^{2t} = 1$
($t = 0$) and $-2 u \in \mathbb{Z}^d$, i.e., $u \in (\frac{1}{2}\mathbb{Z})^d$,
giving $\Gamma_{\mathrm{full}} = \{I + \operatorname{ad}(u) : u \in (\frac{1}{2}\mathbb{Z})^d\}$.
The level-$2$ congruence $\gamma \equiv I_{d+1} \pmod 2$ forces
$-2 u \equiv 0 \pmod 2$, i.e., $u \in \mathbb{Z}^d$, which is precisely
$\Gamma_{\mathbb{G}_m^d}$. Since
$(I + \operatorname{ad}(u))(\mu(s)) = \mu(s + u)$, the exponential map
$s \mapsto (e^{2\pi i s_1}, \dots, e^{2\pi i s_d})$ identifies
$\Gamma_{\mathbb{G}_m^d} \backslash X \xrightarrow{\sim} \mathbb{G}_m^d(\mathbb{C})$
(and $s \mapsto (e^{4\pi i s_1}, \dots, e^{4\pi i s_d})$ identifies
$\Gamma_{\mathrm{full}} \backslash X \xrightarrow{\sim} \mathbb{G}_m^d(\mathbb{C})$
with `Index = 1`).

A $\mathbb{Q}$-Lie subalgebra $U \subseteq \mathfrak{g}$ meets $X$ iff
$U$ contains some $-e_0/2 + q$ ($q \in \mathbb{Q}^d$); since
$[e_0, \cdot] = 2 \cdot \operatorname{id}$ on $\mathfrak{g}_2$, any
such $U$ has the form $\mathbb{Q}(-e_0/2 + q) \oplus W$ for a
$\mathbb{Q}$-subspace $W \subseteq \mathfrak{g}_2$, whose image under
$s \mapsto e^{2\pi i s}$ is precisely the torsion coset
$(e^{2\pi i q_1}, \dots, e^{2\pi i q_d}) \cdot \exp(2\pi i W_{\mathbb{C}}) = \zeta \cdot T$.
Conversely, every torsion coset arises in this way.

### 1.3 Step 3: Model-free `L13675` count and 4-step `L13676` height bridge

- **Model-free count (`L13675`):** Applying `L13675`
  (`MixedShimuraBounds.EffectiveBound`) to
  $(D + 1, D_{\mathrm{dat}}, \mu_0, \Gamma_{\mathrm{full}})$ with
  $s = D + 1$ (`Index = 1`) bounds the number of optimal subvarieties
  of any closed $V \subseteq \mathbb{G}_m^D(\mathbb{C})$ cut out in
  Fourier weight $\le \delta$ by $\operatorname{ack}(26, \delta + D + 2)$.
  Under $\Gamma_{\mathrm{full}}$, `IsForm` invariance under
  $u \in (\frac{1}{2}\mathbb{Z})^D$ requires $\chi \in (2\mathbb{Z})^D$,
  so each monomial $z^e = \prod (e^{4\pi i s_j})^{e_j} = e^{-2\pi i (-2 e) \cdot s}$
  has Fourier index $\chi = -2 e$ (`HeightAtMost delta chi` iff
  $\|e\|_\infty \le \lfloor \delta/2 \rfloor$). For
  $C'_d \subset \mathbb{G}_m^{d+2}$ ($D = d + 2$), the defining
  equations $z_1 - 2 = 0$, $z_2 - 3 = 0$, and
  $z_{j+3} - a_j z_3 - b_j = 0$ ($1 \le j \le d - 1$) involve only
  monomials $e \in \{0, 1\}^{d+2}$, hence $\chi \in \{0, -2\}^{d+2}$,
  so `CutOutInWeight` holds at **$\delta_w = 2$ uniformly for all
  parity words $w$ of arbitrary length $L$**, giving the uniform count
  $\le \operatorname{ack}(26, 2 + (d + 2) + 2) = \operatorname{ack}(26, d + 6)$.

- **4-step existential-model height bridge (`L13676`):** Applying
  `L13676` (`MixedShimuraBounds.Models.Heights`) at
  $(D + 1, D_{\mathrm{dat}}, \mu_0, N = 2, s = D + 2)$ yields
  $\Lambda \le \Gamma_{\mathbb{G}_m^D}$ (since $\gamma \equiv I_{D+1} \pmod 2$)
  of index $\le R := \operatorname{ack}(26, D + 3)$ and a projective
  model $\theta = (\theta_0, \dots, \theta_{r-1})$ ($r \le R$) of
  $\Lambda \backslash X$, transferring heights to standard
  $\mathbb{G}_m^D$ coordinates in four explicit steps:
  1. *Global monomiality:* In `Model.form` at $\mu_1 = \mu_0$, each
     $f_i$ satisfies `IsForm D_dat mu_0 Lambda k chi_i f_i` with
     `HeightAtMost R chi_i`. On our datum ($J_0 = 0, \mathfrak{g}_1 = 0, D.u = 0$),
     `IsForm.index` forces $f_i(B_0(\mu(s))) = c_i e^{-2\pi i \chi_i \cdot s}$
     for a constant $c_i \in \mathbb{C}$. By `Model.ne`, some
     $c_{i_0} \neq 0$; since $e^{-2\pi i \chi_{i_0} \cdot s}$ is
     nowhere vanishing on $X$, the projective scaling factor is
     nowhere vanishing, so
     $\theta(\mu(s)) = [c_0 e^{-2\pi i \chi_0 \cdot s} : \dots : c_{r-1} e^{-2\pi i \chi_{r-1} \cdot s}]$
     holds globally on $X$.
  2. *Dual-lattice recovery:* By `Model.sep`,
     $\theta(\mu(s)) = \theta(\mu(s')) \iff s - s' \in \Lambda$
     (viewing $\Lambda \le \mathbb{Z}^D$), so
     $\{\chi_i - \chi_j : c_i c_j \neq 0\}$ spans the dual lattice
     $\Lambda^\vee \supseteq \mathbb{Z}^D$ over $\mathbb{Z}$. Effective
     integer linear algebra (Hermite/Smith normal form) writes every
     standard basis vector $e_m \in \mathbb{Z}^D$ as
     $e_m = \sum_a n_{m, a}(\chi_{i_a} - \chi_{j_a})$ with explicitly
     bounded integer exponents $|n_{m, a}| \le E(D, R)$, yielding the
     exact coordinate inversion

     $$
     z_m = e^{2\pi i s_m} = \prod_a \left(\frac{\theta_{j_a}(\mu(s)) / c_{j_a}}{\theta_{i_a}(\mu(s)) / c_{i_a}}\right)^{n_{m, a}} \qquad (1 \le m \le D).
     $$

  3. *Algebraizing $c_i / c_j$ via `Eqns` at $U_0 = \mathbb{Q} e_0$:*
     The 1-dimensional $\mathbb{Q}$-Lie subalgebra
     $U_0 := \mathbb{Q} e_0$ has generator height $\omega = 1$ and
     meets $X$ at the single point $\{\mu_0\}$ ($s = 0$). Applying
     `Eqns` at $\omega = 1$ cuts out $\theta(\mu_0) = [c_0 : \dots : c_{r-1}]$
     via `CutOutOverIntegers (ack 26 (D + 4))`. Effective
     0-dimensional elimination bounds the algebraic degree and Weil
     height of every ratio $c_i / c_j$ ($c_j \neq 0$) by an explicit
     function of $D$. Substituting Step 2's Laurent monomials into the
     affine-linear equations of $C'_d$ and clearing denominators gives
     an explicit `CutOutOverIntegers b_w C'_d` representation in
     $\theta$.
  4. *Extracting seed heights from `HeightsAtMost`:* Since
     $\Gamma_{\mathbb{G}_m^D} \ge \Lambda$, `HeightsAtMost` cuts out
     every 0-dimensional optimal point $W = \{P(x)\} \subset C'_d$ via
     `CutOutOverIntegers (ack 26 (b_w + D + 3))` in $\theta$.
     Effective 0-dimensional elimination bounds the algebraic degree and
     Weil height of every ratio $\theta_j(P(x))/\theta_i(P(x))$, hence
     via Steps 2–3 of $z_3(P(x)) = y_{t_0}(x) = x + 1$, hence of
     $x \in \overline{\mathbb{Q}}$.

### 1.4 Step 4: Divisor criterion on post-gap Collatz curves and 2D surfaces

In shifted coordinate $y = x + 1$, write $y_t(y) = a_t y + b_t$
($a_0 = 1, b_0 = 0$) with root $r_t := -b_t / a_t \le 0$. On an odd
step ($w_t = 1$), $a_{t+1} = \frac{3}{2} a_t$ and
$b_{t+1} = \frac{3}{2} b_t$, so $r_{t+1} = r_t$ (unchanged; three
consecutive odd-run iterates satisfy $z_1 z_3 z_2^{-2} = 1$). On an
even step ($w_t = 0$), $a_{t+1} = a_t / 2 > 0$ and
$b_{t+1} = (b_t + 1)/2$, so $r_{t+1} = r_t - 1/a_t < r_t$. Because at
least one even step occurs strictly between $t_{j-1}$ and $t_j$ for
every $1 \le j \le d - 1$, the roots satisfy
$0 = r_{t_0} > r_{t_1} > \dots > r_{t_{d-1}}$.

If a nontrivial character
$2^a 3^b \prod_{j=0}^{d-1} (a_{t_j} y + b_{t_j})^{e_j} \equiv \zeta \in \mu_\infty$
held identically on $C'_d$, taking divisors on $\mathbb{P}^1$ gives
$\sum_{j=0}^{d-1} e_j [r_{t_j}] - (\sum_{j=0}^{d-1} e_j)[\infty] = 0$,
forcing $e_0 = \dots = e_{d-1} = 0$ by pairwise distinctness of
$r_{t_j}$, and then $2^a 3^b = \zeta$ forces $a = b = 0$. Hence $C'_d$
lies in no proper torsion coset (special hull $\mathbb{G}_m^{d+2}$,
defect $\delta(C'_d) = d + 1$). Any seed $x \in \overline{\mathbb{Q}}$
(with $y_{t_j}(x) \neq 0$ for all $j$) admitting two multiplicatively
independent relations modulo $\langle \mu_\infty, 2, 3 \rangle$ puts
$P(x) = (2, 3, y_{t_0}(x), \dots, y_{t_{d-1}}(x))$ into a torsion coset
$S$ of dimension $\le d$, making $\{P(x)\}$ a 0-dimensional optimal
(atypical) subvariety ($\delta(\{P(x)\}) \le d < d + 1 = \delta(C'_d)$).
Step 3 yields Clause (a2). Clause (a3) follows identically on a 2D
surface $V \subset \mathbb{G}_m^d$ ($d \ge 5$) via the divisor
criterion on $\mathbb{P}^2$ for pairwise distinct zero lines, with
codimension-$\ge 3$ subtori giving $2 + (d - 3) - d = -1 < 0$.

## 2. Proof of Clause (b) (`L13671` Kummer lift at $k = 2$ and sharp $k \ge 3$ wall)

### 2.1 Clause (b1): Degree-$4$ Kummer lift at $k = 2$

Write $\Gamma_{\{2,3\}} = \{\pm 1\} \times 2^{\mathbb{Z}} \times 3^{\mathbb{Z}}$.
Since $(-1)^4 = 1$, $[\Gamma_{\{2,3\}} : \Gamma_{\{2,3\}}^4] = 2 \cdot 4 \cdot 4 = 32$,
partitioning $\Gamma_{\{2,3\}}^2$ into $32^2 = 1024$ cosets
$u = \varepsilon_1 2^{r_1} 3^{s_1} X^4$,
$v = \varepsilon_2 2^{r_2} 3^{s_2} Y^4$ ($X, Y \in \Gamma_{\{2,3\}} \subset K^\times$).
For each coset, put $\alpha := a \varepsilon_1 2^{r_1} 3^{s_1} / c \in K^\times$
and $\beta := b \varepsilon_2 2^{r_2} 3^{s_2} / c \in K^\times$. Each
solution $(u, v)$ yields $4$ distinct affine $K$-points
$(\pm X, \pm Y)$ on $C_{\alpha, \beta} : \alpha X^4 + \beta Y^4 = 1$.

Over $k = \overline{K}$ ($\operatorname{char} k = 0$) with $N = 2$ and
$\sigma = \max(4, D)$, $C_{\alpha, \beta}$ is cut out by a single
degree-$4$ polynomial (`CutOutInWeight sigma`). Its projective closure
$\overline{C}_{\alpha, \beta} : \alpha X^4 + \beta Y^4 - Z^4 = 0$
has Jacobian $(4\alpha X^3, 4\beta Y^3, -4 Z^3)$, vanishing only at
$(0, 0, 0)$, so $\overline{C}_{\alpha, \beta}$ is a smooth irreducible
plane quartic of genus $g = (4 - 1)(4 - 2)/2 = 3 \ge 2$ (very ample
canonical bundle $\omega \cong \mathcal{O}(1)$). Thus every
irreducible subvariety $Z \subseteq C_{\alpha, \beta}$ (either
$C_{\alpha, \beta}$ itself or a 0-dimensional point) satisfies
`GeneralType`. Applying `L13671.Count` to each coset gives
$\# C_{\alpha, \beta}(K) \le \operatorname{ack}(23, \sigma + 1)$;
dividing by $4$ and summing over $1024$ cosets yields
$\le 256 \cdot \operatorname{ack}(23, \sigma + 1)$. The general rank-$r$
group $\Gamma$ with $w$ roots of unity has index
$[\Gamma : \Gamma^4] = \gcd(w, 4) 4^r \le w 4^r$, yielding the general
bound identically.

### 2.2 Clause (b2): Sharp $k \ge 3$ projective-line wall

For any $k \ge 3$, $d \ge 1$, and $\alpha_1, \dots, \alpha_k \in K^\times$,
restrict $S_d : \sum_{i=1}^k \alpha_i X_i^d = Z^d \subset \mathbb{P}^k_{\overline{K}}$
to $\{X_4 = \dots = X_k = 0\}$:
$\alpha_1 X_1^d + \alpha_2 X_2^d + \alpha_3 X_3^d - Z^d = 0$. Choosing
any $d$-th roots $\omega_1^d = -\alpha_1 / \alpha_2$ and
$\omega_2^d = \alpha_3$ over $\overline{K}$, the $d^2$ projective lines
$\{[\lambda : \omega_1 \lambda : \mu : \omega_2 \mu : 0 : \dots : 0]\}$
lie identically on $S_d$. The three disjoint pairings
$\{(1, 2), (3, 0)\}$, $\{(1, 3), (2, 0)\}$, and $\{(2, 3), (1, 0)\}$
yield $3 d^2$ distinct projective lines $\mathbb{P}^1_{\overline{K}} \subset S_d$
(including $\mathbb{Q}$-rational lines $(t, -t, 1, 1)$ when signs
cancel), each of genus $0$, violating `GeneralType` in `L13671.Count`.
Under `L13671.Lang`, residual genus-$0$ or positive-rank genus-$1$
special subvarieties $Z \subset S_d$ can still carry infinitely many
$K$-points, so ruling out infinitely many $\{2, 3\}$-unit lifts on $Z$
requires a multiplicative-torus theorem. $\square$
