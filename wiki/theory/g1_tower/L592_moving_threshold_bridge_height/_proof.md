---
name: theory/g1_tower/L592_moving_threshold_bridge_height/_proof
title: Proof
desc: |
  Proof of L592's recursion legs: (H-REC) and (H-DROP) from
  L578(a)–(d) plus the odd/even step arithmetic, the derived caps
  (2.5)/(2.6), the K_M collision in the minimum-height currency, the
  geometric tail floor and the clearance-indexed threshold H_0^M, and
  the import-free u = 1 face — with the H2-overlap check run and
  recorded. The endpoint law's derivation rides in the statement's §1.
tags: []
sources: []
created: 2026-07-30T02:45:00Z
updated: 2026-10-07T20:15:27Z
---

# Proof

***

The endpoint law's derivation ((1.3)/(1.4)/(1.5)) is three lines and rides
in the statement's §1. This page proves the recursion legs. Numbering
follows the statement's; the body below is the height-recursion engine
carried whole from the source route's engine page.

## 1. The two new legs

Setting and notation are the statement's §2 exactly: a late stretch of
`J >= 1` consecutive-pd witness windows on a divergent positive
shortcut-`T` orbit under H1, past L577's initial-segment fence and past the
value-floor index (every odd value in the span `>= 6`, L578(c)'s
hypothesis, divergence consumed at L29(i) and nowhere else). Window `i`
runs from the pd anchor `p_i` of depth `delta_i`, exit
`e_i = p_i + delta_i`, to the next pd anchor `p_{i+1}`; it carries `tau_i`
steps, `O_i` odd and `E_i` even, and `t_i = log2 x_{e_i} + 1`.

**(H-REC) — the upward recursion.** For every window of the stretch,

    t_{i+1} < 102 t_i + 89.                                       (H-REC)

*Proof.* From time `e_i` to time `e_{i+1}` the orbit takes exactly
`tau_i + delta_{i+1}` steps, of which `E_i` are even and
`O_i + delta_{i+1}` are odd (the run `p_{i+1}, ..., e_{i+1} - 1` is all odd,
and no anchor lies inside an odd run). An even step multiplies the value by
`1/2`; an odd step multiplies it by `(3/2)(1 + 1/(3x))`. Hence, exactly,

    t_{i+1} = t_i + Σ_{odd} [(L3 - 1) + log2(1 + 1/(3x_j))] - E_i
            <= t_i + (O_i + delta_{i+1}) [(L3 - 1) + log2(19/18)],

using `E_i >= 0` and the value floor `x_j >= 6` (the same span-form carry cap
L578(c) uses). Now L578(d) gives `O_i <= tau_i < 90 t_i + 80`; and L578(a)
(`Q_i <= 5 delta_i`) with the canonical-witness identity
`Q_i = 3 delta_{i+1} - 2 tau_i` (L578(b) with L578(e)'s canonical choice — the
same step [[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]]'s
leg (0) takes) and `delta_i < t_i` give

    delta_{i+1} < (1/3)(5 t_i + 2(90 t_i + 80)) = (185 t_i + 160)/3.

So `O_i + delta_{i+1} < 151.667 t_i + 133.334`, and
`(L3 - 1) + log2(19/18) < 0.66298`, whence
`t_{i+1} < 101.55 t_i + 88.41`. ∎

**(H-DROP) — the downward bound.** For every window of the stretch,

    t_{i+1} > (2/5) t_i.                                          (H-DROP)

*Proof.* Only the `E_i` even steps decrease `log2 x`, so
`log2 x_{e_{i+1}} >= log2 x_{e_i} - E_i > (t_i - 1) - (3/5) t_i` by L578(c). ∎

Neither leg uses per-hop reset-toll accounting, the record-drop account
`Σ(5 delta_n - Q_n) = S_a - S_b`, off-fiber or K5 selection, `q_217`, or any
H1 implication beyond the statement's own late-window setup.

## 2. The height comparison and the coefficient cap

Let `t_- = min_{i<J} t_i`, `t_+ = max_{i<J} t_i`, and let `H >= J` be the
number of all-anchor hops in the stretch. Iterating (H-REC) forward from the
minimizing index and (H-DROP) backward from it (and `102 > 5/2`):

    t_+ < 102^{J-1} (t_- + 1).                                    (2.5)

Composed with the statement's (2.1)
`B_w < 153 Σ_{i<J} t_i + 134 J <= 153 J t_+ + 134 J`, and `J <= H`,
`t_- >= log2 6 + 1 > 1.63`:

    B_w < 2H 102^H (t_- + 1).                                     (2.6)

This is the missing coefficient input the source route recorded — not of a
polynomial shape `A H^r t^s`, but exponential in `H` with the height
entering linearly.

## 3. The effective moving threshold

**Moving-threshold law, minimum-height currency (candidate proof;
import-conditional on the `u ≠ 1` face).** With
`C_M = C_A log 3 log 2 max(log M, 0.16)`, `C_A = 24*(7/5)*30^6*3^{9/2}` as
on the import row (L591), put

    K_M(t) = floor( ((2/5) t - C_M (log2(t+1) + 5)) / (9 C_M) ).  (3.2)

If both endpoint mantissas of the stretch are `<= M` and `u ≠ 1`, then

    H > K_M(t_-).                                                 (3.3)

*Proof.* Suppose `1 <= H <= K_M(t_-)`. By (2.6) and the statement's (1.3),
`X < (14427/10000) H (2e H 102^H (t_- + 1))^{C_M}`; by the
statement's (2.2), `X > 2^{(2/5) t_- - 1}`. Taking `log2`, a contradiction
follows as soon as

    (2/5) t_- - 1 >= log2(14427/10000) + log2 H +
                     C_M [log2(2e) + log2 H + H log2 102 + log2(t_- + 1)],

and `2 log2 H <= 1.5 H`, `log2 102 < 6.68`, `log2(2e) < 2.45` reduce the
right side to `0.53 + C_M [2.45 + 8.18 H + log2(t_- + 1)]`; substituting
`9 C_M H <= (2/5) t_- - C_M (log2(t_- + 1) + 5)` from `H <= K_M(t_-)` leaves
`(2/5) t_- - 2.55 C_M + 0.53`, which is `<= (2/5) t_- - 1` because
`C_M > 1.3*10^{12}`. The right side is increasing in `H`, so it suffices
to check `H = K_M(t_-)`. ∎

`K_M(t) → ∞` effectively — linearly, slope `1/(22.5 C_M)` — and it is
non-trivial from `t ≈ 200 C_M`. The exact onset value is small: at `M = 3`
the strict brackets `5/3 < 3^{1/2} < 2`, `1 < log 3 < 2`, `2/3 < log 2 < 1`
give `2^{48} < 200 C_3 + 1 < 2^{57}`, hence
`K_3(200 C_3) = floor((75 − log2(200 C_3 + 1))/9) = 2` exactly (the bracket
lies strictly between 2 and 3). The evidence evaluates the thresholds at
its certified strict lower surrogate `C_M_lower`, never at an actual
`C_M`: its printed values `3`, `38`, `437` at `200`, `1000`, `10^4` times
the surrogate are values at the surrogate, with the collision certified at
`H = K` and at `H = floor(K/2)`.

## 3b. The threshold indexed by the CURRENT clearance

The source route's *second* seam read: "TENDING permits large spikes
followed by much smaller (but still tending) clearances, so the tail
minimum need not be comparable to the current `Q_n`. Replacing every future
depth in a `K(Q_n)`-window by `Q_n/5` would silently assume monotonicity
not present in L577(E)." Monotonicity is indeed absent — and unnecessary.
(H-DROP) supplies a **geometric** tail floor, which is enough.

Let the stretch begin at the pd anchor `p_0` carrying clearance `Q`. Then

    t_0 >= L3 delta_0 >= (L3/5) Q > (19/60) Q,

by L578(a) (`Q <= 5 delta_0`) and `x_{e_0} + 1 = 3^{delta_0} m_0 >= 3^{delta_0}`;
and (H-DROP) iterated gives `t_i > (2/5)^i t_0`, so over `J <= H` windows

    t_- > T(H, Q) := (19/60) (2/5)^{H-1} Q.                       (3.4)

Define

    H_0^M(Q) = max{H >= 1 : H <= K_M(T(H, Q))}    (0 if none).    (3.5)

**Clearance-indexed moving threshold (candidate proof, import-conditional).**
No bounded-bank (`m <= M`, `u ≠ 1`) endpoint return occurs within
`H_0^M(Q)` consecutive-anchor hops of a late pd anchor of clearance `Q`;
and `H_0^M(Q) → ∞` effectively.

*Proof.* Suppose a return at `H <= H_0^M(Q)` hops, spanning `J <= H`
windows. By (3.4), `t_- > T(H, Q) >= T(H_0^M(Q), Q)`, since `T` decreases in
`H`. `K_M` is nondecreasing wherever it is positive — its bracket
`(2/5) t - C_M (log2(t+1) + 5)` has derivative
`2/5 - C_M/((t+1) ln 2) > 0` for `t + 1 > (5/2) C_M/ln 2 < 3.61 C_M`, far
below `K_M`'s own onset at `t ≈ 200 C_M` — so
`K_M(t_-) >= K_M(T(H_0^M(Q), Q)) >= H_0^M(Q) >= H`, contradicting (3.3). ∎

This is a threshold that moves with the **current** clearance. Its growth
is logarithmic, `H_0^M(Q) ~ log_{5/2}(Q/C_M)` — the evidence prints, at
the same certified lower surrogate `C = C_M_lower`,
`H_0(10^3 C) = 1`, `H_0(10^6 C) = 8`, `H_0(10^{12} C) = 22`,
`H_0(10^{24} C) = 52`, `H_0(10^{48} C) = 111`, each with its
collision certified at `H = H_0` and its monotonicity margin checked; the
evidence's search helper fails loudly on cap exhaustion rather than
returning the cap as a value. It is trivial below
`Q ≈ 632 C_M > 8*10^{14}`.

**Reading (the form L580(b) lacked).** Under H1, at a pd anchor
`t_i >= L3 delta_i >= (L3/5) Q_i > (19/60) Q_i`, so for every `V`
there is an index past which every late stretch has
`t_- >= (19/60) V`: **eventually always, no bounded-bank
(`m <= M`, `u ≠ 1`) endpoint return occurs within
`K_M((19/60) V)` consecutive-anchor hops.** L580(b) gives
this only per fixed `K` and with no rate; the threshold here is explicit.
The onset index remains ineffective — H1 supplies no rate — exactly as
L580(b)'s finite prefix is unbounded.

**The `u = 1` face, import-free.** Substituting the statement's (1.5)
`X < 520 H O^{133/10}` (L328, tier read live) and `O <= B_w` into the same
collision gives `H > K_1(t_-)` with

    K_1(t) = floor( ((2/5) t - (133/10) log2(t+1) - 24) / 100 ),

non-trivial from `t ≈ 620` (`K_1(619) = 1`): the evidence prints
`K_1(10^3) = 2`, `K_1(10^4) = 37`, `K_1(10^6) = 3997`,
`K_1(10^9) = 3999995`, each with its collision certified at `H = K_1`.
This face carries no Diophantine import beyond L328 and no astronomical
constant. (It is not new territory: L427(a), an open claim, reads the
`u = 1` diagonal as void for G1 purposes, and L376 prices it at any
distance. It is recorded because it is the same composition with its
constant made small, and it shows the composition is not an artifact of the
astronomical `C_M`.)

## 4. Relation to the obstruction as originally recorded

- The source route's recorded arrow (3.1) is **repaired**, not merely
  named: (2.5) is exactly the `t_+`-versus-`t_-` comparison the obstruction
  said H1 does not give, and it comes from L578(a)–(d) with no H1 content.
- The original countermodels are inadmissible twice over. First, as
  constructed they violate the exact even-step budget
  `5E + c_6 O < 3(log2 x_e + 1)` of L578(b)/(c) (the harness tests only its
  `E`-only corollary `E < (3/5) t`); a corrected countermodel exists at
  fixed `(t_-, H, J)` with `t_+` as large as the budgets allow. Second —
  and decisively — (2.5) caps `t_+` at `102^{J-1}(t_- + 1)`, so **no**
  countermodel family can send `t_+ → ∞` with `(t_-, J)` fixed. At
  `J = 2, t_- = 20` the cap is `2142`.
- The originally proposed restoring input (HC) was the right *kind* of
  input but the wrong *shape*: polynomial in `H` is unnecessary. And (HF)'s
  second half — the current-to-tail floor modulus `psi` — is not needed
  either: (H-DROP) supplies `psi(Q) = (19/60)(2/5)^{H-1} Q` geometrically
  (§3b). The route's §5 schedule `Q_n = n^3` at squares, `n` otherwise,
  refutes *monotonicity*, which the argument never uses. The
  restoring-input analysis is therefore superseded in full; what it was
  reaching for is proved, at a weaker growth rate than it hoped
  (logarithmic in `Q`, not `exp(cQ/C_M)`).

## 5. Scope, stated loud

- Two currencies, both effective: the stretch's **minimum** window exit
  height (`K_M`, linear in `t_-`) and the **current** clearance at the
  stretch's first pd anchor (`H_0^M`, logarithmic in `Q`, §3b). Neither is
  a rate: the onset index of the eventually-always statement stays
  ineffective, because H1 supplies no rate at which the clearances grow.
- `K_M` is astronomical in its onset: non-trivial only from
  `t ≳ 200 C_M > 2.6*10^{14}`. Nothing on any finite battery reaches it,
  exactly as with [[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]]'s
  `δ*(M)` and as L580 consumes Evertse.
- The statement is about consecutive-pd stretches (the pd substream), so it
  does not subsume L580(b), which is unconditional and covers arbitrary
  anchor pairs. It is the effective refinement on the substream the rank-1
  door's fragment ledger reads, and it extends L595 from `W = 1` to all
  `W`.
- Every quantifier is the eventually-always TENDING form. H2-overlap
  check, run and recorded: (H-REC)/(H-DROP)/(2.5)/(2.6)/(3.3) contain no
  H1 implication — they hold for any stretch of positive-clearance
  consecutive-pd windows past the value floor — so, exactly like the
  statement's (1.3) and (2.3), they survive deleting the tower horn and
  register no progress against H2; H1 enters only to make late clearances
  positive and to send `t_- → ∞`, and weakening it to "`Q` unbounded"
  breaks precisely that step (the source route's §5 schedules are the
  witnesses, re-derived in this claim's evidence).
