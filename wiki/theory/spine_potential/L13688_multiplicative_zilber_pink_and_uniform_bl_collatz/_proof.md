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
updated: 2026-12-08T22:53:40Z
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

Thus `LieLattice (d + 1)` holds, and all four conjuncts of
`MixedShimuraBounds.Small D (d + 1)` hold at $n = s = d + 1 \ge 2$:
(i) $n = d + 1 \le s$; (ii) $\max |c_{ijk}| = 2 \le d + 1 = s$;
(iii) `HeightAtMost s D.w` holds for $D.w = e_0$ (entries in $\{0, 1\}$,
denominators $1 \le s$); and (iv) $D.u = 0 \le \operatorname{span}_{\mathbb{Q}}\{0\}$
trivially. Taking $w = e_0$,
$\operatorname{ad}(w) = \operatorname{diag}(0, 2, \dots, 2)$ satisfies
$\operatorname{ad}(w)(\operatorname{ad}(w) - 1)(\operatorname{ad}(w) - 2) = 0$
with $\mathfrak{g}_0 = \mathbb{Q} e_0$, $\mathfrak{g}_1 = 0$, and
$\mathfrak{g}_2 = \bigoplus_{j=1}^d \mathbb{Q} e_j$. Under the
**ambient** Killing form $B_{\mathfrak{g}}(X, Y) = \operatorname{tr}(\operatorname{ad}(X)\operatorname{ad}(Y))$,
we have $B_{\mathfrak{g}}(e_0, e_0) = \sum_{j=1}^d 2^2 = 4 d > 0$, so
the Killing-orthogonal complement *inside grade zero*,
$(\mathbb{Q} e_0)^{\perp_{B_{\mathfrak{g}}}} \cap \mathfrak{g}_0$,
vanishes; hence centrality on $\mathfrak{g}_0^{\perp_{B_{\mathfrak{g}}}} \cap \mathfrak{g}_0$
and `Pure D 0` hold vacuously. With
$D.u = 0$, $J_0 = 0$, $\mu_0 = -e_0 / 2$, and any
$s = \sum_{j=1}^d s_j e_j \in \mathfrak{g}_{2, \mathbb{C}}$, we have
$[s, e_0] = -2 s$ and $\operatorname{ad}(s)^2 = 0$, whence

$$
\mu(s) = \bigl(1 + \operatorname{ad}(s)\bigr)\!\left(-\frac{e_0}{2}\right) = -\frac{e_0}{2} - \frac{1}{2}[s, e_0] = -\frac{e_0}{2} + s.
$$

### 1.2 Step 2: Arithmetic group via `IsAut`, level-$2$ congruence, and torsion cosets

By `MixedShimura.IsAut`, an invertible real matrix
$a \in \mathrm{GL}_{d+1}(\mathbb{R})$ satisfies `IsAut D mu_0 a` iff
$a$ preserves the Lie bracket ($a \operatorname{ad}(x) = \operatorname{ad}(a x) a$),
fixes $\mathfrak{g}_2 = \bigoplus_{j=1}^d \mathbb{R} e_j$ pointwise
($a e_j = e_j$ for $1 \le j \le d$), and preserves $X$. Writing
$a e_0 = c e_0 + v$ ($c \in \mathbb{R}, v \in \mathfrak{g}_{2, \mathbb{R}}$),
bracket preservation on $[e_0, e_j] = 2 e_j$ gives
$2 e_j = a([e_0, e_j]) = [c e_0 + v, e_j] = 2 c e_j$ (since $[v, e_j] = 0$),
forcing $c = 1$ identically. Thus every $a$ satisfying `IsAut` has the
exact block form $a = \begin{pmatrix} 1 & 0 \\ v & I_d \end{pmatrix} = I + \operatorname{ad}(-v/2)$
($v \in \mathbb{R}^d$), which automatically preserves $X$ via
$a(-e_0/2 + s) = -e_0/2 + (s - v/2)$. Intersecting with
$\mathrm{GL}_{d+1}(\mathbb{Z})$ forces $v \in \mathbb{Z}^d$, i.e.,
$u := -v/2 \in (\frac{1}{2}\mathbb{Z})^d$, giving
$\Gamma_{\mathrm{full}} = \{I + \operatorname{ad}(u) : u \in (\frac{1}{2}\mathbb{Z})^d\}$
with `Index = 1` (single coset representative $I$). The level-$2$
congruence $\gamma \equiv I_{d+1} \pmod 2$ forces $v \in (2\mathbb{Z})^d$,
i.e., $u \in \mathbb{Z}^d$, which is precisely $\Gamma_{\mathbb{G}_m^d}$. Since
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

  3. *Algebraizing $c_i / c_j$ via `Eqns` at $U_0 = \mathbb{Q} e_0$, cone
     Rabinowitsch, and primitive element $\eta$:* The 1-dimensional
     $\mathbb{Q}$-Lie subalgebra $U_0 := \mathbb{Q} e_0$ has generator
     height $\omega = 1$ and meets $X$ at the single point $\{\mu_0\}$
     ($s = 0$). Applying `Eqns` at $\omega = 1$ yields
     `CutOutOverIntegers (ack 26 (D + 4))` for the orbit
     $\Lambda \cdot \mu_0$ (whose image in $\Lambda \backslash X$ is
     the single projective point $\theta(\mu_0) = [c_0 : \dots : c_{r-1}]$),
     providing an algebraic parameter $\eta_0$ (`AlgebraicOfSize B_0`)
     and integer polynomials $\mathcal{E}_0 \subset \mathbb{Z}[T, X_0, \dots, X_{r-1}]$
     cutting out $\theta(\mu_0)$ *inside* $\operatorname{cone}(\theta, X)$
     (requiring every $P \in \mathcal{E}_0$ to vanish on all scalar multiples
     $s \cdot x$, $s \in \mathbb{C}^\times$, i.e., every homogeneous component
     $P_d(\eta_0, x) = 0$ in the $X$-variables for $0 \le d \le B_0$).
     By `Model.eqn`, $\operatorname{cone}(\theta, X)$ is defined by
     $\forall P \in \mathcal{E}_{\mathrm{cone}},\, P(\zeta, x) = 0$ together
     with the existential nonvanishing condition
     $\exists Q \in \mathcal{X}_{\mathrm{cone}},\, Q(\zeta, x) \neq 0$
     (with finitely many $Q \in \mathcal{X}_{\mathrm{cone}}$ by `SizeAtMost R`).
     On each chart $Q \in \mathcal{X}_{\mathrm{cone}}$ separately in the affine
     slice $x_{i_0} = 1$ ($c_{i_0} \neq 0$), impose
     $P(\zeta, x) = 0$ ($\forall P \in \mathcal{E}_{\mathrm{cone}}$),
     $y Q(\zeta, x) - 1 = 0$ (single Rabinowitsch variable $y$), and the
     homogeneous components $P_d(\eta_0, x) = 0$ ($\forall P \in \mathcal{E}_0,
     0 \le d \le B_0$, imposing the relative cone equations on all scalar
     representatives). Because $y = 1/Q(\zeta, x)$ is uniquely determined by
     $x$, each chart system has solution set equal to the restriction of the
     singleton $\{x : x_i = c_i/c_{i_0}\}$ to $\{Q(\zeta, x) \neq 0\}$ (hence
     either empty or $0$-dimensional), and the finite union over
     $Q \in \mathcal{X}_{\mathrm{cone}}$ recovers the unique point
     $x_i = c_i / c_{i_0}$; effective 0-dimensional elimination over
     $\mathbb{Q}(\zeta, \eta_0)$ on each chart separately (taking the maximum
     bound across nonempty charts) bounds
     the algebraic degree and Weil height of every ratio $c_i / c_{i_0}$
     (and hence every $\kappa_m := \prod_a (c_{i_a} / c_{j_a})^{n_{m, a}}$)
     by an explicit function of $D$. By the effective Primitive Element
     Theorem, the number field $F := \mathbb{Q}(\{c_i / c_{i_0}\})$ is
     generated by a single primitive element $\eta \in F$ satisfying
     `AlgebraicOfSize b_1 eta` with each $\kappa_m \in \mathbb{Q}[\eta]$
     of bounded degree and rational height. Substituting Step 2's
     Laurent monomials
     $z_m = \kappa_m(\eta)\prod_a (\theta_{j_a}/\theta_{i_a})^{n_{m, a}}$
     into the rational affine-linear equations of $C'_d$ and clearing
     rational denominators and monomial denominators $\theta_{i_a}$
     (none of which vanishes on $\operatorname{cone}(\theta, X)$ since
     $c_{i_a} \neq 0$ in Step 1) yields homogeneous integer polynomials
     in $\mathbb{Z}[T, X_0, \dots, X_{r-1}]$ evaluated at $T = \eta$,
     which is literally `CutOutOverIntegers D mu_0 theta b_w C'_d`
     (respecting `L13676`'s `AlgebraicOfSize b_w eta` parameter).
  4. *Extracting seed heights from `HeightsAtMost` over the finite fiber:*
     Since $\Lambda \le \Gamma_{\mathbb{G}_m^D}$ (`Index <= R`),
     `HeightsAtMost` cuts out every 0-dimensional optimal orbit
     $W = \Gamma_{\mathbb{G}_m^D} \cdot \mu_x \subset C'_d$ (representing
     $P(x) \in \Gamma_{\mathbb{G}_m^D} \backslash X \cong \mathbb{G}_m^D(\mathbb{C})$)
     via `CutOutOverIntegers (ack 26 (b_w + D + 3))` in $\theta$
     (with algebraic parameter $\eta_W$ and polynomial set $\mathcal{E}_W$).
     In $\Lambda \backslash X$, the image $\theta(W)$ is a finite fiber
     of cardinality $\le [\Gamma_{\mathbb{G}_m^D} : \Lambda] \le R$.
     As in Step 3, for each $Q \in \mathcal{X}_{\mathrm{cone}}$ separately in
     the affine slice $x_{i_0} = 1$, impose $P(\zeta, x) = 0$
     ($\forall P \in \mathcal{E}_{\mathrm{cone}}$), $y Q(\zeta, x) - 1 = 0$,
     and every homogeneous component $P_d(\eta_W, x) = 0$ in the $X$-variables
     ($\forall P \in \mathcal{E}_W$, enforcing the relative cone equations on
     all scalar representatives). Each chart yields an empty or $0$-dimensional
     system over $\mathbb{Q}(\zeta, \eta_W)$ whose finite union over
     $Q \in \mathcal{X}_{\mathrm{cone}}$ is precisely the finite fiber
     $\theta(W)$ (in $x_{i_0} = 1$). Effective 0-dimensional elimination on
     each chart separately bounds the algebraic degree and Weil
     height of every ratio $\theta_j(\mu_x)/\theta_{i_0}(\mu_x)$, hence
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
Step 3 yields Clause (a2). For Clause (a3), let
$V \subset \mathbb{G}_m^d$ ($d \ge 5$) be parameterized by $d$
**non-constant** affine-linear forms $\ell_1, \dots, \ell_d$ on
$\mathbb{A}^2_{u, v}$ with pairwise distinct affine zero lines (hence
all distinct from the line at infinity $W = 0$ in $\mathbb{P}^2$;
requiring non-constancy is essential since $(1, u, v, u + 1, v + 1)$ has
$5$ distinct lines in $\mathbb{P}^2$ yet lies in the proper torsion
coset $\{z_1 = 1\}$). The divisor criterion on $\mathbb{P}^2$ forces
every multiplicative relation $\prod_{j=1}^d \ell_j^{e_j} \equiv \zeta$
to have $e_1 = \dots = e_d = 0$, so $V$ lies in no proper torsion coset
($\delta(V) = d - 2$). Because $V$ is a 2-dimensional affine-linear
subspace in $(z_1, \dots, z_d)$, eliminating $(u, v)$ cuts $V$ out in
$\mathbb{G}_m^d$ by $d - 2$ affine-linear equations (Fourier index
$\chi \in \{0, -2\}^d$, uniform weight $\delta = 2$), so `L13675` at
$s = d + 1$ bounds the number of optimal subvarieties of $V$ by
$\operatorname{ack}(26, 2 + (d + 1) + 1) = \operatorname{ack}(26, d + 4)$.
Every intersection with a codimension-$\ge 3$ torsion coset is atypical
($2 + (d - 3) - d = -1 < 0$), and while *0-dimensional* codimension-2
intersections are typical, any *excess (1-dimensional)* intersection
with a codimension-2 torsion coset is also atypical
($1 > 2 + (d - 2) - d = 0$; e.g., $(u, u + v - 1, u + 2(v - 1), v, v + 1)$
has pairwise distinct affine zero lines yet meets the codimension-2
subtorus $\{z_1 = z_2 = z_3\}$ along the curve $\{v = 1\}$) and is
likewise covered by the at most $\operatorname{ack}(26, d + 4)$ optimal
subvarieties.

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
(with homogeneous coordinates $[X_1 : X_2 : \dots : X_k : Z]$) to
$\{X_4 = \dots = X_k = 0\}$:
$\alpha_1 X_1^d + \alpha_2 X_2^d + \alpha_3 X_3^d - Z^d = 0$. Choosing
any $d$-th roots $\omega_1, \omega_2 \in \overline{K}$ with
$\omega_1^d = -\alpha_1 / \alpha_2$ and $\omega_2^d = \alpha_3$ (working
strictly over $\overline{K}$; note that over $K$ itself, $S_d$ may have
no $K$-points at all, e.g., $K = \mathbb{Q}, k = 3, d = 2, \alpha_i = -1$),
the $d^2$ projective lines
$$\{[\lambda : \omega_1 \lambda : \mu : 0 : \dots : 0 : \omega_2 \mu] : [\lambda : \mu] \in \mathbb{P}^1_{\overline{K}}\}$$
(with $k - 3$ zeros in $X_4, \dots, X_k$ and $\omega_2 \mu$ in the final
$Z$ coordinate) lie identically on $S_d$. The three disjoint coordinate
pairings $\{(X_1, X_2), (X_3, Z)\}$, $\{(X_1, X_3), (X_2, Z)\}$, and
$\{(X_2, X_3), (X_1, Z)\}$ yield $3 d^2$ distinct projective lines
$\mathbb{P}^1_{\overline{K}} \subset S_d$ over $\overline{K}$ (giving
$\mathbb{Q}$-rational lines such as $[t : -t : 1 : 0 : \dots : 0 : 1]$
only for special coefficients satisfying $\alpha_1 + (-1)^d \alpha_2 = 0, \alpha_3 = 1$).
Each line has genus $0$, so the `GeneralType` hypothesis of
`L13671.Count` fails identically on $S_d$ (while the lines themselves
have cancelling proper subsums). Under `L13671.Lang`, residual
genus-$0$ or positive-rank genus-$1$ special subvarieties
$Z \subset S_d$ can still carry infinitely many $K$-points, so ruling
out infinitely many nondegenerate $\{2, 3\}$-unit lifts on $Z$ requires
a multiplicative-torus theorem. $\square$
