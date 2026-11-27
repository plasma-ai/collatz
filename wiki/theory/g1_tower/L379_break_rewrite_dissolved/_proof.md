---
name: theory/g1_tower/L379_break_rewrite_dissolved/_proof
desc: |
  Proof of L379: THEOREM U (unified hop identity, factor window,
  equality characterization), the five dagger promotions (general
  telescope, cycle ledger with pinning, spike-or-break law, fenced
  thresholds 80/662, backward-CRT realization, steering read), and
  the EIM splices E1/E2/E3 consuming L328. Self-contained given the
  L376 fenced measure and the L328 unfenced measure as cited
  inequalities.
tags: []
sources: []
created: 2026-07-23T21:10:00Z
updated: 2026-10-31T22:10:48Z
---

# theory/g1_tower/L379_break_rewrite_dissolved/_proof

[[theory/g1_tower/L379_break_rewrite_dissolved/_index|..]]

***

## 0. Conventions

Shortcut map T(x) = (3x+1)/2 for odd x, x/2 for even, on positive
integers. Plus lane: an odd x is written x = 2^d m - 1 with
d = v_2(x+1) >= 1 (depth) and m = (x+1)/2^d odd (mantissa). Twin
lane (the 3x-1 mirror): x = 2^d m + 1 off the pole x = 1, carries
negated throughout; twin displays below are recorded where they are
sharp witnesses, and every kill statement on this page is plus-lane.

**Hop-boundary convention (explicit, load-bearing).** An anchor is
an odd orbit value arrived at from an even value, plus the segment's
initial odd point — equivalently, the first odd value once a
halving run ends. From anchor x = 2^d m - 1 the next d T-steps are
odd steps (depth drops by one per step: T(2^k m - 1) =
2^{k-1}(3m) - 1 for k >= 2, and the depth-1 point 2m - 1 maps to
3m - 1, even), reaching the even value 3^d m - 1; then
v = v_2(3^d m - 1) >= 1 even steps reach the next anchor
x' = (3^d m - 1)/2^v = 2^{d'} m' - 1. The intermediate odd points of
the odd-step run are NOT anchors. A hop is this anchor-to-anchor
segment; tight iff v = 1, break iff v >= 2. Stopping a composition
at the intermediate "half-mantissa" (the odd value mid-run) is
exactly the bookkeeping that manufactured the break-rewrite
obstruction; composing anchor to anchor is what Section 1 does.

Chain quantities over W consecutive hops (anchors x_0, ..., x_W,
depths d_i, valuations v_i): D = sum_{i<W} d_i (the odd-step count),
V = sum v_i = W + X with X = sum (v_i - 1) >= 0 (the deficit),
A = sum_{i<W} (d_{i+1} + v_i) (the halvings ledger; equivalently
the index identity of Lemma A-dagger (ii) below);
n_1 = #(hops of depth 1); B = #(breaks),
so B <= X; L3 = log2(3). Partial sums D_i, A_i over the first i
hops. A chain is a W-hop window of a positive T-orbit; a cycle is a
chain with x_W = x_0 (then also m_W = m_0, d_W = d_0); a mantissa
return is a chain with m_W = m_0 (depths free at the ends).

Consumed inequalities, cited not re-proved:

- [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] fenced measure
  (kappa = 57), stated and proved as LEMMA PW in section 1 of
  [[theory/g1_tower/L376_no_u1_return_pw/_proof|L376's proof]]:
  |L3 - p/q| > 1/(57 q^2) for all integers p and all
  1 <= q <= Q_57 = q_217 - 1 > 10^100. Used fenced-only, Q <= 10^100.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] unfenced
  measure: |L3 - p/q| > 1/(360 q^{143/10}) for ALL p and ALL q >= 1;
  x^{14.3} read as the positive t with t^10 = x^143 (10th-power
  exact comparisons).

## 1. THEOREM U — the unified hop identity

**Theorem U.** Every plus hop, tight or break alike, satisfies

    m'·2^{d'+v} = 3^d·m + (2^v - 1),    v = v_2(3^d m - 1) >= 1,

with the v_2-exactness automatic (2^{d'} m' - 1 = x' is odd). The
telescope factor f := m' 2^{d'+v} / (3^d m) = 1 + (2^v - 1)/(3^d m)
satisfies

    1 + 1/(2x' + 1) <= f < 1 + 1/x',

with left equality iff the hop is tight. Twin lane:
m'·2^{d'+v} = 3^d·m - (2^v - 1) with v = v_2(3^d m + 1), window
1 - 1/x' < f <= 1 - 1/(2x' - 1), right equality iff tight.

*Proof.* From the hop-boundary convention, x' = (3^d m - 1)/2^v, so
x' + 1 = (3^d m + 2^v - 1)/2^v; multiplying by 2^v and writing
x' + 1 = 2^{d'} m' gives the identity. Exactness: x' odd.

Window: substitute 3^d m = 2^v x' + 1 into f:
f = 1 + (2^v - 1)/(2^v x' + 1) = 1 + (1 - 2^{-v})/(x' + 2^{-v}),
which is strictly increasing in v; the value at v = 1 is
1 + (1/2)/(x' + 1/2) = 1 + 1/(2x' + 1) (attained exactly on tight
hops, where 3^d m = 2x' + 1), and the supremum as v -> infinity is
1 + 1/x', never attained. Twin: same substitution with
3^d m = 2^v x' - 1 gives f = 1 - (1 - 2^{-v})/(x' - 2^{-v}),
strictly decreasing in v, value 1 - 1/(2x' - 1) at v = 1, infimum
1 - 1/x'. QED

**The dissolution.** The predecessor obstruction (the break rewrite)
asserted that at break hops the clean geometric +1 carry sum of the
tight-hop telescope is lost and a two-lane alternating telescope is
needed. Both halves of the premise are false: the per-halving unit
carry in u = x + 1 coordinates (odd step u -> 3u/2 carry-free, even
step u -> (u+1)/2 carry +1) compounds over the v-halving run into
the single Mersenne carry 2^v - 1 = 1 + 2 + ... + 2^{v-1} — one
lane, one sign, no alternation. What the obstruction got RIGHT is
recorded in [break_ledger.md](break_ledger.md): (i) the tight-hop
germ-tower mantissa recursion m -> (3^d m + 1)/2^{d'+1} genuinely
does not cross breaks, so a consumer needing that exact recursion
still stops at the tight stratum; (ii) something real is priced at
breaks — it is the break ledger (the residual), not a telescope
failure.

## 2. LEMMA A-dagger — the general telescope

Over any W-hop chain of any positive T-orbit (breaks included; no
realization side condition):

    (i)   m_W 2^A = 3^D m_0 + C,
          C = sum_{i<W} 3^{D - D_{i+1}} 2^{A_i} (2^{v_i} - 1) > 0;
    (ii)  A = D - d_0 + d_W + W + X (the index identity);
    (iii) m_W = m_0 3^D 2^{-A} P with P = prod f_i > 1;
    (iv)  per-hop carry ratio (2^{v_i} - 1)/(3^{d_i} m_i) < 1/x_{i+1}
          (the ARRIVAL anchor's value — the sharp form);
    (v)   twin lane: C subtracted, P < 1, carry bound 1/(x_{i+1}-1).

*Proof.* (i) Compose Theorem U over the chain: each hop contributes
m_{i+1} 2^{d_{i+1}+v_i} = 3^{d_i} m_i + (2^{v_i} - 1); multiply the
i-th relation by 3^{D - D_{i+1}} 2^{A_i} and sum — the telescoping
leaves m_W 2^A on the left, 3^D m_0 plus the positive carry pile C
on the right, with A = sum_{i<W} (d_{i+1} + v_i). (ii) Expand that
sum: sum d_{i+1} = D - d_0 + d_W and sum v_i = W + X. (iii) Divide
(i) by 3^D and by 2^A; P = prod f_i > 1 since every f_i > 1 by the
window. (iv) By the window, f_i - 1 < 1/x_{i+1}, i.e. the carry
ratio against the SOURCE mantissa is bounded by the reciprocal of
the ARRIVAL anchor. (v) Mirror. QED

## 3. THEOREM S-dagger — deficit separatrix and cycle ledger

**Theorem S-dagger.** Every positive T-cycle (trivial included),
read through its anchor decomposition, satisfies exactly

    (W + X) - D(L3 - 1) = log2 P,   0 < log2 P < sum_i log2(1 + 1/x_i),

so in particular W + X > D(L3 - 1); and since each depth-1 hop
contributes 1 to W and each deeper hop contributes at most d_i/2,
W <= (D + n_1)/2, whence

    n_1 + 2X > (2 L3 - 3) D > (4/25) D        [cert 3^50 > 2^79].

Consequences:

- (a) All-tight cycles (X = 0): W > D(L3 - 1), the duty separatrix,
  with mean hop depth D/W < 1/(L3 - 1) < 12/7 (plus lane; cert
  3^12 > 2^19), n_1 > (2 L3 - 3) D, minimum depth 1 (the depth-2
  wall is decided by the twin's 9-8 Catalan pair, cert 2^3 < 3^2),
  and depth-1 density n_1 >= 2W - D > (2 - 1/(L3-1)) W > (2/7) W
  (same 3^12 > 2^19 certificate) — deep-top all-tight cycles are
  dead outright, no fence.
- (b) Deep-top break tax: all hop depths >= 2 forces n_1 = 0, so
  X > (L3 - 3/2) D > (2/25) D — an all-deep cycle must pay >= 8.4
  percent of its depth in excess halvings; also X > (2 L3 - 3) W.
- (c) Deficit pinning: if x_min >= W/ln2 then
  sum log2(1 + 1/x_i) <= W/(x_min ln2) <= 1 — the window has width
  <= 1 with irrational endpoints, so the integer W + X is forced:
  X = ceil(D(L3 - 1)) - W (plus lane; twin X = floor(D(L3-1)) - W).
  Classical in substance (the forced cycle exponent), recorded here
  in ledger form; it FIRES on both twin witnesses below.
- (d) Depth-1 duty: X <= W/6 forces n_1 > W/186 > 0
  [cert 3^53 > 2^84].
- (e) Twin lane flips: W + X < D(L3 - 1), realized sharply by the
  twin 5-cycle (W, D, X) = (1, 2, 0): 1 < 1.1699 (the 9-8 Catalan
  certificate 2^3 < 3^2), and by the twin 17-cycle
  (W, D, X) = (2, 7, 2): 4 < 4.0947, margin 0.0947 bits (the
  Pythagorean-comma certificate 2^11 < 3^7, exact closure
  2^11 = 3^7 - 139). The 17-cycle crosses a break (B = 1): the
  pinch is genuinely break-stable.

*Proof.* On a cycle m_W = m_0, so (iii) of Lemma A-dagger reads
2^A = 3^D P, i.e. A - D L3 = log2 P; substitute the index identity
(ii) with d_W = d_0: A = D + W + X. The bounds on log2 P are the
factor window (each f_i in (1, 1 + 1/x_i); on a cycle the arrival
anchors run over all of x_1..x_W = x_0's cycle). For the ledger:
W = n_1 + #(deeper hops) and D >= n_1 + 2(W - n_1), so
W <= (D + n_1)/2; then W + X > D(L3 - 1) gives
n_1 + 2X > 2D(L3 - 1) - D = (2 L3 - 3) D. The certificate
3^50 > 2^79 certifies 2 L3 - 3 > 4/25 = 0.16 (2 L3 - 3 = 0.16992...).
(a): X = 0 and n_1 counts; D/W < 1/(L3 - 1) since W > D(L3 - 1);
1/(L3 - 1) = 1.70951... < 12/7 = 1.71428..., certified by 3^12 > 2^19
(which gives L3 > 19/12, so 1/(L3 - 1) < 12/7). (b): n_1 = 0 in the
ledger, then halve. (c): width and integrality as displayed;
irrational endpoints since L3 is irrational. (d): if X <= W/6 then
the ledger with D >= 2W - n_1 gives
n_1 (2 L3 - 2) > W (4 L3 - 6 - 1/3), i.e.
n_1 > W (12 L3 - 19)/(6 L3 - 6) = W/179.5... > W/186; the deciding
ratio (12 L3 - 19)/(6 L3 - 6) > 1/186 is bracket-certified in the
evidence (hand certificates 3^53 > 2^84 and 3^41 < 2^65 alone reach
the slightly weaker W/187). (e): mirror of the pinch with
P < 1. QED

## 4. THEOREM K-dagger — the spike-or-break law

**Theorem K-dagger.** Every plus mantissa return (m_W = m_0)
satisfies the unconditional ledger

    (d_W - d_0) + W + X > D(L3 - 1),

and with all hop depths >= 2 (endpoint depth d_W free):

    (d_W - d_0) + X > D(L3 - 3/2) > (2/25) D.

Nonvacuous, and sharp in kind: break-funded all-deep returns exist.
The complete list of all-deep first returns with x_0 < 2*10^6 is
x_0 = 3, 23, 39, 5631, and every one pays with a NEGATIVE spike
d_W - d_0, the deficit X covering the whole demand (x_0 = 39:
depths (3, 2), spike -1, X = 2; x_0 = 5631: W = 8, spike -5,
X = 14).

*Proof.* On a mantissa return, (iii) reads 2^A = 3^D P again, but
now the index identity keeps its endpoint term:
A = D - d_0 + d_W + W + X, so
(d_W - d_0) + W + X = D(L3 - 1) + log2 P > D(L3 - 1). All-deep:
W <= D/2, subtract. The witness list and payments are
machine-checked (evidence check 5); the all-tight special case
(X = 0, spike pays all) is the predecessor's cascade-death law, and
the cycle special case (spike = 0) is S-dagger (b) — this theorem
is the correct joint promotion, and the naive all-tight form FAILS
verbatim across breaks precisely because spikes go negative. QED

## 5. Fenced thresholds — THEOREM C-dagger / C1-dagger

**Theorem C-dagger (single-bin cap).** For every plus mantissa
return (cycles included) with D <= Q <= 10^100:

    min_{1<=i<=W} x_i < 57 · D · W / ln2

(for cycles: the minimum odd element of the whole cycle).

**Corollary C1-dagger (deep-top general kill).** No plus mantissa
return — in particular no positive T-cycle — has D <= Q once all
anchor depths are >= d with (2^d - 1) · d · ln2 >= 57 Q^2.
Criterion-exact minima:

    d*_gen(10^12) = 80,      d*_gen(10^100) = 662

(ladder through the intermediate fences 80/120/199/331/662; the
all-tight thresholds on the same fences are 51/418, mantissa
currency).

*Proof.* On a return, A - D L3 = log2 P. The Diophantine side:
A/D in lowest terms is p/q with q <= D <= Q, so the L376 fenced
measure gives A - D L3 = D |L3 - A/D| > D/(57 q^2) >=
D/(57 D^2) = 1/(57 D). The Archimedean side: log2 P <=
sum log2(1 + 1/x_{i+1}) <= W/(x_min ln2) by the factor window
(arrival anchors). Combining: x_min < 57 D W/ln2. For C1-dagger:
all depths >= d forces every anchor x = 2^{d_i} m_i - 1 >=
2^d - 1 and W <= D/d, so the cap needs
2^d - 1 <= x_min < 57 D (D/d)/ln2 <= 57 Q^2/(d ln2); once
(2^d - 1) d ln2 >= 57 Q^2 this is a contradiction. The displayed
minima are certified bracket computations (evidence check 6): at
Q = 10^12, d = 80 satisfies the criterion and d = 79 fails; at
Q = 10^100, d = 662 satisfies and 661 fails. QED

The price of crossing breaks is visible in the base: the all-tight
thresholds run in mantissa currency (floor 3^d via m >= 1 on the
tight germ tower), the general thresholds in value currency (floor
2^d - 1 from the anchor form alone) — d* grows by the factor L3
exactly, nothing worse.

Sign discipline: the twin 17-cycle IS an all-deep general cycle
(depths {4, 3}); any plus kill in this stratum must consume the
carry sign, and C1-dagger does (P > 1); the 17-cycle survives via
P < 1.

## 6. The EIM splices E1 / E2 / E3

Common core: at a positive T-cycle, 0 < A - D L3 = log2 P and

    log2 P < sum_{i<W} 1/(x_{i+1} ln2) <= W/((2^delta - 1) ln2)
           <= D/(delta (2^delta - 1) ln2),

where delta = min_i d_i, using x >= 2^delta - 1 and W <= D/delta.
On the Diophantine side, with the L328 unfenced measure (A/D = p/q
in lowest terms, q <= D): A - D L3 = D |L3 - A/D| >
D/(360 q^{143/10}) >= 1/(360 D^{133/10}) for every D >= 1, no
fence.

**Theorem E2 (fenced, depth-floor only).** No positive T-cycle with
D <= Q and all anchor depths >= delta*(Q), where delta*(Q) is
minimal with delta (2^delta - 1) ln2 >= 57 Q^2:
delta*(10^12) = 80, delta*(10^100) = 662. (The same criterion and
minima as C1-dagger, re-derived with no height import: the depth
hypothesis itself supplies the anchor floor.)

**Theorem E1 (the unfenced logarithmic-depth kill).** No positive
T-cycle exists whose anchor depths all satisfy

    d_i >= (143/10) log2 D + 9        (every D — no fence).

*Proof.* Suppose delta >= (143/10) log2 D + 9. Then
2^delta >= 2^9 D^{143/10}, so 2^delta - 1 >= 511 D^{143/10}
(E1a: 512 t - 1 >= 511 t for t >= 1), and with delta >= 9:

    delta (2^delta - 1) ln2 >= 9 · 511 · ln2 · D^{143/10}
                             > 360 D^{143/10}      (E1b: 3187 > 360),

hence log2 P <= D/(delta (2^delta - 1) ln2) <
D/(360 D^{143/10}) = 1/(360 D^{133/10}), contradicting the L328
floor log2 P = A - D L3 > 1/(360 D^{133/10}) from the common core.
QED

**Theorem E3 (unfenced tight-stratum kill).** No tight mantissa
return (all v_i = 1, m_W = m_0, all hop depths >= d_min) exists with
d_min >= (143/10) log_3 D + 6 (= 9.02... log2 D + 6, every D).
*Proof sketch.* On the tight stratum the factor window sharpens to
mantissa currency: log2 P <= D/(d_min 3^{d_min} ln2); the
hypothesis gives 3^{d_min} >= 729 D^{143/10} and d_min >= 6, and
6 · 729 · ln2 = 3031... > 360. QED

**Reading (band confinement).** The deep top of plus cycle space is
dead past a LOGARITHMIC depth with no fence: the surviving stratum
for the break-ledger residual is exactly the band
2 <= delta < (143/10) log2 D + 9, and inside any fence the constant
thresholds of E2/C1-dagger are far better (80/662 vs the log term
at ~4759 for D = 10^100). E1's constant 9 carries ~8.8x slack
(3187/360); any mu-improvement to the L328 measure drops the slope
14.3 proportionally.

## 7. LEMMA L-dagger — realization with prescribed deficits

For every (depth, deficit) word ((d_0, v_0), ..., (d_{W-1}, v_{W-1});
d_W) with all d_i, v_i >= 1, the backward recursion

    m_i = (2^{d_{i+1} + v_i} m_{i+1} - (2^{v_i} - 1)) / 3^{d_i}

is integral on exactly one odd congruence class of m_W mod 2·3^D,
and every member realizes the word with EXACT valuations.

*Proof.* Backward from m_W: each division by 3^{d_i} is one
congruence condition mod 3^{d_i} on m_{i+1}'s class; by CRT the W
conditions compose to one class mod 3^D, and oddness of every m_i
is one further condition mod 2 (the recursion preserves parity
options independently of the 3-adic conditions), giving one odd
class mod 2·3^D. Stepwise integrality follows from the single
congruence by the tail-congruence argument: the composed carry
satisfies C ≡ 2^{A_i} C^{(i)} (mod 3^{D - D_i}) at every cut, so
integrality at the top propagates down. Exactness of the valuations
is automatic from 3^{d_i} m_i - 1 = 2^{v_i} (2^{d_{i+1}} m_{i+1} - 1)
with odd second factor. Twin: carry sign flipped; break words
realize off-pole automatically. QED

**Attribution.** On the plus lane, L-dagger is the classical
parity-vector realization theorem read in anchor coordinates. The word
((d_i, v_i); d_W) is the shortcut-map parity vector
1^{d_0} 0^{v_0} ... 1^{d_{W-1}} 0^{v_{W-1}} of x_0 = 2^{d_0} m_0 - 1,
of length N = D + v_0 + ... + v_{W-1} with D ones.
[[../library/everett_1977_iteration/_index|Everett (1977) Theorem 1
realizes each such vector exactly on the starts a + 2^N Q, Q >= 0,
whose N-th iterates are b + 3^D Q with 0 <= b < 3^D]]; fixing the
endpoint depth d_W fixes Q mod 2^{d_W+1} and turns this into the one
odd class of m_W mod 2·3^D, each positive member realized since
b < 3^D.
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976)
Theorem 1.2 with Corollary 1.3 gives the residue coding mod 2^N]]. Both
sources are recorded at read status claims checked. The proof above is
self-contained and consumes neither source; they are cited for
attribution only.
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93's
Lemma V (V1) is the corpus's forward form: one odd class mod 2^{e+1}
per valuation word]], cited for comparison and not as a premise.

**Consequence (deficit supply is combinatorially free).** Deep-top
words with ANY prescribed deficit X are inhabited — the evidence
realizes an all-depth-2 word with X = 18 on D = 20, against demand
only (L3 - 3/2)·20 = 1.7 — so S-dagger/K-dagger cannot be
strengthened by realizability arguments alone; the residual is
genuinely Diophantine, not combinatorial.

## 8. LEMMA R-dagger — the steering read across breaks

Along any plus chain: log2(m_i/m_0) = D_i L3 - A_i + log2 P_i with

    0 < log2 P_i < (1/ln2) [ sum_{k<i, tight} 3^{-d_k}/m_k  +
                             sum_{k<i, break} 1/x_{k+1} ],

so the arrival positions frac(log2 m_i) remain the rigid rotation
read position_0 + D_i·L3 (mod 1) with strictly one-sided error; the
deficit enters only through the integer A_i, invisible mod 1 (the
read is deficit-blind); the lane's +-1 stays visible as the SIDE of
the rotation orbit on general chains (twin: one-sided negative).
Error budget: exponentially small in depth on tight stretches
(3^{-d} mantissa currency), < 1 bit per crash at breaks
(arrival-value priced).

*Proof.* Take log2 of A-dagger (iii) at cut i. The budget: on tight
hops f_k - 1 = 1/(3^{d_k} m_k) exactly (the window's left endpoint
with 2^{v}-1 = 1); at breaks f_k - 1 < 1/x_{k+1} by the window; sum
using ln(1 + t) < t and divide by ln2. One-sidedness is P_i > 1.
QED

## 9. Scope and honesty

- Classical ingredients, declared: A > D·L3 on cycles is the
  classical positive-cycle constraint 2^E > 3^O in hop currency;
  the single-bin cap on cycles is the Eliahou-genre minimum-element
  bound; deficit pinning is the forced cycle exponent; the
  realization constructor with prescribed deficits (L-dagger) is the
  Terras–Everett parity-vector realization in anchor coordinates
  (section 7); the telescope-plus-irrationality-measure mechanism
  of E1/E2/E3 is the classical cycle-exclusion genre (Steiner;
  Simons–de Weger; Eliahou's bounds use the explicit continued
  fraction of log2 3 over a finite range instead of an
  irrationality measure), which stratifies by W — the depth-floor
  (delta-)stratification in tower coordinates is the new-to-corpus
  content. New here besides it: the unified carry, the ledger split
  (duty vs deficit, with certificates), the two-bin split, and the
  break-stable steering read.
- E1/E3 are conditional on L328 at its recorded provenance grade
  (inherited verbatim); E2 and C1-dagger are conditional on L376's
  fenced measure. THEOREM U, A-dagger, S-dagger, K-dagger, L-dagger,
  R-dagger consume nothing beyond elementary arithmetic.
- Every kill on this page is a cycle or mantissa-return statement.
  Nothing here claims divergent-orbit consequences, and nothing
  claims the all-deep cycle stratum (delta >= 2) is dead: the
  unconditional full-stratum death is deep-top all-tight cycles only
  (S-dagger (a); all-tight cycles with a depth-1 hop, the trivial
  cycle among them, are not excluded); the residual band of E1 is
  where the break ledger lives.
