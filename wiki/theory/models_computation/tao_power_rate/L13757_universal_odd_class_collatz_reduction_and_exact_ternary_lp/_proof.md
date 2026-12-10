---
name: theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_proof
desc: |
  Proof of L13757: aggregate and fixed-target odd-class reduction via
  L13707(a), s14.3 (79)-(82), and L13707/_proof.md per-head bound; quinary
  mod-3^b transfer; physical frontier theorem and exact integer 1-step /
  coherent multi-step LP certification; level-2 closed equations; ternary KL
  limit 1 via s14.3 (83); quinary Haar ceiling beta and block-depth
  equivalence; retarded < 3/4, < 1/2 obstructions and anchored
  O_k((1 + log X)^k) barrier.
tags: []
sources: []
created: 2026-12-10T01:22:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_proof

[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|..]]

***

Clauses (a4), (b), (c2), and (c3) are zero-import. Clause (a1) consumes
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707(a)]]
at statement level; Clause (a2) consumes the selected density
$G_{\mathrm{fin}}^{n, s} \ge \pi_n(s)/1800$ from the telescope `(79)`–`(82)`
of `entropy_route`
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Section 14.3 (and
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]);
Clause (a3) consumes the per-head upper bound $O_{d, c}(2^h/z)$ in
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof|L13707/_proof.md]]
(resting on
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]],
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]], and
`entropy_route`
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
and `s14.1`–`s14.2` `(74)`–`(76)`), and its clocked equivalence also uses
Clause (a1); Clause (c1) consumes `s14.3` `(83)`.

## Proof of (a): Universal odd-residue-class reduction and quinary transfer

### Part (a1): Untimed equivalence via `L13707(a)`

Let $Q = 2^a 3^b$ ($a, b \ge 0$) and $A = \{x > 0 : x \text{ odd},\; x \equiv r \pmod Q\}$
with $a = 0$ or $r$ odd, so $q = \operatorname{lcm}(2, Q)$ and
$N_A(X) = X/q + O(1)$. If every positive integer reaches $1$ under $3x + 1$,
then $\#(A \cap B(1) \cap [1, X]) / N_A(X) = 1$ identically.

Conversely, suppose $E := \{x \ge 1 : \min_{j \ge 0} T^j(x) > 1\}$ is
nonempty. Picking any $n \in E$ gives
$D(1) = \sup_{X \ge 1} \#(E \cap [1, X])/X \ge 1/n > 0$. By `L13707(a)`,
$\underline{d}(E) > 0$. Choose $L \ge 1$ with $2^{-L} < \frac{1}{2}\underline{d}(E)$.
Among $x \in E \cap [1, X]$, discarding multiples of $2^L$ loses at most
$2^{-L} X + 1$, and stripping powers of $2$ from the remaining integers maps at
most $L$ integers to each odd part, giving $\gg X$ odd integers in
$E \cap [1, X]$. Next, for any sterile odd $u$ ($3 \mid u$), replace $u$ by
$4 u + d$ (with $d = 1$ here; the same holds for $d \in \{1, -1, 5\}$). Since
$3(4 u + d) + d = 4(3 u + d)$, $S(4 u + d) = S(u)$, so $4 u + d$ is an odd
ternary unit in the same component, at most $9 u$, with total multiplicity at
most $2$ when fertile starts are retained unchanged. This supplies $\gg X$
fertile odd integers $w \in E \cap [1, X]$.

*Exact class transport ($d \in \{1, -1, 5\}$):* Set $a' := \max(1, a)$, pick
the least positive odd representative $r_2$ of $r \bmod 2^{a'}$, and let
$k := a' - 1$, $s := S^k(r_2)$, and $E_k$ be the sum of the first $k$
$2$-valuations of $r_2$. For any nonnegative **even** integer $t$, set
$x := r_2 + 2^{E_k} t$. At every prefix step $0 \le i < k$, the increment
$3^i 2^{E_k - E_i} t$ is divisible by $2^{e_i + 1}$ (since $t$ is even), so
$x$ experiences the exact same $k$ valuations as $r_2$ and arrives at
$S^k(x) = s + 3^k t$; moreover $E_k \ge k = a' - 1$ and $t$ even guarantee
$x \equiv r_2 \pmod{2^{a'}}$. Fix $t_0 \equiv (r - r_2) 2^{-E_k} \pmod{3^b}$
(vacuous if $b = 0$). For each odd ternary unit $w$, solve
$$
2^e w \equiv d + 3(s + 3^k t_0) \pmod{3^{k + b + 1}}.
$$
Because $3 \nmid d$, the right-hand side is coprime to $3$ regardless of
whether $3 \mid r$. By lifting the exponent ($v_3(4^{3^j} - 1) = j + 1$), $2$
generates $(\mathbb{Z}/3^{k + b + 1}\mathbb{Z})^\times$ with order
$2 \cdot 3^{k + b}$. Choosing $e$ in one fixed full period above a threshold
satisfying $2^e > 3 s + 3^{k + 1} + |d|$ ensures that
$t := ((2^e w - d)/3 - s) / 3^k$ is positive, even, congruent to $t_0 \bmod 3^b$,
and exceeds $w$, giving $x = r_2 + 2^{E_k} t \in A$ with $x \le C_A w$ and
$S^{k + 1}(x) = w$ at common odd depth $k + 1$. Since $S^{k + 1}$ is
deterministic, $w \mapsto x$ is injective. Applying this map to the $\gg X$
fertile odd $w \in E \cap [1, X / C_A]$ yields
$\liminf_{X \to \infty} \#(A \cap E \cap [1, X]) / N_A(X) > 0$, contradicting
$\limsup \#(A \cap B(1) \cap [1, X])/N_A(X) = 1$. By partial summation,
positive lower natural density implies positive lower logarithmic density, so
upper relative logarithmic density $1$ gives the identical equivalence. For all
integers $x \equiv r \pmod{2^a 3^b}$, write $r \equiv 2^j s_0 \pmod{2^a}$
($s_0$ odd if $j < a$, else $j = a$) and lift odd witnesses $u$ to $2^j u$.

### Part (a2): Fixed-target linear floor via `s14.3` `(79)`–`(82)`

Fix $p = 3$, $d \in \{1, -1, 5\}$, a fertile odd $y$, and $c_0 > \kappa$. For
outward gaps $g_1, \dots, g_n \ge 1$, put $A_i := \sum_{j \le i} g_j$ and
$Y_i := \sum_{j \le i} 3^{j - 1} 2^{-A_j}$. Unrolling $3 x_i = 2^{g_i} x_{i-1} - d$
from $x_0 = t$ yields $x_i = 2^{A_i} (t - d Y_i) / 3^i$; the single congruence
$t \equiv d Y_n \pmod{3^n}$ implies $Y_n - Y_i \equiv 0 \pmod{3^i}$ and hence
every prefix $x_i$ is an odd integer.

In `entropy_route` `s14.3` (telescoping Eqs. `(79)`, `(81)`, `(82)` and the
final error bound immediately before `(83)`, using `s08`), there is a fixed
favorable unit class $v \bmod 3^{q_0}$ ($q_0 = 3{,}561{,}250$,
$p_0 = 3{,}176{,}250$) such that for every lift, all sufficiently large $n$,
and $|s - 2 n| \le 2\sqrt{n}$, the **selected** mass obeys
$G_{\mathrm{fin}}^{n, s} \ge \pi_n(s)/1800$ where
$\pi_n(s) = \binom{s - 1}{n - 1} 2^{-s}$. (Display `(83)` itself bounds the
unrestricted density $R_n^{n, s} \ge G_{\mathrm{fin}}^{n, s}$, which does not
by itself control intermediate real offsets.) On this selected subfamily,
$A_i \ge i$ for $i \le p_0$, every completed checkpoint $S \ge p_0$ has
$A_S \ge \frac{49}{25} S$, and every regular or terminal block satisfies
$i - S \le 0.26 S$, whence
$A_i / i \ge (1.96 + 0.26) / 1.26 = 37/21 > 7/4$ for all $i \ge p_0$. Since
$3 / 2^{7/4} < 9/10$, summing the initial prefix and geometric tail gives
$0 < Y_i < M := 2^{p_0 + 4}$ uniformly for all $i \le n$.

Among $e \in \{6, \dots, 11\}$, exactly two exponents give fertile odd parents
$u = (2^e y - d)/3$ ($\operatorname{ord}_9(2) = 6$); at most one lies on a
cycle through $y$. Choose a nonperiodic $u$, then pick $f \ge p_0 + 12$ in one
full period modulo $2 \cdot 3^{q_0}$ solving
$2^f u \equiv d(1 + 3 v) \pmod{3^{q_0 + 1}}$. Then $t := (2^f u - d)/3$ is
nonperiodic, $t \equiv d v \pmod{3^{q_0}}$, and $10 M < t \le B y$ with
$B = 2^{p_0 + 32 + 2 \cdot 3^{q_0}}$. For every selected word from $t$,
$t - d Y_i > 0$ (even for $d = 5$) and $t + |d| Y_i < 1.1 t < 2 t$ (even for
$d = -1$). Normalization $3^n \cdot 2^{-s}$ gives at least
$2^s 3^{-n} \pi_n(s) / 1800$ valid words at depth $n$ and total $s$. Distinct
words at one depth give distinct odd starts by forward determinism, and
distinct depths cannot collide without returning to nonperiodic $t$.

Set $V := \log_2(X / (2 t))$ and $n_* := \kappa V$. For every integer
$n \in [n_*, n_* + \sqrt{n_*}]$, take $s := \lfloor V + n \log_2 3 \rfloor$.
For large $V$, $|s - 2 n| \le 2\sqrt{n}$,
$X / (4 t) \le 2^s / 3^n \le X / (2 t)$, so $0 < x_n \le X$ (including
$d = -1$ via $t + Y_n < 2 t$), and Stirling gives
$\pi_n(s) \ge 1 / (100\sqrt{n})$. Summing over $\ge \sqrt{n_*}/2$ depths with
$\sqrt{n} \le 2\sqrt{n_*}$ yields at least
$\frac{X}{4 t} \cdot \frac{1}{1800} \cdot \frac{1}{100 \cdot 2\sqrt{n_*}} \cdot \frac{\sqrt{n_*}}{2} = \frac{X}{1{,}440{,}000 t} > 2^{-22} X / t \ge 2^{-22} X / (B y)$
distinct odd starts $\le X$ hitting $y$ in $n + 2 \le c_0 \log_2(X/y)$ odd
steps. Applying sterile replacement and the class transport of Part (a1)
transfers this linear count into every eligible class $A \bmod 2^a 3^b$.

### Part (a3): Clocked late-hit theorem and equivalence

Fix $p = 3$, $d \in \{1, -1, 5\}$, and $c > \kappa$.

1. *Zero-import small-height concentration:* For sufficiently small fixed
   $\epsilon > 0$, outside $O_\epsilon(2^{(1 - \delta_\epsilon) h})$ odd
   $h$-bit starts, an odd time $p_* = \kappa h + O(\epsilon h)$ reaches an odd
   value $v \le 2^{2\epsilon h}$. Indeed, starting a block of $\lfloor l/8 \rfloor$
   odd steps at bit length $l$, any valuation word with partial sums within
   $\epsilon l$ of $2 i$ uses $< l - 1$ dyadic digits, so its exact dyadic mass
   $2^{-\sum e_i}$ transfers to the $l$-bit shell, and Chernoff's bound gives
   failure fraction $O_\epsilon(2^{-c_\epsilon l})$. Up to first crossing below
   $2^{0.8 l}$, $\ln\prod (1 + d/(3 x_i)) = O(l 2^{-0.8 l})$ for all three
   carries, precluding premature crossing for small $\epsilon$ and dropping
   $(2 - \log_2 3)\lfloor l/8 \rfloor + O(\epsilon l + 1)$ bits. Restarting at
   each block minimum until bit length $\le \epsilon h + 1$ has total bit
   length $O(h)$. At a first failed restart $u$ of bit length $l \ge \epsilon h - O(1)$,
   $u$ is a record minimum of the preceding $i = O(h)$ steps (total $s = O(h)$),
   confining the original start $x$ to $|2^s u / 3^i - x| = O(h 2^{h - l})$;
   summing over $O(h^3)$ choices of $(i, s, l)$ yields the power saving
   $O_\epsilon(2^{(1 - \delta_\epsilon) h})$. Summing good-block increments
   gives $p_* = \kappa h + O(\epsilon h)$.
2. *Per-head upper bound and summability:* Assign each fertile odd $x$ to the
   first minimizer $z = T^j(x)$ of $2^{j/16} T^j(x)$ over $j \ge 0$. Then $z$
   is fertile odd and satisfies $T^i(z) \ge 2^{-i/16} z$ for all $i \ge 0$.
   By the per-head upper bound in `L13707/_proof.md` (resting on `L30`, `L118`,
   and `s02/s04/s14.1`–`s14.2` `(74)`–`(76)`), at most $C 2^h / z$ odd $h$-bit
   starts are assigned to $z$. Moreover $\sum_z 1/z < \infty$ over all such
   heads: on the first $l$ shortcut steps of an $l$-bit head, all states are
   $\gg 2^{15 l / 16}$, forcing odd count $\ge (15 l / 16 - O(1)) / \log_2 3 > (1/2 + \eta) l$
   for a fixed $\eta > 0$, whence parity periodicity and Chernoff give a
   power saving in each $l$-bit shell. Thus the shell fraction assigned to
   heads $z > M$ is $O(\sum_{z > M} 1/z) \to 0$ uniformly in $h$.
3. *Joining the clocks:* If $x$ visits $1$ and its assigned head $z$ is visited
   after the small-height cut $v \le 2^{2\epsilon h}$ at shortcut time $j_*$,
   then $2^{(j - j_*)/16} z \le v \le 2^{2\epsilon h}$ bounds the extra odd
   time by $32\epsilon h$. Because $1$ is fixed under $S$ on all three ternary
   maps, $2^{j/16} T^j(x)$ cannot attain a strict post-$1$ minimum, so any
   orbit hitting $1$ has $\tau_1(z) < \infty$. Setting
   $K(M) := \max(\{0\} \cup \{\tau_1(z) : z \le M,\; \tau_1(z) < \infty\}) < \infty$,
   choosing $\epsilon$ from $c - \kappa > 0$, then sending $h \to \infty$, then
   $M \to \infty$ shows that fertile late eventual hits have shell density $0$.
   For sterile starts, discarding first valuations $> J$ loses $O(2^{-J} X + 1)$
   and each remaining branch injects into fertile starts of size $O(X)$;
   sending $J \to \infty$ proves $\#\{x \le X \text{ odd} : c\log_2 X < \tau_1(x) < \infty\} = o(X)$.
   Combining with Part (a1) establishes the clocked equivalence for every
   eligible class $A$.

### Part (a4): Zero-import quinary transfer control

Fix $p = 5, d = 1$ and eligible $A \bmod 2^a 3^b$. Freeze $a' - 1$ dyadic steps
from an odd representative of $r \bmod 2^{a'}$ preserving $r \bmod 3^b$; the
affine increment formula with $5$ in place of $3$ shows that the endpoints
contain a full tail of an odd progression mod $2 \cdot 5^\ell 3^b$. Appending
exponent $j$ transports the mod-$3^b$ residue by $F_j(v) = (5 v + 1)/2^j$. On
$\mathbb{Z}/3^b\mathbb{Z}$, $F_1 F_2^{-1}(v) = 2 v$ and
$F_1(2 F_1^{-1}(v)) = 2 v - 1/2$, so $\langle F_1, F_2 \rangle$ contains
translation by a unit and acts transitively on $\mathbb{Z}/3^b\mathbb{Z}$
(every inverse on a finite set is a positive power). Given any fertile odd $y$
($5 \nmid y$), choose the forced parity $j_0 \in \{0, 1\}$ with
$2^{j_0} y \equiv 1 \pmod 5$ if $e$ has that parity, steer the endpoint residue
$v \bmod 3^b$ to $(2^{j_0} y - 1)/5 \bmod 3^b$, and solve simultaneously
$2^e y \equiv 5 v + 1 \pmod{5^{\ell + 1}}$ and $e \equiv j_0 \pmod{\varphi(3^b)}$
(omitting the latter if $b = 0$). Since $2$ generates
$(\mathbb{Z}/5^{\ell + 1}\mathbb{Z})^\times$ of order $4 \cdot 5^\ell$ and
$\gcd(4 \cdot 5^\ell, \varphi(3^b)) = 2$ with both congruences agreeing mod $2$,
CRT yields a solution $e$ in one bounded period above the progression start.
Back-substitution gives an odd ancestor in $A$ at uniformly bounded depth and
height factor.

## Proof of (b): Exact rational finite-level KL LP frontier and coherent blocks

### Part (b1): Carry conjugacy and physical frontier theorem

For $p \in \{3, 5\}$ and unit $d$, set $h := p - 1$ and
$D_{p, k, d} := \{a \bmod p^k : 2 a \equiv d \pmod p\}$. Doubling cycles
through the $h$ nonzero classes mod $p$, so $a \mapsto 2^h a$ returns to
$D_{p, k, d}$, while $b = (2 a - d)/p$ is fertile iff $p \nmid b$, in which
case a unique $t \in [0, h - 1]$ satisfies $2^{t + 1} b \equiv d \pmod p$ and
returns $2^t b$ to $D_{p, k, d}$. For $p = 3$ and $d \in \{1, -1, 5\}$,
multiplication by $d$ maps $D_{3, k, 1}$ bijectively to $D_{3, k, d}$ while
intertwining $a \mapsto 2^2 a$, $a \mapsto (2 a - d)/3$, fertility, wait $t$,
and every lift mod $3^{k + b}$; hence $H_{k, b, s}$ is identically conjugate
across all three ternary carries.

Now suppose $v > 0$ satisfies $H_{k, b, s} v > v$ strictly on $D_{p, k, d}$.
Assign each positive integer phase vertex $u$ mass $v_{[u]} u^{-s}$. Along any
length-$b$ block of phase returns, there are finitely many branch patterns,
each with positive homogeneous slope and bounded affine offset; hence by strict
slack on the finitely many phase classes, there exists $M \ge 1$ such that for
every integer phase vertex $u > M$, all its length-$b$ block children are
positive integers whose total mass is $\ge v_{[u]} u^{-s}$ (and for $d > 0$ the
affine correction increases child mass).

Given any fertile odd anchor $y$, since $2$ generates $(\mathbb{Z}/p^2\mathbb{Z})^\times$,
$y$ has infinitely many fertile positive direct odd parents
$w_e = (2^e y - d)/p$. At most one is periodic, and each integer $z \in [1, M]$
can use at most one $w_e$ as its last odd vertex before its first visit to $y$.
Hence some nonperiodic fertile parent $w_e$ has its entire predecessor cone
disjoint from $[1, M]$; doubling $w_e$ to the phase gives a nonperiodic phase
vertex $u_0$ whose predecessor cone stays strictly above $M$. Starting from
$\{u_0\}$, repeatedly replace any active leaf $\le X$ by its length-$b$ phase
return children until every frontier vertex exceeds $X$. Because distinct
return paths have distinct first edges and $u_0$ is nonperiodic, all vertices
on distinct branches are pairwise distinct (otherwise a forward orbit would
visit $u_0$ twice, forming a cycle); since there are finitely many integers in
$[1, X]$, expansion terminates with all frontier vertices in $(X, C X]$ for a
constant $C$ depending only on $(p, d, b)$. Mass conservation gives
$v_{[u_0]} u_0^{-s} \le \sum_{w \in \text{frontier}} v_{[w]} w^{-s} \le (\max v) X^{-s} \cdot \#\text{frontier}$,
whence rescaling $X \mapsto X / C$ yields $\#(B(y) \cap [1, X]) \gg_{y, s} X^s$.
By continuity of finitely many strict inequalities, $s$ can be raised to
$s + \eta$ on the same vector $v$; stripping powers of $2$ (multiplicity
$O(\log X)$) and applying the sterile replacement and class injection of
Part (a1) yields $\gg_{A, y} X^s$ odd predecessors in every eligible class
$A \bmod 2^a 3^b$.

### Part (b2): Exact integer certification and upper-bound propagation

Fix denominator $D = 2^{24}$. For any rational exponent $s = m/n$, every
homogeneous branch weight $(u/w)^s$ is bracketed by exact integer $n$-th root
inequalities $L^n w^m \le D^n u^m < (L + 1)^n w^m$ (using $L/D$ for lower
certificates and $U/D$ with $U = L + \mathbf{1}_{L^n w^m < D^n u^m}$ for upper
certificates). A positive integer vector $v$ with $H^{\mathrm{lo}}_{k, b, s} v > v$
(checked in exact unrounded integers with denominator $D^b$ over every residue
and every physical carry) certifies $\alpha_p(k, b) > s$.

Conversely, a positive integer vector $u$ with $H^{\mathrm{hi}}_{k, b, s} u < u$
excludes all $s' \ge s$: first, if $H_{k, b, s} v \ge v$ for some $v > 0$,
evaluating at an index $i$ maximizing $v_i / u_i$ gives
$v_i \le (H_{k, b, s} v)_i \le (v_i / u_i) (H_{k, b, s} u)_i < v_i$, a
contradiction. Second, if $s' > s > 0$ admitted a subsolution $v > 0$, setting
$r := s / s' \in (0, 1)$ and $w := v^r > 0$ gives, on every expanded lift
choice, $(\sum c_j^{s'} v_{i_j})^r \le \sum c_j^s w_{i_j}$ by the elementary
inequality $(\sum x_j)^r \le \sum x_j^r$, contradicting the exclusion at $s$.
All 28 one-step brackets and 18 coherent multi-step brackets stated in (b2) are
live-constructed and verified in exact unrounded Python integers in
[evidence/main.py](evidence/main.py).

### Part (b3): Exact spectral characterization and level-2 closed equations

For $b = 1$, every policy $\pi$ choosing one lift per fertile row yields a
nonnegative matrix $P_\pi(s)$ containing the single Hamiltonian cycle
$a \mapsto 2^{p - 1} a$ on $D_{p, k, d}$ (since $v_p(2^{p - 1} - 1) = 1$,
$\operatorname{ord}_{p^k}(2^{p - 1}) = p^{k - 1}$), so $P_\pi(s)$ is
irreducible. Applying Brouwer's fixed-point theorem to
$v \mapsto F_{k, s}(v) / \|F_{k, s}(v)\|_1$ on the simplex gives a nonzero
nonnegative eigenvector $v^*$ (strictly positive by the Hamiltonian cycle) with
eigenvalue $\lambda^*$; its minimizing policy $\pi^*$ satisfies
$P_{\pi^*}(s) v^* = \lambda^* v^* \implies \rho(P_{\pi^*}(s)) = \lambda^*$,
while every policy $\pi$ satisfies $P_\pi(s) v^* \ge \lambda^* v^* \implies \rho(P_\pi(s)) \ge \lambda^*$.
Thus $\lambda^* = \min_\pi \rho(P_\pi(s))$.

At $k = 2$, the level-$2$ lift minimum is a single scalar across $D_{p, 2, 1}$;
normalizing it to $1$, writing $A = 2^{-h s}$, $P : a \mapsto 2^h a \bmod p^2$,
and $B_a$ for the odd-branch weight ($0$ on the sterile row), the maximal
vector satisfying $v \le A P v + B$ is $h = (I - A P)^{-1} B$, so feasibility
holds iff $\min h \ge 1$. For $p = 3$ (on $s < 1/2$, non-forced rows satisfy
$4^{-s} + (3/4)^s > 1$), the minimum occurs at the sterile row $5 \bmod 9$,
whose cycle $5 \to 2 \to 8 \to 5$ gives
$(1/64)^s + (3/16)^s + (3/32)^s = 1$ ($\alpha_3(2, 1) = 0.436588393391...$).
For $p = 5$ (on $s < 1/3$, non-forced rows satisfy
$16^{-s} + (5/16)^s > 1$), the minimum occurs at the sterile row $13 \bmod 25$,
whose cycle $13 \to 8 \to 3 \to 23 \to 18 \to 13$ gives
$(1/16^5)^s + (5/32)^s + (5/4096)^s + (5/16384)^s + (5/524288)^s = 1$
($\alpha_5(2, 1) = 0.257795312401...$).

## Proof of (c): Limiting pressure, quinary ceiling, retarded ceilings, and anchored barrier

### Part (c1): Ternary KL limit $= 1$ conditional on `s14.3` `(83)`

Fix $0 < s < 1$ and $d = 1$ (other ternary carries follow by Part (b1)
conjugacy). Let $v \bmod 3^{q_0}$ be the favorable cylinder of `s14.3` `(83)`.
For every phase state $a \in D_{3, k, 1}$, pick $1 \le e \le E := 2 \cdot 3^{q_0}$
so that $t = (2^e a - 1)/3 \equiv v \pmod{3^{q_0}}$. By `(83)`, at depth $n$
and total $2 n$ every lift of $t$ has at least
$(4/3)^n \binom{2 n - 1}{n - 1} 2^{-2 n} / 1800 \gg (4/3)^n / \sqrt{n}$ valid
words. If a terminal leaf $x_n$ is divisible by $3$, increase its last gap
$g_n$ by $2$ (replacing $x_n$ by $4 x_n + 1$, a unit, with multiplicity $\le 2$
and total $2 n + 2$; all intermediate states are already units). Translating
each word into the phase tree of Part (b1) and stopping at the first phase
visit after division $n + 1$ gives prefix-disjoint branch histories of length
$\le E + 2 n + 3$, each carrying weight $\ge (3^{n + 1} / 2^{E + 2 n + 3})^s$,
for total weight $\gg_s (4/3)^{(1 - s) n} / \sqrt{n} > 1$ for a sufficiently
large fixed $n$.

Choose $k \ge q_0 + n + 3$. After $j \le n + 1$ divisions, any arbitrary choice
of high ternary digits still agrees with the physical residue through at least
$k - j \ge q_0 + 2 \ge 2$ digits, so fertility, waits, and all constructed
branch histories survive **every** lift policy $\pi$. If some policy had
$\rho(P_\pi(s)) \le 1$, its strictly positive Perron vector $u$ would satisfy
$P_\pi(s) u \le u$; expanding the finite stopped tree from a minimum coordinate
of $u$ would give $u_{\min} \ge (\text{total weight}) \cdot u_{\min} > u_{\min}$,
a contradiction. Thus $\min_\pi \rho(P_\pi(s)) > 1$, so by Part (b3)
$\alpha_3(k, 1) > s$ for all $k \ge q_0 + n + 3$. Since $\alpha_3(k, b) \ge \alpha_3(k, 1)$
and $\alpha_3(k, b) \le 1$ (from physical counting), $\lim_{k \to \infty} \alpha_3(k, b) = 1$
uniformly in $b \ge 1$.

### Part (c2): Zero-import quinary Haar ceiling and block-depth equivalence

Let $\langle \cdot \rangle$ denote normalized Haar measure on the $p$-adic
phase $\{a \in \mathbb{Z}_p : 2 a \equiv d \pmod p\}$. Multiplication by
$2^{p - 1}$ preserves Haar measure; for uniform $a$, $(2 a - d)/p$ is uniform
on $\mathbb{Z}_p$, each wait $t \in \{0, \dots, p - 2\}$ occurs with
probability $1/p$, and conditional on $t$, $2^t(2 a - d)/p$ is uniform on the
phase. Therefore $\langle U_s f \rangle = A_p(s)\langle f \rangle$ with
$$
A_p(s) = 2^{-(p - 1) s} + \frac{1}{p}\sum_{t = 0}^{p - 2} \left(\frac{p}{2^{t + 1}}\right)^s
= 1 + (1 - 2^{-(p - 1) s})\left(\frac{p^{s - 1}}{2^s - 1} - 1\right).
$$
Bounding every lift minimum by its average shows that any positive subsolution
$H_{k, b, s} v \ge v$ requires $A_p(s)^b \ge 1$, hence $A_p(s) \ge 1$. For
$p = 5$, $\phi(s) := \ln(5^{s - 1}/(2^s - 1))$ satisfies
$\phi''(s) = (\ln 2)^2 2^s / (2^s - 1)^2 > 0$ on $s > 0$,
$\lim_{s \to 0^+} \phi(s) = +\infty$, $\phi(1) = 0$, and
$\phi'(1) = \ln 5 - 2\ln 2 > 0$. Thus $\phi$ has a unique root
$\beta \in (0, 1)$ (certified $6509/10000 < \beta < 651/1000$,
$\beta = 0.650918639897975...$) and is strictly negative on $(\beta, 1)$,
ruling out all $s \in (\beta, 1)$. The $r$-th power inequality of Part (b2)
also excludes $s = 1$ (since $s = 1$ would imply feasibility for every
$s' \in (\beta, 1)$).

To prove $\sup_{k, b} \alpha_p(k, b) = \sup_k \alpha_p(k, 1)$: clearly
$\alpha_p(k, b) \ge \alpha_p(k, 1)$ for all $b \ge 1$. Conversely, if
$H_{k, b, s} v \ge v$ with $v > 0$, set $K := k + b$ and
$w := \operatorname{Lift} v$ on $D_{p, K, d}$. Over the first $b$ returns,
every lift choice at precision $K$ agrees on the $k$ terminal digits read by
$v$, so $F_{K, s}^b w = U_s^b w \ge w$. By superadditivity of $F_{K, s}$,
$z := \sum_{j = 0}^{b - 1} F_{K, s}^j w > 0$ satisfies
$F_{K, s} z \ge \sum_{j = 1}^{b} F_{K, s}^j w \ge z$, whence
$\alpha_p(K, 1) \ge s$. Combining with Part (b2)'s $5^9$ lower certificate
$464/1000 = 58/125$ proves (c2).

### Part (c3): Retarded backward-tree ceilings and fixed-depth anchored barrier

1. *Retarded ceilings:* In the retarded lift-minimum operator $F_\theta$ on
   fertile residues mod $p^l$ ($l \ge 2$) with branch weights
   $w_e = \min(1, (p / 2^e)^\theta)$ ($e \ge 1$), for each $e$ the eligible
   root classes correspond bijectively to fertile child classes mod $p^{l - 1}$
   via $u \equiv 2^{-e}(p v + d) \pmod{p^l}$. Bounding each minimum of $p$
   lifts by their average gives
   $\sum_u (F_\theta v)_u \le \frac{1}{p}\left(\sum_{e \ge 1} w_e\right)\sum_u v_u$.
   Because $w_e$ decreases with $\theta$:
   - For $p = 3, \theta = 3/4$:
     $\sum_{e \ge 1} w_e = 1 + \frac{3^{3/4}}{2^{3/4}(2^{3/4} - 1)} = 2.987998... < 3$.
   - For $p = 5, \theta = 1/2$:
     $\sum_{e \ge 1} w_e = 2 + \frac{\sqrt{5}}{2(\sqrt{2} - 1)} = 4.699172... < 5$.
   Hence $\sum (F_\theta v)_u < \sum v_u$ for every $v > 0$, precluding any
   positive subsolution at $\theta \ge 3/4$ ($p = 3$) or $\theta \ge 1/2$
   ($p = 5$).
2. *Fixed-depth anchored barrier:* If an odd start $x \le X$ hits a fixed
   anchor $a$ after $j \le k$ odd steps with valuation word $(g_1, \dots, g_j)$
   and total gap $G = \sum_{i = 1}^j g_i$, then
   $$
   2^G a = x \prod_{i = 0}^{j - 1} \left(p + \frac{d}{x_i}\right) \le X (p + |d|)^j.
   $$
   Hence $G \le L := \lfloor \log_2(X (p + |d|)^k / a) \rfloor$. Each positive
   word $(g_1, \dots, g_j)$ determines at most one start $x$ from $a$, and
   there are $\binom{L}{j}$ words of length $j$ with sum $\le L$ (zero if
   $L < j$). Summing over $0 \le j \le k$ yields
   $O_{p, d, k, a}((1 + \log X)^k)$ starts, which has zero relative density in
   every positive-density progression.
