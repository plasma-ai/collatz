---
name: theory/g1_tower/L381_u2_collar
desc: |
  L381 (THEOREM PW-2 + COROLLARY K5 + LEMMA LOCK): the u != 1 collar.
  PW-2: for every real beta, O ||O L3 - beta|| > 1/114 for every
  O in [1, q_217) outside at most 217 integers (one per CF level;
  beta = 0 empty). K5 kills anchor pairs of ANY mantissa ratio, any
  height, off the ratio's exceptional fiber, at floor 114 O E/ln2;
  R: at most 217 above-floor scales per ratio below q_217. LOCK:
  zero carry freedom at arrivals with 2 E m_B <= X_f. Mints the
  fiber-threading residual. Proved; map: T (plus).
tags: []
sources: []
id: L381
statement: |
  Plus lane on the shortcut map T (T(x) = (3x+1)/2 at odd x, x/2 at
  even x); anchor coordinates y = x + 1 = 2^d m with d = v_2(x+1) >= 1
  and m odd; window A -> B between anchors: N steps, O odd, E = N - O
  even, nu = N + d_B - d_A, mantissa ratio u = m_B/m_A = b/a in lowest
  terms (a, b odd), beta_u = log2 u; L3 = log2 3 with continued
  fraction convergents p_k/q_k, theta_k = ||q_k L3||, fence level
  K = 217 (q_217 ~ 1.31e106 > 10^100). LEMMA SEP: for irrational
  alpha, every real beta and every level k, at most one integer O in
  [0, q_{k+1}) has ||O alpha - beta|| < theta_k/2. THEOREM PW-2: for
  every real beta there is a set EXC(beta) of integers, at most one
  per window [0, q_{k+1}) — hence at most 217 members below q_217 —
  such that every integer O in [1, q_217) outside EXC(beta) satisfies
  O ||O L3 - beta|| >= c* = 1/112.789 > 1/114, with
  c* = min over k <= 216 of q_k theta_k / 2, attained at k = 13; at
  beta = 0 the exceptional set is empty on O >= 1 (L376's fenced
  measure is the empty-exception instance, at its dedicated constant
  57). COROLLARY K5 (off-fiber kill; the standing hypotheses are part
  of the statement): an anchor pair with E >= 1, ANY mantissa ratio u
  (any height, 3-smooth or not), O < q_217, O outside EXC(beta_u),
  and all even-step values >= Y is impossible once Y >= 114 O E/ln2.
  COROLLARY R (per-ratio scale rigidity): every pair above that floor
  is its own CF level's unique exception, so a fixed ratio u admits
  at most 217 above-floor scales O below q_217; u = 1 admits none,
  and the one inhabited resonance of the 3-power ratios is the E = 0
  in-cascade family (u = 3^O, nu = 0), which is not a return. LEMMA
  LOCK (regime-conditional 2-adic lock): for E >= 1 the pair ledger
  reads 2^nu m_B = 3^O m_A + c' with nu >= 1 and c' odd, so
  c' == -3^O m_A (mod 2^nu); in the regime 2 E m_B <= X_f (all
  even-step values >= X_f, E <= X_f) c' is the unique positive
  integer below 2^nu in that class, hence m_B is a function of
  (nu, O, m_A): arrivals with m_B <= X_f/(2E) have zero carry
  freedom. FC3 (executed finite computation): Baker-Davenport
  certified per-(ratio, decade) floors ||O L3 - beta_u|| >=
  1/(kappa_eff O) through O <= 10^104 for all 226 non-3-smooth odd
  coprime ratios of height <= 33, exact integer arithmetic. Cofactor
  collapse: the window form depends only on the cell (nu, O, a, b)
  (the common factor s = m_A/a cancels), and exact cross-class
  window-form coincidences occur exactly on the 3^Z lattice
  (u_1/u_2 = 3^t with nu_1 = nu_2 and O_1 - O_2 = t). [map: T (plus)]
status: proved
tier: 0
depends_on: [L328, L376]
created: 2026-07-23T23:00:57Z
updated: 2026-10-07T21:08:29Z
---

# theory/g1_tower/L381_u2_collar

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L381_u2_collar/_proof|_proof]]: Proof of L381: the window dictionary and exact carry ledger, LEMMA
SEP and THEOREM PW-2 with the certified constant c*, COROLLARY K5
and COROLLARY R, LEMMA LOCK's determinism regime, the
Baker-Davenport amplifier behind FC3, the auxiliary planks
(3-power transport, integrality clause, drift quantum, THEOREM B,
phase separation, pigeonhole collapse, the carry rigidity lemmas),
and the cofactor collapse with the 3^Z relation lattice.

[[theory/g1_tower/L381_u2_collar/collar_map|collar_map]]: The assembled u != 1 collar: the kill list K1-K5 and the finite
computations FC1-FC5, the certified quality tables (exact-scan
kappa_u and the BD staircase), the dual-completion pinch, the
transcendence-free boundary map in all three directions, the
collapse accounting against the three-log comparator, and the
record honesty (verification history, the not-honored source
record, engineering debts).

[[theory/g1_tower/L381_u2_collar/evidence/_index|evidence/]]: Evidence for L381: the certified CF ladder and the PW-2 constant
c*, exhaustive SEP/PW-2 low-level validation with exact borderline
decisions, the exception census, the ledger dictionary and
K5/R/Q/LOCK legs on harvested T-orbit windows with negative
controls, the BD amplifier battery through 10^105, the equal-delta
lattice, and the K5 benchmark bracket. 20 checks; ~13 s default,
~6 s --quick, ~46 s --full.

***

## Significance

L381 is the u != 1 face of the return problem — the collar around
every window whose mantissa moves. [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]
prices the u = 1 face with the homogeneous fenced measure; the moment
the mantissa ratio u = m_B/m_A differs from 1 the Diophantine form
nu - O L3 + beta_u becomes inhomogeneous, one form per ratio, and the
height spectrum of realizable ratios is unbounded. Before this claim
the only instrument on that face was the three-log (Matveev-class)
table, with kill thresholds around 2^(3.71e12) at ratio height 3 and
degradation linear in the mantissa bits. THEOREM PW-2 replaces it,
below the q_217 fence, with a universal Dirichlet-quality fence: one
constant (114), every real target beta at once, at the price of at
most one exceptional scale per CF level per target. The kill
threshold at the O = E = 10^6 benchmark drops to 47.2 bits — a
collapse factor of about 8e10 in the threshold exponent, uniform in
height off the fiber.

The three headline objects divide the labor. PW-2 is the
approximation law; COROLLARY K5 is its orbit-side kill (any ratio,
any height, off-fiber, at floor 114 O E/ln2); COROLLARY R turns the
same chain around into rigidity — a fixed ratio can be realized by
above-floor pairs at no more than 217 scales in a range of ~1.31e106,
and every realized above-floor pair sits exactly on its ratio's
exceptional fiber. LEMMA LOCK is the 2-adic completion: in the regime
2 E m_B <= X_f the carry integer is pinned to a single value by its
prescribed 2-adic address and its Archimedean size, so deep arrivals
have zero carry freedom — the window ledger is deterministic there.
The Archimedean and 2-adic halves together pinch the surviving face
from both completions of Q.

What survives is stated precisely as THE FIBER-THREADING RESIDUAL
(see Current standing and
[[research/g1_tower/u2_collar_l381/doors/fiber_threading/_index|doors/fiber_threading]]):
approximation theory bounds the exceptional fiber per ratio but
cannot decide which fiber points an integral orbit realizes, and
realized single hops are automatic fiber points. The residual is a
dynamics question, not an approximation question — the collar prices
configurations; dynamics must supply them.

## How to verify

Read [[theory/g1_tower/L381_u2_collar/_proof|_proof]] for the complete proofs:
the window dictionary and ledger (sec 1), LEMMA SEP and THEOREM PW-2
(secs 2-3), K5 and R (sec 4), LEMMA LOCK (sec 5), the
Baker-Davenport amplifier behind FC3 (sec 6), the auxiliary planks
(3-power transport, the integrality clause, the drift quantum LEMMA
Q, THEOREM B, the phase-separation law, the pigeonhole collapse
THEOREM BM; sec 7), and the cofactor collapse with the 3^Z relation
lattice (sec 8). All of it is elementary: classical continued
fraction facts plus exact integer ledgers; no transcendence input
anywhere below the fence.
[[theory/g1_tower/L381_u2_collar/collar_map|collar_map]] assembles the kill
list K1-K5, the finite computations FC1-FC5, the certified quality
tables, the transcendence-free boundary map, and the collapse
accounting. Run `evidence/main.py` (exact integer/Fraction
arithmetic; `--quick` for the reduced battery) to re-derive the
certified ladder and c*, validate SEP/PW-2 exhaustively on low
levels, re-run the exception census, check K5/R/Q and the ledger
dictionary on real T-orbit windows, exercise LOCK's determinism
regime with teeth, re-certify the BD floors, and re-classify the
equal-delta lattice.

## Current standing

Proved, author-recorded at tier 0, with the proofs complete on
[[theory/g1_tower/L381_u2_collar/_proof|_proof]] and every constant
re-derived by the evidence here. The claim consumes
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] (the certified CF
ladder of L3, the fence data a_j <= 55 through level 217, and the
beta = 0 instance) and cites
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] for the
unfenced comparison beyond q_217 only; outside the statement, the
auxiliary plank LEMMA G+1 reads
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U
at v = 1 (_proof sec 7.5). Nothing else is consumed. On 2026-10-07
the statement's FC3 range was corrected from "through O <= 10^105" to
"through O <= 10^104": the retained BD battery (evidence check 8,
decades j = 1..104 with M = 10^j, each decade's floor covering
O <= M) certifies floors only through O <= 10^104, as _proof sec 6
and its evidence summary record.

THE FIBER-THREADING RESIDUAL — G1's primary open object, minted
here. What the collar does not price: an orbit escaping through
fresh, growing-height ratios each sitting at one of its own
exceptional scales — pairs whose (O, u) lies on EXC(beta_u) (at most
one scale per CF level per ratio), together with the inherited
above-hyperbola escape (O E >= 2^F ln2/57) and the range O >= q_217.
Realized above-floor single hops are automatic fiber points by
COROLLARY R's chain, and the +1's own coprimality (gcd(m, 3^d m + 1)
= 1) pushes every single-hop pair to maximal ratio height — so the
fiber is inhabited by forced algebra, and no approximation statement
alone can close the face. What closes it, if anything, is an
orbit-side cap: a value-reading bound on which ratios an orbit can
realize at given (O, E, floor), needed only against ratios pinned to
their own exceptional scales. The item (t1) — whether deep-top
forces mantissa returns or bounded height along a subsequence — is
explicitly separate: the collar prices pairs given their
(u, O, E, floor); (t1) would supply the hypothesis that priced pairs
occur. They compose; neither subsumes the other.

Verification history, recorded honestly: the earlier record ran
refutation-charged passes over the collar assembly, the
dual-completion pinch (one scope caveat on a single hand-off
sentence, recorded on
[[theory/g1_tower/L381_u2_collar/collar_map|collar_map]]), and the
per-class calculus, plus an additional independent pass at full
re-run depth — all confirmed. Those records bind nothing here: this
page's standing rests on the proofs and the re-run evidence here,
which is author evidence; no report, grade or verification record of
an independent review of this claim is retained in this repository,
so no tier is warranted.
One source machine record was recorded NOT HONORED — zero-byte
output; its unique content is carried only where independently
corroborated, and nothing on this page or its evidence descends
from it.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the u != 1 face of the return-side collapse: the collar
whose K5/R kills corner every fixed ratio, whose LOCK leg feeds the
depth side's freshness, and whose fiber-threading residual is the
reduction target the funnel leaves standing]].

## Roadmap

- [x] Proved, author-recorded at tier 0: PW-2 with the certified
  constant c* = 1/112.789, the K5/R off-fiber kills, LEMMA LOCK's
  determinism regime, and the BD floors through 10^104; evidence green
  (20 checks).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  paths and the examination date, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the earlier passes this card recounts as history left none.
- [x] The three-log comparator is replaced below the fence: the
  benchmark threshold collapses to 47.2 bits, uniform in height off
  the fiber.
- [x] Height-uniform exception-free floors are dead by THEOREM B — walled at
  [[research/g1_tower/u2_collar_l381/doors/height_uniform_fence/_index|height_uniform_fence]].
- [ ] [[research/g1_tower/u2_collar_l381/doors/fiber_threading/_index|fiber_threading]]
  — G1's primary open object, minted here: escape through fresh
  growing-height ratios each pinned to its own exceptional scale.
- [ ] (t1) — whether deep-top forces mantissa returns or bounded
  height along a subsequence — is explicitly separate: it would
  supply the hypothesis that priced pairs occur.

**Next:**

1. Mint the orbit-side cap: a value-reading bound on which ratios an
   orbit can realize at given (O, E, floor), needed only against
   ratios pinned to their own exceptional scales.
2. Supply (t1); it composes with the collar — the collar prices
   pairs given (u, O, E, floor), (t1) makes priced pairs occur.

## Research

Approaches and exploratory work concerning L381 are collected in
[[research/g1_tower/u2_collar_l381/_index|its research collection]].
