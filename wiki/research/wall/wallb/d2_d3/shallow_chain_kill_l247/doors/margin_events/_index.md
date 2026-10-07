---
name: research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events
desc: |
  F-a fence: L247's open supply hypothesis H_Fa (all-(n0, r) chain
  existence) follows from the landing analysis except at margin
  events. Every event needs drift |eta| > 1; in-window-ness is the
  word condition d <= 2l;
  (3^(t+3)+5)/16 gives in-window l = 2 events at every scale —
  floor-guarded avoidance is dead; no m = -1 event is l=1-in-window;
  every negative-margin event fires within d steps of its 2-adic
  gate. Bar: prove blocking impossible on every z-ladder rung or
  exhibit it; the open l = 1 classes are m <= -5 and m > 0.
tags: []
sources: []
status: open
created: 2026-07-24T02:37:50Z
updated: 2026-10-07T22:38:32Z
---

# research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events

[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/_index|..]]

***

Open — the claim's one theory gap, a fence datum rather than a
non-existence datum.

**The approach.** The backward construction lands stages via the
isolated-miss + no-3-consecutive-deep + X4-shift analysis, which
covers bump levels l in {0, 1, 2} provided the 4^l-bumped heads
share their deep/shallow itinerary. The all-(n0, r) existence clause
is L247's supply hypothesis H_Fa, not a proved clause: the landing
analysis would give it unless margin events block every l on every
rung of the z-ladder, and termination of the z-ladder is H_Fa's open
obligation.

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
STAGE HEAD and the divergence window never outruns the state; the
family below shows the converse — archimedean smallness of the
window does not prevent events, so the remaining content of the
door is the blocking question, not an approximation question.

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
3^(-(r-1)) for a run of length r — but rare is not absent. By the
drift threshold below, that same gap-0 run family is the one family
that provably CANNOT produce a margin event: the two facts are
consistent because the cap bounded the wrong quantity.

**Event centers.** An event at epoch j is an exact Diophantine
near-miss at head level: with S_j the gap sum, c_j the base
telescoping constant (c_{i+1} = 2^(a_i+1) c_i + 3^i) and
beta = bitlen(x_j),

    |2^(S_j+j) x_0 - (c_j + 3^(j+1) 2^(beta-2))| = 3^j M(x_j),

so an event places the head within 3^j W_j / 2^(S_j+j) of the
explicit shifted 3-smooth rational (c_j + 3^(j+1) 2^(beta-2)) /
2^(S_j+j). The known events are exactly M = 1 near-misses of
their centers. On the 3n-1 twin the +1 drift terms flip sign and
every center moves: the instrument is sign-consuming, as the L321
separator prices.

**Why head elimination cannot supply a two-log form.** The route —
eliminate the head between an l = 1 and an l = 2 event and read the
residue as a two-log linear form — is closed, not merely unfinished.
With A_j = S_j + j and the centers above, elimination between epochs
j, k gives exactly 2^(A_k) N_j - 2^(A_j) N_k = 2^(A_j) 3^k m_k -
2^(A_k) 3^j m_j, where m_i is the signed margin. The bump level
moves the companion, never the base orbit, so an l = 1 and an l = 2
event at the same base epoch use the SAME center: at j = k the
eliminated form is identically 0, and simultaneous blocking permits
exactly that case. At k > j, with q = k-j, p = A_k-A_j, d the
deep-epoch count and C_{j,k} = (c_k - 2^p c_j)/3^j > 0 the local +1
carry, the residue is exactly 3^q m_k - 2^p m_j =
(2^(q+d) - 3^q) B_k - C_{j,k}. The eliminated upper bound
|3^q m_k - 2^p m_j| <= 2^p W_j + 3^q W_k is the triangle inequality
on the same combination of the same two margins, so elimination
extracts nothing the two window bounds did not already carry; and
the reformulation replaces the residue by a near-cancellation
between two quantities differing by exactly that residue. Even at
the coarse grade the bound is sharp: for every p, q >= 1 there are
positive odd u, v, each a unit mod 3, with 3^q v - 2^p u = 1, so
parity and unit-class data alone cannot beat the trivial bound at
any exponent pair. Brick: a word-aware separation of C_{j,k} from
(2^(q+d) - 3^q) B_k — equivalently dynamic signed-margin-pair
rigidity with the height transfer — not a sharper coefficient-one
irrationality exponent. Reopening condition: any one of a same-epoch
bumped-companion exclusion, that carry-to-boundary separation, or an
actual high-floor blocking rung.

**The drift threshold and the window law.** Let eta_j be the
normalized drift of the 4^l companion — eta_j =
(y_j - 2^(e_j) x_j)/2^(e_j) with e_j = bitlen(y_j) - bitlen(x_j) —
so eta_0 = 0 and eta_{j+1} = (2^(a_j+1) eta_j + 1 - 2^(-e_{j+1}))/3,
a function of the gap word and the bit-length differences alone.
Then m(y_j) = 2^(e_j)(m_j + eta_j) exactly (m the signed margin
x - 3*2^(beta-2)), and an event at epoch j occurs iff
-eta_j < m_j <= 0 (for eta_j > 0) or 0 < m_j <= -eta_j (for
eta_j < 0). Since m_j is a unit mod 3, every event requires
|eta_j| > 1, and eta_j < zeta_j := sum_{k<j} 2^(k+G_k)/3^(k+1) with
G_k the sum of the last k gaps — so every event requires
zeta_j > 1, a condition on the gap word alone. A word that is
identically gap-0 through epoch j has zeta_j = 1 - (2/3)^j < 1 and
admits NO event at any epoch <= j, at any head, at any bump level;
and the drift can cross the threshold only at an epoch with
a_j >= 1, since eta_j < 1 gives eta_{j+1} < (2^(a_j+1)+1)/3, at
most 1 exactly when a_j = 0. In-window-ness is likewise a pure word
condition: an event at epoch j lies inside the level-l compared
window iff

    j + S_j <= beta_j + 2l - 2

(S_j the head's gap-word sum, beta_j the event state's bit length;
the deficit burn j + #deep and the bit-length drift cancel the deep
counts exactly).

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
On the raw legal-unit state space, in-window events exist AT EVERY
SCALE, in an explicit family: for every t = 0 mod 4 the head
(3^(t+3) + 5)/16 carries an in-window l = 2 margin event at epoch
t + 2 (event state 3*2^t - 1, margin -1, compared window exactly
t + 3 — the event sits on the window's last row; the head is
integral exactly when t = 0 mod 4). Its first three members,
t = 4, 8, 12, are the heads 137, 11072, and 896807 — the complete
list of events over all unit heads through 22 bits (2,796,200 heads
swept exhaustively at both parities, l in {1, 2}: zero l = 1 events,
these three l = 2 events, zero heads with both). The member at
t = 40 (65 bits) is the first known event at a head above 2^60, and
the family continues at every t = 0 mod 4 tested (through t = 600;
heads to 950+ bits), each member machine-verified with the firing
proved by the companion's closed-form orbit
y_j = 2^(c_j) 3^(t+3-j) + r_j (the residual r_j backstepping
t-independently from 5, contracting q_{j+1} < q_j/3 from
q_3 = 11/64). A floor-guarded avoidance statement — no epoch of any
stage within the envelope, effective proof consuming the floor — is
therefore unprovable: no floor protects against single l = 2
events. What survives, and all the construction needs, is the
BLOCKING statement below. Two cautions on reading the sweep zeros:
the l = 1 zero is a window-length effect, not structural protection
(opening the comparison window past the companion's stage length
over the same heads through 14 bits yields 170 l = 1 mismatches,
206 l = 2, and 165 heads with both — those are not margin events in
this door's sense, but they kill any "l = 1 is arithmetically
scarce" reading); and no known event is a blocking rung — blocking
demands in-window events at BOTH l = 1 and l = 2 at one head, and
in the complete event-state box t <= 600, -23 <= m < 0 and
t <= 200, 0 < m <= 11 (6,933 events) there is no in-window event
with m != -1 at either level and no head with both levels margined
in-window at any epoch. Extended coverage, all of it evidence and
none of it a floor claim: exhaustive over every unit head < 2^30,
both bump levels — zero in-window l = 1 events, no first mismatch
with offset d <= 3 (d defined below), and every event with d < 6
in that domain has m = -1 (completeness certificate: d is
non-decreasing along the walk, so the walk may stop when d first
reaches the target floor); the wider event-state box t <= 500,
every odd unit margin |m| <= 1001, depth t + 300 — 5,643 events,
125 in-window, all m = -1 at l = 2, zero in-window l = 1, margin
census {-127: 4, -85: 10, -71: 16, -47: 3, -7: 731, -5: 1214,
-1: 3653, +1: 11, +229: 1}; the in-window algebraic locus
h = (3^(j+1) + r)/2^dd, dd <= 2 (the event-center identity divided
by 2^t: the offset is log2(3^(j+1)/h) pinned to an integer, so an
in-window l = 1 head sits within a factor 4 of 3^(j+1)) swept with
zero first mismatches at d <= 2 for |r| <= 4000 at j <= 50 and
|r| <= 800 at j <= 85, heads to 136 bits — the small-|r| slice
only, |r| being a priori unbounded; 3-adic perturbations
head_t + s*3^r of family members (1,496 heads to 84 bits): no
offset below 4, and every low-offset survivor is itself a family
member — the family is 3-adically rigid; gate-form checks: every
first mismatch over unit heads < 2^16 (466 events, 456 with
m < 0) satisfies the gate law k* + 1 <= j <= k* + 1 + d by
assertion, and the pure-orbit deficit identity is asserted for
every odd unit |m| <= 20001 to depth 400.

**What closing it needs.** Blocking a rung requires in-window margin
events at BOTH l = 1 and l = 2 at the same head. Two exact laws
bound this: (i) the window law above — in-window iff
j + S_j <= beta_j + 2l - 2, a pure word condition; (ii) every
m = -1 event has j + S_j >= beta_j + 2 (its spine forces the gate
gap and the post-gate gap, which the even-variant head reduction
cannot remove), so NO m = -1 event is ever inside the l = 1 window,
and the in-window l = 2 events with m = -1 are exactly the family
above. The remaining sub-obligation is that no in-window l = 1
event exists at any legal head: m = -1 is killed by (ii);
|m| in {2, 3, 4} is impossible mod 2 / mod 3; the open classes are
m <= -5 and m > 0. A blocking rung additionally needs the same
head to carry an in-window l = 2 event, i.e. (within the swept box)
to be a family head. Alternatively the counterexample arm: exhibit
a rung whose stage head carries in-window events at both l = 1 and
l = 2.

**The offset variable.** At a first mismatch put
d := (j + S_j) - beta_j + 2 = j + D - bitlen(h) + 2, D the
deep-epoch count before j (the two forms agree by the bit-length
ledger beta_j = bitlen(h) + S_j - D). The window law reads: an
l = 1 event is in-window exactly when d <= 2, an l = 2 event
exactly when d <= 4; the family above sits at d = 4 — the window's
last row — and (ii) is the statement d >= 4 on the m = -1 class.
On the two open classes the exhaustive head-side minima are d >= 7
(m <= -5, attained at head 37367, m = -85, j = 13) and d >= 8
(m > 0) over all unit heads < 2^28, and d >= 6 for both through
2^30 — finite-domain evidence, not floors (the m > 0 minimum
already moved 33 -> 16 -> 12 inside the tested range). A "separate
d = 3 from d = 4" brick would be a statement about the m = -1
class, which (ii) already settles.

**The location form.** The carry identity
3^j x_j = 2^(S_j+j) x_0 - c_j plus the event threshold force the
supercritical price 3^(j+1) < 2^(j+D+2) at every margin event,
either margin sign; with D <= j an in-window l = 1 event needs both

    bitlen(h)/2 <= j < (bitlen(h)+2)/log2 3 - 1,
    D/j in [log2 3 - 1, 1],

a band of relative width ~ 0.13 bitlen(h) in the first-mismatch
epoch, with the deep word held above the critical density
log2 3 - 1 = 0.58496 over the whole prefix. The measured minimum
of j/bitlen(h) over every exhaustively found first mismatch is
0.7143 (h < 2^18), 0.7000 (< 2^22), 0.6923 (< 2^26) — above the
ceiling 1/log2 3 = 0.63093 and decreasing with the domain — and
every minimizer is a family member, so the decrease is the family
walking to its own limit ((t+2)/bitlen(head_t) -> 1/log2 3 from
above), not drift toward a counterexample. The corridor ceiling is
therefore sharp at the family: no cruder epoch/density bound can
close the l = 1 arm, and any proof must separate d = 4 from
d <= 2 at the family's asymptotic ratio, not away from it.

**The gate form of the P- obligation (state-side).** Write the
chain downward from an event x_j = 3*2^t + m: the descent states
are the forward Syracuse orbit of the event state, and — with Q_k
the partial valuation sums and C_k the event-side carry — the
exact deviation identity
x_{j-k} = 3^(k+1) 2^(t-Q_k) + (3^k m + C_k)/2^(Q_k) holds with no
hypothesis. Below the margin's own 2-adic gate
(k* = min{k : v2(3 m_k + 1) >= t - Q_k}, m_k the margin's signed
Syracuse orbit) the deviation IS that orbit, the descent word is
the orbit's valuation word, and each row's steering legality is
decided by m_k mod 9 alone. For m < 0 the deviation is negative
while governed — exactly zeta_k = |m| - |m_k| * 2^(Q_k)/3^k < |m| —
while an event needs zeta_j > |m|; so every negative-margin event
fires strictly after its margin's gate, and since Q_{k*+1} >= t
and Q_j = t + d exactly, it fires within d steps of it:
k* + 1 <= j <= k* + 1 + d (odd heads; an even head 2^(e0) h' adds
e0). An in-window l = 1 event with m <= -5 is therefore confined
to a <= 3-step boundary layer at Q in [t, t+2] past the gate, on a
pre-gate spine that is m-intrinsic — the two-sided tension ("heavy
word AND light window") becomes a statement about <= 3 steps and
the margin classes whose orbits are spine-legal to their gate. The
layer is where the (3^(t+3)+5)/16 family lives (m = -1, layer rows
exactly the gate + post-gate rows (ii) prices); the open question
is whether any |m| >= 5 orbit reaches its gate spine-legally with
the layer's <= 2 spare valuation units.

**The P+ arm.** A positive-margin event requires the companion to
lose its whole 2l-bit lead first: the drift defect identity
eta_j = zeta_j - zeta'_j 2^(-e_j) (zeta' the companion's carry
quotient — the exact identity behind eta_j < zeta_j above) gives
eta_j >= zeta_j/2 > 0 whenever e_k >= 1 for all 1 <= k <= j, while
a positive margin needs eta_j <= -1. So P+ is closed on the
e >= 1 side, and the open P+ side is exactly the e-drop
configurations; the missing input is a comparison between the base
and companion carries at the epochs where their words differ.

**Sign.** The d >= 4 floor is genuinely 3n+1-specific and fails on
the twin at every scale: for every k the 3n-1 head
h_k = (9^(k+2) - 1)/8 has its first mismatch at epoch 2k + 3 with
d = 3 and margin +1 (verified k <= 25, largest 83 bits). The
door-sufficient statement d >= 3 is, by contrast, satisfied on
both signs on all present evidence — the sign consumption of this
fence is carried upstream by the backward-window datum, not by the
fence lemma itself; the gate form's negative-orbit argument
consumes the +1 through the carry recursion and is not derived on
the twin.

**Brick.** Exclude d <= 2 on the two open margin classes.
Deep-count / no-three-deep alone cannot: the supercritical price
forces deep density > 0.58496 while no-three-deep permits 2/3, and
the surviving corridor has positive entropy;
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]'s
values-form kill blocks replacing that corridor by a
mechanical/band-narrow word; the needed input is value-side. On
the P- side the brick is the boundary layer: which margins
m <= -5 have orbits spine-legal to their gate AND can spend the
layer's <= 2 spare valuation units so the drift crosses |m| at a
legal row. On the P+ side it is the base-vs-companion carry
comparison at word-divergence epochs.

**Reopening / falsification.** Any one of: a legal unit head whose
first mismatch has d <= 2 (the counterexample arm — blocking
additionally needs an in-window l = 2 event at the same head); a
first mismatch with j/bitlen(h) < 1/log2 3; a value-side
separation of the +1 carry from the cut on the
[0.585, 0.667]-density corridor; or an emptied boundary layer,
which closes P- outright.

Consumers of the all-threshold construction — including
[[theory/wall/wallb/d2_d3/L248_growth_amortization/_index|L248]]'s
c = 1 amortized kill — inherit this fence verbatim where they invoke
unbounded chain length; every quantitative refutation with r <= 16
is unconditional. The terrain pricing stands:
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] /
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] price the gap-word
excess that Case-B (gap-rich) words must carry — with the pre-gate
word confined to the margin's own orbit word by the gate form, the
CF terrain prices only the post-gate layer — and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s effective
measure is NOT consumed by the exact laws above — the family shows
no irrationality-measure strengthening could have proved the
refuted avoidance statement.
