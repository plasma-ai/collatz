---
name: theory/spine_potential/L13630_base2_spectral_transfer_operator
desc: |
  Exact 2-term Base-2 shift-autocorrelation recurrence, finite-rank
  Collatz-Wielandt spectral transfer operator on Z/(2^(d-1))Z x Z/2^d Z
  contracting block-L^k norms for all b >= d + 1, asymptotic rate bound
  limsup_b F_(k,b)(z) <= (1/2) log_2 lambda, and zero-float exact integer
  certification criterion for rational tilts z = u/v > 0.
tags: []
sources: []
id: L13630
statement: |
  Let T(x) = x/2 (x even), T(x) = (3x + 1)/2 (x odd) be the shortcut map,
  a_b(x) = sum_(j=0)^(b-1) (T^j(x) mod 2) for x in Z/2^b Z, and for real
  z > 0 and integer k >= 1 put A_(k,b)(z) = sum_(d mod 2^b)
  (sum_(y mod 2^b) z^(a_b(y) + a_b(y + d)))^k and
  F_(k,b)(z) = (log_2 A_(k,b)(z)) / (2 k b). Define the shift-autocorrelation
  Gamma_(b,Delta)(d; z) = sum_(y mod 2^b) z^(a_b(y) + a_b(3^Delta y + d))
  for Delta in Z and d in Z/2^b Z (with 3^Delta reduced mod 2^b), so that
  A_(k,b)(z) = sum_(d mod 2^b) Gamma_(b,0)(d; z)^k.
  (a) EXACT 2-TERM BASE-2 RECURRENCE: for every b >= 2, Delta in Z, z > 0,
  and d in Z/2^b Z with q = floor(d/2) in Z/2^(b-1) Z, putting
  s_e(Delta) = ((3^Delta mod 2^b) - 1)/2 mod 2^(b-1) and
  s_o(Delta) = (1 - (3^(Delta-1) mod 2^b))/2 mod 2^(b-1),
  Gamma_(b,Delta)(2q; z) = Gamma_(b-1,Delta)(q; z) +
  z^2 Gamma_(b-1,Delta)(3q - s_e(Delta); z) and
  Gamma_(b,Delta)(2q + 1; z) = z Gamma_(b-1,Delta+1)(3q + 2; z) +
  z Gamma_(b-1,Delta-1)(q + s_o(Delta); z).
  (b) FINITE-RANK BASE-2 COLLATZ-WIELANDT OPERATOR: fix d >= 2 and set
  P_d = 2^(d-1) = ord_(2^(d+1))(3). For b >= d, r in Z/P_d Z, and
  w in Z/2^d Z, put
  W_bar_b^(d)(r, w) = max_(Delta == r mod P_d)
  (sum_(x in Z/2^b Z, x == w mod 2^d) Gamma_(b,Delta)(x; z)^k)^(1/k).
  Define linear operators M_0, M_1 on R_(>=0)^(P_d x 2^d) using
  q_c(w) = floor(w/2) + c 2^(d-1) (c in {0, 1}) by
  (M_c V)(r, w) = V(r, q_c(w)) + z^2 V(r, 3 q_c(w) - s_e(r)) for even w and
  (M_c V)(r, w) = z (V(r + 1, 3 q_c(w) + 2) + V(r - 1, q_c(w) + s_o(r)))
  for odd w, and put T_(d,z,k)^(2)(V) = ((M_0 V)^k + (M_1 V)^k)^(1/k). Then:
  (1) W_bar_b^(d) <= T_(d,z,k)^(2)(W_bar_(b-1)^(d)) entrywise for every
  b >= d + 1;
  (2) if V > 0 entrywise and lambda > 0 satisfy T_(d,z,k)^(2)(V) <= lambda V
  entrywise, then limsup_(b -> infinity) F_(k,b)(z) <= (1/2) log_2 lambda;
  hence for every eps > 0 there exists b_0 >= d such that
  F_(k,b)(z) < (1/2) log_2 lambda + eps for all b >= b_0.
  (c) ZERO-FLOAT EXACT INTEGER CERTIFICATION: for rational z = u/v > 0
  (u, v in Z_(>=1)), strictly positive integer matrix V in Z_(>=1)^(P_d x 2^d),
  and integers p_R, q_R >= 1, put A_c = v^2 M_c V in Z_(>=1)^(P_d x 2^d)
  (c in {0, 1}). If q_R^k (A_0(r, w)^k + A_1(r, w)^k) <= (p_R V(r, w))^k
  for all (r, w), then T_(d,z,k)^(2)(V) <= (p_R / (v^2 q_R)) V and
  limsup_(b -> infinity) F_(k,b)(z) <= (1/2) log_2(p_R / (v^2 q_R)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/spine_potential/L13630_base2_spectral_transfer_operator

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_proof|_proof]]: Proof of L13630: parity splitting of the Base-2 shift-autocorrelation
into an exact 2-term recurrence, exact block-L^k Minkowski contraction
into the finite-rank Collatz-Wielandt operator on Z/(2^(d-1))Z x Z/2^d Z,
asymptotic rate bound, and zero-float integer certification criterion.

[[theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence/_index|evidence/]]: Exact Python and 256-bit flint.arb verification for L13630: brute-force
Fraction check of clause (a) at b = 5, direct arb contraction check of
clause (b.1) at d = 2, b = 4, k = 3, and live zero-float exact integer
certifications via clause (c) at d = 6 and d = 8.

***

**The Base-2 tilted autocorrelation moments $A_{k,b}(z)$ satisfy an exact
2-term shift-autocorrelation recurrence whose block-$L^k$ norms contract
into a finite-rank nonlinear Collatz–Wielandt operator on
$\mathbb{Z}/2^{d-1}\mathbb{Z} \times \mathbb{Z}/2^d\mathbb{Z}$, yielding
zero-float certified upper bounds on the asymptotic rate
$\limsup_{b \to \infty} F_{k,b}(z)$ at cost $O(4^d)$ independent of $b$.**

## Statement

Let $T(x) = x/2$ ($x$ even) and $T(x) = (3x + 1)/2$ ($x$ odd) be the
shortcut map, $a_b(x) = \sum_{j=0}^{b-1} (T^j(x) \bmod 2)$ for
$x \in \mathbb{Z}/2^b\mathbb{Z}$, and for real $z > 0$ and integer
$k \ge 1$ put

$$
A_{k,b}(z) = \sum_{d \in \mathbb{Z}/2^b\mathbb{Z}}
\left(\sum_{y \in \mathbb{Z}/2^b\mathbb{Z}} z^{a_b(y) + a_b(y + d)}\right)^k,
\qquad
F_{k,b}(z) = \frac{\log_2 A_{k,b}(z)}{2 k b}.
$$

For $\Delta \in \mathbb{Z}$ and $d \in \mathbb{Z}/2^b\mathbb{Z}$, define
the **shift-autocorrelation** (with $3^\Delta$ reduced modulo $2^b$)

$$
\Gamma_{b,\Delta}(d; z)
:= \sum_{y \in \mathbb{Z}/2^b\mathbb{Z}} z^{a_b(y) + a_b(3^\Delta y + d)},
$$

so that $A_{k,b}(z) = \sum_{d \bmod 2^b} \Gamma_{b,0}(d; z)^k$.

- **(a) Exact 2-term Base-2 recurrence.** For every integer $b \ge 2$,
  every $\Delta \in \mathbb{Z}$, every $z > 0$, and every
  $d \in \mathbb{Z}/2^b\mathbb{Z}$ with $q = \lfloor d/2 \rfloor \in \mathbb{Z}/2^{b-1}\mathbb{Z}$,
  put
  $s_e(\Delta) = \bigl((3^\Delta \bmod 2^b) - 1\bigr)/2 \bmod 2^{b-1}$ and
  $s_o(\Delta) = \bigl(1 - (3^{\Delta - 1} \bmod 2^b)\bigr)/2 \bmod 2^{b-1}$.
  Then

  $$
  \Gamma_{b,\Delta}(2q; z)
  = \Gamma_{b-1,\Delta}(q; z) + z^2 \Gamma_{b-1,\Delta}\bigl(3q - s_e(\Delta); z\bigr),
  $$

  $$
  \Gamma_{b,\Delta}(2q + 1; z)
  = z \Gamma_{b-1,\Delta+1}(3q + 2; z) + z \Gamma_{b-1,\Delta-1}\bigl(q + s_o(\Delta); z\bigr).
  $$

- **(b) Finite-rank Base-2 Collatz–Wielandt operator.** Fix an integer
  $d \ge 2$ and put $P_d := 2^{d-1} = \mathrm{ord}_{2^{d+1}}(3)$, so
  $s_e(\Delta), s_o(\Delta) \bmod 2^d$ depend only on $\Delta \bmod P_d$.
  For $b \ge d$, $r \in \mathbb{Z}/P_d\mathbb{Z}$, and
  $w \in \mathbb{Z}/2^d\mathbb{Z}$, define
  $\overline{W}_b^{(d)} \in \mathbb{R}_{\ge 0}^{P_d \times 2^d}$ by

  $$
  \overline{W}_b^{(d)}(r, w)
  := \max_{\substack{\Delta \in \mathbb{Z} \\ \Delta \equiv r \pmod{P_d}}}
  \left(\sum_{\substack{x \in \mathbb{Z}/2^b\mathbb{Z} \\ x \equiv w \pmod{2^d}}}
  \Gamma_{b,\Delta}(x; z)^k\right)^{1/k}.
  $$

  For $c \in \{0, 1\}$, set $q_c(w) := \lfloor w/2 \rfloor + c \cdot 2^{d-1} \in \mathbb{Z}/2^d\mathbb{Z}$,
  define linear operators $M_0, M_1$ on $\mathbb{R}_{\ge 0}^{P_d \times 2^d}$ by

  $$
  (M_c V)(r, w) := \begin{cases}
  V(r, q_c(w)) + z^2 V\bigl(r, 3 q_c(w) - s_e(r)\bigr), & w \text{ even}, \\
  z \Bigl(V\bigl(r + 1, 3 q_c(w) + 2\bigr) + V\bigl(r - 1, q_c(w) + s_o(r)\bigr)\Bigr), & w \text{ odd},
  \end{cases}
  $$

  and put $\mathcal{T}_{d,z,k}^{(2)}(V) := \bigl((M_0 V)^k + (M_1 V)^k\bigr)^{1/k}$
  entrywise. Then:
  1. *Exact contraction:* $\overline{W}_b^{(d)} \le \mathcal{T}_{d,z,k}^{(2)}\bigl(\overline{W}_{b-1}^{(d)}\bigr)$
     entrywise for every $b \ge d + 1$.
  2. *Collatz–Wielandt asymptotic rate bound:* if $V \in \mathbb{R}_{>0}^{P_d \times 2^d}$
     and $\lambda > 0$ satisfy $\mathcal{T}_{d,z,k}^{(2)}(V) \le \lambda V$
     entrywise, then $\limsup_{b \to \infty} F_{k,b}(z) \le \frac{1}{2}\log_2 \lambda$.
     In particular, for every $\varepsilon > 0$ there exists an explicit
     $b_0 \ge d$ such that $F_{k,b}(z) < \frac{1}{2}\log_2 \lambda + \varepsilon$
     for all $b \ge b_0$.

- **(c) Zero-float exact integer certification.** Let $z = u/v > 0$ be
  rational ($u, v \in \mathbb{Z}_{\ge 1}$), $V \in \mathbb{Z}_{\ge 1}^{P_d \times 2^d}$,
  and $p_R, q_R \in \mathbb{Z}_{\ge 1}$, and put
  $A_c := v^2 M_c V \in \mathbb{Z}_{\ge 1}^{P_d \times 2^d}$ ($c \in \{0, 1\}$).
  If

  $$
  q_R^k \bigl(A_0(r, w)^k + A_1(r, w)^k\bigr) \le \bigl(p_R V(r, w)\bigr)^k
  \qquad \text{for all } (r, w) \in \mathbb{Z}/P_d\mathbb{Z} \times \mathbb{Z}/2^d\mathbb{Z},
  $$

  then $\mathcal{T}_{d,z,k}^{(2)}(V) \le \frac{p_R}{v^2 q_R} V$ entrywise,
  and $\limsup_{b \to \infty} F_{k,b}(z) \le \frac{1}{2}\log_2\bigl(p_R / (v^2 q_R)\bigr)$.

The complete proof is on [the proof page](_proof.md).

## What it says

Direct enumeration of exact Base-2 autocorrelation tables $A_{k,b}(z)$
(used in
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
at $b \le 20$ and
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
at $b = 16$) scales exponentially as $O(b\, 2^b)$ and stalls past $b \approx 24$.
This claim bypasses direct enumeration completely: splitting the shift-autocorrelation
by parity produces an exact 2-term recurrence whose coarse-$2^d$ $L^k$ norms
contract under a finite-rank operator of size $P_d \times 2^d = 2^{2d-1}$.
Any strictly positive integer sub-eigenvector $V$ verified by exact integer
inequalities (clause (c)) certifies an upper bound on $\limsup_{b \to \infty} F_{k,b}(z)$
that automatically holds at all sufficiently large finite block lengths $b$
with any strict slack $\varepsilon > 0$. Already at $d = 8$
($32{,}768$ states), clause (c) strictly outperforms direct $b = 20$ tables
($1{,}048{,}576$ residues) with zero floating-point rounding.

## What it does not give

- **No lower bound on $F_{k,\infty}(z)$.** Clause (b.2) gives certified
  upper bounds on $\limsup_b F_{k,b}(z)$; universal Base-2 lower bounds
  remain governed by
  [[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]]
  and
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]].
- **No orbit bound by itself.** Combining clause (c) with
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
  or
  [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
  is carried out on
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
  and
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]].

## Standing

Proved, tier 0: author-recorded by Plasma AI. Self-contained
(`depends_on: []`); no external theorem or library card is consumed. No
independent tier-granting review record is filed under the verification
contract, and no Lean declaration covers this claim.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence/main.py
```

Both `--quick` (under one second) and full mode (under five seconds) check
the exact `Fraction` recurrence of clause (a) at $b = 5$, the direct
256-bit `flint.arb` contraction of clause (b.1) at $d = 2, b = 4, k = 3$,
and live zero-float exact integer certifications via clause (c).

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Formalize clauses (a)–(c) in Lean
