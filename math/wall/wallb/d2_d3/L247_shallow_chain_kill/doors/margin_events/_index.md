---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events
desc: |
  The F-a fence: the all-(n0, r) chain-existence clause rests on
  the landing analysis except at margin events. Every event needs
  drift |eta| > 1 and in-window-ness is the word condition
  j + S_j <= beta_j + 2l - 2; the family (3^(t+3)+5)/16 gives
  in-window l = 2 events at every scale, so floor-guarded
  avoidance is dead; no m = -1 event is ever l=1-in-window. Bar:
  prove blocking impossible on every z-ladder rung or exhibit it;
  the remaining sub-obligation is in-window l = 1, |m| >= 5.
status: open
created: 2026-07-24T02:37:50Z
updated: 2026-07-30T01:57:04Z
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
in-window at any epoch.

**What closing it needs.** Blocking a rung requires in-window margin
events at BOTH l = 1 and l = 2 at the same head. Two exact laws now
bound this: (i) the window law above — in-window iff
j + S_j <= beta_j + 2l - 2, a pure word condition; (ii) every
m = -1 event has j + S_j >= beta_j + 2 (its spine forces the gate
gap and the post-gate gap, which the even-variant head reduction
cannot remove), so NO m = -1 event is ever inside the l = 1 window,
and the in-window l = 2 events with m = -1 are exactly the family
above. The one remaining sub-obligation is therefore: no in-window
l = 1 event with |m| >= 5 exists at any legal head (m = -1 is
killed by (ii); |m| in {2, 3, 4} is impossible mod 2 / mod 3;
m = +1 needs drift eta <= -1, observed only far out-of-window).
Such an event must satisfy zeta_j > 5 (a heavy gap word, by the
drift threshold) AND j + S_j <= beta_j (a gap-light window
condition) simultaneously — the quantified tension between these
two is the next brick. A blocking rung additionally needs the same
head to carry an in-window l = 2 event, i.e. (within the swept box)
to be a family head. Alternatively the counterexample arm: exhibit
a rung whose stage head carries in-window events at both l = 1 and
l = 2. Consumers of the all-threshold construction — including
[[wall/wallb/d2_d3/L248_growth_amortization/_index|L248]]'s
c = 1 amortized kill — inherit this fence verbatim where they invoke
unbounded chain length; every quantitative refutation with r <= 16
is unconditional. The terrain pricing stands:
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]] /
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] price the gap-word
excess that Case-B (gap-rich) words must carry, and
[[g1_tower/L328_rhin87_effective_measure/_index|L328]]'s effective
measure is NOT consumed by the exact laws above — the family shows
no irrationality-measure strengthening could have proved the
refuted avoidance statement.
