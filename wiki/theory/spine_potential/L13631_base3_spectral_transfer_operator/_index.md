---
name: theory/spine_potential/L13631_base3_spectral_transfer_operator
desc: |
  Exact Base-3 shift-autocorrelation recurrence on Z/3^a Z with folded
  geometric weights, finite-rank Collatz-Wielandt spectral transfer
  operator on Z/(2*3^d)Z x Z/3^d Z contracting block-L^k norms for all
  a >= d + 2, asymptotic rate bound for F_(k,a)^(3)(y), and zero-FFT
  factored exact integer certification for k in {2, 3, 4}.
tags: []
sources: []
id: L13631
statement: |
  For integers a >= 1, k >= 1, real y in (0, 1), and g = (g_1, ..., g_a) in Z_(>=1)^a,
  set X_a(g) = sum_(j=1)^a 3^(j-1) 2^(-(g_1 + ... + g_j)) mod 3^a,
  G_(a,y)(r) = sum_(X_a(g) == r mod 3^a) y^(g_1 + ... + g_a),
  P_(a,y)(r) = ((1 - y)/y)^a G_(a,y)(r),
  B_(k,a)(y) = sum_(x mod 3^a) (sum_(r mod 3^a) G_(a,y)(r) G_(a,y)(r + x))^k,
  and F_(k,a)^(3)(y) = (log_2 B_(k,a)(y)) / (2 k a). Put P_a = 2 * 3^(a-1) =
  ord_(3^a)(2), define folded geometric weights w_a(e) = (1 - y) y^(e-1) /
  (1 - y^(P_a)) (1 <= e <= P_a - 1) and w_a(0) = (1 - y) y^(P_a - 1) /
  (1 - y^(P_a)), and define the Base-3 shift-autocorrelation
  Gamma_(a,Delta)^(3)(x; y) = sum_(r mod 3^a) P_(a,y)(r) P_(a,y)(2^Delta r + x)
  for Delta in Z/P_a Z and x in Z/3^a Z.
  (a) EXACT BASE-3 SHIFT-AUTOCORRELATION RECURRENCE: for every a >= 2,
  y in (0, 1), Delta in Z/P_a Z, and x in Z/3^a Z,
  Gamma_(a,Delta)^(3)(x; y) = sum_(g, g' in Z/P_a Z) w_a(g) w_a(g')
  1_(3 | N_a) Gamma_(a-1, Delta')^(3)((N_a / 3) mod 3^(a-1); y),
  where Delta' = (g' - g + Delta) mod P_a and
  N_a = (2^(Delta') - 1 + 2^(g') x) mod 3^a.
  (b) FINITE-RANK BASE-3 COLLATZ-WIELANDT OPERATOR: fix d >= 1 and set
  P'_d = 2 * 3^d = ord_(3^(d+1))(2), with folded weights w_tilde_d on
  Z/P'_d Z. For a >= d + 1, r in Z/P'_d Z, and w in Z/3^d Z, put
  W_bar_a^(d)(r, w) = max_(Delta == r mod P'_d)
  (sum_(x in Z/3^a Z, x == w mod 3^d) Gamma_(a,Delta)^(3)(x; y)^k)^(1/k).
  For c in {0, 1, 2}, define linear operators M_c^(3) on R_(>=0)^(P'_d x 3^d)
  by (M_c^(3) V)(r, w) = sum_(g, g' in Z/P'_d Z) w_tilde_d(g) w_tilde_d(g')
  1_(3 | N_bar) V(Delta_bar', (N_bar / 3) mod 3^d), where
  Delta_bar' = (g' - g + r) mod P'_d and
  N_bar = (2^(Delta_bar') - 1 + 2^(g') (w + c 3^d)) mod 3^(d+1), and set
  T_(d,y,k)^(3)(V) = (sum_(c=0)^2 (M_c^(3) V)^k)^(1/k). Then:
  (1) W_bar_a^(d) <= T_(d,y,k)^(3)(W_bar_(a-1)^(d)) entrywise for every
  a >= d + 2;
  (2) if V > 0 entrywise and Lambda > 0 satisfy T_(d,y,k)^(3)(V) <= Lambda V
  entrywise, then limsup_(a -> infinity) F_(k,a)^(3)(y) <=
  log_2(y / (1 - y)) + (1/2) log_2 Lambda; hence for every eps > 0 there
  exists a_0 >= d + 1 such that F_(k,a)^(3)(y) < log_2(y / (1 - y)) +
  (1/2) log_2 Lambda + eps for all a >= a_0.
  (c) ZERO-FFT FACTORED EXACT INTEGER CERTIFICATION: fix 1 <= K_cut < P'_d,
  W_1 in Z_(>=1) (W_p = W_1^2), V in Z_(>=1)^(P'_d x 3^d) (V_max = max V),
  integers w_bar(e) >= W_1 w_tilde_d(e) (1 <= e <= K_cut), and
  tau_tail >= W_p (1 - S_head^2) V_max where
  S_head = (1 - y^(K_cut)) / (1 - y^(P'_d)). Defining two-pass factored sums
  S_c(s, w) = sum_(g'=1)^(K_cut) w_bar(g') 1_(3 | N_bar(s+g', g', w+c 3^d))
  V((s+g') mod P'_d, (N_bar / 3) mod 3^d),
  acc_c(r, w) = sum_(g=1)^(K_cut) w_bar(g) S_c((r - g) mod P'_d, w), and
  U_c(r, w) = ceil((acc_c(r, w) + tau_tail) / W_p), we have
  U_c >= M_c^(3) V entrywise (c in {0, 1, 2}). If positive integers p_R, q_R
  satisfy U_0^k + U_1^k + U_2^k <= floor(p_R V / q_R)^k entrywise (checked
  without overflow in int64 for k = 2, 2-limb 72-bit integers for k = 3 on
  entries < 2^24, and 3-limb 84-bit integers for k = 4 on entries < 2^21),
  then T_(d,y,k)^(3)(V) <= (p_R / q_R) V and
  limsup_(a -> infinity) F_(k,a)^(3)(y) <= log_2(y / (1 - y)) +
  (1/2) log_2(p_R / q_R).
  [map: base-3 dual spectral moments]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13631_base3_spectral_transfer_operator

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_proof|_proof]]: Proof of L13631: exact Base-3 shift-autocorrelation recurrence on Z/3^a Z,
3-adic weight folding and block-L^k Minkowski contraction into the
finite-rank Collatz-Wielandt operator on Z/(2*3^d)Z x Z/3^d Z, asymptotic
rate bound, two-pass zero-FFT factored integer certification, and exact
2-limb 72-bit cube and 3-limb 84-bit fourth-power identities.

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence/_index|evidence/]]: Exact Python and 256-bit flint.arb verification for L13631: brute-force
Fraction check of clause (a) at a = 3, direct arb contraction check of
clause (b.1) at d = 1, a = 3, k = 2, exact 2-limb cube and 3-limb fourth-power
checks on 505 entries each, and live zero-FFT factored integer certifications
via clause (c) at d = 4 and d = 5.

***

**The Base-3 dual autocorrelation moments $B_{k,a}(y)$ on
$\mathbb{Z}/3^a\mathbb{Z}$ contract into a finite-rank Collatz–Wielandt
operator on $\mathbb{Z}/(2\cdot 3^d)\mathbb{Z} \times \mathbb{Z}/3^d\mathbb{Z}$
whose factored two-pass integer implementation certifies upper bounds on
$\limsup_{a \to \infty} F_{k,a}^{(3)}(y)$ for $k \in \{2, 3, 4\}$ with
zero FFTs and zero floating-point rounding.**

## Statement

For integers $a \ge 1$, $k \ge 1$, real $y \in (0, 1)$, and
$g = (g_1, \dots, g_a) \in \mathbb{Z}_{\ge 1}^a$, define

$$
X_a(g) := \sum_{j=1}^a 3^{j-1} 2^{-(g_1 + \dots + g_j)} \pmod{3^a},
\qquad
G_{a,y}(r) := \sum_{X_a(g) \equiv r \pmod{3^a}} y^{g_1 + \dots + g_a},
$$

$$
P_{a,y}(r) := \left(\frac{1 - y}{y}\right)^a G_{a,y}(r),
\qquad
B_{k,a}(y) := \sum_{x \bmod 3^a} \left(\sum_{r \bmod 3^a} G_{a,y}(r) G_{a,y}(r + x)\right)^k,
\qquad
F_{k,a}^{(3)}(y) := \frac{\log_2 B_{k,a}(y)}{2 k a}.
$$

Put $P_a := 2 \cdot 3^{a-1} = \mathrm{ord}_{3^a}(2)$ and define the folded
geometric probability weights on $\mathbb{Z}/P_a\mathbb{Z}$ by

$$
w_a(e) := \begin{cases}
\dfrac{(1 - y) y^{e-1}}{1 - y^{P_a}}, & 1 \le e \le P_a - 1, \\[8pt]
\dfrac{(1 - y) y^{P_a - 1}}{1 - y^{P_a}}, & e \equiv 0 \pmod{P_a}.
\end{cases}
$$

For $\Delta \in \mathbb{Z}/P_a\mathbb{Z}$ and $x \in \mathbb{Z}/3^a\mathbb{Z}$,
define the **Base-3 shift-autocorrelation**

$$
\Gamma_{a,\Delta}^{(3)}(x; y)
:= \sum_{r \in \mathbb{Z}/3^a\mathbb{Z}} P_{a,y}(r)\, P_{a,y}(2^\Delta r + x \bmod 3^a).
$$

- **(a) Exact Base-3 shift-autocorrelation recurrence.** For every
  $a \ge 2$, $y \in (0, 1)$, $\Delta \in \mathbb{Z}/P_a\mathbb{Z}$, and
  $x \in \mathbb{Z}/3^a\mathbb{Z}$,

  $$
  \Gamma_{a,\Delta}^{(3)}(x; y)
  = \sum_{g, g' \in \mathbb{Z}/P_a\mathbb{Z}} w_a(g) w_a(g')\,
  \mathbf{1}_{3 \mid N_a(\Delta, g, g', x)}\,
  \Gamma_{a-1, \Delta'}^{(3)}\!\left(\frac{N_a(\Delta, g, g', x)}{3} \bmod 3^{a-1};\, y\right),
  $$

  where $\Delta' = (g' - g + \Delta) \bmod P_a$ (projected modulo
  $P_{a-1}$) and $N_a(\Delta, g, g', x) := (2^{\Delta'} - 1 + 2^{g'} x) \bmod 3^a$.

- **(b) Finite-rank Base-3 Collatz–Wielandt operator.** Fix an integer
  $d \ge 1$ and set $P_d' := 2 \cdot 3^d = \mathrm{ord}_{3^{d+1}}(2)$, with
  level-$d$ folded geometric weights $\tilde{w}_d$ on $\mathbb{Z}/P_d'\mathbb{Z}$.
  For $a \ge d + 1$, $r \in \mathbb{Z}/P_d'\mathbb{Z}$, and
  $w \in \mathbb{Z}/3^d\mathbb{Z}$, define
  $\overline{W}_a^{(d)} \in \mathbb{R}_{\ge 0}^{P_d' \times 3^d}$ by

  $$
  \overline{W}_a^{(d)}(r, w)
  := \max_{\substack{\Delta \in \mathbb{Z}/P_a\mathbb{Z} \\ \Delta \equiv r \pmod{P_d'}}}
  \left(\sum_{\substack{x \in \mathbb{Z}/3^a\mathbb{Z} \\ x \equiv w \pmod{3^d}}}
  \Gamma_{a,\Delta}^{(3)}(x; y)^k\right)^{1/k}.
  $$

  For $c \in \{0, 1, 2\}$, define linear operators $M_c^{(3)}$ on
  $\mathbb{R}_{\ge 0}^{P_d' \times 3^d}$ by

  $$
  (M_c^{(3)} V)(r, w)
  := \sum_{\bar{g}, \bar{g}' \in \mathbb{Z}/P_d'\mathbb{Z}}
  \tilde{w}_d(\bar{g}) \tilde{w}_d(\bar{g}')\,
  \mathbf{1}_{3 \mid \bar{N}(\bar{\Delta}', \bar{g}', w + c \cdot 3^d)}\,
  V\!\left(\bar{\Delta}',\, \frac{\bar{N}(\bar{\Delta}', \bar{g}', w + c \cdot 3^d)}{3} \bmod 3^d\right),
  $$

  where $\bar{\Delta}' = (\bar{g}' - \bar{g} + r) \bmod P_d'$ and
  $\bar{N}(\bar{\Delta}', \bar{g}', \tilde{w}) := (2^{\bar{\Delta}'} - 1 + 2^{\bar{g}'} \tilde{w}) \bmod 3^{d+1}$,
  and put $\mathcal{T}_{d,y,k}^{(3)}(V) := \bigl(\sum_{c=0}^2 (M_c^{(3)} V)^k\bigr)^{1/k}$
  entrywise. Then:
  1. *Exact contraction:* $\overline{W}_a^{(d)} \le \mathcal{T}_{d,y,k}^{(3)}(\overline{W}_{a-1}^{(d)})$
     entrywise for every $a \ge d + 2$.
  2. *Collatz–Wielandt asymptotic Base-3 rate bound:* if
     $V \in \mathbb{R}_{>0}^{P_d' \times 3^d}$ and $\Lambda > 0$ satisfy
     $\mathcal{T}_{d,y,k}^{(3)}(V) \le \Lambda V$ entrywise, then
     $\limsup_{a \to \infty} F_{k,a}^{(3)}(y) \le \log_2\bigl(y/(1 - y)\bigr) + \frac{1}{2}\log_2 \Lambda$.
     In particular, for every $\varepsilon > 0$ there exists an explicit
     $a_0 \ge d + 1$ such that
     $F_{k,a}^{(3)}(y) < \log_2\bigl(y/(1 - y)\bigr) + \frac{1}{2}\log_2 \Lambda + \varepsilon$
     for all $a \ge a_0$.

- **(c) Zero-FFT factored exact integer certification ($k \in \{2, 3, 4\}$).**
  Fix an integer cutoff $1 \le K_{\mathrm{cut}} < P_d'$, scale
  $W_1 \in \mathbb{Z}_{\ge 1}$ ($W_p := W_1^2$), strictly positive integer
  matrix $V \in \mathbb{Z}_{\ge 1}^{P_d' \times 3^d}$ ($V_{\max} := \max V$),
  integer upper bounds $\overline{w}(e) \ge W_1 \tilde{w}_d(e)$
  ($1 \le e \le K_{\mathrm{cut}}$), and an integer tail ceiling
  $\tau_{\mathrm{tail}} \ge W_p (1 - S_{\mathrm{head}}^2) V_{\max}$ where
  $S_{\mathrm{head}} := (1 - y^{K_{\mathrm{cut}}})/(1 - y^{P_d'})$. Set

  $$
  S_c(s, w) := \sum_{g'=1}^{K_{\mathrm{cut}}} \overline{w}(g')\,
  \mathbf{1}_{3 \mid \bar{N}(s + g', g', w + c \cdot 3^d)}\,
  V\!\left((s + g') \bmod P_d',\, \frac{\bar{N}(s + g', g', w + c \cdot 3^d)}{3} \bmod 3^d\right),
  $$

  $$
  \mathrm{acc}_c(r, w) := \sum_{g=1}^{K_{\mathrm{cut}}} \overline{w}(g)\,
  S_c\bigl((r - g) \bmod P_d', w\bigr),
  \qquad
  U_c(r, w) := \left\lceil \frac{\mathrm{acc}_c(r, w) + \tau_{\mathrm{tail}}}{W_p} \right\rceil.
  $$

  Then $U_c \ge M_c^{(3)} V$ entrywise for $c \in \{0, 1, 2\}$. If positive
  integers $p_R, q_R \ge 1$ satisfy
  $U_0^k + U_1^k + U_2^k \le \lfloor p_R V / q_R \rfloor^k$ entrywise
  (verified without overflow in `int64` for $k = 2$, exact 2-limb 72-bit
  arithmetic for $k = 3$ on entries $< 2^{24}$, and exact 3-limb 84-bit
  arithmetic for $k = 4$ on entries $< 2^{21}$), then
  $\mathcal{T}_{d,y,k}^{(3)}(V) \le (p_R / q_R) V$ and
  $\limsup_{a \to \infty} F_{k,a}^{(3)}(y) \le \log_2\bigl(y/(1 - y)\bigr) + \frac{1}{2}\log_2(p_R / q_R)$.

The complete proof is on [the proof page](_proof.md).

## What it says

Direct enumeration of exact Base-3 moments $B_{k,a}(y)$ on
$\mathbb{Z}/3^a\mathbb{Z}$ (introduced on
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]]
up to $a = 12$) cannot resolve the $3$-adic autocorrelation excess at
large block lengths because $3^a$ grows exponentially and naive convolution
over $(g, g') \in (\mathbb{Z}/P_d'\mathbb{Z})^2$ scales as $(P_d')^2$.
Clause (b) collapses the Base-3 recurrence onto a finite-rank operator of
size $P_d' \times 3^d = 2 \cdot 9^d$, while clause (c) splits the head
convolution into two 1D cyclic passes of length $K_{\mathrm{cut}} \le 18$
plus a certified analytic tail bound, eliminating all FFTs and floating-point
arithmetic from the verification pass. Already at $d = 5$ and $d = 6$, this
certifies $3^{k-1}\Lambda^k \in (1.0049, 1.072)$ across $k \in \{2, 3, 4\}$
with exact multi-limb integer arithmetic, enabling
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
to surpass the global infinite-$b$ Base-2 ceiling of
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608]].

## What it does not give

- **Does not prove $T_a^{(k)}(y) = 2^{o(a)}$ analytically for all $y > y_k^*$.**
  Each certification produces a concrete finite excess factor
  $3^{k-1}\Lambda^k > 1$ (shrinking toward $1$ as $d$ grows) rather than
  an analytic $d \to \infty$ limit.
- **No orbit bound on its own.** Integration with `L13533` and `L13609`
  is carried out on
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]].

## Standing

Proved, tier 0: author-recorded by Plasma AI. Self-contained
(`depends_on: []`); no external theorem or library card is consumed. No
independent tier-granting review record is filed under the verification
contract, and no Lean declaration covers this claim.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence/main.py
```

`--quick` finishes in under two seconds; the default full run finishes in
under ten seconds.

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Extend exact multi-limb certification to $d = 7$ or prove an analytic
  contraction estimate for $M_c^{(3)}$ on $(y_k^*, 1)$
