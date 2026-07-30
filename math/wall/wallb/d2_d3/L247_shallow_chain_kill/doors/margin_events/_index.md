---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events
desc: |
  The F-a fence: the all-(n0, r) chain-existence clause rests on
  the landing analysis except within an exact window of a
  deep/shallow dichotomy boundary ("margin events"). The window
  obeys the unconditional envelope rho <= R_j/(1 - R_j) with
  R_j = 4^l((3/2)^j - 1)/(4^l head - ((3/2)^j - 1)), so any event
  forces an orbit point within 6*head^(-log_3 2) of the cut 3/2;
  no gap-word cap is needed (the conjectured universal cap is
  refuted). Closing the gap means either proving margin events
  cannot block all of l in {0, 1, 2} on every z-ladder rung, or
  exhibiting one.
status: open
created: 2026-07-24T02:37:50Z
updated: 2026-07-29T23:41:00Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events

[[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/_index|..]]

***

Open — the claim's one theory gap, a fence datum rather than a
non-existence datum.

**The approach.** The backward construction lands stages via the
isolated-miss + no-3-consecutive-deep + X4-shift analysis, which
covers bump levels l in {0, 1, 2} provided the 4^l-bumped heads
share their deep/shallow itinerary. The all-(n0, r) existence clause
is therefore proved modulo margin events blocking every l on every
rung of the z-ladder.

**The window, exactly.** For a base state x with b = bitlen(x), put
M(x) = |x - 3*2^(b-2)| and mu(x) = x/2^(b-1) in [1, 2); for a
companion y put e = bitlen(y) - bitlen(x), d = y - 2^e x, and the
window W = |d|/2^e. Since 3*2^(bitlen(y)-2) = 2^e * 3*2^(b-2), the
perturbation identity y - 3*2^(bitlen(y)-2) = 2^e (x - 3*2^(b-2)) + d
is exact, so M(x) > W forces x and y onto the same deep/shallow
branch — even when their mod-9 steering gaps differ. Strictness is
required: (x, y) = (23, 97) has 2^e M - |d| = -1 and opposite
branches. The deep/shallow predicate is doubling-invariant, so
measuring M at the unsteered state is legitimate.

**The unconditional envelope.** Writing d_j for the drift of the
4^l-bumped companion after j agreed epochs (d_0 = 0), the exact
telescope of the drift ledger gives, with no hypothesis on either
gap word and no statistical input,

    |d_j|/y_j <= R_j := 4^l ((3/2)^j - 1) / (4^l x_0 - ((3/2)^j - 1)),
    rho_j = W_j/x_j <= R_j / (1 - R_j),

and a stage epoch always has 3^j <= 4^l x_0 (deficit), so any margin
event within the compared window forces

    |mu(x_j) - 3/2| <= 2 R_j/(1 - R_j) < 6 * x_0^(-log_3 2)

(l in {1, 2}, x_0 >= 2^20; log_3 2 = 0.6309...). At the working
floor x_0 >= 2^60 every possible event sits within 2^(-35) of the
cut. The envelope is sharp: 3-adically pinned heads attain it to
relative accuracy 2.6e-6. So the window's precision is set by the
STAGE HEAD, the divergence window never outruns the state, and the
remaining content of the door is purely archimedean — an effective
inhomogeneous approximation question for log2 3 against the cut
log2(3/2), the terrain
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]] /
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] price and
[[g1_tower/L328_rhin87_effective_measure/_index|L328]]'s effective
irrationality measure supplies.

**The refuted shortcut.** The natural sharpening — a universal
one-sided cap E(i) <= D on the gap word's excess of gap-0 epochs
(measured D <= 11 across 2,998 family stages), which would give the
poly-width rho <= C/x_0 — is FALSE on unit heads: for every r a
residue class mod 3^(r+1) opens the stage word with r consecutive
gap-0 epochs (the 8 -> 8 lift never gets stuck), and engineered odd
unit heads at bit lengths 61 and 100 realize prefix excess E = 19,
22, 36 with rho * x_0 = 76541 against the family-measured 56.11.
The cap and the constant are density facts about generic words, not
theorems about unit heads; the envelope above is what holds
unconditionally, and it suffices. The gap word's exact kernel
(successor class mod 9 fixed by x mod 27; from {1, 2, 5, 7} uniform
on {1, 4, 7}, from {4, 8} uniform on {2, 5, 8}; stationary gap law
(2/9, 4/9, 1/9, 2/9), mean 4/3, drift of E exactly -1/3 per epoch)
explains why such words are exponentially rare — density
3^(-(r-1)) for a run of length r — but rare is not absent.

**Event centers.** An event at epoch j is an exact Diophantine
near-miss at head level: with S_j the gap sum, c_j the base
telescoping constant (c_{i+1} = 2^(a_i+1) c_i + 3^i) and
beta = bitlen(x_j),

    |2^(S_j+j) x_0 - (c_j + 3^(j+1) 2^(beta-2))| = 3^j M(x_j),

so an event places the head within 3^j W_j / 2^(S_j+j) of the
explicit shifted 3-smooth rational (c_j + 3^(j+1) 2^(beta-2)) /
2^(S_j+j). Both exhibits of record are exactly M = 1 near-misses of
their centers (distances 3^6 and 3^10 scaled). On the 3n-1 twin the
+1 drift terms flip sign and every center moves: the instrument is
sign-consuming, as the L321 separator prices.

**The state of the gap.** No margin event has ever been observed on
the constructor's own runs: every committed chain (r up to 16,
elements to 28836 bits) and every beyond-envelope probe by the
independent confirmation pass (r = 20 at n0 = 2^60 with start bitlen
135,495; r = 6 at n0 = 2^300; r = 10 from a fresh z-ladder) landed
unconditionally and verified forward end to end. The no-3-deep lemma
is asserted live inside every constructor stage, so a silent
violation cannot pass. Beyond observation, the committed stages are
CERTIFIED margin-free with explicit windows: across the seven
committed chains plus a fresh 2^80 ladder, 104,094 compared odd
epochs — 59,083 of them with differing steering gaps — every one has
2^e M(x) - |d| > 0 and no branch mismatch, with committed minimum
margin 72057594037927885 and minimum scaled slack 288230376151711539.
On the raw legal-unit state space events exist and are exactly
located: odd head 137 (bit length 8, l = 2, epoch 6, scaled slack
-49) and head 11072 (bit length 14, l = 2, epoch 10, scaled slack
-305) — constructor-shaped unit heads, far below the floor, and
neither a blocking rung. An exhaustive independent sweep of all unit
heads through 14 bits (both parities, l in {1, 2}, full compared
windows) finds exactly these two events and no other; both are
l = 2 only, no l = 1 event exists in the swept domain, so no known
head is margined at two bump levels simultaneously — the first
exact datum on the blocking question, and it points away from
blocking.

**What closing it needs.** One obligation, and only this one: the
avoidance statement, uniformly over every rung — no epoch of any
stage has |mu(x_j) - 3/2| <= rho_j * mu(x_j). By the envelope the
forbidden set at a rung head is at most bitlen(head) intervals of
total width < 6 * bitlen(head) * head^(-0.63), so the statement is
heuristically overwhelming, but an effective proof must consume the
floor head >= 2^60 or the rung inventory (the exhibits rule out any
state-space-universal certificate), against the event centers above.
Alternatively the counterexample arm: a rung whose stage contains
such an epoch at head >= 2^60 AND blocks all of l in {0, 1, 2}.
Consumers of the all-threshold construction — including
[[wall/wallb/d2_d3/L248_growth_amortization/_index|L248]]'s
c = 1 amortized kill — inherit this fence verbatim where they invoke
unbounded chain length; every quantitative refutation with r <= 16
is unconditional.
