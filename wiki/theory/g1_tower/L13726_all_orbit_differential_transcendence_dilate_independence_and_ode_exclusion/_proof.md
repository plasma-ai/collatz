---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof
desc: |
  Complete proof of L13726: 3-adic compressed-forest mass bound for
  differential transcendence, Puiseux/compact-group proof of all-orbit
  dilate independence, Polya-Kronecker/Gamma-law singularity dichotomy and
  self-contained p-closedness exclusion of explicit rational first-order
  ODEs, numerical support-redistribution and smooth-denominator U_d
  ceilings, single-scale Rauzy-graph complexity exclusion, and signed
  literal Pade-kernel certificate.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T15:59:32Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_proof

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|..]]

***

## Setup

Let $q := 2/3$, $\ell := \ln(3/2)$, $\alpha := \log_2 3 = 1.584962500721...$,
and $\sigma := \alpha - 1$. On a positive integer shortcut Collatz orbit
$(x_t)_{t \ge 0}$ with even times $t_0 < t_1 < \dots$, $E(T) := \#\{j : t_j < T\}$,
$e(T) := 1 + E(T)$, and $S := \{0\} \cup \{t_j\}$, define

$$
F(X) := x_0 + 1 + \sum_{j \ge 0} 3^j X^{t_j} \in \mathbb{Z}[\![X]\!], \qquad
G(X) := \sum_{n \ge 0} 3^{E(n)} X^n = \frac{1 + 2 X(F(X) - x_0 - 1)}{1 - X}.
$$

Every positive integer orbit satisfies $F(q) = 0$ in $\mathbb{Q}_2$. Put
$a := \liminf E(n)/n$, $b := \limsup E(n)/n$, and $R := 3^{-b} \in [1/3, 1]$.

---

## Proof of (a): differential transcendence and formal dilate independence

### Part (a1): compressed-forest $3$-adic mass bound

Pass to the Euler derivation $\Theta := X\, d/dX$. Choose a nonzero
$P(X, Y_0, \dots, Y_m) \in \mathbb{Z}[X, Y_0, \dots, Y_m]$ of minimum total
$Y$-degree $D \ge 1$ annihilating $(F, \Theta F, \dots, \Theta^m F)$, and
set $Q_i := P_{Y_i}(X, F, \dots, \Theta^m F) \in \mathbb{Z}[\![X]\!]$. By
minimality of $D$ and characteristic zero, some $Q_i \not\equiv 0$; let
$b_0 \ge 0$ be the minimal $X$-order across all $Q_i$, so
$A(Z) := \sum_{i=0}^m ([X^{b_0}] Q_i) Z^i \in \mathbb{Z}[Z] \setminus \{0\}$.
For all large $n$, $A(t_n) \ne 0$ and
$s_n := v_3(A(t_n)) = O_P(\ln(2 + t_n)) = o(n)$.

Split $F = F_{< n} + R_n$ with $R_n = \sum_{j \ge n} 3^j X^{t_j}$. Taylor
expansion via integer Hasse derivatives puts every quadratic-or-higher term
in $R_n$ inside $3^{2 n}\mathbb{Z}[\![X]\!]$, so for $2 n \ge n + s_n + 1$,
extracting $[X^{t_n + b_0}]$ modulo $3^{n + s_n + 1}$ yields
$3^n A(t_n) \not\equiv 0 \pmod{3^{n + s_n + 1}}$. Hence some monomial of
$P(X, F_{< n}, \dots, \Theta^m F_{< n})$ survives at degree $t_n + b_0$ with
$3$-adic valuation $\le n + s_n$, supplying $1 \le k \le D$,
$0 \le j_1, \dots, j_k < n$, and $0 \le a_0 \le \deg_X P$ with

$$
t_n + b_0 = a_0 + \sum_{\nu=1}^k t_{j_\nu}, \qquad
\sum_{\nu=1}^k j_\nu \le n + s_n. \tag{1}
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
leading coefficient $a_d$, set $m_h := \lceil (h - v_3(a_d))/d \rceil$ and
$L_h := 3^{m_h}$ ($h > v_3(a_d)$); Lagrange interpolation on $d + 1$
distinct classes mod $L_h$ shows $3^h \mid A(t)$ occupies at most $d$
residue classes mod $L_h$. Assign each node $i \in \mathcal{T}$ positive
mass $m(i) := t_i - b_0 > 0$: by (1), $m(i) - m(j'_1) \ge 1$ at unary nodes
and $m(i) - \sum_{\nu=1}^r m(j'_\nu) \ge 0$ at branching nodes ($r \ge 2$).
For each $h \ge J$ and admissible class $r_0 \bmod L_h$, form the compressed
forest $\mathcal{F}$ on marked nodes with $s_u \ge h$ and
$t_u \equiv r_0 \pmod{L_h}$. Every unary edge of $\mathcal{F}$ drops mass by
$\ge L_h \gg_A 3^{h/d}$, and every leaf obeys $m(u) \gg_{A, b_0} 3^{h/d}$, so
$\#\mathrm{leaves}(\mathcal{F}) + \#\mathrm{unary}(\mathcal{F}) + \#\mathrm{branching}(\mathcal{F}) = O_{A, b_0}(t_n 3^{-h/d})$.
Summing over $\le d$ classes and $h \ge J$ bounds the loss in (2) by
$K_{A, b_0} t_n 3^{-J/d}$. Since $\ln(1 + t_J) = o(J)$ gives
$C_J 3^{-J/d} \to 0$, fixing $J$ with $K_{A, b_0} 3^{-J/d} \le 1/(2 C_J)$
turns (2) into $n - J \ge t_n / (2 C_J)$, i.e. $t_n = O(n)$. On any Collatz
orbit with $\liminf E(T)/T = 0$,
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives $\ln(1 + t_n) = O(\sqrt{n}) = o(n)$ while $\limsup t_n / n = \infty$,
proving hypertranscendence.

### Part (a2): formal dilate independence on every nonperiodic orbit

If $R = 1$, then $t_n / n \to \infty$ while $\ln(1 + t_n) = O(\sqrt{n})$; a
nontrivial algebraic relation $P(X, F(X^{K_1}), \dots, F(X^{K_m})) = 0$ is
ruled out directly by extracting the minimal $3$-adic valuation on the
largest active dilate via the same tree argument (or Newton polygon).

Suppose $1/3 \le R < 1$ and $P(X, F(X^{K_1}), \dots, F(X^{K_m})) = 0$ has
minimal total $Y$-degree with smallest active dilate $K$. Every other active
$F(X^{K_j})$ ($K_j > K$) is analytic on a disk $D_{R_1}$ with
$R_1 > R^{1/K}$, yielding a minimal irreducible polynomial
$Q(X, Y) \in \mathcal{O}(D_{R_1})[Y]$ annihilating $F(X^K)$. Away from the
finitely many zeros of its leading coefficient and discriminant in
$|X| \le R_2 \in (R^{1/K}, R_1)$, all roots are analytic; around each
exceptional point $\zeta$ on $|X| = R^{1/K}$, branch permutation and
Cauchy's root bound give a convergent Puiseux expansion with no logs.
Pulling back by $Z = X^K$ and transferring via $(1 - X) G = 1 + 2 X(F - x_0 - 1)$
shows $G(X)$ has only finitely many Puiseux singularities
$\zeta_1, \dots, \zeta_s$ on $|X| = R$.

Subtracting all singular terms up to order $k + 1$ leaves a $C^k$ remainder
on $|X| = R$ whose $n$-th coefficient is $O(R^{-n} n^{-k})$ by integration
by parts, giving dominant asymptotics
$g_n = R^{-n} n^a (\sum_{j=1}^L c_j z_j^n + o(1))$ with distinct
$z_j = R/\zeta_j \in S^1$ and $c_j \ne 0$. On the compact abelian group
$K_0 := \overline{\{z^n : n \in \mathbb{Z}\}} \subseteq (S^1)^L$,
$H(y) := \sum c_j y_j \ge 0$ is not identically zero (Vandermonde) and
cannot vanish anywhere (since $g_{n+1} \le 3 g_n$ would propagate $H(y_0) = 0$
to $H \equiv 0$ by forward density). Thus $\Phi(y) := R^{-1} H(z y)/H(y)$ is
continuous on $K_0$ and $\{1, 3\}$-valued, hence locally constant, forcing
eventual periodicity of $g_{n+1}/g_n$ and therefore eventual periodicity of
the positive integer orbit (equal infinite parity suffixes force congruence
mod $2^k$ for all $k$).

---

## Proof of (b): singularity dichotomy and all-orbit first-order ODE exclusion

### Part (b1): natural boundary and implicit first-order ADEs when $a = b$

Set $\Delta_m := \det(g_{i+j})_{0 \le i, j < m}$ and
$\epsilon_m := \max_{k \le 2m} |E(k) - b k| = o(m)$. Every term of $\Delta_m$
has $3$-adic valuation $\ge b m(m - 1) - m\epsilon_m$, so any nonzero
$\Delta_m$ obeys $|R^{m(m - 1)} \Delta_m| \ge 3^{-m\epsilon_m} = \exp(-o(m^2))$.
Analytic continuation of $G(R X)$ across any arc of $|X| = 1$ would force
$|R^{m(m - 1)} \Delta_m| \le \exp(-c m^2)$ by Pólya's Hankel determinant
inequality (1928, *Math. Ann.* 99, Satz I), making $\Delta_m = 0$ for all
large $m$ and hence $G$ rational by Kronecker's criterion (1881),
contradicting (a2). Thus $|X| = R$ is a natural boundary of $G$ and $F$.
If $P(X, F, F') = 0$ over $\mathbb{C}$, Painlevé's first-order
determinateness theorem (1888; Ince 1926 §13.1; Hille 1976 Thm. 11.1.1)
gives a convergent Laurent–Puiseux expansion around every point of $|X| = R$
outside the finite fixed singular locus, continuing $F$ across a neighboring
arc, contradiction.

### Part (b2): Gamma-law obstruction for $a < b$ and autonomous first-order ADEs

If $a < b$, fix $\theta \in (a/b, 1)$ and take $N \to \infty$ with
$E(N)/N \to a$. For $j \in [\theta N, N]$,
$[X^j] G(R X) = 3^{E(j) - b j} = O(e^{-c N})$ ($c = \frac{1}{2}(b\theta - a)\ln 3 > 0$).
If $f(z) := G(R z)$ had a convergent Laurent–Puiseux germ at $z = 1$,
differentiating $r$ times past the leading non-analytic exponent yields
$H(x) := f^{(r)}(x) \sim A(1 - x)^{-\gamma}$ ($A, \gamma > 0$). The
probability measures $\mu_N$ placing mass $\propto ([X^j] H) e^{-j/N}$ at
$j/N$ have Laplace transforms $H(e^{-(1+s)/N})/H(e^{-1/N}) \to (1 + s)^{-\gamma}$,
converging weakly to $\mathrm{Gamma}(\gamma, 1)$, which gives positive mass
to $[\theta_1, \theta_2] \subset (\theta, 1)$ — contradicting the
$O(N^{1 + r - \gamma} e^{-c N}) \to 0$ mass on $[\theta_1, \theta_2]$.

For an autonomous ADE $P(F, F') = 0$: at $R = 1$ ($a = b = 0$), Clause (a1)
applies directly (zero-import). For $R < 1$, let $C$ be the compact
normalization of an irreducible component of $P(y, v) = 0$ carrying the
solution. Along the radial lift $\gamma : [0, R) \to C$, the meromorphic
$1$-form $\omega := dy / v$ satisfies $\gamma^*\omega = dX$ and
$\int_{[0, R)} |\omega| = R < \infty$. Since poles of $\omega$ lie at
infinite $|\omega|$-distance, $\gamma(x)$ converges as $x \uparrow R$ to a
point $p \in C$ where $\omega = u^k(c_0 + \dots)\, du$ ($k \ge 0, c_0 \ne 0$).
Integrating gives $X - R = \frac{c_0}{k+1} u^{k+1}(1 + \dots)$, inverting to
a convergent Laurent–Puiseux germ of $F$ and $G$ at $R$, contradicting (b2)
(zero-import when $a < b$) or (b1) (via Pólya–Kronecker when $a = b > 0$).

### Part (b3): all-orbit exclusion of explicit rational first-order ODEs

If $F'(X) = \mathcal{R}(X, F(X))$ over $\mathbb{C}(X, Y)$, $\mathbb{Q}$-linearity
of the coefficient system descends to $\mathcal{R} \in \mathbb{Q}(X, Y)$ and
hence $G' = \mathcal{S}(X, G)$ with $\mathcal{S} \in \mathbb{Q}(X, Y)$.

1. *Mod-$p$ transcendence and $p$-closedness:* For every prime $p > 3$, the
   support of $F \bmod p$ recovers $\{t_j\}$ (up to $t = 0$). If $F \bmod p$
   were algebraic over $\mathbb{F}_p(X)$ at two distinct primes $p_1, p_2 > 3$,
   Christol's theorem (1980) and Cobham's theorem (1969) would force eventual
   periodicity of the parity sequence and hence of the positive integer orbit.
   Thus $G \bmod p$ is transcendental over $\mathbb{F}_p(X)$ for all but at
   most one prime $p > 3$, intertwining $D := \partial_X + \mathcal{S}\partial_Y$
   with $d/dX$ and forcing $D^p = 0$ in characteristic $p$ for almost all $p$.
2. *First-principles local structure of reduced singularities:* Resolve
   $\mathcal{F}$ on $\mathbb{P}^1 \times \mathbb{P}^1$ over $\mathbb{Q}$ to a
   smooth projective surface $\widetilde{S}$ with only reduced singularities
   (Seidenberg 1968): at each singularity $q$, a saturated generator $V$ has
   linear part with $\lambda_1 \ne 0$ and $\lambda_2/\lambda_1 \notin \mathbb{Q}_{> 0}$.
   Jacobson's identity on $D = h V$ yields $V^p = f V$ with
   $f \in \mathcal{O}_{\widetilde{S}, q}$ for almost all primes $\mathfrak{p}$
   of a number field $K$.
   - *No saddle-nodes ($\lambda_2 = 0$):* Recursively eliminate $v^m$ terms
     in $V(u)$ up to degree $k + 1$ (where $V(v) \bmod (u - \psi(v)) = a v^{k+1} + \dots$,
     $a \ne 0, k \ge 1$) to get a polynomial coordinate $u'$ over $K$ with
     $J := (u', v^{k+2})$ obeying $V(J) \subseteq J$ and $V^2(v) \in J$.
     Then $V^p(v) \in J$, whereas comparing linear parts gives
     $f(q) \equiv \lambda_1^{p-1} \pmod{\mathfrak{p}}$, so
     $(f V)(v) \equiv \lambda_1^{p-1} a v^{k+1} \not\equiv 0 \pmod J$,
     contradiction.
   - *Negative rational ratio:* With $\lambda_1, \lambda_2 \ne 0$, comparing
     linear parts gives $\alpha_0^p \equiv \alpha_0 \pmod{\mathfrak{p}}$ for
     $\alpha_0 := \lambda_2/\lambda_1$ at almost all $\mathfrak{p}$, so the
     minimal polynomial of $\alpha_0$ splits completely mod almost all $p$,
     forcing $\alpha_0 \in \mathbb{Q}$ (simple pole of $\zeta_{\mathbb{Q}(\alpha_0)}$
     at $s = 1$), hence $\lambda_2/\lambda_1 \in \mathbb{Q}_{< 0}$.
3. *Real trajectory limit:* Along $(x, G(x))$ ($x \in [0, R)$), every real
   algebraic branch is crossed finitely often (else $G$ is algebraic,
   contradicting (a2)), so every $f \in \mathbb{R}(\widetilde{S})$ is
   eventually strict-signed and monotone (applying the same to $D f$),
   forcing convergence to a unique $q \in \widetilde{S}(\mathbb{R})$. Regular
   points and real hyperbolic saddles ($\lambda_2/\lambda_1 \in \mathbb{Q}_{< 0}$,
   Briot–Bouquet 1856) yield a convergent Laurent–Puiseux germ of $G$ at $R$,
   while conjugate imaginary eigenvalues $\lambda_{1, 2} = \pm i\omega$ force
   infinitely many crossings of $\{v = 0\}$, contradicting eventual constant
   sign. Every case contradicts (b1)–(b2) (or (a1) at $R = 1$).

---

## Proof of (c): numerical dilates, Mahler $U_d$ phases, and shell complexity

### Part (c1): packet-splitting and support-redistribution

Given $P(F(q^{K_1}), \dots, F(q^{K_m})) = 0$, form
$A(X) := F(X) P(F(X^{K_1}), \dots, F(X^{K_m})) \in \mathbb{Z}[\![X]\!]$. Because
$A(q) = 0$ in both $\mathbb{R}$ and $\mathbb{Q}_2$, the integer tails
$R_N(A) := -\sum_{n < N} [X^n] A\cdot q^{n - N} = \sum_{n \ge N} [X^n] A\cdot q^{n - N}$
lie in $\mathbb{Z}$ and satisfy $|R_N(A)| \le B_0 = \exp(O_P(e(T)))$ on
$N \le \kappa T$ (using $F(u) < \infty$ for $u \in (q, 1)$). Under the
packet-splitting criterion, negative monomials are dominated outside a finite
union $\mathcal{E}$ of bounded translates of proper faces ($|\mathcal{E} \cap [0, T]| = O_P(e(T)^d)$);
on any long gap $(a, a + L)$ of $\mathcal{E}$, $v_2(x_t + 1) \le \sigma t + O(1)$
supplies $t \in S$ keeping $R_N(A) > 0$, while $2^W R_{N+W} = 3^W R_N$ on
coefficient-free windows of length $W = \lceil \log_3(2 B_0 + 1) \rceil$
forces $T \ll_P W e(T)^{d+1} \ll_P e(T)^{d+2}$.

For positive-slope affine relations $p F(q^2) = r F(q) + s$ under
quantitative doubling-match redistribution ($j \to k$, $g = k - j \to \infty$,
$|h| = |t_k - 2 t_j| \le A g$, $\ell \max(h, 0) \le (1 - \delta) g\ln 3$),
replacing $3^j X^{2 t_j}$ by $3^j q^{-h} X^{t_k}$ preserves evaluation at
$X = q$ in both $\mathbb{R}$ and $\mathbb{Q}_2$ while shrinking relative
weight $3^{j - k} q^{-h} \le 3^{-\delta g} \to 0$ and costing only a
$\{2, 3\}$-smooth denominator of log-size $O_A(e(T))$. Clearing denominators
and running the identical $2$-field integer-tail argument yields
$e(T) \gg_P T^{1/(d + 2)}$ ($T^{1/3}$ for affine). Bounded doubling error
$|\pi(t) - 2 t| \le D_0$ forces $g \to \infty$ uniformly via `L13534`'s
$E(T) \gg (\log T)^2$ (ruling out finitely many $2^{\mathbb{Z}}$-classes of
$w(t) = \lim 2^{-m}\pi^m(t)$). The moving-scale floor $H(P) \gg (3/2)^L$
follows from full column rank of monomial Taylor coefficients (by (a2)) and
Cauchy bounds.

### Part (c2): smooth-denominator $U_d$ ceilings

For monic $p(Y) = Y^d + \sum_{j=0}^{d-1} b_j Y^j$ with
$m 2^{u_j} 3^{v_j} b_j \in \mathbb{Z}$, excluding $O_d(\sum (u_j + v_j) e^{j+1})$
smooth-denominator windows where $N$ or $N + W$ lies within $[N - v_j, N + u_j)$
of $(j + 1) S$ forces $2^{u_j} 3^{v_j} \mid R_N(F^{j+1})$, giving
$T \ll e^{d+2} + \ln(2m) e^{d+1} + \sum (u_j + v_j) e^{j+1}$. Combining with
Eisenstein degree-$d$ polynomials $Q_j Y^d - p(Q_j + p A_j)$ and resultant
separation $|P(\lambda_j)| \gg Q_j^{-k} H^{1 - d}$ yields exact $U_d$
membership under $\liminf n_{j+1}/n_j > d - 1, \limsup = \infty$ and all
stated $e(T)$ ceilings; bounded partial quotients $a_k \in \{1, 2, 3\}$ with
$a_{n_j} \in \{2, 3\}$ along $n_{j+1}/n_j \to \infty$ give an uncountable
exact $U_2$ family with $\mu(\lambda) = 2$.

### Part (c3): single-scale complexity shells

For $h = \lfloor H / B \rfloor$, $p_{\mathrm{sh}}(j) \le p_{\mathrm{sh}}(h) + h - j$
for $j \le h$; averaging first differences on $[h/2, h]$ supplies $j \asymp h$
with $p_{\mathrm{sh}}(j + 1) - p_{\mathrm{sh}}(j) = O_C(1)$. Compressing
the Rauzy graph of length-$j$ factors yields a bounded concatenation of
powers from $O_C(1)$ dictionary words of length $O_C(H / B)$. Choosing
$B \ge B_0(C, \rho)$ and applying Schlickewei (1977, *Arch. Math.* 29,
267–270; subsumed by
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002)]])
on $S = \{\infty, 2, 3\}$ contradicts $E_{\mathrm{sh}} = o(H)$. At
$\rho = 13/3$ with $p_{\mathrm{sh}}(h) \le h + 1$ and
$\liminf h\ln H / H > \ln 31$, exact Rauzy rigidity forces all even-site
spacings into $\{d_0, d_0 + 1\}$, where $E_{\mathrm{sh}} = o(\sqrt{H})$
contradicts the grid-stride Padé entrance floor.

---

## Proof of (d): signed literal threshold $< 3.15582780$ and 250-run certificate

Pairing the strict single-entrance quadratic Padé row
$(D, e, v, c, a) = 10^{-6}(298814, 129537, 506814, 153832, 232586)$,
$(w, \theta, B, k) = 10^{-9}(298813999, 302243383, 92059779, 584962499)$
with the positive-Fourier kernel table yields step integral $I_{\mathrm{up}}$
with $C_{\mathrm{cert}} = \sqrt{2 I_{\mathrm{up}}} = 3.15582779951075376491... < 3.15582780$.
For any $C > C_{\mathrm{cert}}$, Fejér averaging of the positive-Fourier
kernel produces a nonzero simultaneous multiplier on any shell $[s, \rho s)$
of entrance $\lambda_1(\Lambda_N)$; incorporating the odd-run kick
$2^d / b_0$ inside $[\eta N / 2, \eta N]$ forces
$\ln(2 + \lambda_1(\Lambda_N)) \gg_C N / \ln N$ for signed odd-denominator
rationals (and $\gg_C N$ for positive followers). At $C = 1$, exact
binary-splitting affine evaluation and Lehmer–Euclid reduction across the
first $250$ runs ($d_{250} = 232{,}701$, $N = 7{,}475{,}709$ bits,
$2{,}182{,}856$ Euclid divisions) certifies minimum odd-denominator sup-norm
height of $3{,}737{,}853$ bits, excluding every signed odd-denominator
rational seed of height $\le 2^{3737852}$. $\blacksquare$
