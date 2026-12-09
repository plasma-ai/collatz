---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof
desc: |
  Complete proof of L13726: 3-adic compressed-forest mass bound for
  differential transcendence, Puiseux/compact-group proof of dilate
  independence at R < 1, Polya-Kronecker/Gamma-law singularity dichotomy and
  self-contained p-closedness exclusion of explicit rational first-order
  ODEs, numerical support-redistribution and smooth-denominator U_d
  ceilings, single-scale Rauzy-graph complexity exclusion, and signed
  literal Pade-kernel certificate.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T21:40:00Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|..]]

***

## Setup

Let $q := 2/3$, $\ell := \ln(3/2)$, $\alpha := \log_2 3 = 1.584962500721...$,
and $\sigma := \alpha - 1$. On a positive integer shortcut Collatz orbit
$(x_t)_{t \ge 0}$ with even times $t_0 < t_1 < \dots$, $E(T) := \#\{j : t_j < T\}$,
$e(T) := 1 + E(T)$, and $S := \{0\} \cup \{t_j : j \ge 0\}$, define

$$
F(X) := x_0 + 1 + \sum_{j \ge 0} 3^j X^{t_j} \in \mathbb{Z}[\![X]\!], \qquad
G(X) := \sum_{n \ge 0} 3^{E(n)} X^n = \frac{1 + 2 X(F(X) - x_0 - 1)}{1 - X}.
$$

Every positive integer orbit has infinitely many even times (otherwise
$v_2(x_t + 1)$ would drop by $1$ forever) and satisfies $F(q) = 0$ in
$\mathbb{Q}_2$. Put $a := \liminf E(n)/n$, $b := \limsup E(n)/n$, and
$R := 3^{-b} \in [1/3, 1]$ (the radius of convergence of $G$, and of $F$
when $R < 1$). A supercritical orbit obeys
$\liminf_{T \to \infty}(T - E(T))/T > 1/\alpha$, ensuring $F(u) < \infty$
at some real $u \in (q, 1)$ and finite real phase $\lambda := F(q)$.

---

## Proof of (a): differential transcendence and formal dilate independence

### Part (a1): compressed-forest $3$-adic mass bound

Pass to the Euler derivation $\Theta := X\, d/dX$, which is linked to $d/dX$
by an invertible triangular transformation over $\mathbb{Q}(X)$. Choose a
nonzero $P(X, Y_0, \dots, Y_m) \in \mathbb{Z}[X, Y_0, \dots, Y_m]$ of
minimum total $Y$-degree $D \ge 1$ annihilating
$(F, \Theta F, \dots, \Theta^m F)$, and set
$Q_i := P_{Y_i}(X, F, \dots, \Theta^m F) \in \mathbb{Z}[\![X]\!]$. By
minimality of $D$ and characteristic zero, some $Q_i \not\equiv 0$; let
$b_0 \ge 0$ be the minimal $X$-order across all $Q_i$, so
$A(Z) := \sum_{i = 0}^m ([X^{b_0}] Q_i) Z^i \in \mathbb{Z}[Z] \setminus \{0\}$.
For all large $n$, $A(t_n) \ne 0$ and
$s_n := v_3(A(t_n)) = O_P(\ln(2 + t_n)) = o(n)$.

Split $F = F_{< n} + R_n$ with $R_n = \sum_{j \ge n} 3^j X^{t_j}$. Taylor
expansion via integer Hasse derivatives puts every quadratic-or-higher term
in $R_n$ (and the difference from replacing $F_{< n}$ by $F$ inside $P_{Y_i}$)
inside $3^{2 n}\mathbb{Z}[\![X]\!]$. For $2 n \ge n + s_n + 1$, extracting
$[X^{t_n + b_0}]$ modulo $3^{n + s_n + 1}$ yields
$3^n A(t_n) \not\equiv 0 \pmod{3^{n + s_n + 1}}$. Hence some monomial of
$P(X, F_{< n}, \dots, \Theta^m F_{< n})$ survives at degree $t_n + b_0$ with
$3$-adic valuation $\le n + s_n$. Dropping factors where $C_0$ is selected
supplies $1 \le k \le D$, $0 \le j_1, \dots, j_k < n$, and
$0 \le a_0 \le \deg_X P$ with

$$
t_n + b_0 = a_0 + \sum_{\nu = 1}^k t_{j_\nu}, \qquad
\sum_{\nu = 1}^k j_\nu \le n + s_n. \tag{1}
$$

Fix large $J$ so (1) holds, $A(t_i) \ne 0$, and $t_i > b_0$ for all $i > J$.
Expanding (1) recursively from root $n > J$ while retaining only children
$> J$ builds a finite rooted tree $\mathcal{T}$ of size $M := |\mathcal{T}|$.
With $C_J := 1 + \deg_X P + D t_J$, telescoping gives $t_n \le C_J M$, and
weighting nodes by $w(i) := i - J \ge 1$ yields

$$
n - J \ge M - \sum_{i \in \mathcal{T}} (s_i - J + 1)_+. \tag{2}
$$

If $d := \deg A = 0$, the loss vanishes for $J > v_3(A)$. If $d \ge 1$ with
leading coefficient $a_d \ne 0$, set
$m_h := \lceil (h - v_3(a_d))/d \rceil \ge 1$ and $L_h := 3^{m_h}$
($h > v_3(a_d)$); Lagrange interpolation on $d + 1$ distinct classes mod
$L_h$ yields $a_d = \sum_{r = 0}^d A(t^{(r)}) / \prod_{u \ne r}(t^{(r)} - t^{(u)})$
with every summand having $3$-adic valuation $> v_3(a_d)$, contradiction, so
$3^h \mid A(t)$ occupies at most $d$ residue classes mod $L_h$. Assign each
node $i \in \mathcal{T}$ positive mass $m(i) := t_i - b_0 > 0$: by (1),
$m(i) - m(j'_1) \ge 1$ at unary nodes and
$m(i) - \sum_{\nu = 1}^r m(j'_\nu) = a_0 + \sum_{\mathrm{disc}} t_j + (r - 2) b_0 \ge 0$
at branching nodes ($r \ge 2$). For each $h \ge J$ and admissible class
$r_0 \bmod L_h$, form the compressed forest $\mathcal{F}$ on marked nodes
with $s_u \ge h$ and $t_u \equiv r_0 \pmod{L_h}$. Every unary edge of
$\mathcal{F}$ drops mass by $\ge L_h \ge 3^{-v_3(a_d)/d} 3^{h/d}$, and every
leaf obeys $3^h \le |A(t_u)| \ll_A (1 + t_u)^d$, so
$m(u) \gg_{A, b_0} 3^{h/d}$. Telescoping $m$ across $\mathcal{F}$ gives
$\#\mathrm{leaves}(\mathcal{F}) + \#\mathrm{unary}(\mathcal{F}) + \#\mathrm{branching}(\mathcal{F}) = O_{A, b_0}(t_n 3^{-h/d})$.
Summing over $\le d$ classes and $h \ge J$ bounds the loss in (2) by
$K_{A, b_0} t_n 3^{-J/d}$. Since $\ln(1 + t_J) = o(J)$ gives
$C_J 3^{-J/d} \to 0$, fixing $J$ with $K_{A, b_0} 3^{-J/d} \le 1/(2 C_J)$
turns (2) into $n - J \ge t_n / (2 C_J)$, i.e. $t_n = O(n)$. On any Collatz
orbit with $\liminf E(T)/T = 0$,
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives $\ln(1 + t_n) = O(\sqrt{n}) = o(n)$ while $\limsup t_n / n = \infty$,
proving hypertranscendence.

### Part (a2): formal dilate independence on every not eventually periodic orbit with $R < 1$

Suppose $1/3 \le R < 1$ and $P(X, F(X^{K_1}), \dots, F(X^{K_m})) = 0$ is a
nonzero relation of minimal total $Y$-degree, with smallest active dilate
$K := \min\{K_i : Y_i \text{ appears in } P\}$. Every other active
$F(X^{K_j})$ ($K_j > K$) has radius of convergence $R^{1/K_j} > R^{1/K}$,
hence is analytic on some open disk $D_{R_1}$ with $R_1 > R^{1/K}$.
Substituting them gives a minimal-degree nonzero polynomial
$Q(X, Y) = \sum_{r = 0}^d c_r(X) Y^r \in \mathcal{O}(D_{R_1})[Y]$
annihilating $F(X^K)$, irreducible over $\mathcal{M}(D_{R_1})$. Away from
the finitely many zeros of $c_d$ and the discriminant $\Delta$ in
$|X| \le R_2 \in (R^{1/K}, R_1)$, all $d$ roots are locally analytic; around
each exceptional point $\zeta$ on $|X| = R^{1/K}$, branch permutation on a
punctured disk yields a single-valued branch in $u = (X - \zeta)^{1/e}$
($1 \le e \le d$), and Cauchy's root bound
$|Y| \le 1 + \max_{r < d} |c_r(X)/c_d(X)| \ll |X - \zeta|^{-M}$ rules out
essential singularities, giving a convergent Puiseux expansion with no
logarithms. Pulling back by a local $K$-th root and transferring via
$G(X) = (1 + 2 X(F(X) - x_0 - 1))/(1 - X)$ (with $(1 - X)^{-1}$ analytic on
$|X| \le R < 1$) shows $G(X)$ has only finitely many Puiseux singularities
$\zeta_1, \dots, \zeta_s$ on $|X| = R$.

At least one singularity carries a non-analytic term $(1 - X/\zeta_j)^\nu$
with $\nu \in \frac{1}{e}\mathbb{Z} \setminus \mathbb{Z}_{\ge 0}$; let
$\nu_{\min}$ be the smallest such exponent and choose integer
$k > \max(0, -\nu_{\min} + 1)$. Subtracting all singular terms with
$\nu \le k + 1$ leaves a $C^k$ remainder on $|X| = R$ whose $n$-th
coefficient is $O(R^{-n} n^{-k})$ by integration by parts, while
$[X^n](1 - X/\zeta)^\nu = \zeta^{-n} \frac{n^{-\nu - 1}}{\Gamma(-\nu)}(1 + O(1/n))$.
With $a_0 := -\nu_{\min} - 1$, retaining the dominant singularities gives
$g_n = R^{-n} n^{a_0}(\sum_{j = 1}^L c_j z_j^n + o(1))$ with pairwise
distinct $z_j = R / \zeta_j \in S^1$ and $c_j \ne 0$.

On the compact abelian group
$K_0 := \overline{\{z^n : n \in \mathbb{Z}\}} \subseteq (S^1)^L$ (in which
$\{z^n : n \ge 0\}$ is dense), $H(y) := \sum_{j = 1}^L c_j y_j \in [0, \infty)$
is not identically zero by invertibility of the Vandermonde matrix
$(z_j^m)_{0 \le m < L, 1 \le j \le L}$. If $H(y_0) = 0$, taking
$z^{n_k} \to y_0$ and using $g_{n + 1} \le 3 g_n$ gives
$0 \le H(z^r y_0) \le (3 R)^r H(y_0) = 0$ for all $r \ge 0$, forcing
$H \equiv 0$ by forward density, contradiction. Thus $\min_{K_0} H > 0$, so
$\Phi(y) := R^{-1} H(z y)/H(y)$ is continuous on compact $K_0$ and
$\{1, 3\}$-valued, hence locally constant. Choosing $p \ge 1$ with $z^p$ in
the continuity neighborhood of $1_{K_0}$ gives $\Phi(z^p y) = \Phi(y)$, so
$g_{n + 1}/g_n = \Phi(z^n)$ is eventually $p$-periodic. Equal infinite
parity suffixes force $x_{N + p} \equiv x_N \pmod{2^k}$ for every $k \ge 1$,
hence $x_{N + p} = x_N$, making the orbit eventually periodic. Conversely,
any eventually periodic orbit has rational $F(X)$.

---

## Proof of (b): singularity dichotomy and all-orbit first-order ODE exclusion

### Part (b1): natural boundary and implicit first-order ADEs when $a = b$

Set $\Delta_m := \det(g_{i + j})_{0 \le i, j < m}$ and
$\epsilon_m := \max_{k \le 2 m} |E(k) - b k| = o(m)$. Every permutation
product in $\Delta_m$ has $3$-adic valuation
$\sum_{i = 0}^{m - 1} E(i + \pi(i)) \ge b m(m - 1) - m\epsilon_m$, so any
nonzero $\Delta_m$ obeys
$|R^{m(m - 1)} \Delta_m| \ge 3^{-m\epsilon_m} = \exp(-o(m^2))$. Analytic
continuation of $G(R X)$ across any arc of $|X| = 1$ would force
$|R^{m(m - 1)} \Delta_m| \le \exp(-c m^2)$ ($c > 0$) by Pólya's Hankel
determinant inequality (1928, *Math. Ann.* 99, Satz I), forcing
$\Delta_m = 0$ for all large $m$ and hence $G$ (and $F$) rational by
Kronecker's criterion (1881), contradicting (a1) when $R = 1$ and (a2) when
$R < 1$. The rational link transfers the natural boundary from $G$ to $F$
(even at $R = 1$, since any arc has a subarc avoiding $1$).

If $P(X, F, F') = 0$ over $\mathbb{C}$, Painlevé's first-order
determinateness theorem (1888; E. L. Ince, *Ordinary Differential Equations*,
1926, Ch. XIII §13.6, p. 311, referring to §12.5) guarantees that around
every point $X_0$ of $|X| = R$ outside the finite fixed singular locus of
$P$, the solution admits a convergent Laurent–Puiseux expansion in
$(X - X_0)^{1/k}$, continuing $F$ analytically across a neighboring arc of
$|X| = R$, contradiction.

### Part (b2): Gamma-law obstruction for $a < b$ and autonomous first-order ADEs

If $a < b$, fix $\theta \in (a / b, 1)$ and take $N \to \infty$ with
$E(N)/N \to a$. By monotonicity of $E$, every $j \in [\theta N, N]$ obeys
$[X^j] G(R X) = 3^{E(j) - b j} = O(e^{-c N})$ with
$c := \frac{1}{2}(b\theta - a)\ln 3 > 0$. By Pringsheim's theorem, $1$ is a
singularity of $f(z) := G(R z)$. If $f$ had a convergent Laurent–Puiseux
germ at $z = 1$, differentiating $r \ge 0$ times past the leading
non-analytic exponent yields $H(x) := f^{(r)}(x) \sim A(1 - x)^{-\gamma}$ as
$x \uparrow 1^-$ with $A, \gamma > 0$. The probability measures $\mu_N$
placing mass $\propto ([X^j] H) e^{-j / N}$ at $j / N$ have Laplace
transforms $H(e^{-(1 + s)/N}) / H(e^{-1 / N}) \to (1 + s)^{-\gamma}$ for all
$s \ge 0$, converging weakly (via $u = e^{-t} \in [0, 1]$ and Weierstrass
polynomial approximation) to $\mathrm{Gamma}(\gamma, 1)$, which gives
positive mass to $[\theta_1, \theta_2] \subset (\theta, 1)$ — contradicting
the $O(N^{1 + r - \gamma} e^{-c N}) \to 0$ mass on $[\theta_1, \theta_2]$.

For an autonomous ADE $P(F, F') = 0$: at $R = 1$ ($a = b = 0$), Clause (a1)
applies directly (zero-import). For $R < 1$, let $C$ be the compact
normalization of an irreducible component of $P(y, v) = 0$ carrying the
solution. Along the radial lift $\gamma : [0, R) \to C$, the meromorphic
$1$-form $\omega := dy / v$ satisfies $\gamma^*\omega = dX$ and
$\int_{[0, R)} |\omega| = R < \infty$. Since poles of $\omega$ lie at
infinite $|\omega|$-distance, $\gamma([0, R))$ stays in a compact subset of
$C \setminus \{\text{poles of } \omega\}$ and converges as $x \uparrow R$ to
a point $p \in C$ where $\omega = u^k(c_0 + \dots)\, du$
($k \ge 0, c_0 \ne 0$). Integrating gives
$X - R = \frac{c_0}{k + 1} u^{k + 1}(1 + \dots)$, inverting to a convergent
Laurent–Puiseux germ of $F$ and $G$ at $R$, contradicting (b2) (zero-import
when $a < b$) or (b1) (via Pólya–Kronecker when $a = b > 0$).

### Part (b3): all-orbit exclusion of explicit rational first-order ODEs

If $F'(X) = \mathcal{R}(X, F(X))$ over $\mathbb{C}(X, Y)$, $\mathbb{Q}$-linearity
of the coefficient system descends to $\mathcal{R} \in \mathbb{Q}(X, Y)$ and
hence $G' = \mathcal{S}(X, G)$ with $\mathcal{S} \in \mathbb{Q}(X, Y)$. At
$R = 1$, Clause (a1) already rules out every ADE; assume now $R < 1$ (though
Steps 1–2 hold for all $R$).

1. *Mod-$p$ transcendence and $p$-closedness:* For every prime $p > 3$, the
   nonzero coefficients of $F \bmod p$ are $3^j \not\equiv 0 \pmod p$ on
   $\{t_j\}$, recovering the parity sequence (up to $t = 0$). If $F \bmod p$
   were algebraic over $\mathbb{F}_p(X)$ at two distinct primes $p_1, p_2 > 3$,
   Christol's theorem (1980) and Cobham's theorem (1969) would force eventual
   periodicity of the parity sequence and hence of the positive integer orbit.
   Thus $G \bmod p$ is transcendental over $\mathbb{F}_p(X)$ for all but at
   most one prime $p > 3$, embedding $\mathbb{F}_p(X, Y) \hookrightarrow \mathbb{F}_p((X))$,
   intertwining $D := \partial_X + \mathcal{S}\partial_Y$ with $d/dX$, and
   forcing $D^p = 0$ in characteristic $p$ for almost all $p$.
2. *First-principles local structure of reduced singularities:* Resolve
   $\mathcal{F}$ on $\mathbb{P}^1 \times \mathbb{P}^1$ over $\mathbb{Q}$ to a
   smooth projective surface $\widetilde{S}$ with only reduced singularities
   (Seidenberg 1968): at each singularity $q \in \widetilde{S}(\overline{\mathbb{Q}})$,
   a saturated generator $V$ has linear part with $\lambda_1 \ne 0$ and
   $\lambda_2 / \lambda_1 \notin \mathbb{Q}_{> 0}$. On a dense open chart
   $D = h V$, Jacobson's identity $(h V)^p = h^p V^p + (h V)^{p - 1}(h) V$
   yields $V^p = f V$ with $f \in \mathcal{O}_{\widetilde{S}, q}$ for almost
   all primes $\mathfrak{p}$ of a number field $K$.
   - *No saddle-nodes ($\lambda_2 = 0$):* Recursively eliminate $v^m$ terms
     in $V(u)$ to obtain $\psi(v) \in K[\![v]\!]$ with
     $V(u - \psi(v)) \in (u - \psi(v))$. By isolation of $q$,
     $V(v) \bmod (u - \psi(v)) = a v^{k + 1} + O(v^{k + 2})$ ($a \in K^\times, k \ge 1$).
     Truncating $\psi$ at degree $k + 1$ gives a polynomial coordinate $u'$
     over $K$ with $J := (u', v^{k + 2})$ obeying $V(J) \subseteq J$ and
     $V^2(v) \in J$, hence $V^p(v) \in J$ for all $p \ge 2$. Yet comparing
     linear parts gives $f(q) \equiv \lambda_1^{p - 1} \pmod{\mathfrak{p}}$,
     so $(f V)(v) \equiv \lambda_1^{p - 1} a v^{k + 1} \not\equiv 0 \pmod J$
     for almost all $\mathfrak{p}$, contradiction.
   - *Negative rational ratio:* With $\lambda_1, \lambda_2 \ne 0$, comparing
     linear parts gives $\alpha_0^p \equiv \alpha_0 \pmod{\mathfrak{p}}$ for
     $\alpha_0 := \lambda_2 / \lambda_1$ at almost all $\mathfrak{p}$, so the
     minimal polynomial of $\alpha_0$ over $\mathbb{Q}$ splits completely mod
     almost all rational primes $p$, forcing $\alpha_0 \in \mathbb{Q}$ (simple
     pole of $\zeta_{\mathbb{Q}(\alpha_0)}$ at $s = 1$), hence
     $\lambda_2 / \lambda_1 \in \mathbb{Q}_{< 0}$.
3. *Real trajectory limit via the explicit ODE:* Write $\mathcal{S} = N / D_0$
   coprime. Along $(x, G(x))$ ($x \in [0, R)$), $G$ is real-analytic, so
   $D_0(x, G(x)) = 0 \implies N(x, G(x)) = 0$, which occurs at most finitely
   often (finitely many common zeros of coprime polynomials). For any real
   algebraic branch $y = h(x)$ defined on $(R - \delta, R)$, the real
   algebraic function $\mathcal{S}(x, h(x)) - h'(x)$ has only finitely many
   zeros and poles, so on some terminal interval $(R - \delta', R)$ it either
   vanishes identically — in which case if $G(x_0) = h(x_0)$ at any
   $x_0 \in (R - \delta', R)$ away from the finite polar locus of $\mathcal{S}$,
   Picard–Lindelöf uniqueness forces $G \equiv h$, contradicting transcendence
   of $G$ from (a2) — or has strict constant sign, permitting at most one
   crossing of $G$ with $h$ on $(R - \delta', R)$ because at any crossing
   $G'(x) - h'(x) = \mathcal{S}(x, h(x)) - h'(x)$ carries that fixed sign.
   Decomposing real algebraic curves into Puiseux branches shows every
   nonzero $f \in \mathbb{R}(\widetilde{S})$ is eventually strict-signed
   along the lifted trajectory; applying the same to the rational derivative
   $D f$ makes $f$ eventually monotone, hence convergent in $[-\infty, +\infty]$
   as $x \uparrow R$. Taking projective ratios against an eventually largest
   coordinate proves convergence to a unique $q \in \widetilde{S}(\mathbb{R})$.
   - If $q$ is regular for $\widetilde{\mathcal{F}}$, the smooth analytic
     leaf through $q$ projects onto $x$ to give a convergent Laurent–Puiseux
     germ of $G$ at $R$.
   - If $q$ is a real hyperbolic saddle ($\lambda_2 / \lambda_1 \in \mathbb{Q}_{< 0}$),
     Briot–Bouquet (1856) supplies two convergent analytic separatrices
     straightening to $\{u = 0\}, \{v = 0\}$ with
     $\dot u = u(\lambda_1 + o(1))$, $\dot v = v(\lambda_2 + o(1))$; any real
     trajectory converging to $(0, 0)$ lies on one separatrix, again giving a
     convergent Laurent–Puiseux germ of $G$ at $R$.
   - If $q$ has conjugate imaginary eigenvalues $\lambda_2 = \overline{\lambda_1}$,
     $\lambda_2 / \lambda_1 \in \mathbb{Q}_{< 0}$ forces
     $\lambda_{1, 2} = \pm i\omega$ ($\omega \in \mathbb{R}^\times$). In real
     local rational coordinates $(u, v)$ at $q$ diagonalizing the linear part,
     $\dot\theta = \omega + O(r)$ is bounded away from $0$, forcing infinitely
     many crossings of $\{v = 0\}$ and contradicting eventual constant sign of
     the rational function $v$.

   Every case contradicts (b1)–(b2).

---

## Proof of (c): numerical dilates, Mahler $U_d$ phases, and shell complexity

### Part (c1): packet-splitting, support-redistribution, and moving-scale height floor

**Packet-splitting criterion.** Let
$A(X) := F(X) P(F(X^{K_1}), \dots, F(X^{K_m})) \in \mathbb{Z}[\![X]\!]$ and
write $f_t := [X^t] F \ge 1$ on $S$. Choose the overall sign of $P$ so that
every negative monomial $N$ of $A$ is assigned a positive monomial $M$ whose
dilate weights (after dropping slots $B_0$) partition into packets $B_\ell$
summing to the weights of $N$, with $|B_0| \ge 1$ or some $|B_\ell| \ge 2$.
Map each tuple $(t_1, \dots, t_r) \in S^r$ of $N$ injectively to the tuple
$(s_1, \dots, s_u) \in S^u$ of $M$ repeating $t_\ell$ on $B_\ell$ and placing
$0$ on $B_0$; this preserves the $X$-exponent and multiplies the coefficient
magnitude by $f_0^{|B_0|} \prod_\ell f_{t_\ell}^{|B_\ell| - 1}$. Fix
$H > 2 \sum_N |c_N|$. Every tuple of $N$ with $|B_0| = 0$ and some split
packet $|B_\ell| \ge 2$ having $f_{t_\ell} > H$ uses at most $|c_N|/H$ of the
matched positive contribution of $M$; summing across all $N$ consumes $< 1/2$
at every tuple of $M$. Every remaining tuple of $N$ has either $|B_0| \ge 1$
(lying on a 1-slot-dropped proper face of $M$) or $f_{t_\ell} \le H$ on a
split packet (giving bounded $t_\ell \le t_{\max}(H)$, hence a bounded shift
$z + h$, $0 \le h \le H_0$, of a 1-slot-dropped face). Letting $\mathcal{E}$
be the finite union of these bounded translates of proper faces (plus $\{0\}$),
$|\mathcal{E} \cap [0, T]| = O_P(e(T)^d)$, and outside $\mathcal{E}$ every
coefficient of $A$ is nonnegative and retains $\ge 1/2$ of every positive
monomial contribution.

Because $A(q) = 0$ in both $\mathbb{R}$ and $\mathbb{Q}_2$, the integer tails
$R_N(A) := -\sum_{n < N} [X^n] A\cdot q^{n - N} = \sum_{n \ge N} [X^n] A\cdot q^{n - N}$
lie in $\mathbb{Z}$ (first formula has only powers of $2$ in denominator;
second lies in $\mathbb{Z}_2$). Fixing $u \in (q, 1)$ with $F(u) < \infty$
and $\kappa \in (0, 1)$ with $q^{-\kappa}(q / u) \le 1$, splitting at degree
$T$ bounds $|R_N(A)| \le B_0 = \exp(O_P(e(T)))$ uniformly on
$N \le \kappa T$. On any long gap $(a, a + L) \subseteq [0, \kappa T]$ of
$\mathcal{E}$ ($a = z + h$, $0 \le h \le H_0$, missing slot weight $K$),
$v_2(x_t + 1) \le \sigma t + O(1) < 0.6 t + O(1)$ prevents odd runs from
spanning $[L/(4 K), L/(2 K)]$, supplying $t \in S$ with
$z + K t \in (a, a + L/2]$ and $[X^{z + K t}] A \ge 1/2$. Telescoping across
$[N, a + L)$ forces $R_N(A) > 0$ on $(a, z + K t]$ once
$L \gg \ln(2 B_0)$. Setting $W := \lceil \log_3(2 B_0 + 1) \rceil = O_P(e(T))$,
any coefficient-free window $[N, N + W)$ with $R_N(A) > 0$ satisfies
$2^W R_{N + W}(A) = 3^W R_N(A)$, contradicting $0 < R_{N + W}(A) \le B_0 < 3^W$.
Charging every long gap to $W$-left neighborhoods of the $O_P(e(T)^{d + 1})$
support points of $A$ gives $T \ll_P W e(T)^{d + 1} \ll_P e(T)^{d + 2}$. For
$F(q^2) = A_0(F(q))/B_0(F(q))$ ($a := \deg A_0, b := \deg B_0$), clearing to
$A_0(Y_1) - B_0(Y_1) Y_2$ lets $Y_1^a$ absorb all negative terms when
$a \ge b + 2$ (splitting weight $2$ into two $1$'s) and lets $Y_1^b Y_2$
absorb all lower terms when $a \le b$ (via discarded slots).

**Quantitative doubling-match redistribution.** Given edges $j \to k$ on $S$
with $t_j \le t_k \le 3 t_j$, $g = k - j \to \infty$ uniformly,
$|h| = |t_k - 2 t_j| \le A g$, and $\ell\max(h, 0) \le (1 - \delta) g\ln 3$,
the substitution $3^j X^{2 t_j} \mapsto 3^j q^{-h} X^{t_k}$ preserves
evaluation at $X = q$ in both $\mathbb{R}$ and $\mathbb{Q}_2$ while yielding
relative weight $3^{j - k} q^{-h} = 3^{-g}(3/2)^h \le 3^{-\delta g} \to 0$.
Fixing scale $T$ and redistributing all sources $j$ with $t_j \le T / 3$
(leaving $t_j > T / 3$ untouched at $2 t_j > 2 T / 3$, plus a fixed finite
redistribution on finitely many initial sites) gives a series $V_T(X)$ with
$V_T(q) = F(q^2)$ in $\mathbb{R}$ and $\mathbb{Q}_2$,
$\operatorname{supp}(V_T) \cap [0, \kappa T] \subseteq S$ ($\kappa < 1/3$),
$[X^s] V_T / [X^s] F \to 0$ uniformly on $s \in S \cap [0, \kappa T]$, and
a single $\{2, 3\}$-smooth common denominator $M_T$ with
$\ln M_T = O_A(e(T))$. Clearing denominators of
$A_T(X) := F(X) P(F(X), V_T(X))$ by $D_T$ ($\ln D_T = O_P(e(T))$) gives
$\tilde{A}_T \in \mathbb{Z}[\![X]\!]$ whose leading $Y_1^{d + 1}$ term
strictly dominates all competing degree-$(d + 1)$ monomials outside a finite
union of bounded shifts of $d S$. Running the identical $2$-field
integer-tail argument on $[0, \kappa T]$ yields
$e(T) \gg_P T^{1/(d + 2)}$ ($e(T) \gg T^{1/3}$ for $p F(q^2) = r F(q) + s$,
$p, r > 0$). If a partner map $\pi : S \to S$ satisfies
$|\pi(t) - 2 t| \le D_0$ eventually, then $w(t) := \lim 2^{-m}\pi^m(t)$
satisfies $|w(t) - t| \le D_0$ and $w(\pi(t)) = 2 w(t)$;
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]'s
$E(T) \gg (\log_2 T)^2$ rules out finitely many $2^{\mathbb{Z}}$-classes of
$w(t)$ (which would force $E(T) = O(\ln T)$), forcing $g = k - j \to \infty$
uniformly while $|h| \le D_0$.

**Moving-scale height floor.** On any not eventually periodic orbit with
$R < 1$ (or $m = 1$ at $R = 1$), (a2) (resp. (a1)) makes the finitely many
monomials $\prod_{i = 1}^m F(X^{K_i})^{e_i}$ of total degree $\le d$ linearly
independent over $\mathbb{Q}$, so their Taylor coefficient matrix has full
column rank through some finite degree $J$. For $L \ge 3$,
$q^L = (2/3)^L \le 8/27 < 1/3 \le R$, so every $F(q^{L K_i})$ converges
absolutely. Any nonzero integer combination $Q(X)$ of height $H$ has a first
nonzero integer coefficient $c_b \in \mathbb{Z} \setminus \{0\}$ with
$b \le J$, while Cauchy bounds on a fixed disk $|X| \le r < R$ give
$|[X^n] Q| \le C H r^{-n}$. Dividing by $X^b$ at $X = q^L$ ($q^L < r / 2$)
gives $|Q(q^L) q^{-b L}| \ge 1 - O_{r, J}(H q^L)$, forcing
$H \gg (3/2)^L$ whenever $Q(q^L) = 0$.

### Part (c2): slot-aware smooth denominators, exact Mahler $U_d$, and optimal $\mu = 2$ $U_2$

**Slot-aware smooth-denominator bound.** Let $A := F p(F)$ and
$R_N(B) := -\sum_{n < N} [X^n] B \cdot q^{n - N}$, obeying
$2 R_{a + 1}(B) = 3(R_a(B) - [X^a] B)$. For each $i \ge 1$,
$R_N(F^i) \in \mathbb{Z}$ since $F(q) = 0$ in $\mathbb{Q}_2$. Because
$|b_j| \le K$ and $|\lambda p(\lambda)| q^{-\kappa T} \le 1$, splitting at
$T$ gives $|R_N(A)| \le B_0 = \exp(O_{d, K, \mathrm{orb}}(e(T)))$ uniformly
for $N \le \kappa T$. Put $W := \lceil \log_3(m B_0 + 1) \rceil \ll \ln(2 m) + e(T)$.
Whenever $N \ge v_j$ and $[N - v_j, N + u_j)$ misses $(j + 1) S$, iterating
$2 R_{a + 1} = 3 R_a$ forward $u_j$ steps and backward $v_j$ steps forces
$2^{u_j} 3^{v_j} \mid R_N(F^{j + 1})$, hence $m b_j R_N(F^{j + 1}) \in \mathbb{Z}$.
Excluding the $O_d(\sum_{j < d} (u_j + v_j) e(T)^{j + 1})$ values of $N$
where $N$ or $N + W$ hits such an exception window makes
$m R_N(A), m R_{N + W}(A) \in \mathbb{Z}$. On any long gap $(a, a + L)$ of
$d S$, $[X^n] A = [X^n] F^{d + 1} \ge 0$ and the same $2$-field telescoping
with $2^W(m R_{N + W}(A)) = 3^W(m R_N(A))$ forces
$T \ll_{d, K, \mathrm{orb}} e(T)^{d + 2} + \ln(2 m) e(T)^{d + 1} + \sum_{j = 0}^{d - 1} (u_j + v_j) e(T)^{j + 1}$.

**Witness envelope and Liouville / CF ceilings.** Whenever degree-$\le d$
witnesses of log-heights $h_j \ge 1$ and validity endpoints $L_j \to \infty$
obey $T \ll e(T)^{D + 1} + h_j e(T)^D$ on $1 \le T \le L_j$ ($D = d + 1$),
with $h_{j + 1} \ll L_j$ and $h_j \ll L_j^a$ ($0 \le a < 1$), evaluating at
$T = L_j$ gives $e(L_j) \gg L_j^b$ with
$b := \min\{\frac{1}{D + 1}, \frac{1 - a}{D}\}$, and on
$[L_j, L_{j + 1}]$ witness $j + 1$ gives
$T \ll e(T)^{D + 1} + L_j e(T)^D \ll e(T)^{D + 1/b}$, yielding all-scale
$e(T) \gg T^{1/C}$ with $C = D + 1/b$. For Liouville phases
$\lambda = L + \sum B^{-n_j}$ ($n_{j + 1} \ge n_j^\gamma$) or rapid continued
fractions ($\ln q_{j + 1} \ge (\ln q_j)^\gamma$), taking $d = 1$ ($D = 2$),
$h_j \ll n_j$ (resp. $\ln q_j$), $L_j \gg n_{j + 1}$ (resp. $\ln q_{j + 1}$),
and $a = 1/\gamma$ gives $C = \max(5, 2 + 2\gamma/(\gamma - 1))$.

**Exact Mahler $U_d$ family.** Write the truncation $\xi_j = A_j / Q_j$
($Q_j := B^{n_j}$) and $\lambda_j := [p(1 + p\xi_j)]^{1/d}$. Because
$p \nmid B$, $p \nmid Q_j$, so $R_j(Y) := Q_j Y^d - p(Q_j + p A_j)$ is
Eisenstein at $p$ after dividing out any integer content, hence irreducible
of degree $d$ with height $H(R_j) \asymp_p Q_j$ and
$|R_j(\lambda)| = p^2 Q_j(\xi - \xi_j) \asymp_{p, B} B^{n_j - n_{j + 1}}$,
forcing $w_d(\lambda) = \infty$ (and transcendence of $\xi, \lambda$) from
$\limsup n_{j + 1}/n_j = \infty$. For any nonzero $P \in \mathbb{Z}[Y]$ of
degree $k < d$ and height $H \ge 2$, the nonzero integer resultant
$\operatorname{Res}(R_j, P)$ gives $|P(\lambda_j)| \gg_{p, d} Q_j^{-k} H^{1 - d}$
and $|P(\lambda) - P(\lambda_j)| \ll_{p, d} H B^{-n_{j + 1}}$. Under
$L_0 := \liminf n_{j + 1}/n_j > d - 1$, fix $k < L' < L_0$ and
$\varepsilon > 0$, and take the first $j$ with
$(1 - k / L') n_{j + 1} \ln B \ge (d + \varepsilon)\ln H$: minimality yields
$Q_j \le H^{(d + \varepsilon)/(1 - k / L')}$ while
$H^d Q_j^k B^{-n_{j + 1}} \ll H^{-\varepsilon} \to 0$, giving
$w_k(\lambda) \le d - 1 + d k / (1 - k / L_0)$ upon sending
$\varepsilon \downarrow 0$, $L' \uparrow L_0$. Under power-law gaps
$n_{j + 1} \ge n_j^\gamma$ ($\gamma > 1$), the witness envelope yields
$C = d + 1 + \max(d + 2, (d + 1)\gamma/(\gamma - 1))$ for general $B$, while
for $\{2, 3\}$-smooth $B$ the monic polynomial
$Y^d - p(1 + p A_j / Q_j)$ puts its entire denominator into the $j = 0$ slot
($u_0 + v_0 = O_B(n_j)$), giving $T \ll e(T)^{d + 2} + n_j e(T)$ on
$1 \le T \le L_j \asymp n_{j + 1}$ and hence
$C = 1 + \max(d + 2, \gamma/(\gamma - 1))$ ($C = d + 3$ for
$\gamma \ge (d + 2)/(d + 1)$). Under polylog gaps
$n_{j + 1} \ge n_j(\ln n_j)^A$, setting $s_0 = 1$ ($\{2, 3\}$-smooth $B$) or
$s_0 = d + 1$ (general $B$) gives $e(L_j) \gg (\ln L_j)^{A / s_0}$,
monotonicity covers $[L_j, L_j^2]$, and on $(L_j^2, L_{j + 1}]$ we have
$n_{j + 1} \ll \sqrt{T}$, giving $e(T) \gg T^{1/(2 s_0)} \gg (\ln T)^{A / s_0}$.

**Uncountable optimal $\mu = 2$ exact $U_2$ family.** Let
$\lambda = [0; a_1, a_2, \dots]$ have $a_k = 1$ for $k \notin \{n_j\}$ and
$a_{n_j} \in \{2, 3\}$ along $n_{j + 1}/n_j \to \infty$. Bounded partial
quotients $\le 3$ force irrationality exponent $\mu(\lambda) = 2$ (and
$n_{j + 1} - n_j \to \infty$ makes the expansion non-eventually-periodic, so
$\lambda$ is neither rational nor quadratic). Replacing the tail after $n_j$
by all $1$'s yields a quadratic irrational $\lambda_j \ne \lambda$ (since
$a_{n_{j + 1}} \in \{2, 3\} \ne 1$) whose $2 \times 2$ continued-fraction
matrix product gives a minimal quadratic polynomial $R_j \in \mathbb{Z}[Y]$
of height $H(R_j) = \exp(O(n_j))$, while agreement through index
$n_{j + 1} - 1$ yields
$|\lambda - \lambda_j| \le (q_{n_{j + 1} - 1} q_{n_{j + 1} - 2})^{-1} = \exp(-\Omega(n_{j + 1}))$,
so $|R_j(\lambda)| = \exp(-\Omega(n_{j + 1})) = H(R_j)^{-\Omega(n_{j + 1}/n_j)}$.
Since $n_{j + 1}/n_j \to \infty$, $w_2(\lambda) = \infty$, proving $\lambda$
is an exact Mahler $U_2$-number with $\mu(\lambda) = 2$.

### Part (c3): single-scale macroscopic linear-complexity shells

Suppose for contradiction that $E_{\mathrm{sh}} = o(H)$ along a sequence of
shells $[s, \lfloor \rho s \rfloor)$ ($\rho > \alpha$,
$H = \lfloor \rho s \rfloor - s$) satisfying
$p_{\mathrm{sh}}(h) \le C h + O(1)$ at $h := \lfloor H / B \rfloor$. For
every $j \le h$, every $j$-factor of the shell extends to an $h$-factor
except possibly at the last $h - j$ suffix positions, so
$p_{\mathrm{sh}}(j) \le p_{\mathrm{sh}}(h) + h - j \le (C + 1) h + O(1)$.
Averaging first differences across $[\lfloor h / 2 \rfloor, h)$ yields a
length $l \in [H / (2 B), H / B]$ with $p_{\mathrm{sh}}(l) \le (C + 1) h + O(1)$
and $p_{\mathrm{sh}}(l + 1) - p_{\mathrm{sh}}(l) \le 2 C + o(1)$.

In the Rauzy graph $G_l$ of length-$l$ factors (vertices of out-degree and
in-degree in $\{0, 1, 2\}$, at most one vertex of out-degree $0$ and at most
one of in-degree $0$), mark the initial factor, the terminal factor, every
vertex of out-degree $2$, and every vertex of in-degree $2$. Then the number
of marked vertices is $D_0 \le 4 C + 6 = O_C(1)$ (independent of $B$).
Compressing maximal unbranched walks between marks produces $\le 2 D_0$
compressed edges, each a simple path of length $\le p_{\mathrm{sh}}(l) = O_C(H / B)$.
Call a compressed edge *short* if its length is $< l / (3 D_0)$ and *long*
otherwise. Every strongly connected component (SCC) of short edges is either
a singleton or a single simple directed cycle: otherwise some marked factor
$w$ admits two distinct simple return walks in the SCC of lengths
$p, q < l / 3$ appending distinct next letters $w_{l - p} \ne w_{l - q}$,
impossible because $w$ has periods $p$ and $q$ with $l - p - q \ge 0$, which
forces $w_{l - p} = w_{l - p - q} = w_{l - q}$. The shell traverses at most
$O_{C, B}(1)$ long edges, moving between them through the DAG of short SCCs
with arbitrary powers of their simple cycles. Hence the shell is a
concatenation of $O_{C, B}(1)$ powered factors drawn from a dictionary of
$d \le 3 D_0 = O_C(1)$ words (independent of $B$), each of maximum length
$M \le (C + 1) H / B + O(1) = O_C(H / B)$.

Set $P := x_s + 1$, $g(w) := \sum_j 3^j q^{p_j}$ for any word $w$ with even
positions $p_0 < p_1 < \dots$, and $R := P + g(\text{shell}) \ge P$. Then
$v_2(R) \ge H$, $\log_2 P \le \sigma s + O(1) \le (1 - \varepsilon) H$ (since
$\rho > \alpha$), and each dictionary word value $g_i$ ($1 \le i \le d$)
obeys $3^M g_i \in \mathbb{Z}$, $v_2(g_i) \ge 0$, and
$|g_i|_\infty \le 2^{o(H)}$ (since $E_{\mathrm{sh}} = o(H)$). Pass to a
subsequence fixing the powered-piece pattern and making all piece/block
length ratios to $H$ converge; take a $\mathbb{Z}$-basis of the subgroup of
$\mathbb{R}$ generated by these limits, lift to integer length sequences
$L_1, \dots, L_k$, and put $z_i := q^{L_i}$. Let $K_0$ be the subfield of
sequence germs generated over $\mathbb{Q}$ by the $q^{o(H)}$ shifts and
$3^{o(H)}$ even-count factors (every nonzero element of $K_0$ has numerator
and denominator of size $2^{o(H)}$, hence $|\cdot|_\infty, |\cdot|_2, |\cdot|_3 \in [2^{-o(H)}, 2^{o(H)}]$).
Because the $\mathbb{Q}$-algebra generated by
$\{P, g_1, \dots, g_d, z_i^{\pm 1}\}$ and the finitely many $K_0$-generators
is countable, pass to a diagonal subsequence along which every countable
$\mathbb{Q}$-linear relation among its monomials is either eventually
identically zero or eventually never zero. Distinct Laurent monomials $z^v$
have strictly distinct real weights $w(v)$, so the unique least-weight
monomial dominates at both $\infty$ and $2$.

Choose a $K_0(z)$-basis $\{b_1, \dots, b_s\} \subseteq \{P, g_1, \dots, g_d\}$
($s \le d + 1$). Geometric summation of powered cycles yields
$D(z) R = \sum_{j = 1}^s A_j(z) b_j$ with $D, A_j \in K_0[z^{\pm 1}]$,
$D \ne 0$. Normalize the unique least-weight monomial $z^v$ across all $A_j$
(occurring in slot $j_0$) to have coefficient $1$. Since $R \ge P$ and
$|b_j|_\infty \le P \cdot 2^{o(H)}$, comparing real magnitudes yields
$|D(z)|_\infty \le 2^{o(H)} |z^v|_\infty$, forcing the least weight of $D$ to
be $\ge w(v)$ and hence $|D(z)|_2 / |z^v|_2 \le 2^{o(H)}$. Let
$T_m \subseteq K_0$ be the $\mathbb{Q}$-span of degree-$\le m$ monomials in
the finitely many coefficients of the $A_j$, and extend a $\mathbb{Q}$-basis
$\mathcal{B}_m$ of $T_m$ to a $\mathbb{Q}$-basis $\mathcal{B}_{m + 1}$ of
$T_{m + 1}$; polynomial growth of $\dim T_m$ makes
$|\mathcal{B}_m| / |\mathcal{B}_{m + 1}|$ arbitrarily close to $1$. Take
coordinates $x_{a, t, j} := a z^t b_j$ ($a \in \mathcal{B}_{m + 1}$,
$t \in [-N_0, N_0]^k$, $1 \le j \le s$), which are $\mathbb{Q}$-linearly
independent along every infinite subsequence of our diagonal subsequence.
Keep coordinate forms at $v = \infty$ and $v = 3$; at $v = 2$, replace each
interior pivot $x_{a, t + v, j_0}$ ($a \in \mathcal{B}_m$, $t$ interior to
$[-N_0, N_0]^k$) by the fixed-rational-coefficient form
$a z^t D(z) R = \sum_{j = 1}^s a A_j(z) z^t b_j$, forming a unitriangular
system at $v = 2$ ordered by increasing weight $w(t)$. Clearing denominators
to a primitive integer vector $\tilde{\mathbf{x}}$ costs at most $2^{o(H)}$
outside $\{2, 3\}$ (while $\{2, 3\}$-units leave the $3$-place product
invariant), and $H(\tilde{\mathbf{x}}) \le 2^{O(H)}$. Every $z^t$ cancels in
$|\cdot|_\infty |\cdot|_2 |\cdot|_3$, each tile coordinate contributes
$\le 2^{\alpha M + o(H)}$, the seed coordinate contributes $\le P \cdot 2^{o(H)}$,
and each replaced pivot replaces $|z^v|_2 |b_{j_0}|_2$ by
$|D(z)|_2 |R|_2 \le 2^{-H + o(H)} |z^v|_2$. Per pair $(a, t)$, the
logarithmic three-place product is at most

$$
\log_2 P + d\alpha M - (1 - \delta) H + o(H).
$$

Fixing $B \ge B_0(C, \rho)$ so $d\alpha M / H < \varepsilon / 3$ (possible
because $d \le 3 D_0 = O_C(1)$ is independent of $B$) and then $m, N_0$ so
$\delta < \varepsilon / 3$ fixes the ambient dimension and forces a
three-place product $\le H(\tilde{\mathbf{x}})^{-\eta}$ ($\eta > 0$).
Schlickewei's $p$-adic Subspace Theorem (1977, *Arch. Math.* 29, 267–270;
subsumed by
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002)]])
forces an infinite subsequence into a single proper rational subspace,
contradicting $\mathbb{Q}$-linear independence on our diagonal subsequence.

---

## Proof of (d): signed literal threshold $< 3.15582780$ and 250-run certificate

### Step 1: strict single-entrance quadratic Padé row

Set the parameters
$(D, e, v, c, a) = 10^{-6}(298814, 129537, 506814, 153832, 232586)$ and
$(w, \theta, B, k) = 10^{-9}(298813999, 302243383, 92059779, 584962499)$,
with $s := \theta + w$, $T := 1 + \theta$, $E_0 := \theta - 1 + v + a$,
$J_0 := (D + e)\ln(1 + e / D) - e$, $f(y) := B(e - y)_+ / (D + y)$,
$g(y) := c(y - 1 + v)_+$, $b(y) := B + f(y) + g(y)$, and
$\epsilon(y) := b(y)/(2\alpha)$. On a shell $[u, u + n)$ of length $n$
starting at $u = D n + O(1)$ and ending at $N = (1 + D) n + O(1)$, grid the
shell at order $m$ and stride $h := n / m$ with column weights
$q^{\lfloor h j \rfloor}$; placing an event at position $t$ into index $j$
with $|t - \lfloor h j \rfloor| \le h\epsilon(y) + O(1)$ costs
$h b(y) + o(h)$ numerator bits after clearing by a power of $6$ (since
$E_{\mathrm{sh}} = O_C((\ln N)^2) = o(h)$). For each free quadratic column
$p = j / m \in [0, s]$, put $r := s - p$ and
$r' := r - \min\{(r - 1 + v)_+, w - a\}$, and prescribe free linear columns
on $[\theta, s]$ and free quadratic columns on $[0, s]$ with bit budgets

$$
K_1(p) := k + B - c(a - p + \theta)_+, \qquad
K_2(p) := k - f(r) - c(r - 1 + v - w + a)_+,
$$
$$
G(s + t) := k + 2 B + f(t) + c(t - 1 + w + v - a)_+.
$$

Form $P_1 := L - 2\sum A_j X^j S_{\le \lfloor m r' \rfloor}$,
$P_0 := -[P_1 S + P_2 S^2]_{\le \lfloor m s \rfloor}$, and
$\mathcal{P} := P_0 + P_1 Y + P_2 Y^2$. Convexity of $f, g$ bounds every
row $(s + t)$ contribution by $G(s + t)$ and guarantees $p + r' \ge \theta + a$
(derivative contact $\operatorname{ord}_X \mathcal{P}_Y(X, S) \ge \theta m - O(1)$).
The integrated box surplus
$k(s + 2 w - 1) - B(2 - 3 w + 2 J_0) - \frac{c}{2}(a^2 + (v - a)^2 + E_0^2) > 0$,
certified live alongside all $25$ strict positivity gates in
[evidence/main.py](evidence/main.py), produces a nonzero polynomial with
$\operatorname{ord}_X G_0 \ge T m - O(1)$ and
$\operatorname{ord}_X G_1 \ge \theta m - O(1)$.

At the unscaled rational entrance $Z := x_u + 1$ (odd denominator $b_0$),
$V := Z + S(1) = 3^{E_{\mathrm{sh}}} q^n(x_{u + n} + 1)$ satisfies
$v_2(V) \ge n$, so $\mathcal{P}(1, -Z) = G_0(1) - V G_1(1) + V^2 P_2(1)$ has
$2$-adic valuation $\ge T n - O(h) - o(n)$ and denominator dividing
$b_0^2 2^{O(h)} 3^{s n + O(h)}$. Whenever
$\frac{1}{n}\log_2|Z|, \frac{1}{n}\log_2|V| = \sigma D + o(1)$ and
$2\log_2 b_0 = o(n)$ ($h = o(n)$):

- Strict gate $T - \alpha s - 2\sigma D > 0$ forces $\mathcal{P}(1, -Z) = 0$.
- If $P_2 \ne 0$, $\sup K_2 \le k < \sigma$ gives earliest-term real
  dominance $|P_2(1)| \ge 2^{-\sigma s n - o(n)}$, and strict gates
  $\sigma(D - w) > 0$ and $T > s$ force
  $|V^2 P_2(1)| > |V G_1(1)| + |G_0(1)|$, contradiction.
- If $P_2 = 0$, $L \ne 0$ obeys $k + B < 1$ (with certified margin
  $1 - k - B - c a/(2\alpha) > 0$), giving earliest-term $2$-adic dominance
  $|L(1)| \ge 2^{(\theta - \alpha s) n - o(n)}$; strict gate
  $\sigma(D + T) + \theta - \alpha s > 0$ forces $|V L(1)| > |G_0(1)|$,
  contradiction.

### Step 2: self-contained positive-Fourier kernel step integral

For kernel order $m_0 \in [2, 40]$ and $q_0 \in [17 m_0, 36 m_0]$, define
$P(z)$ with paired roots
$\cos(2\pi\lfloor q_0 j / m_0 \rfloor / q_0), \cos(2\pi\lceil q_0 j / m_0 \rceil / q_0)$
($1 \le j \le \lfloor (m_0 - 1)/2 \rfloor$), plus
$\cos(2\pi\lfloor q_0 / 2 \rfloor / q_0)$ for even $m_0$; then $P \ge 0$ on
the $q_0$-cosine grid and $P(1) > 0$. Expanding
$P(\cos(2\pi x)) = \sum p_j e^{2\pi i j x}$ and placing radius-$1/q_0$
triangles at $j / q_0$ with weights $p_j / p_0$ yields a kernel with value
$1$ at $0$, support radius $m_0 / q_0$, nonnegative Fourier coefficients,
and mean $\mu = P(1)/(q_0 p_0)$ (with $p_0$ exact via $m_0$-point average).
Fejér averaging the product of chosen kernels across all shell events
supplies a nonzero simultaneous multiplier $< L$ whenever
$L \prod_i \mu_i > 1$ (multiplying phases by $\lceil (\ln N)^2 \rceil$ ensures
$m \to \infty$; the ordinary radius-$\epsilon$ triangle has mean $\epsilon$).
Since the literal word obeys $E(t) = (\ln t)^2 / C^2 + O_C(1)$, any step
cost $L(y)$ satisfies
$\sum_j L(y_j) = \frac{2\ln N}{C^2}\int_0^1 \frac{L(y)}{D + y}\, dy + o(\ln N)$.
Live outward ball arithmetic (`python-flint` at 192-bit precision) in
[evidence/main.py](evidence/main.py) builds the kernel table (SHA-256
`36870cab202dfc4cd3413525cece3c87752607e2d60cb44644db27d6cacecc89`) and
integrates over $65{,}536 + 1 + 65{,}536$ monotone subintervals to certify
$C_{\mathrm{cert}} := \sqrt{2 I_{\mathrm{up}}} = 3.15582779951075376491... < 3.15582780$
(base-2 $4.55289711625369431700... < 4.55289712$), guaranteeing stride
$h \ge N^{\varepsilon(C)}$ for every fixed $C > C_{\mathrm{cert}}$.

### Step 3: both-signs $N/\ln N$ and positive-follower $N$ height growth

Let $x_0 = u_0 / b_0$ ($\gcd(u_0, b_0) = 1$, odd $b_0 \ge 1$,
$H_0 := \max(|u_0|, b_0)$) follow the first $N$ literal bits, and fix small
$\eta > 0$ relative to the strict Padé margins. Some complete odd run starts
at $t \in [\eta N / 2, \eta N]$ with length $d \asymp_C \eta N / \ln N$.
Because a later even bit occurs, $x_t \ne -1$, so $2^d \mid b_0(x_t + 1) \ne 0$
gives $|x_t + 1| \ge 2^d / b_0$. If $\ln(2 + H_0) \le c N / \ln N$ with
$c(C, \eta) > 0$ small, then $|x_t + 1| > 4^{E(N) + 1} > 2$. Subsequent odd
steps multiply $|x + 1|$ by $3/2$, while even steps obey
$|x_{k + 1} + 1| \ge \frac{1}{2}|x_k + 1| - \frac{1}{2} > \frac{1}{4}|x_k + 1|$
whenever $|x_k + 1| > 2$; hence $|x_k + 1| > 2$ persists through $N$, giving
$\sigma(u - \eta N) - O_C((\ln N)^2) \le \log_2|x_u + 1| \le \sigma u + O(\ln(2 + H_0) + 1)$.
Since $|S(1)| \le E_{\mathrm{sh}} 3^{E_{\mathrm{sh}}} = 2^{O((\ln N)^2)}$,
$|V| / |Z| \to 1$ while $2\log_2 b_0 = o(n)$; small $\eta$ triggers Step 1's
contradiction, proving $\ln(2 + H_0) \gg_C N / \ln N$. Any nonzero
$(u, v) \in \Lambda_N$ with $\max(|u|, |v|) \le H_0$ has $v \ne 0$; dividing
out $2^j = 2^{v_2(\gcd(u, v))}$ ($j \le \log_2 H_0$) and any odd gcd yields
a reduced odd-denominator follower of $N - j \sim N$ bits, proving
$\ln(2 + \lambda_1(\Lambda_N)) \gg_C N / \ln N$. For positive followers,
$x_{k + 1} + 1 > \frac{1}{2}(x_k + 1)$ at every even step gives
$x_u + 1 \ge (3/2)^u 3^{-E(u)}(x_0 + 1)$ immediately, permitting $H_0$ up to
$\exp(c' N)$ and proving $\ln(2 + H_0) \gg_C N$.

### Step 4: exact 250-run literal $C = 1$ certificate

Exact rational brackets $l = \lfloor 10^{12}\sqrt{i} \rfloor / 10^{12}$,
$h = l + 10^{-12}$ with degree-80 exponential Taylor sums and geometric tail
bound $(h^{81}/81!)/(1 - h / 82)$ lock every unmodified floor $d_i$
($1 \le i \le 250$) uniquely, yielding $d_{250} = 232{,}701$ and
$N = \sum_{i = 1}^{250}(d_i + 1) = 7{,}475{,}709$. Exact affine composition
$(A, B, N) \mapsto (3^d A, 3^d(B + 2^N) - 2^{N + d}, N + d + 1)$ gives
$X_N := (-B A^{-1}) \bmod 2^N$ (SHA-256
`68224823dd6a754add17c6cf6f65f3d790282721a8a6d05fd19237e0cef7551e`).
Half-GCD-batched Euclidean reduction (verified per batch to preserve exact
positive quotients, $P > R > |J|$, and the exact ordinary division count
$2{,}182{,}856$) terminates at consecutive lattice basis vectors
$(p, a), (r, b)$ of $\Lambda_N$ satisfying $|p b - r a| = 2^N$,
$0 < r \le |b|$, $|a| < p < |b|$, $a b < 0$, $p \equiv X_N a \pmod{2^N}$,
$a$ odd negative, $\gcd(p, a) = 1$, and $p$ of exact bit length
$3{,}737{,}853$ ($p > 2^{3737852}$, SHA-256
`7f11f1fe9c438d7461b248b335191fbd124714895d05da4d1cef3c7a64ed7337`). For any
nonzero integer combination $\alpha(p, a) + \beta(r, b)$ with
$\alpha\beta \ne 0$: if $\alpha\beta > 0$ then
$|\alpha p + \beta r| = |\alpha| p + |\beta| r > p$; if $\alpha\beta < 0$
then since $a b < 0$,
$|\alpha a + \beta b| = |\alpha||a| + |\beta||b| \ge |b| > p$. Checking
$(\pm 1, 0)$ and $(0, \pm 1)$ proves $\pm(p, a)$ are the unique
$L_\infty$-shortest nonzero vectors of $\Lambda_N$, excluding every signed
odd-denominator rational seed of height $\le 2^{3737852}$. $\blacksquare$
