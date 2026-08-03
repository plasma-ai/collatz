# LEADS — survey 20.1 (harness run 19 iter 5): the finitisation-gap prior-art survey + the rare-dips financing attack

Woven 2026-07-30 from run wf_aa375faf-750 (4/4 delivered, 0 errors, 40.1
min, 843K subagent tokens, ~$62 fan-out burn). PIN-DEVIATION on every row:
opus pinned, claude-fable-5 served (all 4 recorded rows); effort pin held
per meta (opus requested); standing ACCEPT carries (msg 2013429A). Reports
byte-untouched under `tmp/survey/20_1/`. Tier-0 language throughout; no
grades here — verdicts belong to REVIEW. Entries ordered by how much a
cheap computational probe would sharpen them (a probe ordering for
04-EXPERIMENT, never a verdict).

## Leads (probe-order)

### 1. w* — the burst–cooldown word witness: word-level RDX is FALSE [03; report §4]

Explicit parity word (bursts d_{i+1} = ceil(d_i·log2 3) at gap 1, one-block
cooldown [1 0^29], growing burst schedule L_j = j+3): DIV\* holds, EVERY
anchor is pd, pd-anchor dips Q ∈ {1,2} infinitely often (so ¬H1), and
Q > V episodes of UNBOUNDED pd-length for every V ≥ 2 — while every
positional corpus law (L577(A)–(F), R-A, record ledger, L599 bookkeeping,
L600 LEMMA A bank direction) holds verbatim. Machine face EXECUTED
(`20_1/rdx_word_witness.py`, exit clean): 3 cycles, 1782 letters, 21
anchors, W1–W7 all green including the 1782-bit cylinder lift whose TRUE
orbit (terminates in 14,374 steps) keeps all 20 designed anchors globally
pd, all 5 dips, all 15 episode anchors. Consequence (agent's words): the
finitisation step's positional face is DEAD — no argument consuming only
pd-anchor structure (Q-recursion, financing laws, R-A, any positional
functional) can close it; the only lawful residual input is integrality of
ν(w) (the tape). Upgrades the SUST seam ruling (pd-anchor structure
necessary but NOT sufficient) and proposes kill test 7: any candidate
finitisation fragment must fail on w* or name its non-positional input.
Support: candidate proofs §4.2 (uniform anchor arithmetic, exact-integer
certificates), executed script. Probe: mutations (cooldown gap 29→27 must
un-pd the cooldown anchor; R-A coeff 5→4 must fail; delete-cooldown must
kill the dips), 5–6-cycle extension, ν-digit census to N ≈ 20,000
(§10). Agent strength language: central artifact; candidate proof +
machine face.

### 2. The splitting (S) ⟺ (S_tail) ∧ RDX; the finitisation step IS RDX [03; §3]

RDX: on every divergent ¬H1 orbit, some V ≥ V₁ has eventually bounded
maximal Q > V pd-episode runs. Candidate proof of the splitting via the
SUST sandwich; consequences: (i) RDX is ¬H1-class content — L528-side,
filing discipline binds (never L527 progress); (ii) the g1 tower's demand
machinery is unavailable on RDX's class by hypothesis (dips reset the
demand side i.o.); (iii) (S)'s excess over L527 is exactly RDX, a second
integrality-hard kill with LESS leverage than L527's own horn. Helm-facing
verdict (agent's words): de-prioritize (S) as a route to L527; treat the
SUST instrument as strength calibration; kill effort stays on TIF\* proper.
Probe: adversarial walk of the splitting (a page of elementary steps) —
REVIEW/parent material, not compute.

### 3. The obstruction record + RDX-TIF quarry (second Bernstein–Lagarias slice) [03; §7–8]

Door-grammar obstruction: the posed mechanism class (positional derivation
of RDX, with or without bit-count-as-cardinality) DEAD on the w* wall
composed with L600 COROLLARY; new bar shape: a finitisation proof must
consume ν(w)-integrality on the DIV\* ∧ ¬H1(episode-unbounded) word class.
Reopening: a non-integrality theorem for ν on a class containing w*-type
words, or a non-positional reader — the one named crack is L331 COROLLARY
TG rational-shift germs (fences verbatim: open/untiered, q=3, N≤45, (19,30)
ladder only, divergent-transfer unpriced). Quarry: RDX-TIF ⟺ RDX; with
L601's ν = Φ contact this is a SECOND slice of the Bernstein–Lagarias open
half, disjoint from TIF\*'s slice (lives on ¬H1 words); floor instance: the
first mandatory consequence of any finitisation proof is ν(w*) ∉ Z_{>0} —
one explicit 2-adic non-integrality instance; Mahler-method contact named
as speculative. Ghost discharged: e.p. words force cycles; enemy words are
provably non-e.p.; discriminating input = integrality.

### 4. The sustainable-class residue floor G_V(L), base case solved by Rozier Lemma 6.1 [01; §3–4, RQ-3, STRONGEST]

NEW synthesis (not printed anywhere, agent's sweep): ∃G_V ↑ ∞ with min odd
seed realizing a V-sustainable pd-interval of clock length L ≥ G_V(L) —
any growing G_V finitises: SUST_T(B,V) ≤ G_V^{-1}(2^B) gives (S) with
explicit F(B). First printed-shape candidate strictly WEAKER than L529 yet
sufficient for the sandwich rung. Solved base case fetched: Rozier 2017
Lemma 6.1 (arXiv 1510.01610) — min I_0(j, j−1) ≥ 2^{j/(1+log2 3)} − 2 ≈
2^{0.3869j}, closed-form via inverse powers of 2 mod 3^k (pure carry
arithmetic — the corpus sign-site in different clothes); the ONLY printed
proved seed floor strictly inside the supercritical regime. Obligations
named (i)–(v) incl. the factor-vs-prefix gap (LBH charges window START;
deep windows of a small seed are factors; surviving transport is
prefix-through-window). Probe (same-day falsification, agent's design):
exact enumeration of min I_0(j, j−t) for t = 2..6, j ≤ 60 (t even
positions parametrize; one CRT/inverse computation per pattern); kill
criterion pre-registered: sub-exponential collapse at any fixed t kills
the lead and names its witness pattern; persistence with stable c_t files
the t=2 case as a candidate-proof target.

### 5. The compactified sag conjecture/probe θ_r = Q_r/(3·log2(x_e+1)+3) [02; §7, §9 gap 4, STRONGEST]

The CF-skeleton transport verdict: the most transportable printed
per-orbit theorem is the dimension-one singularity exclusion
(Khintchine/BGMRV); its mechanism = record duality + bounded deferral +
COMPACT gauge ceiling. Corpus holds inputs 1–2 (R-A record ledger;
carry_chain_bound log-bounded deferral); input 3 is MISSING and provably
not free (L578(f); the door's open height column). Two-clause conjecture
(tier 0): (i) between consecutive carry-chain resets the gauge θ sags
below 1 − ε at least once; (ii) sustaining θ → 1 forces divergent
per-anchor payment in height/bank currency. Probe (one session, existing
drivers): compute θ along the exit census, near-critical staircase, L597
flat family, post-tape Mersenne windows; measure (sag depth per reset
cycle, per-anchor payment) on maximal Q > V stretches. Pre-registered
kill: a family sustaining θ ≥ 1 − ε over unboundedly many reset cycles
with bounded payment kills clause (ii) — the staircase is the mandatory
first harness (θ ~ 1 by construction; clause (ii) is where it must pay).
H2 flags carried. NOTE vs lead 1: w* likely bears on this — REVIEW must
grade the pair jointly (the sag conjecture is positional-flavored; kill
test 7 applies: does θ consume anything beyond pd-anchor structure?).

### 6. THEOREM C + COROLLARY D: paradox-route steps 2–3 closed elementarily, import-free [04; §6, STRONGEST]

THEOREM C (candidate proof): every paradoxical window with harmonic mean
h ≤ M and pairwise-distinct values lies in the explicit box
q ≤ M(1 + ln 2M), j ≤ 2q, n ≤ 2^j·M — new ingredient: the distinctness
majorization q/h ≤ Σ_{t≤q} 1/(2t−1); the rest is R-T's own Cor 4.3 line +
backward doubling; cycles face named, not smuggled. COROLLARY D: on every
divergent orbit the paradoxical windows' harmonic banks tend to infinity
at rate h ≥ j/(2 + ln j) — the route's composed step-3 sentence VERBATIM,
Conjecture-6.2-free (their §6 needs 6.2; their §5 needs excursion tables,
covers only M < 113,383). Novelty checked statement-vs-statement against
the fetched v5 primary (neither the majorization nor the rate display
appears). Weakness said loudly: harmonic (value) currency only — mantissa-
blind; the 2^N−1 skeleton sails through; L427(b) service reduces to
hop-ceiling link 7 (churn conversion); recommendation: route re-pointed or
parked. Probe: E1–E8 battery (§10; E1–E4, E6–E7 already green in the
survey's own `crop_analysis.py` run; E5 dip-crop certificate and E8 ghost
control outstanding; abstract-side mutation for E2 specified — the census
cannot stress the majorization, slack min 1.2178).

### 7. The cropping gate lemma: dead-as-posed, with the force-region identity [04; §2–5]

Gate (carry small internal bank to an endpoint-bounded subwindow retaining
the paradox inequality) is dead STRUCTURALLY: (i) the h-certificate is
value-sourced, so any subwindow containing it has x_min ≤ h; (ii) every
altitude-priced ceiling is force-empty at x_min ≤ h (endpoint-bank ceiling
needs x_min > (h+1)^{2.81e12·ln(2e)}-scale; reachable diagonal face needs
x_min > 520 vs census max dip 103); (iii) depth-blindness: the paradox
constrains only values and parity totals; the only crossing m ≤ (x+1)/2
transfers value smallness, which empties the ceilings. Census-universal
kill: argmin crop leaves BOTH halves non-paradoxical 593/593 (left fails
growth, right fails coefficient); both killing artifacts hand-traced
((661,27,17), (4325,65,41) — both dips land on the Mersenne anchor 31);
fallbacks (b)–(d) all dead. LEMMA B (the transfer that DOES exist): every
paradoxical window has a one-hop subwindow at the dip with both endpoint
banks ≤ (h+1)^{log2 3}/2 (per-hop law 2m' ≤ 3^d m) — composes with
nothing (its x_min is the dip). Completion-pair mismatch named exactly
(R-side instrument, Z_2-side target; +1 at paradox direction and Mersenne
carry). Empirical notes for reopening: 2nd-smallest bank ≤ h+1 on 593/593
(no mechanism, realizability open); repeated banks 210/593; argmin-value ≠
argmin-bank 205/593.

### 8. Two-model sandwich: the finitisation IS the carry seam (machine-checked both walls) [02; §5]

Model 1: the L577(C) Q-recursion with FREE legal inputs (d,g) realizes the
dual witness exactly (4,201 indices, 0 mismatches; reset-coeff mutation
fires) — seam-ruling REFINEMENT: the lawful source boundary is the
financing coupling (THEOREM U/L578/L599), not the recursion; an argument
consuming the recursion with free (d,g) is sequence-level with extra
steps. Model 2: the carry-free model 3^k·u on Z_2-units is odometer-rigid
— deep-hit sets are exact APs of difference 2^{d−2}; max consecutive run
above V was ≤ 1 in every trial; SUST-analogue ≤ 2 outright (H2 flag:
model statements). The genuine orbit sits exactly between; the carry
recursion is the one separating term. Scratch script inlined in the
report (tier 0, zero evidentiary weight, rerun to verify). NOTE vs lead 1:
w* strictly dominates Model 1 (it also carries clock/R-A/financing
bookkeeping and integer prefix lifts) — REVIEW should grade Model 1 as
independent convergent evidence, not a second witness.

### 9. Non-minimality wall brick: 1^∞ is the ghost and lives in every enemy orbit closure [02; §4]

One-line theorem shape: H1 forces unbounded 1-runs (depths → ∞, L578(e)),
so the enemy word's shift-orbit closure contains 1^∞, whose 2-adic seed is
ν(1^∞) = −1 — the ghost/fixed point; a minimal subshift containing a
fixed point is that point, so the enemy closure is NEVER minimal. Kills
every uniform-recurrence-from-minimality import (Birkhoff, Auslander–
Ellis) structurally; second brick for the dormant pole-proximality entry's
wall (cited, not re-opened). The L34 ghost in symbolic dress with a
topological address.

### 10. EAH shelf verdict: no per-orbit variant exists; a.e. is un-upgradeable in print [02; §1–3]

Catalogue with hypotheses/quantifiers/effectivity: Kelmer, Kelmer–Yu, KKR
(the exact translate-independence criterion eq. 1.7 + empty-window
statistic), Kirsebom–Kunde–Persson (the load-bearing row: exponential-rate
EAH sets are measure-null yet dimension-positive — Bugeaud–Liao
((1−ν)/(1+ν))², so uncountably many words DO sustain forever: the
foreign-literature confirmation that integrality is the only door),
Kelmer–Oh, HKKP, Zhang, KLP, He–Li–Velani survey (field map: a.e.
throughout), BGMRV (dim-1 improvables = BA ∪ singular — printed proof
that a.e. dichotomies never upgrade by softness), Cheung 4/3. DML/SML
lane: per-orbit but category-blocked (T is 2-to-1 non-etale); char-p
return sets realize the dual witness's geometric-progression pattern
(Bell–Ghioca–Tucker) — the enemy pattern is PRINTED dynamics one category
over. Delta*/IP* mint rediscovers the rank-1 door's pair currency from the
foreign side (convergent evidence, not a new lane; bridge not cheaper than
the priced pair route). Anti-re-buy rows explicit.

### 11. Collatz horizon shelf verdict: the unpopulated middle; LBH the near-miss [01; §2–3]

No printed Collatz-native shape crosses the gap. Strength chain: proved
stratum (Terras κ≤2593 / Garner κ<105,000 / R-T Thm 5.3 constants,
verification-financed; Rozier floors stopping AT criticality; Heppner/
Allouche/Korec/Tao density with exceptional sets at every scale; cycle
lane G0) — unpopulated middle where (S)/(S_tail) live — conjectural
stratum (R-T 6.1/6.2, LBH), every item implying FULL Collatz. Three death
modes: wrong window class (subcritical vs SUST's supercritical), wrong
quantifier (density can't see one orbit's tail — Tao Remark 1.4 is the
printed concession; v6/v7 revised 2026-07 with no visible erratum,
literature-file flag), wrong charge site (floors charge window-START
value, free under divergence). LBH (Hyp 2.3) = the unique printed
statement whose proof flows down the whole sandwich AND passes the carry
pre-kill; its proved faces (Thm 2.6 r ≤ r_H, Lemma 2.4, Lemma 6.1) stop
exactly at criticality. S12: the printed depth-demand shelf contains
exactly the local 2-adic cap — the SUST horizon object has NO printed
antecedent (novelty fact for any future mint).

### 12. R-T Conjecture 6.2 status + Niu discrepancy SETTLED [01; §1]

6.2 verbatim (delay d_T(n) ≤ α·log n, all n ≥ 2 — a DELAY bound, not
stopping time): OPEN as of 2026-07-30; no proof/refutation/progress; only
two citing works (2607.24844 Christoffel-words; one amateur ms). Logical
price: 6.2 implies full Collatz. Niu 2605.13886: WITHDRAWN 2026-05-20
(v2 comment: redundancy vs R-T v4; never claimed a global bound). The
11.1-vs-19.3 discrepancy explained: arXiv keeps v1 PDF downloadable after
withdrawal; the LISTING is authoritative. Consumption guard: cite v1 only
with the withdrawal notation + this dated check. Sweep: no live 2025–26
global delay-bound preprint (2112.12962 v16 is mod-4-classes only;
2603.04479 statistical; 2605.15094 generalized-map). Ecosystem note:
ccchallenge.org (Collatz literature formalization effort, 2026) —
potential external checkpoint for the Lean layer, listing-only.

### 13. Fernández–Ibáñez 2026: Christoffel words as extremal structures [01; S11]

arXiv 2607.24844 (2026-07-24, cites R-T): Christoffel words are unique
maximizers of C_min(d) up to rotation on D_{N,r}; explicit orbit-minimum
bounds by word data; cycle restrictions. Closest 2026 print to the
near-critical-staircase geometry (staircase is Christoffel-adjacent);
value-floor/cycle-lane species (same charge-site verdict as Rozier Thm
2.6); bridge if ever imported for R-A geometry: transcription + the
cyclic-vs-linear mismatch (their extremality is cyclic; SUST stretches
are linear factors). Literature-standing line for staircase/cheap-window
pages.

### 14. Dip bookkeeping D1–D4: the exact profile geometry (fragments true, not finitisers) [03; §2, §6]

D1 (dip handoff in: entry gap ≥ d₀ + (3d₁ − V)/2); D2 (dip ceiling:
Q_i ≤ V + 2(e_i − e₀) — clearance rebuilds ≤ 2 per clock after a dip; the
cap's currency is CLOCK, nothing else); D3 (R-A inside the episode, H2);
D4 (dip handoff out: dips approached fast, left slowly). Kill tests run:
FRAG-1/FRAG-2 survive all six + the new w* test as TRUE statements and
fail as finitisers (they convert dips into ramp constraints priced in
clock — and clock is free). The refill inversion (finding): the burst-top
dip is the REFILL site — bank rises ≈ L3·D_top bits at each crash while
episodes burn ≤ ~2 bits/hop; any financing story must charge the dips and
the dips are where the orbit gets paid. Sign-sites tabled (§11).

### 15. Quarry filings Q-EAH / Q-SYN / Q-SING / Q-DML / Q-PAIR [02; §8]

Contract-form entries with directions and bridge prices: Q-EAH (enemy as
EAH point — free bookkeeping, makes the dimension wall citable); Q-SYN
((S) ⟺ uniform syndeticity of lows — free; value is the closure of the
topological shelf); Q-SING ((S_tail) = non-singularity per seed — the
recommended frame; bridge = the sag conjecture); Q-DML (return-set
regularity — strictly stronger, category-blocked, dead as lane, marker of
over-strength); Q-PAIR (Delta*-germ = the door's pair currency
rediscovered — convergent evidence, no new lane).

## Backlog rows carried

None — the 19.5 backlog was fully graded and archived; this launch's set
is complete per the manifest below.

## Angle manifest (this step's entire accounting)

| angle | status | notes |
| ----- | ------ | ----- |
| 01_collatz_horizon_shapes | completed | report 54.8KB; PIN-DEVIATION (fable-5 served); primaries fetched incl. R-T v5 whole, Rozier 1510.01610 pp.1–15, Tao abs+v7, Lagarias bibliography machine-extracted |
| 02_eventually_always_hitting | completed | report 58.2KB; PIN-DEVIATION; KKR HTML + KKP PDF + HLV survey fetched; two scratch machine checks run (script inlined, tier 0) |
| 03_rare_dips_financing_exclusion | completed | report 34.5KB; PIN-DEVIATION; `rdx_word_witness.py` executed beside the report (exit clean, W1–W7 green) |
| 04_paradox_cropping_transfer | completed | report 30.3KB; PIN-DEVIATION; `crop_analysis.py` beside the report; E1–E4, E6–E7 green in-survey; 19.5 falsification record independently reproduced |
| self_measured_box referee | CUT-AT-PLAN | width, not merit — $170 iteration arm under the 19.2 rate guard prices width 4; licensed 20.2 candidate |
| stratification derivation pass | CUT-AT-PLAN | same width cut; licensed 20.2 candidate |
| interval-Lehmer certified-CF route | CUT-AT-PLAN | same width cut; licensed 20.2 candidate |
