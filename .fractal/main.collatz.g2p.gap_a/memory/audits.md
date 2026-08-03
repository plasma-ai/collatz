---
name: audits
desc: REVIEW audit ledger — one entry per iteration; central claim, verdict, fingerprint.
tags: []
sources: []
created: 2026-07-31T14:50:37Z
updated: 2026-07-31T14:50:37Z
---

# audits

## 103.1

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 14:50:37 UTC 2026.

**Central claim audited:** the staged GAP A route filing's pillar — Theorem A
(exact-regime rigidity: `EXACT_N ⟺ v₂(u_N) = 1 + d_{N+1}`; forced successor;
tail-realization equivalence with the E1* effective onset `N > log₃ m₀` and
the pullback-sign discharge) together with the corrected equivalent
formulation (GAP A on the corner ⟺ no corner-confined divergent positive
integer), Theorem B (all-period periodic exact-skeleton kill,
NT-forces-supercritical + negative fixed point), and the corner valuation laws
(ADM/LET/DROP/ODD/RUN/V3) — all at candidate-proof rung, tier 0.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand-walked ADM's four admission
congruences (`3⁻¹ ≡ 3 mod 4`, letter-1 class `x ≡ 1 mod 8`, letter-2 class
`x ≡ 11 mod 16`, next anchors `(3x+1)/4`, `(9x+5)/8`), LET, both DROP
branches (`w′ = 3w/4`; `w′ = 6(3s+2)` with `3s+2 = (3x−1)/16`, closed form
`v₂(x′−1) = v₂(3x−1) − 3`), ODD's `(V−2)/2` exit count with intermediate
admissibility, RUN; (ii) re-derived E1* from the realization identity
(`R_N = (2^{H_N}/3^{D_N})m_N`, per-hop factor `≤ 4/3` at gap one against
`2^{H_N} ≥ 4^N`, onset `N > log₃ m₀`); (iii) re-derived the H2₂-automatic
lemma at both anchor depths against the live pd definition; (iv) re-derived
Theorem B's period-boundary exponent (closing hop `1 + p₀`), the valuation
drain `v₂(y_{kL} − y*) = v₂(y₀ − y*) − kE` against `y* ∈ Z₂` (odd
denominator), and the NT tame-clock argument for subcritical patterns;
(v) confirmed RESOLVE's pin-modulus correction `2^{n+Δ_n+1}` is the exponent
consistent with the verified counting law `2^{K−1}(3/8)^n` (the refuted prose
exponent gives `2^K(3/16)^n`); (vi) fresh re-run of the staged
`corner_law.py` (byte-verified copy, digest `e6ff72dd…`) with
`--census-bits 24`: printed `CORNER LAW PASS: 2048 residues for the mod-16
admission law; 2047+1024 valuation transfers; 682 even-valuation deaths at
the predicted exit time; 8388608 odd x censused, max confinement 15 excluding
x=1; 3/3 mutations red`, exit 0, JSON key-sorted-identical to the staged
artifact; (vii) staged `main.py` byte-identical to ATTACK's audited driver
(digest `3fa0e753…`).

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 103.1; CONVERGE model stamp `claude-opus-5` matches its step pin;
RESOLVE stamp `claude-fable-5` matches its pin). No record failure this
iteration. GAP A remains OPEN — the filing is ground gained, not bar-passing.

Addendum (COMMIT seat, same iteration): **no fingerprint token was recorded**
— the REVIEW session ended while the final test.sh battery ran in the
background, before the token could be computed over the settled surface. The
node was not finishing this iteration (GAP A open), so no finish gate reads
this entry; per the gate law a missing token blocks a finish, never a commit.
Gate state at COMMIT, each re-run individually after REVIEW's fixes: ledger
--check, reflint, display-gate, wiki lint math/wiki/helm (0 issues), both
evidence drivers (printed PASS, exit 0), lint.sh — all green. The next
iteration's REVIEW fingerprints its own settled surface as normal.

## 103.2

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 17:05:50 UTC 2026.

**Central claim audited:** the depth-2 return system pillar — Theorem C
(exact return coordinates `3X_k−1 = 2^{2r_k+4}u_k`, run length exactly `r_k`,
return recurrence `1 + 3^{r_k+2}u_k = 2^{2r_{k+1}+3}u_{k+1}`, affine form
`z_{k+1} = λ(r_k)z_k + 1` with the corrected-scope C3 exit table and the
converse pinned by `u_0 ≡ 2 (mod 3)`) — together with the flagged lead
riding it, Theorem F (the mod-8 return criterion: the exit alternative a
function of `(r mod 2, u mod 8)`, one admitting cell per row,
`u ≡ −3^{−(r+2)} (mod 8)`, mod-24 with F1; F1′ 3-adic auto-rigidification;
F4 the residual parity face a congruence at NO fixed modulus) — all at
candidate-proof rung, tier 0.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived all EIGHT cells of
F2's exit table from `3^{r+2} mod 8 ∈ {1,3}` by r-parity and the
`v₂(L) = 1/2/≥3 ⟺ depth-exit/gap-exit/admitted` trichotomy — every cell
matches the draft's table; (ii) hand re-derived F3's admitting congruence
(`3⁻¹ ≡ 3 mod 8`, so `u ≡ 7 mod 8` at even r, `≡ 5` at odd r) and F1
(`4^{r+2} ≡ 1 mod 3` forces `u ≡ 2 mod 3`, floors `z ≥ 40`, `≥ 160` at
`r ≥ 1`); (iii) re-derived C2's converse integrality (`u_0 ≡ 2 mod 3 ⟺
3 | 1 + 2^{2r+4}u_0`; `X_0 ≡ 3^{−1} ≡ 11 mod 16`) and D's telescope
(`log₂z_{i+1} − log₂z_i = α − βr_i + ε_{i+1}` exact, signs verified,
Cesàro step legal on one divergent orbit — X_k → ∞ along the return
subsequence per the filed cycle/divergent dichotomy); (iv) re-derived G1's
descent (`z > 32/5` threshold against the attained floor 160) and checked
the x=27 counterexample to the unqualified C3 continuation
(`3·27−1 = 80 = 2⁴·5`, candidate 31 ≡ 7 mod 8, depth 5); (v) fresh re-run of
the staged promote copy of `mod8_return_criterion.py` (digest verified
`1d7be97f…be2`) at census-bits 18 into my own scratch: exit 0, printed green
line verbatim as recorded, all census numbers match the records (10,922
even-q anchors; 8/8 pure cells matching the congruence-only prediction;
admitted 2730 = 0.249954 vs exact 1/4; sustaining 1820 = 0.166636 vs 1/6;
u ≡ 5 mod 6 always; mod-24 classes {23}/{5}; floors 40/160 attained; F1′
pinning 8/2/5 by r mod 3 at return images, free {2,5,8} at general anchors;
twin cycle at the twin's admitted cell (r,u) = (0,1); 3/3 teeth REFUTED at
returncode 1 with the discriminating gate).

Records: all three valid (each stamped 103.2; CONVERGE `claude-opus-5`
matches its pin; RESOLVE `claude-fable-5` matches its pin; ATTACK served by
`gpt-5.6-sol` per CONVERGE's rollout check of the seed pin). Chain verdicts:
ATTACK's C/D/E + stretch obstruction + disproved reading all HELD by
CONVERGE; CONVERGE's own F/G HELD by RESOLVE's first independent full-depth
audit; the one DOWNGRADE (the attack driver's non-discriminating mutation
exit-code gate, Verdict 6, refined by RESOLVE's clean/dirty-directory
analysis) is repaired by RESOLVE's patched driver (option A), which I file.
GAP A remains OPEN — bar clauses 1 and 4 FAIL/OPEN; the iteration is ground
gained (coordinates + necessary pricing + the weld), not bar-passing.

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery runs merge-inherited evidence legs measured in
tens of minutes — killed after the per-gate confirmations, the 103.1
precedent): tools ledger --check, tools reflint, tools display-gate
(offending: 0 after four repairs — two mine, two inherited on L527
corridor_family_dimension), wiki lint math/wiki/helm (0 issues), memory
lint clean, lint.sh exit 0, five evidence drivers green at their filed
locations (main.py and corner_law.py green per the 103.1 record and
untouched; return_system.py, mod8_return_criterion.py, dead_route_probes.py
run fresh this seat, printed PASS lines read, exit 0).

Fingerprint token (computed after all writes, from the worktree root):
`3d0c094b7d0cb8056969bdcde7f4758bb96a6284`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 103.3

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 19:29:42 UTC 2026.

**Central claim audited:** the iteration's load-bearing product — Theorem W′
(the exact production/precision weld `Q_K z_K = P_K z_0 + C_K`,
`C_K/P_K = S_K`, `z_K = 2^{Δ_K}(z_0 + S_K)`) with its valuation–size trade
corollary (`A_K := Q_K z_K` has `v₂(A_K) = 3K + 2R_K + 2r_K + 3 = N_{K+1}`
exactly and odd part `u_K`, so every single-horizon size-versus-valuation
engine over F's bit count + C4's pin + the D/G3/D′ ledger proves no more than
`u_K ≥ 1` plus (V2)) — the theorem-grade wall that replaces the route page's
reopening condition 1 with condition (1′) — together with Theorem H/(SER-ret)
(the seed series `Σ 2^{−ρ_j}` with both completions in closed form: real
`z_0(2^{E_*}−1)` on divergent orbits, 2-adic `−z_0`), Theorem D′ (the
L579(vi)-transport summable correction via L683 tier 1), Remark H1 (the
eventually-periodic corroboration of Theorem B — CONVERGE's self-correction
honored: corroboration, never a theorem slot), and E′ (the corner-sharp
display `log2 Z_j > N_j − d_{j+1} ≥ N_j − 2`). All tier 0, candidate rungs as
marked.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived the full W′
recursion (`P_{i+1} = a_i P_i`, `Q_{i+1} = b_i Q_i`,
`C_{i+1} = a_i C_i + Q_{i+1} > 0`), the closed form (W3) by my own induction
(base `Δ_0 = 0, S_0 = 0`), `C_K/P_K = Σ Q_j/P_j` by dividing the carry
recursion, and `log₂(P_K/Q_K) = αK − βR_K = Δ_K` from the exponent
bookkeeping; (ii) hand re-derived the valuation law
`A_K = 2^{3K+2R_K+2r_K+3} u_K` (P_K odd, no cancellation) and the corollary's
two-sided reduction (`A_K ≥ 2^{v₂} ⟺ u_K ≥ 1`;
`A_K ≤ P_K z_0 2^{E_*} ⟺ (V2)`); (iii) hand re-derived D′'s summability
(`ε_i = log₂(1 + 1/(z_i−1))`, `z_i − 1 = 3(X_i−1)/2`,
`ε_i ≤ 4/(3X_i ln 2)` at `X_i ≥ 11`, L683 read live: proved tier 1) and
(V1)–(V3); (iv) hand re-derived (SER-ret) (`z_0 + S_K = A_K/P_K`, `P_K` odd,
`v₂ → ∞` forces 2-adic convergence to `−z_0`) and H1's both-completions
geometric argument including the `c = α/β` irrationality step
(`2q + p = 0` degenerate case checked) and the `Δ_P < 0` contraction branch
(integer subsequences converging must be eventually constant); (v) verified
the Insertion-3 arithmetic `(3K+2R_K) − log₂(z_K/z_0) = K(3−α) + R_K(2+β) −
E_K` and the (1′) precision guard's `u_K = 2^{Δ_K−2r_K−3}(z_0+S_K)`;
(vi) fresh re-run of the staged driver `two_completion_seed.py` (digest
`6630c532…` — CONVERGE and RESOLVE staged copies byte-identical, verified) in
my own scratch (`tmp/review/`): printed final line `TWO-COMPLETION SEED PASS:
248 realized returns … 8 periodic and 3 eventually periodic reset words obey
the sign law … 2040 nonzero DICT shifts over 2816 corner block transitions
… (min slack 3527560040/3486784401); 4/4 teeth refuted their mutated
statements`, exit 0; the printed JSON's periodic table internally consistent
(every `Δ_P > 0` word has negative 2-adic seed, every `Δ_P < 0` positive);
tooth `sign_law` run explicitly, printed `MUTATION REFUTED`, exit 1.

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 103.3; CONVERGE model stamp `claude-opus-5` matches its step pin;
RESOLVE stamp `claude-fable-5` matches its pin). Chain verdicts: the attack's
four claims HELD by CONVERGE (V at candidate; W identities held with the wall
completed by N2; Ψ/V=2 composition exact with the constant sharpened by N1;
G3-vs-RATE settled negative); CONVERGE's own N1/N2 CONFIRMED by RESOLVE's
full-depth audit; CONVERGE's N3 self-correction (H1 redundant with Theorem B
— A3 supplies the exactness hypothesis) CONFIRMED by RESOLVE and honored in
the staged draft. No disagreement at claim level anywhere in the chain. GAP A
remains OPEN — no new subclass killed this iteration; the product is the
wall, the sharpened display, the dropped dependency, and the two settled
mandatory verdicts (Ψ-composition exact at V=2, not reopening condition 2;
G3 delivers nothing toward RATE). Plan done-condition arms 2 and 3 MET; arm 1
NOT MET and walled as posed.

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery's evidence-leg loop runs merge-inherited legs
measured in tens of minutes — per-gate confirmations run instead, the
103.1/103.2 precedent; no finish gate this iteration): tools ledger --check,
tools reflint, tools display-gate (offending: 0), wiki lint math/wiki/helm
(no issues; two hyphen-dangle issues my filing introduced were repaired
this seat), memory lint clean, lint.sh exit 0; the new driver
`two_completion_seed.py` run fresh at its filed location (printed
`TWO-COMPLETION SEED PASS…`, exit 0); the five prior drivers untouched by
this iteration and green per the 103.1/103.2 records.

Fingerprint token (computed after all writes, from the worktree root):
`5b2d4e8f04ec940f75c14628be145da64a0b5e11`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 125.1

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 22:51:53 UTC 2026.

**Central claim audited:** the iteration's load-bearing product — the
RATE-OCC/SLOW-KILL package: RATE-OCC (WINDOW-FLOOR transported to return
coordinates: on a hypothetical positive realizer,
`F(J) = #{K : Δ_K ≤ J} ≤ 32(H+1)2^{199H/200}(J+1)2^{199J/200} + 2^{29}` for
`J ≥ 29`, `H = ⌈log₂(z_0+S_∞)⌉` — the sharp constant, RESOLVE-corrected) with
its word-data contrapositive SLOW-KILL (every corner word with an eventual
profile `Δ_k ≤ c·log₂(k+M) + O(1)`, `1 < c < 200/199`, has no positive
realizer, at the (TAIL-KILL) suffix quantifier) and the explicit inhabiting
aperiodic critical-mean word (`c = 251/250`, exact integer decision rule) —
together with the flagged lead finding riding it (OCC-FLOOR
`F(J) ≥ ⌊J/α⌋+1` universal over corner words + OCC-DICHOTOMY's
instrument-family reach ladder), COVER (the N1-corollary tail equivalence:
`t_j = s_j = 0` eventually ⟺ finite seed support, with the "cylinder minimum
necessarily stabilizes" consequence), and the (RUN2)/(Y1)–(Y5) depth-2 run
law + mod-3 confinement invariant with RESOLVE's general-`r` paired-demand
form. All tier 0, candidate/proved rungs as marked in the staged drafts.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand-walked RATE-OCC's full chain —
the weld (`log₂λ(r) = α−βr` re-derived, product `= 2^{Δ_K}`), the coordinate
step (`z − X = (X−1)/2 ≥ 0`, so `Δ_K ≤ J ⟹ X_K ≤ B2^J ≤ 2^{J+H}`),
distinctness (divergent orbit repeats no point; anchors inject into blocks),
the block sum with `Σ2^{−ai} ≤ 4 ⟺ 3^{200} ≥ 2^{201}`, `(M+1) ≤ (J+1)(H+1)`,
and the exact factorization `2^{aM} = 2^{aJ}2^{aH}` behind the sharp constant;
(ii) hand-walked SLOW-KILL's contradiction (`F(J_K) ≥ K−O(1)` vs
`O(log K · K^{199c/200})`, `199c/200 < 1 ⟺ c < 200/199`), the ledger
exclusion of `c ≤ 1` (divergence of `Σ2^{−Δ}` against D′/L683), the
tracking induction's constants, and the aperiodicity step (`α/β ∈ Q` would
force `log₂3 = (3q+2p)/(2q+p) ∈ Q`); (iii) hand-walked COVER's partition
(clock recurrence ⟹ `[N_J,∞) = ⊔(O_j ⊔ G_j)`), OCC-FLOOR (`Δ_K ≤ αK`),
BLOCK-MEET (`(9/8)z+1 < 2z` at `z ≥ 8`, unboundedness by the
no-repeat/cycle-exclusion argument), and all of (Y1)–(Y5) plus the
general-`r` paired-demand identities (`Y' = 6(1+3^ru)`, the `8·3^ru`
valuation-3
interlock, completion `⟺ v ≡ 0 mod 3`, length `(v−3)/3`) from the return
maps re-derived myself; (iv) four independent exact-integer certificate
checks in my own scratch code (`3^{200} ≥ 2^{201}`;
`17^{251}8^{250} < 16^{251}9^{250}`; `17^{251}27^{250} < 16^{251}32^{250}`;
`(1−p*)/p* = α/β` as a symbolic identity at random rationals) — all pass;
(v) the H=64 SHARP-cap crossing recomputed from the stated rule alone with
my own shapes (count bits 87,254; 200th-power comparison TRUE at `m = 349`;
`m = 149` does NOT cross) — matching the drivers and both records;
(vi) fresh re-run of the staged patched driver `window_rate_floor.py`
(byte-verified copy, sha256 `1d9a5f33…089`, into `tmp/review/`): printed
`WINDOW RATE FLOOR PASS: 75 realized return edges on 24 bounded-reset orbits
satisfy the exact weld and z-to-X occupancy transfer; the feedback word
crosses the H=64 SHARP cap 32(H+1)2^(199H/200) at J=87600 (200th-power exact
decision; weak-cap margin floor 1); 4/4 mutations refuted.`, exit 0, JSON
crossing block internally consistent with RESOLVE's record (this doubles as
the RESOLUTION.md spot-check — its verdict 10, confirmed on the artifact).

Records: all three valid (SUMMARY.md `# 125.1`; CONVERGENCE.md `125.1`,
model stamp `claude-opus-5` matches its step pin; RESOLUTION.md `125.1`,
stamp `claude-fable-5` matches its pin). Chain verdicts: the attack's three
claims HELD by CONVERGE (COVER with the novelty downgrade to N1-corollary;
claim 2 split — occupancy HELD, chronological derivation FAILED by
countermodel with CONVERGE's correction that the conclusion is undetermined
rather than "false as stated", SLOW-KILL HELD with the TAIL-KILL suffix
strengthening; collapse probe HELD as failed-approach); CONVERGE's own new
work (OCC family, x+5 coordinate) VERIFIED by RESOLVE's full-depth
third-implementation audit; RESOLVE's one substantive scope fix (the staged
`9w+1` display is the `r = 1` case only; general-`r` form proved and probed
exhaustively; density corrected `1/28 → 1/7`) honored in the staged drafts.
No claim-level disagreement anywhere in the chain. GAP A remains OPEN — bar
clause 1 and the L260/L261 half of clause 4 untouched; everything filed is
subclass ground, coordinates, or instrument pricing (partial credit per the
door's rule). Plan done-conditions: all three arms MET on the artifacts
(COVER settled Outcome A; RATE-FLOOR resolved as the split verdict with the
four mandatory verdicts; the collapse probe's obstruction named at its exact
stall point).

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery's evidence-leg loop would run 70 merge-inherited
legs measured in tens of minutes — per-gate confirmations run instead, the
103.1/103.2/103.3 precedent; no finish gate this iteration): tools ledger
--check (up to date), tools reflint, tools display-gate (offending: 0),
wiki lint math/wiki/helm (no issues), memory lint clean (one hyphen-dangle
my entry introduced, repaired this seat), lint.sh exit 0; the five NEW
drivers run fresh at their filed locations (printed `COVER CENSUS PASS`,
`WINDOW RATE FLOOR PASS`, `OCC-REACH PASS`, `Y-COORDINATE PASS`,
`PAIRED DEMAND PROBE PASS`, each exit 0, outputs carded under
evidence/out/); the six prior drivers untouched by this iteration and green
per the 103.1/103.2/103.3 records. Filed-driver digests match the chain's
recorded values (digit_cover `4758…97d6`, window_rate_floor `1d9a5f33…089`
patched sharp-cap form, occ_reach `f4fb925b…1fea`, y_coordinate
`e8ea…7a9c`). Radio: results + door proposal posted to the parent
(`74008E10`, p6).

Fingerprint token (computed after all writes, from the worktree root):
`5a194b2554ea2210f432ae2d38e8e413ead76822`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 125.2

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Sat Aug  1 01:29:41 UTC 2026.

**Central claim audited:** the reset-event system package — (E-map)/(E-domain)
(the exact event-to-event map `w⁺ = 3^{2h−1}a` with the independent
target-domain condition, and the DISPROOF of the pair-only closure reading at
`X = 619`), the event affine/cascade laws ((E-aff)/(E-lowbit)/(E-demand), the
W′-regrouping honesty note), and the load-bearing kill **EVENT-FLOOR-E**
(elementary, divergence-free, effective: on every corner-confined chain
`R_K ≥ log_{q*}(K/B) − 1`, `q* = 1 + α/3`,
`liminf R_K/log₂K ≥ 1/log₂q* = 12.5807991235…` — killing the adaptive
aperiodic subclass `R_K = o(log K)` strictly inside the maximal-slope band)
— plus the CONVERGE/RESOLVE extensions riding it: the (E-F2)/(E-F2b) exit
tables and mod-12/24 pins, NEW-3 saturation (the instrument's exact ceiling),
(E-Bgen) general-r t-form with deposit `4^ρ − 3^ρ`, (E-F2c) run-length
rotation, and RESOLVE's (E-READOUT) joint transition readout. All tier 0,
candidate rungs as marked (the pair-only refutation at disproved).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived the event map by my
own composition (reload `Y₁ = 6(1+3^r u) = 6·2^{3h}a`, descent `3h+1 → 4` in
exactly `h−1` hops per (Y3), `Y⁺ = 48·9^{h−1}a = 16·3^{2h−1}a`) and the event
affine law from (C-rec) (compose `λ(r)` with `h−1` copies of `9/8`; deposits
compound to `8((9/8)^h−1)`; clearing denominators gives (E-aff) exactly);
(ii) hand-walked every step of EVENT-FLOOR-E: the value cap's exactness
(`z+8 ≤ (9/8)(z+8)` per return, equality iff `r = 0`), the charge
(`2^{3h} ≤ 1+3^ru ≤ (16/15)3^ru` via F1's `u ≥ 5` and `r ≥ 1`, and
`3^ru = (3/4)^r z/8 ≤ 3z/32`, so `2^{3h} ≤ z/10`), the telescope's exact
constant identity (`C/3 + C/α = q*C/α`), the inversion (`R_K ≥ i` from `i`
events strictly below `K`), and the floor constant recomputed myself
(`1/log₂(1.0566416…) = 12.58079…`); (iii) hand-checked the LTE input
(`v₂(9^h−1) = 3+v₂(h)`), NEW-2b's splitting `9^ha−1 = a(9^h−1)+(a−1)`, and
(E-READOUT)'s trichotomy on `D = 3^ρ(9^ha−1)+4^ρ`; (iv) confirmed the
(E-domain) reading is stated unambiguously in the filed draft ("even" is the
whole condition, `e⁺ ≥ 1` always) and the 518/1044 ≈ 1/3 census is the
heuristic-consistent split; (v) fresh re-run of RESOLVE's third
implementation `resolve_event_system.py` (digest-verified byte-equal copy,
sha256 `a388c68c…c6f1`, into `tmp/review/`, SYSTEM python3 — stdlib-only
confirmed): printed `RESOLVE EVENT SYSTEM PASS`, exit 0, every recorded
figure reproduced (10922/1562/518/1044; first (E-domain) failures
X = 619, 1707, 2667; charges 1562/1562; mod-8 table 1562; pins 1562/518/292;
(E-READOUT) 518 with six exact rotation-period certificates; value cap 15427
anchors; B=1 identities 292 edges + 42 telescopes; sibling weld 16384/8192;
creature certificates n ≤ 8); the `charge_129_9` tooth run explicitly —
printed `MUTATION RED: z-charge 129/9 fails at X=38827`, true exit 1.

Records: all three valid (SUMMARY.md `# 125.2`; CONVERGENCE.md `125.2`, model
stamp `claude-opus-5` matches its step pin; RESOLUTION.md `125.2`, stamp
`claude-fable-5` matches its pin). No record failure. Chain verdicts: ATTACK's
claims all HELD by CONVERGE (V1–V8; V2 raised to Disproved — a one-witness
refutation of a universal reading); CONVERGE's NEW-1..NEW-6 all HELD by
RESOLVE's full-depth audit + third implementation written from the corner
primitives alone; RESOLVE's two extensions (128/9 charge-sharpness frontier,
Arm B exact-face equality `x ≡ 11 mod 16`) machine-backed; no claim-level
disagreement anywhere in the chain. Breakthrough flag carried (CONVERGE,
RESOLVE concurred): EVENT-FLOOR is the FIRST kill of any kind inside the
maximal-slope band `R_K = o(K)`, landing exactly on the inter-event charge
law the route's chronological-rate brick names as its only reopening object.
GAP A remains OPEN — bar clauses 1 and 4 undischarged; the surviving reset
band is `12.58·log₂K ≪ R_K = o(K)` plus the bounded-h stratum outside it;
partial credit per the door's rule, never bar-passing. Plan done-conditions:
A1 MET (theorem + three independent implementations, teeth red); A2 MET at
option (i) — the named subclass kill — with the charge law posed; A3 staged
(revised per V8); Arm B MET (sharpened to exact face equality); Arm C staged
and verified. ATTACK-seat model attribution unreadable from the step row
(standing operator note; not a record failure — the summary stamp governs).

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery's evidence-leg loop runs merge-inherited legs
measured in tens of minutes — per-gate confirmations run instead, the
103.x/125.1 precedent; no finish gate this iteration): tools ledger --check
(up to date), tools reflint (no issues), tools display-gate (offending: 0),
wiki lint math (no issues; the auto-created event_system.mutations index
desc filled), wiki lint memory (no issues), lint.sh exit 0; the five NEW
drivers run fresh at their filed locations this seat (printed `RESET EVENT
SYSTEM PASS`, `EVENT FLOOR EFFECTIVE PASS`, `RESET READOUT PASS`, `RESOLVE
EVENT SYSTEM PASS`, `INDEPENDENT CHECKS PASS`, each exit 0, outputs carded
under evidence/out/); the eleven prior drivers untouched by this iteration
and green per the 125.1 record. Filings: the event-system section +
EVENT-FLOOR + sibling comparison on the route page; chain item 4 frontier
update + second cheap test; Arm C scope edits (three spots); four stale
L683 tier labels corrected to the live tier 2; the PENDING door proposal
staged; evidence cards for five drivers + two JSONs + the mutations dir.
Radio: results + door-adoption judgment request posted to the parent
(`B3A60A6F`, p6).

Fingerprint token (computed after all writes, from the worktree root):
`56e42899aca75830e78e6da1ee16cd6934396b0a`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 125.4

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Sat Aug 1 06:19:12 UTC 2026.

**Central claim audited:** A6.3 + the frontier verdict — the explicit
steering theorem (for every r ≥ 1 the B=1 event word `(J_r, 1^r)` with
`v₂(145·9^{J_r−1}−1) = 5r+3` has jump-coefficient pattern `(≠0, 0^r)`,
`K_r = 3J_r+9 < 2^{5r+3}`, hence `Z(K_r) ≥ r > (log₂K_r−3)/5`), killing the
uniform and `o(log B)` forms of the Z(B) trailing-run target — the result
the frontier reprice (D6), the door proposal, and the next pose lean on.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) re-derived the algebraic chain
linking the selection rule to the run law by hand
(`8(5ξ−4) = 27(145·9^{J−1}−1)` from `ξ(J) = (87·9^J+1)/8` via 27·145 =
435·9, so `v₂(5ξ−4) = 5r` exactly ⟺ selection `= 5r+3`, and A6.1's h=1 run
`⌊v₂(5ξ−4)/5⌋ = r`), then verified the identity on integers and re-scanned
the least odd J honestly with my own 30-line checker
(`tmp/review_steering_check.py`): J₁=55, J₂=1239, J₃=22743 reproduced,
K_r bounds hold — printed PASS read this seat. (ii) Fresh full re-run of
RESOLVE's third implementation (`resolve_audit.py`, S1–S13, built from
ADM/LET primitives with raw-orbit ground truth): printed `RESOLVE AUDIT
PASS: all sections green`, exit 0. (iii) My own fresh census runs
reproduce the window defect the parent endorsed fixing: printed
`B=88 W=20 … Z=3` vs `B=88 W=40 … Z=4` — the uniform window truncates the
measured quantity exactly as CONVERGE §4.2/RESOLVE §3.6 state. Known
defects all carry staged fixes applied at this seat's filing: (SEED-T)
real-side biconditional FALSE (explicit witness family — fix replaces with
the two one-way implications), (DESCENT) two text defects, (COUNT)
parenthetical, the census window declarations.

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 125.4; CONVERGE model `claude-opus-5` matches its step pin; RESOLVE
model `claude-fable-5` matches its pin). No record failure this iteration.
GAP A remains OPEN — nothing here is bar-passing; the filings are ground
gained (the event-clock package completed from 125.3, the zero-run law and
steering transport, the frontier reprice) at candidate rung, tier 0.

## 161.1

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Sat Aug 1 08:23:02 UTC 2026.

**Central claim audited:** the closeout iteration's load-bearing product — the
two mathematical repairs of the pool9 lot-E docket: R1, the exact mod-27
spent-side law (for consecutive return states `(s,v)→(r,u)`, (C-rec) forces
`2^{2r+3}u ≡ 19 (mod 27)` at `s = 0` and `≡ 1 (mod 27)` at `s ≥ 1` — a
past-reading restriction, not a forward demand, replacing F1′'s refuted
unqualified no-larger-modulus sentence), and R2, the in-domain F4
noncongruence witnesses (for every fixed `m`, two allowed
`L = 1 + 3^{r+2}u` in Theorem F's own domain, congruent mod `2^m` with
opposite valuation parity, via the odd-step progression
`L = L_0 + 8·3^{r+3}t` covering every multiple of 8 at every modulus) —
plus the filing package riding them (R3–R7 repairs, terminal handoff D1,
estate map D2, radio drafts D3) and the two audit-chain strengthenings
((TRI-ret) with its mod-81 ladder; the strict mod-216 return-image F4 form).
All tier 0, candidate-proof rung at best; no GAP A/L528/tier claim anywhere.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived R1's two-case
reduction from (C-rec) + F1 alone (`v = 3m+2 ⟹ 9v ≡ 18 (mod 27)`, +1 gives
19; `s ≥ 1 ⟹ 27 | 3^{s+2}`, +1 gives 1) and both named transitions on
integers (`1+9·47 = 424 = 8·53 ≡ 19`, `1+27·5 = 136 = 8·17 ≡ 1 (mod 27)`);
(ii) hand re-derived R2's load-bearing steps: `24·3^{r+2} = 8·3^{r+3}`, the
admitted mod-24 classes force `L ≡ 0 (mod 8)` at both reset parities
(`1+1·7 = 8`; `1+3·5 = 16 ≡ 0`), the divided step `3^{r+3}` is odd hence
bijective mod `2^{M−3}`, and the exact-valuation pair `(j, j+1)`,
`j ≥ max(m,3)`, is congruent mod `2^m` with opposite parity; (iii) fresh
re-run of the staged `return_system.py` (census-bits 18) into my own
scratch (`tmp/review/161_1/`): printed `RETURN SYSTEM PASS: … mod-27
spent-side law, in-domain F4 witnesses, … 5/5 mutations red`, exit 0, JSON
BYTE-IDENTICAL to the staged artifact; figures read from the JSON — 2,897
sustaining edges, mod-27 counts 2173/724, named transitions rhs 19/1, 24 F4
witness pairs (m = 3..14, both parities), all five mutation returncodes 1;
(iv) the new tooth run explicitly (`--mutation spent_mod27_blind`,
census-bits 14): printed `MUTATION FIRED spent_mod27_blind: (0,47)->(0,53)
has RHS 19 mod 27`, exit 1 — discriminating, not decorative;
(v) RESOLVE's one disagreement hand-verified as REAL: `u = 143` lies in
F1′'s class (`143 ≡ 8 mod 9`) yet `z−1 = 1143 = 9·127` has cofactor
`127 ≡ 1 (mod 3)` — no legal predecessor — so CONVERGE's mod-72
return-image sentence overclaims exactly as RESOLVE found, and the
adjudication filed here is RESOLVE's strict mod-216 form (F4STRICT, 105
pairs, every witness a checked genuine return image).

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 161.1; CONVERGE model stamp `claude-opus-5` matches its step pin;
RESOLVE stamp `claude-fable-5` matches its pin; ATTACK model `gpt-5.6-sol`
verified against the codex rollout by both CONVERGE and RESOLVE
independently). No record failure. Chain verdicts: ATTACK's R1/R2 HELD by
CONVERGE (own 72,222-edge census + 168 own-construction witness pairs) and
CONFIRMED by RESOLVE's shared-nothing third implementation (124,999 edges;
207 pairs; symbolic complete-case check); CONVERGE's (TRI-ret)/mod-81
strengthening CONFIRMED by RESOLVE (2,432 two-step chains); CONVERGE's F4
mod-72 sentence REFUTED by RESOLVE (116/210 witnesses not return images)
with the proved strict replacement staged — the one claim-level
disagreement in the chain, settled on RESOLVE's side by my own hand-check.
GAP A remains OPEN; bar clauses 1 and 4 FAIL/OPEN; the iteration files as
`Partial result` (CONVERGE's label correction adopted) — a repair docket +
terminal handoff containing two sub-results at candidate-proof rung. This
is the wind-down closeout: completion arm 3 (parent stop/retire order
2E4E09B6) executes this iteration.

Addendum (COMMIT seat, same iteration): **no fingerprint token was
recorded** — the REVIEW session ended while the full test.sh battery ran in
the background, before the token could be computed over the settled
surface; the battery itself was killed at the step boundary ~1,237 log
lines in (mid merge-inherited g2_divergence legs, ZERO failures observed
to that point; the log is tmp/review/161_1/test_battery.log). Per the gate
law — a missing token blocks a finish, never a commit (the 103.1
precedent) — the iteration commit lands now and the FINISH DEFERS one
iteration: the next REVIEW fingerprints its own settled surface on the
committed text and the next COMMIT fires `fractal node finish` + the
DRAINED radio. Gate state at COMMIT, each run fresh at the REVIEW seat
this iteration after all filings: tools ledger + --check (up to date),
reflint (clean), display-gate (offending: 0), wiki update/lint green on
math + wiki + helm + memory, lint.sh exit 0, done-condition greps all
pass on the tracked tree (139/138 once inside the scoping sentence, (R3)
defined and resolving, zero /Users/ strings under evidence/, zero
campaign labels, "not bar-passing" present), and the repaired driver run
fresh at its filed location (`RETURN SYSTEM PASS … 6/6 mutations red`,
exit 0, plus the `spent_mod27_blind` tooth run explicitly red). The drain
estate (repairs, handoff, estate map, consumption rulings) is COMMITTED
this iteration; only the finish ceremony and DRAINED signal wait on the
fresh fingerprinted review.

## 161.2

**RECORD FAILURE — no REVIEW verdict exists for this iteration** (this
note written at the COMMIT seat, Claude Fable 5 `claude-fable-5`,
Sat Aug 1 10:12:51 UTC 2026; it claims no audit and no verdict — it
records why none landed and what the next iteration owes).

**What happened:** the REVIEW session ended at its own turn boundary
while its full test.sh battery ran in the background — the seat ended a
message to idle-wait on a background-task notification, and in this
harness a turn end IS the step end: the battery was killed at 1,535 of
an expected ~4,637 log lines (`tmp/review/161_2/test_battery.log`,
started 10:02:21Z, mid the L583 canonical-word leg, ZERO failures
observed to that point), before the audits entry, post-mortem, restore,
or fingerprint could land. The same mechanism killed the 161.1 battery;
the root cause is now identified and named: **the REVIEW seat must never
end its turn while its battery runs — background the run, then keep the
turn alive with cheap poll calls (e.g. `wc -l` on the log every minute
or two) until the exit file lands, then write everything in the same
turn.** A foreground run cannot fit the tool's 10-minute per-call
ceiling; polling is the pattern.

**What the seat DID verify before dying (worked, but earns nothing
without the landed entry — the next REVIEW re-verifies from the
records rather than trusting this note):** all three records current and
model-pinned (SUMMARY/preflight, CONVERGENCE `claude-opus-5` = pin,
RESOLUTION `claude-fable-5` = pin); ATTACK's battery green to COMPLETION
(84 legs, 1,918 s, `gate battery: all green` at log line 4,634, exit 0
deduced from `set -euo pipefail` + terminal marker); ATTACK's NO-GO
refuted by CONVERGE and RESOLVE on the standing rule at
`.gitignore:250-258` (evidence-driver run outputs regenerate-on-demand
fleet-wide; "battery runs must never sweep them into wiki link rows or
commits") — rule re-read and `git check-ignore` re-run at the REVIEW
seat's own hands, both L527 JSONs matching `.gitignore:257`; the dirty
diffs read directly (only `elapsed_seconds` floats; the untracked L315
report deterministic, seven records all `"exit": 1, "killed": true`);
the five route greps reproduced; the corrected radio drafts verified
truthful (originals defective — temporal falsity); the DRAINED addressee
verified at relay `9D6091CF` clause (6) = the parent; the model-pin
finish gate confirmed NOT EXECUTABLE at this seat's own activity sweep
(16-column row schema, zero model mentions; pin `claude-fable-5` matches
the session identity). Working drafts for the next seat:
`tmp/review/161_2/audits_entry_draft.md` and `postmortem_draft.md`
(consume only with fresh verification; their battery placeholders were
never filled).

**New casualty found and repaired at COMMIT:** the killed battery's own
`wiki update` (10:02:21Z) swept the untracked `mutation_results.json`
into the keyhole evidence `_index.md` link rows — the standing rule's
named hazard, realized because the file predated the update phase (it
did not in ATTACK's clean-start run, and will not in the next REVIEW's
clean-start run). Restore executed at the COMMIT seat and recorded here
per the rule: `git checkout HEAD --` on the two L527 output JSONs and
the keyhole `evidence/_index.md`, `rm` of the untracked deterministic
L315 report; post-restore `git status --porcelain` = the untracked plan
file only, which this commit adds. The claim-bearing surface is
byte-identical to the 161.1-audited committed text.

**Finish: DEFERRED a second time** — a missing token blocks a finish,
never a commit (the gate law; 103.1/161.1 precedent). The GO-only
corrected drafts (`tmp/attack/161_2/RADIO_*.corrected.txt`) stay staged,
unsent. **The next iteration owes exactly: (a) REVIEW runs the full
battery to completion at its seat (background + poll, never a turn end),
lands the `## 161.3` entry (the two-auditor GO-WITH-FINDINGS adjudication
stands on the records; re-verify, do not re-litigate), executes the
post-battery restore per the standing rule, fingerprints LAST — expected
token: the empty blob `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`;
(b) COMMIT re-runs the token, commits, posts the corrected outbox +
DRAINED (`--parent`, subject exactly `DRAINED: main.collatz.g2p.gap_a`,
p8), and fires `fractal node finish` under completion arm 3 (order
2E4E09B6).**

## 161.3

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own
identity; matches the `model:` pin in the deployed `steps/06-REVIEW.md`.
Timestamp: Sat Aug 1 11:41:05 UTC 2026.

**Central claim audited:** the OPEN ITEM consumption record — the staged
replacement (digest `59385973f7ef…3742`, ATTACK's staged text = CONVERGE's
ADJUDICATED promote copy, byte-identical, endorsed verbatim by RESOLVE)
for the parent-appended `OPEN ITEM — pool9 lot-e remainder` block at the
route page's terminal lines 3962–3974: the four inherited findings (F1′
refuted as stated; out-of-domain F4 witnesses; machine-local JSON paths;
clause-blind author gate) are each consumed by repairs already committed
and audited SURVIVED at 161.1. A grading record, not new mathematics; no
GAP A/L528/closure/tier claim anywhere in the chain.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier —
**with one label correction found at this seat that the whole detached
chain missed** (repaired at this pen before filing, below). Concrete
basis, my own work this seat: (i) fresh re-run of the pointer verifier
from a byte-equal copy (digest `62e0f032…c284` verified) into my own
scratch (`tmp/review/161_3/out/`): printed `OPEN ITEM POINTER
VERIFICATION PASS: 21/21 required verdicts`, exit 0, JSON BYTE-IDENTICAL
to ATTACK's artifact; (ii) the replacement target re-derived live —
`sed -n '3962,3974p' | shasum -a 256` gives `f8c3c4e88cd4…46dd` matching
`replacement_target.json`, the block is the page's unique `OPEN ITEM`
occurrence and its terminal lines (3,974 total); (iii) my own hand greps:
`(TRI-ret)` 7 hits and `(F1'-27)` 3 hits on the page, `(F4-prog)` 3 hits
with the progression displayed at `_index.md:2011`, path hygiene
`grep -rE '/Users|/home|/tmp'` over the route `evidence/` tree = 0 hits,
and the two mod-27 lifts recomputed by hand (`1+9·47 = 424 ≡ 19`,
`1+27·5 = 136 ≡ 1 (mod 27)`); (iv) the six mutation artifacts present
under `evidence/out/mutations/` with the discriminating-gate sentence at
`evidence/_index.md` and the six teeth named with witnesses on the route
page at `_index.md:3473–3488`.

**The label correction (my one substantive finding):** the evidence
card's prose at `evidence/_index.md:378` reads "**Five** mutation teeth"
and lists five, omitting `tri_ret_offset_shifted` — while the same card's
link-row desc says "six mutation teeth", the driver carries six, six
artifacts are committed, and the route page names all six with exact
witnesses. The staged text's sentence "six named teeth … the exact
refuting witness stated on the card" is made literally true by repairing
the card count: "Five" → "Six" with the sixth tooth appended to the list
carrying its witness in the page's own wording (`r_prev + 3` refuted at
`v_3(136-1) = 3`). A cheap owed repair (drain order clause 4; REVIEW's
label-correction duty), landed at this pen as a second tracked edit
beside the block replacement — a recorded deviation from the plan's
"one route-page edit" expected surface, covered by the fingerprint.

**Records:** all three valid — SUMMARY.md first line `161.3`;
CONVERGENCE.md `161.3`, model stamp `claude-opus-5` = its step pin;
RESOLUTION.md `161.3`, stamp `claude-fable-5` = its step pin; ATTACK
model attribution not machine-readable (known defect `9E22414D`/
`6A04C8A7`), noted, not a drop. Chain verdicts: ATTACK's five claims all
HELD by CONVERGE (independent re-runs byte-identical; `return_system.py`
regenerated byte-identical from an independent location — bar clause 5's
relocation claim now witnessed outside the author's seat; battery
artifact-verified with the leg list re-derived from the script's own
rule); CONVERGE's one DOWNGRADE (the keyhole `mutation_results.json` is
NOT covered by the `**/evidence/output/` ignore rule — it sits one level
shallower; `git check-ignore --no-index` proof) CONFIRMED by RESOLVE's
own re-run and adopted here: the file is removed BY HAND before
fingerprinting, never assumed ignored. RESOLVE verified the DRAINED
addressee/subject/timing against the relay `9D6091CF` clause (6) itself,
both drafts true-at-send-time on the GO path, and the finish reason
honest against completion arm 3. No NO-GO anywhere in the chain:
GO-WITH-FINDINGS, unanimous.

GAP A and L528 remain OPEN — the filing is a grading record at tier 0;
the lane's outcome is Partial result; the finish claims completion arm 3
(parent stop/retire order 2E4E09B6), never a bar-passing or walled
verdict. Battery completion evidence, gate state, and the fingerprint
token land in this entry's one addendum after the battery completes at
this seat (the 161.1/161.2 deferral being discharged).

Addendum (same seat, after the battery ran to COMPLETION): **the
deferred debt is discharged — the full battery is green at the REVIEW
seat on the settled post-edit surface.** `bash <node>/scripts/test.sh`
from the worktree root: exit `0` (read from the exit file, written by
the runner after the script returned), wall clock 1,924 s, log 4,640
lines with the unique `gate battery: all green` terminal marker as the
final line — matched LIVE by this seat's own bounded `tail -f | grep`
the moment it printed, not read post hoc — 84/84 evidence legs, all
unique; zero nonzero-FAILURES counters, zero tracebacks; log SHA-256
`6fb27d6be7bb12b9814697a8cc63b2cd65f983e798d2dc6864f3ba0cfe7d9b48`
(`tmp/review/161_3/test_battery.log`). Two seat-mechanics facts for the
record: (a) a FIRST battery launch at this seat was SIGTERM'd (exit 143,
log archived at `test_battery.attempt1_sigterm.log`, 1,541 lines, zero
failures observed) — root cause established at COMMIT: the PARENT's
compute sweep at ~11:51Z (its prefix glob matched this worktree; its
notice `BF1637A2`, ruled "re-run, not a red", concurring with the
activity row's `agent error (exit 143)` on the first REVIEW session) —
an external kill that also confirmed the standing mechanics fact that a
harness-tracked background task dies with its session; (b) the run that
landed was detached into its OWN
process session (python `start_new_session=True`; macOS ships no
setsid), immune to teardown, with the turn held alive by bounded
`timeout N tail -f | grep -m1` waits — the pattern that finally
discharges the named 161.1/161.2 killer. Post-battery restore per the
standing rule, re-executed after the run: the two Tschakaloff
`elapsed_seconds`-only tracked diffs `git checkout HEAD --` restored,
the un-ignored keyhole `mutation_results.json` removed BY HAND
(CONVERGE's adjudicated basis); the same restore had also been run
BEFORE the battery so its `wiki update` phase saw a clean tree — no
link-row sweep occurred (verified: no L315/L527 `_index.md` in the
diff). Gate state at close, each fresh at this seat this iteration:
wiki update+lint math (0 issues), memory lint clean, lint.sh exit 0,
the full battery above; settled tracked surface = exactly the two
intended edits (`routes/gap_a_mod8_branch_criterion/_index.md` +
`evidence/_index.md`), plus memory and the plan file on excluded paths.

Fingerprint token (computed after ALL writes, from the worktree root):
`04c653a334d4ceebd9127c80cc6c21c30968934f`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
