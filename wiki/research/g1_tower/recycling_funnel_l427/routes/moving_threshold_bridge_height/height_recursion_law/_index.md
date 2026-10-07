---
name: research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/height_recursion_law
desc: |
  The route's engine page: a cross-window height recursion, elementary
  from L578(a)-(d), caps the maximum window exit height by the minimum
  one, supplying the missing coefficient input and making the W-uniform
  endpoint law an EFFECTIVE moving threshold in two currencies — no
  bounded-bank endpoint return within K_M(t_-) hops (linear in the
  stretch-minimum height) nor within H_0^M(Q) hops of a late pd anchor
  of clearance Q (logarithmic). Surviving gaps: a rate (the onset
  index) and the supply side.
tags: []
sources: []
status: open
created: 2026-07-29T21:00:00Z
updated: 2026-10-07T22:29:18Z
---

# research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/height_recursion_law

[[research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/_index|..]]

***

Minted as L592 (this page's laws and proofs are carried as L592's
statement §3 and _proof.md) — see
wiki/theory/g1_tower/L592_moving_threshold_bridge_height/.

**Standing: author-recorded (tier 0), candidate proof; the `u ≠ 1` face is
conditional on L591's interface C1 (the linear-forms import row) exactly as
the route's (1.3) is, the `u = 1` face on L328 (tier read live) alone.** The
claim card L592 owns the standing. No novelty assertion of any kind is made;
L580's novelty flag is discharged, and L580 claims corpus-internal novelty of
its assembly only. As of 2026-10-07 this paragraph names the import by its row
L591, drops a stale "no claim id is requested" and a stale "L580's novelty
flag remains blocking", and §§3–5 carry the onset and surrogate corrections
of L592's proof page.

This page extends the route's §§1–7 and repairs its recorded obstruction.
The route originally recorded, as its exact obstruction, the arrow

    t_- → ∞  =/=>  log B_w = o(t_-)   uniformly in the tested stretch,

and states that the restoring input is a cross-window upper height law (HC)
which "H1/TENDING alone supplies neither" of. The input is in fact available
from the standing rows alone, with an exponential-in-`J` constant — a shape
(HC) excludes but which suffices, because the value floor it collides with is
itself exponential in `t_-`.

## 1. The two new legs

Setting and notation are the route's §2 exactly: a late stretch of `J >= 1`
consecutive-pd witness windows on a divergent positive shortcut-`T` orbit
under H1, past L577's initial-segment fence and past the value-floor index
(every odd value in the span `>= 6`, L578(c)'s hypothesis, divergence
consumed at L29(i) and nowhere else). Window `i` runs from the pd anchor
`p_i` of depth `delta_i`, exit `e_i = p_i + delta_i`, to the next pd anchor
`p_{i+1}`; it carries `tau_i` steps, `O_i` odd and `E_i` even, and
`t_i = log2 x_{e_i} + 1`.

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
H1 implication beyond the route's own late-window setup.

## 2. The height comparison and the coefficient cap

Let `t_- = min_{i<J} t_i`, `t_+ = max_{i<J} t_i`, and let `H >= J` be the
number of all-anchor hops in the stretch. Iterating (H-REC) forward from the
minimizing index and (H-DROP) backward from it (and `102 > 5/2`):

    t_+ < 102^{J-1} (t_- + 1).                                    (2.5)

Composed with the route's (2.1)
`B_w < 153 Σ_{i<J} t_i + 134 J <= 153 J t_+ + 134 J`, and `J <= H`,
`t_- >= log2 6 + 1 > 1.63`:

    B_w < 2H 102^H (t_- + 1).                                     (2.6)

This is the route's missing coefficient input — not of (HC)'s polynomial shape
`A H^r t^s`, but exponential in `H` with the height entering linearly.

## 3. The effective moving threshold

**Moving-threshold law, minimum-height currency (candidate proof;
import-conditional on the `u ≠ 1` face).** With
`C_M = C_A log 3 log 2 max(log M, 0.16)`, `C_A = 24*(7/5)*30^6*3^{9/2}` as
on the import row (L591), put

    K_M(t) = floor( ((2/5) t - C_M (log2(t+1) + 5)) / (9 C_M) ).  (3.2)

If both endpoint mantissas of the stretch are `<= M` and `u ≠ 1`, then

    H > K_M(t_-).                                                 (3.3)

*Proof.* Suppose `1 <= H <= K_M(t_-)`. By (2.6) and the route's (1.3),
`X < (14427/10000) H (2e H 102^H (t_- + 1))^{C_M}`; by the
route's (2.2), `X > 2^{(2/5) t_- - 1}`. Taking `log2`, a contradiction
follows as soon as

    (2/5) t_- - 1 >= log2(14427/10000) + log2 H +
                     C_M [log2(2e) + log2 H + H log2 102 + log2(t_- + 1)],

and `2 log2 H <= 1.5 H`, `log2 102 < 6.68`, `log2(2e) < 2.45` reduce the
right side to `0.53 + C_M [2.45 + 8.18 H + log2(t_- + 1)]`; substituting
`9 C_M H <= (2/5) t_- - C_M (log2(t_- + 1) + 5)` from `H <= K_M(t_-)` leaves
`(2/5) t_- - 2.55 C_M + 0.53`, which is `<= (2/5) t_- - 1` because
`C_M >= 0.16 C_A log 3 log 2 > 4*10^{11}` for every `M` (the step needs
only `C_M >= 0.6`). The right side is increasing in `H`, so it suffices
to check `H = K_M(t_-)`. ∎

`K_M(t) → ∞` effectively — linearly, slope `1/(22.5 C_M)` — and it is
non-trivial from `t ≈ 200 C_M`; the evidence prints
`K_M(200 C_M) = 3`, `K_M(1000 C_M) = 38` and `K_M(10^4 C_M) = 437` with the collision certified at
`H = K_M` and at `H = floor(K_M/2)`. HONESTY NOTE on those prints: the
evidence computes on its frozen rational lower bound `C_M_lower`, so
the printed arguments are `200·C_M_lower` etc., NOT the transcendental
`200·C_M`; at the actual constant the exact value differs — at `M = 3`,
elementary bounds (`5/3 < sqrt(3) < 2`, `1 < ln 3 < 2`,
`2/3 < ln 2 < 1`) certify `2^48 < 200·C_3 + 1 < 2^57`, hence
`K_3(200·C_3) = 2`, not `3`. The growth law is unaffected; only the
labeling of the printed arguments differs.

## 3b. The threshold indexed by the CURRENT clearance

The route's *second* seam reads: "TENDING permits large spikes followed by much
smaller (but still tending) clearances, so the tail minimum need not be
comparable to the current `Q_n`. Replacing every future depth in a
`K(Q_n)`-window by `Q_n/5` would silently assume monotonicity not present in
L577(E)." Monotonicity is indeed absent — and unnecessary. (H-DROP) supplies a
**geometric** tail floor, which is enough.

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

This is the requested form: a threshold that moves with the **current**
clearance. Its growth is logarithmic, `H_0^M(Q) ~ log_{5/2}(Q/C_M)` — the
evidence prints `H_0^M(10^3 C_M) = 1`, `H_0^M(10^6 C_M) = 8`,
`H_0^M(10^{12} C_M) = 22`, `H_0^M(10^{24} C_M) = 52`,
`H_0^M(10^{48} C_M) = 111`, each with its collision certified at `H = H_0^M` and
its monotonicity margin checked — values at the same certified lower
surrogate `C_M_lower` (`> 1.3*10^{12}`, valid for `M >= 3`, the range where
`u ≠ 1` occurs), not at an actual `C_M`. It is trivial below
`Q ≈ 632 C_M > 8*10^{14}`.

Both halves of the route's §3 obstruction are therefore repaired: the
coefficient half by (2.5)/(2.6), the current-to-tail half by (3.4). What
remains genuinely open is not a comparison at all but a **rate**: H1 gives no
effective index past which the clearances are large, so the onset of the
eventually-always statement is still ineffective — exactly as L580(b)'s finite
prefix is unbounded.

**Reading (the form L580(b) lacked).** Under H1, at a pd anchor
`t_i >= L3 delta_i >= (L3/5) Q_i > (19/60) Q_i`, so for every `V`
there is an index past which every late stretch has
`t_- >= (19/60) V`: **eventually always, no bounded-bank
(`m <= M`, `u ≠ 1`) endpoint return occurs within
`K_M((19/60) V)` consecutive-anchor hops.** L580(b) gives
this only per fixed `K` and with no rate; the threshold here is explicit. The
onset index remains ineffective — H1 supplies no rate — exactly as L580(b)'s
finite prefix is unbounded.

**The `u = 1` face, import-free.** Substituting the route's (1.5)
`X < 520 H O^{133/10}` (L328, tier read live) and `O <= B_w` into the same
collision gives `H > K_1(t_-)` with

    K_1(t) = floor( ((2/5) t - (133/10) log2(t+1) - 24) / 100 ),

non-trivial from `t ≈ 620` (`K_1(619) = 1`): the evidence prints `K_1(10^3) = 2`,
`K_1(10^4) = 37`, `K_1(10^6) = 3997`, `K_1(10^9) = 3999995`, each with its
collision certified at `H = K_1`. This face
carries no Diophantine import beyond L328 and no astronomical constant. (It is
not new territory: L427(a), an open claim, reads the `u = 1` diagonal as void
for G1 purposes, and L376 prices it at any distance. It is recorded because it is the same
composition with its constant made small, and it shows the composition is not
an artifact of the astronomical `C_M`.)

## 4. Relation to the obstruction as originally recorded

- The recorded arrow (3.1) is **repaired**, not merely named: (2.5) is exactly
  the `t_+`-versus-`t_-` comparison the obstruction said H1 does not give,
  and it comes from L578(a)–(d) with no H1 content.
- The original countermodels are inadmissible twice over. First, as constructed they
  violate the exact even-step budget `5E + c_6 O < 3(log2 x_e + 1)` of L578(b)/(c)
  (the harness tests only its `E`-only corollary `E < (3/5) t`); a corrected
  countermodel exists at fixed `(t_-, H, J)` with `t_+` as large as the
  budgets allow. Second — and decisively — (2.5) caps `t_+` at
  `102^{J-1}(t_- + 1)`, so **no** countermodel family can send `t_+ → ∞`
  with `(t_-, J)` fixed. At `J = 2, t_- = 20` the cap is `2142`.
- The originally proposed restoring input (HC) was the right *kind* of input
  but the wrong *shape*: polynomial in `H` is unnecessary. And (HF)'s second
  half — the current-to-tail floor modulus `psi` — is not needed either:
  (H-DROP) supplies `psi(Q) = (19/60)(2/5)^{H-1} Q` geometrically (§3b).
  The route's §5 schedule `Q_n = n^3` at squares, `n` otherwise, refutes
  *monotonicity*, which the argument never uses. The restoring-input analysis
  is therefore superseded in full; what it was reaching for is proved, at a
  weaker growth rate than it hoped (logarithmic in `Q`, not
  `exp(cQ/C_M)`).

## 5. Scope, stated loud

- Two currencies, both effective: the stretch's **minimum** window exit height
  (`K_M`, linear in `t_-`) and the **current** clearance at the stretch's
  first pd anchor (`H_0^M`, logarithmic in `Q`, §3b). Neither is a rate:
  the onset index of the eventually-always statement stays ineffective, because
  H1 supplies no rate at which the clearances grow.
- `K_M` is astronomical in its onset: non-trivial only from
  `t ≳ 200 C_M > 2.6*10^{14}`. Nothing on any finite battery
  reaches it, exactly as with L595's `delta*(M)`
  and as L580 consumes Evertse.
- The statement is about consecutive-pd stretches (the pd substream), so it
  does not subsume L580(b), which is unconditional and covers arbitrary anchor
  pairs. It is the effective refinement on the substream the rank-1 door's
  fragment ledger reads, and it extends
  L595 (the `pd_pair_three_log_exclusion` route's claim) from `W = 1` to
  all `W`.
- Every quantifier is the eventually-always TENDING form. H2-overlap check, run
  and recorded: (H-REC)/(H-DROP)/(2.5)/(2.6)/(3.3) contain no H1 implication —
  they hold for any stretch of positive-clearance consecutive-pd windows past
  the value floor — so, exactly like the route's (1.3) and (2.3), they survive
  deleting the tower horn and register no progress against H2; H1 enters only
  to make late clearances positive and to send `t_- → ∞`, and weakening
  it to "`Q` unbounded" breaks precisely that step (the route's §5 schedules
  are the witnesses, re-derived in this page's evidence).

## 6. Verification

The evidence moved whole to L592 (the height_recursion_law leg —
wiki/theory/g1_tower/L592_moving_threshold_bridge_height/evidence/); from that
directory:

```sh
python3 height_recursion_law/main.py
```

Exact integers and `Fraction` only. (H-REC), (H-DROP), (2.5), (2.6), the
standing per-window budgets, and the bridge identity are checked on every
consecutive-pd window pair and every `J <= 4` stretch of the battery — odd
seeds below 2000, the long orbits 27, 703, 26623, 670617279, and the Mersenne
seeds, plus the saturation skeletons `2^N - 1, 2^N - 3, 2^N - 5` for
`2 <= N <= 200` (596 members). Five planted mutations must fire, and do: a no-growth (H-REC)
(24,221 firings), a fake (H-DROP) at `4/5` (44), a reversed Mersenne carry
(182,087), dropped-`+1` anchor coordinates (182,087), and a fake threshold
whose `9 C_M` denominator is replaced by `C_M` (3 — the certified collision
breaks, so the constant is doing work). The thresholds are certified by rational
`log2` brackets (power-of-two reduction, `atanh` series with geometric
tail), never by floating point. The imported linear-forms bound is consumed as
published and is not sampled.
