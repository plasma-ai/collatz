---
name: theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp
desc: |
  Corpus-only universal odd-class full-Collatz reduction (untimed via
  L13707(a), fixed-target via s14.3 (79)-(82), clocked c > kappa via L13707
  per-head bound) and quinary transfer; zero-import exact rational LP frontier:
  1-step 3^13 in (0.863, 0.864) (all 3 carries), 2-step 3^11 in (0.845, 0.846)
  > alpha_3(11, 1), 5^9 in (0.464, 0.465); ternary limit 1 via (83), quinary
  ceiling beta = 0.650918..., retarded < 3/4, < 1/2, and anchored
  O_k((1 + log X)^k).
tags: []
sources: []
id: L13757
statement: |
  For p in {3, 5} and unit carry d in {1, -1, 5} (for p = 3) or d = 1 (for
  p = 5), write S(x) = (p x + d) / 2^(v_2(p x + d)) on positive odd integers,
  T(x) = x/2 (x even), (p x + d)/2 (x odd) on Z_(>= 1), B(y) for the set of
  starts whose orbit visits y (including time zero), kappa := (2 - log_2 3)^(-1)
  = 2.40942083..., and tau_1(x) = inf{j >= 0 : S^j(x) = 1} (+infinity on miss).
  For Q = 2^a 3^b (a, b >= 0) and residue r mod Q, an odd cylinder
  A = {x > 0 : x odd, x = r mod Q} is eligible iff a = 0 or r is odd; set
  q := lcm(2, Q), N_A(X) := #{x in A : x <= X} = X/q + O(1), and
  D_A(X, h) := #{x in A cap [1, X] : tau_1(x) > h}.
  (a) UNIVERSAL ODD-RESIDUE-CLASS FULL-COLLATZ REDUCTION AND QUINARY TRANSFER:
  (a1) Untimed equivalence (conditional on L13707(a) at statement level): for
  3x + 1 and every eligible odd class A mod 2^a 3^b (including sterile 3 | r;
  minimum proper odd modulus Q = 3; and extending to all integer classes mod
  2^a 3^b by fixed doubling), universal 1-hitting of all positive integers is
  equivalent to
    limsup_(X -> infinity) #(A cap B(1) cap [1, X]) / N_A(X) = 1
  (and equivalently to upper relative logarithmic density 1 in A).
  (a2) Fixed-target linear floor (conditional on the selected density
  G_fin^(n, s) >= pi_n(s) / 1800 from the s14.3 telescope (79)-(82) preceding
  (83)): for p = 3, d in {1, -1, 5}, every fertile odd y (3 nmid y), and every
  fixed c_0 > kappa, for all sufficiently large X/y there are at least
  2^(-22) X / (B y) distinct odd starts <= X (with p_0 = 3,176,250,
  q_0 = 3,561,250, B = 2^(p_0 + 32 + 2 * 3^(q_0))) reaching y within
  c_0 log_2(X/y) odd steps, transferring to >>_(A, y) X odd starts in every
  eligible class A mod 2^a 3^b.
  (a3) Clocked late-hit theorem and clocked equivalence (conditional on the
  per-head upper bound O_(d, c)(2^h / z) in L13707/_proof.md resting on L30,
  L118, and entropy_route s02, s04, s14.1-s14.2 (74)-(76)): for p = 3,
  d in {1, -1, 5}, and every fixed c > kappa,
    #{x <= X odd : c log_2 X < tau_1(x) < infinity} = o(X),
  so D_A(X, floor(c log_2 X)) = D_A(X, infinity) + o(X) for every eligible A.
  Hence on 3x + 1, with (a1) (so also conditional on L13707(a)), universal
  1-hitting is equivalent to
    liminf_(X -> infinity) D_A(X, floor(c log_2 X)) / N_A(X) = 0
  (and implies that the limit is 0).
  (a4) Quinary transfer control (zero-import): for 5x + 1, every fertile odd
  target (5 nmid y) has odd ancestors in every eligible class A mod 2^a 3^b at
  uniformly bounded depth and height factor.
  (b) ZERO-IMPORT EXACT RATIONAL FINITE-LEVEL KL LP FRONTIER AND COHERENT BLOCKS:
  Let h = p - 1, D_(p, k, d) = {a mod p^k : 2 a = d mod p} (p^(k - 1) phase
  classes), U_s the exact p-adic phase-return operator
  (U_s f)(a) = 2^(-h s) f(2^h a) + 1_(p nmid b) (p / 2^(t + 1))^s f(2^t b)
  where b = (2 a - d) / p and t in [0, h - 1] satisfies 2^(t + 1) b = d mod p,
  F_(k, s) the 1-step min-of-lifts operator, and
  (H_(k, b, s) v)_a := min_(tilde(a) = a mod p^k) (U_s^b Lift v)(tilde(a))
  (tilde(a) mod p^(k + b)) the coherent b-step block operator, with optimum
  alpha_p(k, b) := sup{s in [0, 1] : exists v > 0, H_(k, b, s) v >= v}.
  (b1) Exact carry conjugacy and physical frontier theorem: multiplication by d
  conjugates H_(k, b, s) identically across d in {1, -1, 5} for p = 3. Every
  strict positive subsolution H_(k, b, s) v > v proves
  #(B(y) cap [1, X]) >>_(y, s) X^s for every fertile odd anchor y (and
  >>_(A, y) X^s odd predecessors in every eligible class A mod 2^a 3^b).
  (b2) Exact rational LP brackets (28 one-step and 18 coherent multi-step
  certificates, live-constructed and unrounded exact-integer verified in
  evidence/main.py across all carries):
    - 1-step (b = 1) at 3^13 (all three carries d in {1, -1, 5}):
        863/1000 < alpha_3(13, 1) < 864/1000,
      with lower levels k in {2, 4, 8, 11, 12} bracketed in (436, 437),
      (689, 690), (803, 804), (841, 842), (853, 854) over 1000.
    - 2-step coherent block (b = 2) at 3^11 (all three carries):
        845/1000 < alpha_3(11, 2) < 846/1000  (> alpha_3(11, 1) < 842/1000),
      with (3, 8, b in {2, 3, 4}) in (807, 808), (811, 812), (816, 817) and
      (3, 10, b = 3) in (837, 838) over 1000.
    - 1-step (b = 1) at 5^9:
        464/1000 < alpha_5(9, 1) < 465/1000,
      with k = 2..8 in (257, 258), (297, 298), (333, 334), (380, 381),
      (410, 411), (432, 433), (449, 450), coherent (5, 5, b in {2, 3, 4}) in
      (391, 392), (403, 404), (411, 412) (> alpha_5(6, 1)), and (5, 7, b = 2)
      in (438, 439) over 1000.
  (b3) Exact finite spectral formula and level-2 equations: for b = 1, the
  nonlinear eigenvalue of F_(k, s) equals min_pi rho(P_pi(s)) over all lift
  policies pi. At level k = 2, alpha_3(2, 1) = 0.436588393391... solves
  (1/64)^s + (3/16)^s + (3/32)^s = 1 and alpha_5(2, 1) = 0.257795312401...
  solves (1/16^5)^s + (5/32)^s + (5/4096)^s + (5/16384)^s + (5/524288)^s = 1.
  (c) LIMITING PRESSURE, QUINARY CEILING, RETARDED CEILINGS, AND ANCHORED BARRIER:
  (c1) Ternary KL limit (conditional on s14.3 (83)): lim_(k -> infinity)
  alpha_3(k, 1) = 1, and hence lim_(k -> infinity) alpha_3(k, b) = 1 uniformly
  in b >= 1 for all three ternary carries.
  (c2) Quinary Haar ceiling and block-depth equivalence (zero-import): on the
  p-adic phase, <U_s f> = A_p(s) <f> with
  A_p(s) - 1 = (1 - 2^(-(p - 1) s)) (p^(s - 1)/(2^s - 1) - 1). For both
  p in {3, 5}, sup_(k, b) alpha_p(k, b) = sup_k alpha_p(k, 1). For p = 5,
  5^(s - 1) = 2^s - 1 has a unique root beta = 0.650918639897975... in (0, 1)
  (6509/10000 < beta < 651/1000), and
    58/125 < sup_(k, b) alpha_5(k, b) = sup_k alpha_5(k, 1) <= beta < 651/1000.
  (c3) Retarded backward-tree ceilings and fixed-depth anchored barrier
  (zero-import): for the retarded min-of-lifts operator with weights
  w_e = min(1, (p / 2^e)^theta) at every finite level l >= 2, no positive
  subsolution exists for theta >= 3/4 when p = 3 (1 + 3^(3/4)/(2^(3/4)(2^(3/4) - 1))
  = 2.987998... < 3) or for theta >= 1/2 when p = 5 (2 + sqrt(5)/(2(sqrt(2) - 1))
  = 4.699172... < 5). For any fixed anchor a and fixed depth k >= 0, odd starts
  x <= X reaching a in <= k odd steps number O_(p, d, k, a)((1 + log X)^k),
  having zero relative density in every positive-density progression.
  [map: accelerated S and shortcut T]
status: proved
tier: 0
depends_on:
  - L30
  - L118
  - L13707
created: 2026-12-10T01:22:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_proof|_proof]]: Proof of L13757: aggregate and fixed-target odd-class reduction via L13707(a), s14.3 (79)-(82), and L13707/_proof.md per-head bound; quinary mod-3^b transfer; physical frontier theorem and exact integer 1-step / coherent multi-step LP certification; level-2 closed equations; ternary KL limit 1 via s14.3 (83); quinary Haar ceiling beta and block-depth equivalence; retarded < 3/4, < 1/2 obstructions and anchored O_k((1 + log X)^k) barrier.

[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/_index|evidence/]]: Zero-assert exact-integer and flint.arb verification suite for L13757 live-constructing and verifying all 28 one-step LP certificates (through 3^13 and 5^9, all ternary carries) and all 18 coherent multi-step block certificates (through 3^11 b=2 and 5^5 b=4) in unrounded Python integers, plus level-2 exact roots, quinary ceiling beta, retarded ceilings, class transport, and 2^24 witness replays.

***

**Establishes the corpus-only universal odd-residue-class full-Collatz reduction
(untimed via `L13707(a)`, fixed-target linear via `s14.3` `(79)`–`(82)`, and
clocked $c > \kappa$ via the per-head bound of `L13707/_proof.md`, with zero
Lau and zero Vandehey imports), delivers a zero-import exact-rational finite-level
KL LP frontier across all ternary carries and $5x+1$ (1-step $3^{13} \to (0.863, 0.864)$,
coherent 2-step $3^{11} \to (0.845, 0.846) > \alpha_3(11, 1)$, and 1-step
$5^9 \to (0.464, 0.465)$), and proves ternary KL limit $1$ conditional on
`s14.3` `(83)`, the zero-import quinary Haar ceiling
$\beta = 0.650918639897975...$, retarded $< 3/4$ and $< 1/2$ ceilings, and the
fixed-depth anchored $O_k((1 + \log X)^k)$ barrier.**

## Statement

For $p \in \{3, 5\}$ and carry $d \in \{1, -1, 5\}$ ($p = 3$) or $d = 1$
($p = 5$), write $S(x) = (p x + d) / 2^{v_2(p x + d)}$ on positive odd
integers, $T(x) = x/2$ ($x$ even) and $(p x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $B(y)$ for the set of starts visiting $y$ (including time
zero), $\kappa := (2 - \log_2 3)^{-1} = 2.40942083...$, and
$\tau_1(x) = \inf\{j \ge 0 : S^j(x) = 1\}$ ($+\infty$ on miss). For
$Q = 2^a 3^b$ ($a, b \ge 0$) and residue $r \bmod Q$, the odd cylinder
$A = \{x > 0 : x \text{ odd},\; x \equiv r \pmod Q\}$ is **eligible** iff
$a = 0$ or $r$ is odd; set $q := \operatorname{lcm}(2, Q)$,
$N_A(X) := \#(A \cap [1, X]) = X/q + O(1)$, and
$D_A(X, h) := \#\{x \in A \cap [1, X] : \tau_1(x) > h\}$.

- **(a) Universal odd-residue-class full-Collatz reduction and quinary transfer.**
  - *(a1) Untimed equivalence (conditional on `L13707(a)` statement level):*
    For $3x+1$ and every eligible odd class $A \bmod 2^a 3^b$ (including
    sterile $3 \mid r$; minimum proper odd modulus $Q = 3$; and extending to
    every integer class mod $2^a 3^b$ by fixed doubling), universal $1$-hitting
    of all positive integers is equivalent to

    $$
    \limsup_{X \to \infty} \frac{\#(A \cap B(1) \cap [1, X])}{N_A(X)} = 1
    $$

    (equivalently, upper relative logarithmic density $1$ in $A$).

  - *(a2) Fixed-target linear floor (conditional on the selected density
    $G_{\mathrm{fin}}^{n, s} \ge \pi_n(s)/1800$ from the `s14.3` telescope
    `(79)`–`(82)` immediately preceding `(83)`):* For $p = 3$,
    $d \in \{1, -1, 5\}$, every fertile odd $y$ ($3 \nmid y$), and every fixed
    $c_0 > \kappa$, for all sufficiently large $X/y$ there are at least
    $2^{-22} X / (B y)$ distinct odd starts $\le X$ (with
    $p_0 = 3{,}176{,}250$, $q_0 = 3{,}561{,}250$,
    $B = 2^{p_0 + 32 + 2 \cdot 3^{q_0}}$) visiting $y$ within
    $c_0 \log_2(X/y)$ odd steps, transferring to $\gg_{A, y} X$ odd starts in
    every eligible class $A \bmod 2^a 3^b$.
  - *(a3) Clocked late-hit theorem and equivalence (conditional on the per-head
    upper bound $O_{d, c}(2^h/z)$ in `L13707/_proof.md`, resting on `L30`,
    `L118`, and `entropy_route` `s02`, `s04`, `s14.1`–`s14.2` `(74)`–`(76)`):*
    For $p = 3$, $d \in \{1, -1, 5\}$, and every fixed $c > \kappa$,

    $$
    \#\{x \le X \text{ odd} : c \log_2 X < \tau_1(x) < \infty\} = o(X),
    $$

    hence $D_A(X, \lfloor c \log_2 X \rfloor) = D_A(X, \infty) + o(X)$ for
    every eligible $A$. On $3x+1$, with (a1) (so also conditional on
    `L13707(a)`), universal $1$-hitting is equivalent to
    $\liminf_{X \to \infty} D_A(X, \lfloor c \log_2 X \rfloor) / N_A(X) = 0$
    (and implies that the limit is $0$).

  - *(a4) Quinary transfer control (zero-import):* For $5x+1$, every fertile
    odd target ($5 \nmid y$) has odd ancestors in every eligible class
    $A \bmod 2^a 3^b$ at uniformly bounded depth and height factor.

- **(b) Zero-import exact rational finite-level KL LP frontier and coherent blocks.**
  Let $h = p - 1$ and
  $D_{p, k, d} = \{a \bmod p^k : 2 a \equiv d \pmod p\}$ ($p^{k - 1}$ phase
  classes). Define the exact $p$-adic phase-return operator
  $(U_s f)(a) = 2^{-h s} f(2^h a) + \mathbf{1}_{p \nmid b}(p / 2^{t + 1})^s f(2^t b)$,
  where $b = (2 a - d)/p$ and $t \in [0, h - 1]$ is the unique wait with
  $2^{t + 1} b \equiv d \pmod p$, the 1-step min-of-lifts operator $F_{k, s}$,
  and the coherent $b$-step block operator

  $$
  (H_{k, b, s} v)_a := \min_{\tilde{a} \equiv a \pmod{p^k}} (U_s^b \operatorname{Lift} v)(\tilde{a}) \qquad (\tilde{a} \bmod p^{k + b}),
  $$

  with optimum
  $\alpha_p(k, b) := \sup\{s \in [0, 1] : \exists v > 0,\; H_{k, b, s} v \ge v\}$.

  - *(b1) Carry conjugacy and physical frontier theorem:* Multiplication by $d$
    conjugates $H_{k, b, s}$ identically across $d \in \{1, -1, 5\}$ for
    $p = 3$. Every strict positive subsolution $H_{k, b, s} v > v$ proves
    $\#(B(y) \cap [1, X]) \gg_{y, s} X^s$ for every fertile odd anchor $y$, and
    $\gg_{A, y} X^s$ odd predecessors in every eligible class
    $A \bmod 2^a 3^b$.
  - *(b2) Exact rational LP brackets (28 one-step and 18 coherent multi-step
    certificates, all live-constructed and exact-integer verified in
    [evidence/main.py](evidence/main.py)):*
    - **1-step ($b = 1$) at $3^{13}$ (all three carries):**
      $863/1000 < \alpha_3(13, 1) < 864/1000$ (lower levels
      $k \in \{2, 4, 8, 11, 12\}$ bracketed in $(436, 437)$, $(689, 690)$,
      $(803, 804)$, $(841, 842)$, $(853, 854)$ over $1000$).
    - **2-step coherent block ($b = 2$) at $3^{11}$ (all three carries):**
      $845/1000 < \alpha_3(11, 2) < 846/1000$, strictly exceeding
      $\alpha_3(11, 1) < 842/1000$ (with $(3, 8, b \in \{2, 3, 4\})$ in
      $(807, 808)$, $(811, 812)$, $(816, 817)$ and $(3, 10, b = 3)$ in
      $(837, 838)$ over $1000$).
    - **1-step ($b = 1$) at $5^9$:**
      $464/1000 < \alpha_5(9, 1) < 465/1000$ (levels $k = 2..8$ in
      $(257, 258)$, $(297, 298)$, $(333, 334)$, $(380, 381)$, $(410, 411)$,
      $(432, 433)$, $(449, 450)$; coherent $(5, 5, b \in \{2, 3, 4\})$ in
      $(391, 392)$, $(403, 404)$, $(411, 412)$ beating $\alpha_5(6, 1)$, and
      $(5, 7, b = 2)$ in $(438, 439)$ over $1000$).
  - *(b3) Exact spectral characterization and level-2 equations:* For $b = 1$,
    the nonlinear eigenvalue of $F_{k, s}$ equals $\min_\pi \rho(P_\pi(s))$
    over all lift-selection policies $\pi$. At level $k = 2$,
    $\alpha_3(2, 1) = 0.436588393391...$ is the unique positive root of
    $(1/64)^s + (3/16)^s + (3/32)^s = 1$, and
    $\alpha_5(2, 1) = 0.257795312401...$ is the unique positive root of
    $(1/16^5)^s + (5/32)^s + (5/4096)^s + (5/16384)^s + (5/524288)^s = 1$.

- **(c) Limiting pressure, quinary ceiling, retarded ceilings, and anchored barrier.**
  - *(c1) Ternary KL limit (conditional on `s14.3` `(83)`):*
    $\lim_{k \to \infty} \alpha_3(k, 1) = 1$, and hence
    $\lim_{k \to \infty} \alpha_3(k, b) = 1$ uniformly in $b \ge 1$ for all
    three ternary carries.
  - *(c2) Quinary Haar ceiling and block-depth equivalence (zero-import):*
    With normalized Haar mean $\langle \cdot \rangle$ on the $p$-adic phase,
    $\langle U_s f \rangle = A_p(s)\langle f \rangle$ where
    $A_p(s) - 1 = (1 - 2^{-(p - 1) s})(p^{s - 1}/(2^s - 1) - 1)$. For both
    $p \in \{3, 5\}$, $\sup_{k, b} \alpha_p(k, b) = \sup_k \alpha_p(k, 1)$.
    For $p = 5$, $5^{s - 1} = 2^s - 1$ has a unique root
    $\beta = 0.650918639897975... \in (6509/10000, 651/1000)$ in $(0, 1)$, and

    $$
    \frac{58}{125} < \sup_{k, b} \alpha_5(k, b) = \sup_k \alpha_5(k, 1) \le \beta < \frac{651}{1000}.
    $$

  - *(c3) Retarded backward-tree ceilings and fixed-depth anchored barrier
    (zero-import):* For the retarded min-of-lifts operator with weights
    $w_e = \min(1, (p / 2^e)^\theta)$ at every finite level $l \ge 2$, no
    positive subsolution exists for $\theta \ge 3/4$ when $p = 3$
    ($1 + 3^{3/4}/(2^{3/4}(2^{3/4} - 1)) = 2.987998... < 3$) or for
    $\theta \ge 1/2$ when $p = 5$
    ($2 + \sqrt{5}/(2(\sqrt{2} - 1)) = 4.699172... < 5$). For any fixed
    anchor $a$ and depth $k \ge 0$, odd starts $x \le X$ reaching $a$ in
    $\le k$ odd steps number $O_{p, d, k, a}((1 + \log X)^k)$, giving zero
    relative density in every positive-density progression.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) isolates a completely Lau-free and Vandehey-free corpus reduction
showing that, relative to `L13707(a)` (and, for the clock, the per-head bound
of its proof), verifying density $1$ of $1$-hitting (even under the finite odd
clock $\lfloor c\log_2 X \rfloor$ for any $c > \kappa = 2.40942083...$) in any
single eligible odd residue class modulo $2^a 3^b$ (such as $3 \bmod 6$,
$1 \bmod 162$, or $21 \bmod 864$) is equivalent to full Collatz.

Clause (b) constructs a zero-float, exact-integer finite-level KL LP suite
covering both 1-step operators $F_{k, s}$ and coherent multi-step operators
$H_{k, b, s}$ (where all branches share a single lift mod $p^{k + b}$ before
minimizing), paired with a self-contained physical frontier proof that handles
advanced branches cleanly without relying on the printed `(L4)` index
convention of Krasikov–Lagarias (2003). Note the exact parameter separation:
$X^{0.863}$ is certified by the **1-step** $3^{13}$ vector (all three ternary
carries), while the **2-step** coherent block at $3^{11}$ certifies $X^{0.845}$
(beating the 1-step $3^{11}$ optimum $\alpha_3(11, 1) \in (0.841, 0.842)$).
On $5x+1$, the 1-step ladder reaches $(0.464, 0.465)$ at $5^9$ while Clause (c2)
establishes the structural upper wall $\beta = 0.650918639897975...$ for the
entire quinary finite-level LP family.

## What it does not give

- Does not prove density $1$ of $B(1)$ in any residue class, nor does it decide
  whether $\sup_k \alpha_5(k, 1)$ equals the Haar ceiling
  $\beta = 0.650918639897975...$.
- The finite-level KL exponent $0.863$ at $3^{13}$ is lower than the level-22
  $3x+1$ certificate $\gamma_{22} > 0.92465$ in
  [[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|L13732(b)]];
  Clause (b)'s distinct contributions are the coherent multi-step block operator
  $H_{k, b, s}$, exact all-carry transfer to $3x - 1$ and $3x + 5$, the $5x+1$
  ladder through $5^9$, and the self-contained frontier proof.
- The finite-level LP bounds in Clause (b) are starting-height bounds without
  a short clock; clocked power floors are established separately in `L13732(c)`.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  established the four-density equivalence and per-head upper bound (resting on
  `L30`, `L118`, and Vandehey-free `entropy_route` `s02`, `s04`, `s08`,
  `s14.1`–`s14.3`);
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov–Lagarias (2003), Theorem 2.2]]
  introduced the one-step ternary difference-inequality LP (context only);
  [[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias (2009)]]
  studied the stochastic scalar equation $p^{s-1} = 2^s - 1$ (context only);
  [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
  and `L13732` established the level-5 retarded and level-19..22 ternary KL
  certificates.
- **New here:** Lau-free, Vandehey-free universal odd-class reduction (untimed,
  fixed-target linear via `s14.3` `(79)`–`(82)`, and clocked $c > \kappa$ via
  `L13707/_proof.md`); zero-import quinary mod-$3^b$ transfer; coherent
  multi-step operator $H_{k, b, s}$, self-contained physical frontier proof,
  exact-integer certification of all 28 one-step and 18 multi-step brackets
  across all ternary carries and $5x+1$, level-2 closed equations, ternary
  limit $1$ directly from `s14.3` `(83)`, quinary Haar ceiling $\beta$ and
  block-depth equivalence, retarded $< 3/4, < 1/2$ obstructions, and fixed-depth
  anchored $O_k((1 + \log X)^k)$ barrier.

## Standing

Proved, tier 0 (author-recorded). Clauses (a4), (b), (c2), and (c3) are
**zero-import** (zero external papers, zero private-corpus premises). Zero Lau
and zero Vandehey inputs are used anywhere (note that `entropy_route` credits
unrefereed preprints internally while supplying author-recorded in-corpus
arguments).

**Dependency roles.**

- [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
  (proved, tier 0, Vandehey-free `entropy_route`): Clause (a1) consumes only
  the statement of `L13707(a)`. Clause (a3) consumes the internal per-head
  upper bound $O_{d, c}(2^h / z)$ in
  [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof|L13707/_proof.md]],
  resting on
  [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (tier 1),
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] (tier 0), and
  `entropy_route`
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  Sections 14.1–14.2 `(74)`–`(76)`.
- `entropy_route`
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  Section 14.3: Clause (a2) consumes specifically the **selected** density
  $G_{\mathrm{fin}}^{n, s} \ge \pi_n(s)/1800$ from the `s14.3` telescope
  `(79)`–`(82)` immediately preceding `(83)` (not display `(83)` alone);
  Clause (c1) consumes the unrestricted cylinder density `(83)` directly.
- `L83`, `L5432`, `L13732`, Krasikov–Lagarias (2003), and
  Kontorovich–Lagarias (2009) are cited for context and comparison only.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(c) for
  tier-1 promotion, and independently verify the `L13707` / `entropy_route`
  `s02`–`s14.3` inputs consumed in Clauses (a1)–(a3) and (c1).
- [ ] Determine whether $\sup_k \alpha_5(k, 1)$ attains the Haar ceiling
  $\beta = 0.650918639897975...$ or falls strictly below it.
- [ ] Attack density-$1$ $1$-hitting on a single eligible odd residue class
  modulo $2^a 3^b$, which by Clause (a) settles full Collatz
  ([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).
