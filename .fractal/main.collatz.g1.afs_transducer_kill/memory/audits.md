---
name: audits
desc: |
  The node's REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and the
  audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-31T16:54:21Z
updated: 2026-07-31T16:54:21Z
---

# audits

Cadence re-anchor (credit-outage canon, `wiki/canon_friction.md`): the fleet
pause renumbered this node's run.iter labels `109.x -> 123.x` with unbroken
node continuity — entries labeled `109.1/109.2/109.3` below and entries
labeled `123.1+` are one ledger, one node, one chain; plans directory labels
map the same way.

## Entry: halving realizer correctness (109.1)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T16:53:01Z. Label: `109.1`.

**Central claim audited:** the candidate theorem package on the staged lead
`halving_realizer_correctness` — the raw five-state inverse relation, with
both tapes externally restricted to canonical `L_{3/2}`, has graph exactly
`{(⟨2n⟩, ⟨n⟩) : n ≥ 0}` (Lemma B), and the restricted halving function is
strictly right-sequential: a total 9-state deterministic transduction, no
final-output function, output delay exactly 2 and optimal (C3/C4).

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Refutation attempts at this seat: (i) re-derived by hand the inversion
congruence `2b − c ≡ a (mod 3)` (B1), the accepting-split telescope
`[in] = 2[out]` (B2), the uniqueness argument's all-zero-extension step (B3),
the terminal-carry analysis `c_m ∈ {1,2}` via `N_{m−1} = 1 ⟹ N′_{m−1} ≥ 2`
(A3), the terminal traces `1 —2/0→ 0`, `2 —1/0→ 1 —2/0→ 0` (11), and the C1
witnesses `⟨4⟩ = (2,1,2)`, `⟨8⟩ = (1,1,0,1,2)` — every one agrees with the
staged derivation; (ii) fresh full re-run of the staged `evidence/main.py`
at this seat (out-dir `tmp/review/main_out`, printed output read):
STATUS=PASS, P0–P7 all PASS with the recorded counts reproduced exactly
(68159 raw acceptances, gap counts {1: 15374, 2: 34626}, 639-byte 26-row
table, 345 orbit positions), all four mutation legs exit 1 naming their
intended predicate with computed details. The chain beneath the verdict:
ATTACK (candidate proof) → CONVERGE (all four claims HELD; strengthened to
strict sequentiality; independent 200000-exhaustive checker, 8 mutation
legs) → RESOLVE (full-depth re-walk; third independent implementation,
250000-exhaustive; byte-pinned re-runs) — stamps and model pins all verified
at this seat. Rung filed: tier-0 candidate proof awaiting independent
adversarial audit; no tier asserted beyond it; no breakthrough flag (concur
with both detached seats: program-opening rung, zero Collatz-facing content
by construction).

Fingerprint addendum: audited-state token
`5ee2fd82a38540eab9af28777d11e5fd2b6c740b`, computed after all filings,
label corrections, memory fold, and post-mortem landed (gate battery green,
tree quiescent). Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Entry: transducer carry sustainability (109.2)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T19:15:29Z. Label: `109.2`.

**Central claim audited:** the staged candidate package on the lead
`transducer_carry_sustainability` — the exact growth/deficit restatement of
L527 on the halving machine (D1–D3), the sound freed-carry top-window NFA
with the k=4 `11`-ban and the k=3..8 refinement chain (D4–D6), the exact
length-class/offset laws (N1/N2), the exact height-indexed relation (N3),
the pinned mean and mean-band wall (N4), the Sturmian rotation
identification (N5/N7), the `11`-exception set (N6), and the
bounded-discrepancy ceiling (N8).

**Verdict: REFUTED (statement strength, two named claims; core package not
refuted and filed at corrected statements).** The concrete defect, found at
this seat by counterexample: **the terminal cycle `1 ↔ 2` refutes N4 and N6
as staged.** (i) N4 stated "every orbit with `E → ∞` even passes has
`A_N → log_r 2`"; the orbit tail `… 2 → 1 → 2 → 1 …` has every even-pass
offset 1, so `A_N → 1 ≠ log_r 2` — under the conjecture this kills the
statement on EVERY positive orbit. The proof's step `x_t = x_0 (3/2)^O
2^{−E}` drops the map's `+1` (the very sign-site the lens prices): the
exact identity carries the factor `Π(1 + 1/(3 x_j))` over odd steps, whose
log-sum is unbounded on orbits visiting small values infinitely often and
is `o(E)` exactly when `x_t → ∞` (odd runs grow geometrically, so each
run's correction is `O(1/x_run_start)` and per-run starts dominate). N4 is
TRUE restricted to divergent orbits — all its consequence (the mean-band
wall) needs. (ii) N6's orbit-form statement ("consecutive even-pass
offsets 1,1 only at `4 → 2 → 1`") is refuted across the cycle's odd step
(source `x = 2` twice: offsets 1,1 at heights < 4, where the window
argument cannot bind); the proof proves the consecutive-halvings form,
where the exception set `{4}` is correct, and the cross-odd binding holds
at output height ≥ 4 (D5's original qualifier, which N6 wrongly claimed to
remove). Echoes of both defects sat in `_index.md` (desc + two statement
sentences), D6's realized-band sentence, and the route (G3) extension
draft; ALL corrected at this seat before filing — divergence and height
qualifiers restored, the cycle counterexample recorded in the derivation
as the fence witness.

**Not refuted by this pass (hygiene, not a tier):** everything else.
Refutation attempts at this seat: (i) fresh full re-run of the staged
`evidence/main.py` in scratch (`tmp/review/evidence_rerun/`, printed
output read): STATUS=PASS, Q1–Q6 PASS (1,225,991 growth steps; 3,193,745
realized window transitions; 1305 k=8 simple cycles), all four mutations
flip their named predicates, and the regenerated `window_automata.json`
digest reproduces `f9fc20d92306655b60a5c0b56fd7044ec63ed9a95e426149a8db27b7904d9d16`
byte-exactly; (ii) independent hand re-derivations at this seat, all
agreeing: N1's class recursion (checked at n = 4,5,6,7,8 against computed
canonical words), N2's threshold test (x = 2,4,6,8), N6's inequality
`(27/8) n + 19/8 < 4n ⟺ n ≥ 4`, D1/D2/D3's telescope-bounds-substitution
chain, W_4 = {1012, 0212, 2212} = ⟨5⟩,⟨6⟩,⟨7⟩, and the Sturmian coherence
of the forbidden set (slope α ≈ 0.2905 forces gaps ∈ {2,3}, isolated
3-gaps, ≤ 2 consecutive 2-gaps — exactly `{11,121,2222,2221222,
1221221221}`). The chain beneath: ATTACK (candidate proofs + exact NFA
compute) → CONVERGE (8 claims adjudicated, 7 HELD + 1 partial DOWNGRADE;
independent V1–V8 audit; N1–N5 new results) → RESOLVE (fourth
implementation S1–S6 ALL_PASS; corrected N3 k=6,7 forbidden lists with
CONVERGE's own raw log as corroboration; R1 k=9..14 probe; merged
final-form drafts) — stamps and model pins verified at this seat
(CONVERGE `claude-opus-5` = pin; RESOLVE `claude-fable-5` = pin; ATTACK
model-attribution gap carried as recorded). No breakthrough flag: the
Sturmian-limit identification (R1/N7) is the lead finding and is
computational evidence at exact computed caps; program infrastructure,
not a surviving kill candidate.

Fingerprint addendum: audited-state token
`f48d87f8fc6825b4cc791dd5e5a86f5c611f7e1d`, computed after all filings,
statement corrections, memory fold, and post-mortem landed. Battery state
at token time, stated exactly: the tracked-writing phases (ledger, wiki
update/lint ×3 roots, ledger --check, reflint, display-gate) completed
green at the battery's start; the battery's final phase (touched
evidence-leg FULL replay across estates — the touched set spanned foreign
estates because the wiki regeneration refreshed their pages) had run 37
legs, every completed one green in the log
(`tmp/review/test_battery.log`), and was TERMINATED at this seat before
the step boundary (background processes die there regardless; killing it
attached prevents a detached writer racing COMMIT), leaving the remaining
leg replays unexecuted — a named debt, discharged automatically at the
node-finish gate, which runs this same battery in full. Legs write only
gitignored `output/` homes, so the hashed claim-bearing surface is
quiescent (one foreign-estate write-home defect, L393
`wave_minima_probe_output/`, was deleted from the tree and flagged to the
parent before the token; tracked surface re-verified unchanged after the
termination). This node's own new leg was fresh-run green at this seat in
scratch with the artifact digest byte-reproduced (see verdict body).
Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Entry: through-length-12 Sturmian short-factor package (123.1)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T21:57:45Z. Label: `123.1`.

**Central claim audited:** the staged N9–N15 package on the lead
`transducer_carry_sustainability` — the exact lifted-phase engine with the
`+1` as nonnegative drift (N9); the height-fenced realized bans `121`
(≥ 10, exact source set `{6,10,16,24,26,40}`), `2222` (global), `2221222`
(global), `1221221221` (≥ 14, 30 low sources) with computer-assisted
complete finite residuals (N10–N13 + through-12 corollary); the uniform
certificate `g(w) >= G(m) > 0` with the fence `M(H) -> inf` (N14); the
unconditional subshift ceiling — on a divergent orbit every shift-limit
point of the offset word lies in the Sturmian subshift, so the
factor-forcing programme cannot kill L527 (N14.1, the lead finding); the
theta-interior lemma `0 < theta_k < 1` (N15.0) and the exact one-per-class
threshold-discrepancy set `{2 n_(k-1) : k >= 2}` (N15).

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Refutation attempts at this seat: (i) certificate arithmetic and exponent
identities re-computed by hand (`(63/62)^3 = 250047/238328 < 256/243`,
`19/18 < 2187/2048`, `94/93 < 531441/524288`, `(316/315)^10 < 2^27/3^17`,
`169/144 < 32/27`; `r^(3beta-5) = 256/243`, `r^(7-4beta) = 2187/2048`,
`r^(12-7beta) = 531441/524288`, `r^(10beta-17) = 2^27/3^17` — all agree);
(ii) N14's proof walked whole at this seat: the label-constraint
containment in `[0,1)` (all four inequalities), the intercept form
`q_i = u + c_i` reconstructed from `#1s = 2i - S_i`, the A=B exclusion via
irrationality, the four-case endpoint analysis with `t = beta - 1`
substitution landing every case on `±(N - k beta)`, `k <= m`, and the (4)
monotonicity argument; (iii) N9's five displays re-derived (the
`(3z+1)/2 = r(z+1) - 1` iteration, the class recursion
`n_(k+1) = r n_k + (n_k mod 2)/2`, the N2 threshold substitutions);
(iv) N10's chain re-derived at its labels (labels 1,2,1 give
`p_2 = p_0 + 3 - 2beta + d_0 + d_1`; the ban inequality
exponentiates exactly; residual bound `e_0 <= 12`, `x_0 < n_14 = 315`,
class values re-derived to `n_14`); (v) N14.1's finiteness argument and
N15.0's two 2-adic arguments (even runs strictly decrease `v_2`; all-odd
runs force `n ≡ 2^s - 1 (mod 2^s)`) re-derived; (vi) ONE fresh
computation at this seat: the fourth-implementation leg
(`tmp/resolve/promote/evidence/factor_package_check.py`) re-run to
`tmp/review/factor_package_rerun.log` — exit 0, STATUS=PASS printed, all
R-predicates green with content matching the records (residual sets
element-for-element; R8 exactly-one-per-class 2..24). Stamps: all three
records carry `123.1` on line 1; CONVERGE model `claude-opus-5` and
RESOLVE model `claude-fable-5` match the deployed step pins. The chain
beneath: ATTACK (re-established the inherited 109.3 draft independently,
strengthened P2 to hypothesis-free) → CONVERGE (opus-5, method-disjoint
instrument, all units HELD, U1–U6 new) → RESOLVE (digest-proved re-runs,
fourth implementation R1–R8, full hand-walks, N15.0 new lemma, grades all
WON). No disagreement found with any recorded verdict.

**N4 hostile walk (the plan's named line item): SURVIVED.** The filed
corrected N4 proof walked hostilely at this seat: the exact step identity,
the per-run geometric decay (`sum_i (2/3)^i = 3` gives the run bound
`1/(x ln r)`), runs `<= E + 1`, the Cesàro split (`D <= C_B + E/(B ln r)`
for every `B`, so `D = o(E)`), divergence consumed exactly once (run-start
values -> infinity), `E -> inf` via the all-odd-tail 2-adic exclusion, and
the terminal cycle as the necessity witness — all hold. One wording
looseness repaired at this seat (label-correction law): the consequence's
middle clause read as an unconditional interval statement but is
established and used conditionally on the divergent orbit's existence; a
one-line parenthetical was added to the filed text. The operative
conclusion (no mean-offset band can contradict an H1-TENDING deficit) is
unaffected.

Filing per `tmp/resolve/promote/FILING_MAP.md` follows this entry; the
evidence stamps flag (iteration constants inside two inherited legs) is
resolved per its recommendation: filed byte-identical for digest
continuity, tension noted to the parent at COMMIT.

Fingerprint addendum: audited-state token
`70a5e38e1d7adf9e294a87a329a99fdcd3c0882e`, computed after all filings
(four evidence legs digest-verified byte-identical, derivation N9–N15 +
evidence block, seven `_index.md` edits incl. the adopted OPTIONAL lens
sentence, two route-page edits, the N4 conditionality clarification, the
`1.049171...` display repair), the memory fold, and the post-mortem
landed. Battery state at token time: the full gate battery
(`scripts/test.sh`) ran to completion in background with exit 0 BEFORE
the final display repair (its display-gate phase had reported the
`1.049177` offender it tolerated); after the repair, `wiki update/lint
--path math`, `tools ledger --check`, and `tools display-gate` were
re-run attached — all green, display extinction passed with offending: 0.
No background compute running at token time; tracked surface quiescent.
Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Entry: boundary-hit/drift dichotomy package N16-N21.1 (123.2)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T23:54:32Z. Label: `123.2`.

**Central claim audited:** the staged N16–N21.1 package on
`transducer_carry_sustainability` — most load-bearing: N17.3 (a divergent
orbit hits the thin set `{2 n_(k-1)}` infinitely often IFF its tail is the
forward orbit of a boundary value revisiting `B = {n_j}` infinitely often)
and the lead finding N20 (the exit/hit phase pinnings make the boundary-hit
arm's deterministic obstruction a `||M alpha||` question about the one
explicit irrational — the exact congruence `(m+1) alpha + G == tau~_a -
tau_k (mod 1)`), with N16 (discrepancy = −drift + O(1)), N18 (drift ⟺
non-summable class occupancy), N19 (three-arm dichotomy), N20.2 (summable
`||M_l alpha||` on the hits+finite-drift overlap), N21 (drift arm forces
critically slow growth), N21.1 (deficit = height gain; H1-TENDING is
rate-free).

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Refutation attempts at this seat: (i) N20/E3's congruence re-derived by hand
from filed N9.2/N9.3 + N15/N15.0 (telescope, integer offsets, `-m beta ==
m alpha`, `t = 1 - alpha`) — exact, unconditional; (ii) N17.3's converse
attacked at its weakest joint: I verified independently that an odd
predecessor of `n_j` exists iff `n_(j-1)` is odd and then EQUALS `n_(j-1)`
(the even-`n_(j-1)` case forces `2 n_j == 0 (mod 3)`, killing integrality),
and that the only even-source ladder entry is the thin source `2 n_j`
itself — so i.o. B-visits force i.o. thin hits given finite climbs
(N15.0's index law); (iii) N21's contradiction step and time-counting
walked (injectivity gives distinct times; `W_k < k^(-2) s_k` a.e. would
summably bound `sum W_k/s_k`); (iv) ONE fresh computation at this seat:
RESOLVE's new leg `intercept_pinning_check.py` re-run to
`tmp/review/intercept_rerun` — printed output read: all 8 content
predicates PASS (E3 exact on 561 pairs; N21 deficit identity on 13,870
prefixes), STATUS=PASS, and the three mutation receipts inspected raw:
real subprocess returncode 1 each, with the mutated stdout showing exactly
the NAMED predicate flipped to FAIL (drop_plus_e3 → E3 only; theta_zero →
E1/E2; three_x_minus_one → N21) — no hardcoded boolean anywhere. Stamps:
all three records carry `123.2` line 1; CONVERGE model `claude-opus-5` and
RESOLVE model `claude-fable-5` match the deployed step pins. No
disagreement found with any recorded verdict; RESOLVE's three proof repairs
(the `a >= 2` applicability, explicit `C = 3/(M ln r)`, automatic guard
scope) checked and correct.

Filing per `tmp/resolve/promote/FILING_MAP.md` follows this entry, plus the
parent's mint grant (L606/L607) executed at this seat per its stated
conditions.

## Entry: arm-3 occupancy-residue pincer N22-N24.1 (123.3)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-08-01T02:18:18Z. Label: `123.3`.

**Central claim audited:** the staged N22–N24.1 package on
`transducer_carry_sustainability` — most load-bearing: N23 (no divergent
positive shortcut orbit has `sum_i d_i = infinity`; N19's drift arm is
EMPTY) with its strengthenings N23\* (`V_k < s_k/k^2` for ALL `k >= 4000`
on every divergent orbit, no drift hypothesis), N23\*\* (absolute uniform
constants: `sum d_i < 6001`, `|D_N| < 6003`, effective N20.2 `< 6033`),
N24/N24.1 (occupancy bootstrap; lifetime occupation below `V` is
`O(V^(1-eta))`, `eta > 1/81`), via N22 (Terras–Everett coefficient count +
L601 cylinder-residue pigeonhole) and the per-value no-dip/dip dichotomy.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Refutation attempts at this seat: (i) the N22 tilting count re-derived by
hand (weights `(3/5)^j (2/5)^(s-j)` sum to 1, increase in `j`; minimum on
the counted set at `j = 3s/5` gives count `<= B^s`, `B^5 = 3125/108`;
`197^5 = 296,709,280,757` recomputed digit-exact and
`3125*10^10 < 108*296709280757` checked, so `B < 197/100`); (ii) the
cylinder pigeonhole direction re-derived from L601's identity read LIVE
(`3^{O_s}(n-n') = 2^s(x_s-x_s')` with `3^{O_s}` odd forces
`2^s | n - n'`); (iii) the no-dip chain walked hostilely (product identity,
`Pi <= 2` via C6 with `su <= 1/2`, `n_(k+1) < 2n_k`, the 50th-power
exponentiation direction `50 O < 30 s` against C2); (iv) the dip side's
serve-radius bookkeeping (`j >= 1` because `T^0(y) = y >= n_k >= L_k`;
each low visit serves `<= s` start times; lifetime low capacity `< L_k` by
injectivity — divergence-conditioned exactly where the terminal witness
`1 <-> 2` fails it); (v) C1–C5 order-of-magnitude re-verification at
`k = 4000` in log2 (C2 holds with ~2400 bits of margin; C4: 1983 < 2339;
C5: 39.9 < 46.8) and the no-dip total split C3 + C4 summing to
`s_k/(2k^2)`; (vi) the quantifier collapse confirmed (the direct reading
`W_k < s_k/k^2` for all `k >= 4000` alone bounds `sum W_k/s_k` finite);
(vii) N23\*\*'s head/tail arithmetic (`~3999*3/2` head, `3/3999` tail) and
N24's constants (`r lambda = 597/400`, `(4/3)(597/197) = 796/197`,
`r^200 >= 2^100` iff `9^100 >= 8^100`) re-derived; the sharpness pair
checked in logs (`80 ln(200/199) = 0.401 < ln(3/2) = 0.4055 < 0.406 =
81 ln(200/199)`) — RESOLVE's citation repair (80, not 70) is correct;
(viii) ONE fresh computation at this seat: the staged exit-determining leg
`tmp/resolve/promote/evidence_util/occupancy_pincer_check.py` run fresh to
`tmp/review/leg_rerun` — printed output read: `STATUS=PASS`, P1–P11 all
PASS, all five mutations `FIRED:` naming exactly their intended predicates
(`entropy_q_low -> P1`, `theta_nine_tenths -> P3`, `theta_one -> P6`,
`sign_slack_one -> P7`, `residue_slack_zero -> P8`); (ix) staged legs
grep-checked for session-world tokens — clean. Stamps: all three records
carry `123.3` line 1; CONVERGE model `claude-opus-5` and RESOLVE model
`claude-fable-5` match the deployed step pins. The chain beneath: ATTACK
(candidate proof, 5-mutation driver) → CONVERGE (opus-5; all claims HELD;
N23\*/N23\*\*/N24/N24.1 added; one arm-2 follow-on FAILED with named
obstruction) → RESOLVE (fresh pass after a dead predecessor was archived
unadopted; independent third certificate; digest-proved re-runs; one
draft citation repaired). No disagreement with any inherited verdict.

**Breakthrough flag: ENDORSED at this seat** (rung stays candidate proof,
tier 0): the package is the route's first individual-orbit unconditional
exclusion — the recorded published frontier holds only almost-all
statements — and its `sum_l ||M_l alpha|| < 6033` makes N20.2 effective
with absolute constants. Caveat carried verbatim: no fresh independent
literature sweep by the detached seats; PLAN's survey is the recorded
basis. Root win-signal authorized by the chain (CONVERGE + RESOLVE + this
audit all green) per the seed's win-signal law; sent (`C97ED932`,
priority 8), parent mint-flagged (`092D1244`).

Filing per `tmp/resolve/promote/FILING_MAP.md` executed at this seat
(derivation blocks N22–N24.1 + lens section spliced with the staging
header stripped and one leaked staging heading retitled; ghost-verdict
section amended additively and retitled `(N16–N24.1)`; six evidence legs
under `evidence/util/` with index entries; lead `_index.md` pincer block +
derivation-link extension; route (G3) narrowing paragraph).

Fingerprint addendum: audited-state token
`9307ac08a5f96d7d3d5f5eff5fe381c0f5eeeacf`, computed after all filings,
the heading repair, the memory fold, and the post-mortem landed. Battery
state at token time, stated exactly: the tracked-writing phases (ledger,
wiki update/lint across roots, ledger --check, reflint, display-gate)
completed green in the background log
(`tmp/review/test_battery.log`); after the late heading repair,
`wiki update --path math`, `wiki lint --path math`, `tools ledger
--check`, and `tools reflint` were re-run attached — all green. The
battery's final phase (touched evidence-leg FULL replay, 78 legs in the
set vs branch base) had completed 24 legs, every one green in the log
(zero FAIL lines), and was TERMINATED at this seat before the step
boundary (background processes die there regardless; killing it attached
prevents a detached writer racing COMMIT) — the remaining leg replays are
a named debt discharged automatically at the node-finish gate, which runs
this same battery in full (the identical debt shape recorded at the
109.2 entry, discharged the same way). Legs write only gitignored
`output/` homes; the tracked surface was re-verified quiescent after the
termination (only this iteration's intended filings in the diff). This
iteration's own six new legs are `util/` legs outside the main.py replay
set; the primary was fresh-run green at this seat (verdict body), and all
six were re-run green post-scrub at RESOLVE. Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
