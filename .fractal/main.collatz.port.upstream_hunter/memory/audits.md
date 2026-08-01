---
name: audits
desc: REVIEW's audit ledger — one entry per iteration; central claim, verdict, reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-31T21:58:30Z
updated: 2026-07-31T21:58:30Z
---

# audits

## 127.1

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Fri Jul 31 21:58:30 UTC 2026.

**Central claim:** the integrated integrality-floor lead (staged at
`NODE/tmp/attack/integrated/integrality_floor_sufficiency/`) carries a
certificate-carried conditional chain K^s ⇒ K ⇒ Collatz at the
candidate-proof rung — CERT-A (K0 ⇒ kill L526, riding L260 tier 2),
CERT-B (K1 ⇒ kill L527 ∧ kill L528, self-contained cylinder lemmas),
CERT-C (K^s ⇒ K, forward rotation identity), pillar conclusion through
L315 tier 2 — with green unified evidence (five blocks, 13 planted
mutations all dying) and honest floor language (15/37 recorded as an
attained upper bound only, 2/5 the staged floor).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete: (a) I re-derived the rotation identity (12) by hand in
both letter cases (1100→1001: 2·11 = 3·5+7; 0011→0110: 20 = 2·10) and
walked CERT-A/B/C's every step against the live ledger rows (L260, L315
re-read this step, both proved tier 2); (b) I hand-walked the 001101
residue cycle (18→9→23→16→24→12→18, spread 15, KH1 margin 1, KH1♯ margin
0) confirming the 15/37 upper-bound datum; (c) my own independent script
(`NODE/tmp/review/my_independent_check.py`, written from the page's
definitions, no inherited code) passed on all words p ≤ 14: rotation
identity everywhere, Δ|c_w exactly on trivial words, KH1 with min margin
1 at (4,2,7,0011), twin cycles' zero residues with carries 1/5/2363 and
realizers reproduced — exit 0, printed output read; (d) fresh re-run of
the byte-identical unified battery in my scratch
(`NODE/tmp/review/rerun/`, digests ce304bca…cafc49 / 8bfd69f3…c29b9f
matching the integrated originals): exit 0, PASS on all five blocks and
all 13 mutation deaths, printed output read in full.

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.1` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin. RESOLUTION.md's verdict:
FILE (spot-checked — see V1/V7 there; my audit concurs). CONVERGE Claim
10 DOWNGRADED (delta-record completeness) — confirmed by RESOLVE V7.3,
missing fourth patch staged at `NODE/tmp/resolve/repairs/`; not a filing
gate. §8b (k2_stratum) DEFERRED to next iteration per RESOLUTION.md.

**Addendum — audited-state fingerprint.** Token `78211a05490027bc9a449e5f44773398e5b9ac2c`,
computed after the filing, label corrections (none needed), memory fold,
and post-mortem were on disk. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the generated-view normalization of the filed pages
(path-style H1s, generator link rows, `updated:` stamps) is part of the
hashed surface and matches the corpus convention verified against three
neighboring leads; the node gate battery (`scripts/test.sh`) re-runs
evidence legs whose outputs are deterministic and byte-stable, so its
completion does not move this token.

## 127.2

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Sat Aug 1 00:15:02 UTC 2026.

**Central claim:** the merged staged estate at
`NODE/tmp/resolve/merged/anchor_coordinate_sufficiency/` carries the
family-2 candidate K_anchor = K_A ∧ K_C with a certificate chain at the
candidate-proof rung — CERT-D (K_A ⇒ kill L527 ∧ kill L528 via Lemmas
F/B1 riding L325/L683/L647-MASTER tier 1), CERT-E (K_C ⇒ kill L526
riding L260 tier 2), pillar conclusion through L315 tier 2 — UPGRADED to
an author-recorded equivalence by §10 (Lemmas G/H/I: bounded anchor
forces a positive divergent realizer; K_C ⟺ L526; L527 ∧ L528 exhaust
divergence), with green merged evidence (10 checks, 23 planted mutations
fail-closed); beside it the k2_stratum graft estate (pure insertion,
18-mutation battery) closing the standing thread.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete: (a) I hand-walked the load-bearing steps from the
page text alone: the exact one-step identities (F4) and their telescoped
(F2); B1's no-wrap window (2^{N_j} > (n+1)P_∞ forces 0 < x_{r_j} <
3^{D_j}, so the anchor IS the least representative) and the exact
display Φ_j = (n+1)P_j − R_j^{-1}; Lemma G's split (10.1)/(10.2), the
class-coincidence seed argument, the nonpositive-invariance floor
ν_j ≥ 1 with Γ_1 ≥ 1/3, the increment identity (10.4), and the
pigeonhole on nested cylinders; CERT-E and Lemma H's converse — all
reproduce. (b) I verified Lemma I symbol-by-symbol against the LIVE
L527/L528 rows (read this step): the forbidden properties are exact
quantifier negations (¬P = Q), so P ∨ Q is a tautology; both rows'
"no divergent positive T-orbit has…" shape licenses CERT-D's vacuous
kill; L529's row fixes divergence as T^k → ∞ exactly as R6 cites.
(c) Fresh byte-copy re-run of the merged battery in my scratch
(`NODE/tmp/review/rerun/`, main.py digest 65890984…f527 matching the
filing manifest): printed output read — 10 PASS check lines, 23
`PASS mutation … died` lines, `PASS mutation_audit`, results.json
BYTE-IDENTICAL to the staged output. (d) Merge provenance audited:
diff of the merged page vs ATTACK's staged page is exactly the declared
repair set (R1/R2/R3/R6 + frontmatter/status reconciliation) plus the
§10 append — RESOLVE's "pure additions" phrasing is loose (4 lines
replaced) but every replacement is declared; no silent alteration.
(e) RESOLUTION spot-check: k2 graft placement re-diffed against the
CURRENT pen — pure insertion (0 deleted lines; hunks 603a/604a), and
evidence/_index.md changes exactly the two declared lines (p≤22→p≤24,
thirteen→eighteen).

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.2` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin. RESOLUTION verdicts: FILE
on both legs; my audit concurs. The iteration's lead finding (CONVERGE's
equivalence, RESOLVE-verified with seam R6 closed) carries at exactly
its recorded value: a sharpening of the lane's own tier-1 machinery
(L647 mechanism (a) credited as prior art on the page), not a new-kind
result. Plan-level correction confirmed: the 127.2 plan's bar-4
weakening-loop line is refuted — §10 proves no strict weakening in that
shape retains sufficiency.

**Addendum — audited-state fingerprint.** Token `b3262d42a04b9bd2d63f778900d402e6f925a9f3`,
computed after both filings (manifest hash-verified pre- and post-copy),
the generated-view regeneration (`tools ledger` no-op; `wiki update
--path math` added the new lead's index link row and normalized the new
page's `updated:` stamp and evidence link-row desc — verified pure
generated-view normalization by diff against the merged source), the
in-place green proofs (anchor: 10 checks + 23 mutations PASS,
results.json byte-identical; k2: 5 checks + 18 mutations PASS, exit 0,
results.json byte-identical to filed output), gates (ledger --check,
reflint, wiki lint math/memory all exit 0), the memory fold, and the
post-mortem were on disk. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the full node gate battery (77 touched legs vs the
main merge-base) was launched this step and STOPPED at 25/77 legs with
zero failures (only expected `[ok ] control` probe deaths) to avoid a
detached writer racing COMMIT's staging; both legs THIS iteration filed
were instead re-run to green in place directly (the claim-bearing
checks). Evidence outputs are deterministic and byte-stable, so the
partial battery moved no tracked file — `git status` re-verified stable
at exactly the filing surface before the token was computed.

## 127.3

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Sat Aug 1 02:15:14 UTC 2026.

**Central claim:** the merged staged estate at
`NODE/tmp/resolve/merged/coset_minimum_descent_sufficiency/` carries the
family-3 candidate K_cmd (carry-shifted coset-minimum descent: ∀z ≥ 3
∃N ≥ 5 with nonexceptional two-rung reading, decoded word w, conductor
D = 2^N − 3^k ≥ 3, base b = 3^k z + c_w = 2^N y, gcd(b,D) = 1, and an
exact lift y = 2^h m_D(b) with m_D(b) < z) at the candidate-proof rung —
Lemmas D/P (two-rung + parity-cylinder decoders, re-derived on-page),
Lemmas X/S (exact-lift descent + strong induction), CERT-CYCLE/G1/G2
killing the live L526/L527/L528(+L529) statements vacuously-or-directly,
pillar conclusion through L315 (tier 2, sole load-bearing import) — with
the §10 converse making K_cmd candidate-equivalent to Collatz, the
§§11–12 normal form (Lemma M: coset minima odd; Lemma NF: (K2) ⟺
m_D(b) = odd(y) < z with h = v_2(y) forced; Corollary B: the certificate
engine is the classical Terras-1976 stopping-time criterion, the coset
clause a target restriction; K_B refuted by parity at z = 3), the §8
novelty repair naming that classical vehicle, and green merged evidence
(8 check families + aggregated second leg; 18 + 10 planted mutations
fail-closed).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete: (a) I hand-walked the load-bearing steps from the
merged page text alone: Lemma D's collision threshold re-derived (the
+1-shift on the bridge numerator X(z) = [−3z]_M wraps to X + D exactly
when X < M − D = 3, giving z ≡ 0, 5, 10 mod 16 with anchor numerators
0, 7, 14 against threshold 5, so the anchor keeps only {0,1}); Lemma P's
carry (c_110 = 5 via both (1) and (2)) and the affine identity on
z = 3 (3→5→8→4 = (27·3+5)/8); Lemma X's h genuine halvings from the
integer equality; Lemma S's bases; Lemma C's b = 2^N and
D = 3^k(z−1)+c_w; Lemma M/NF; the K_B parity refutation. (b) I verified
the pillar seam against the LIVE ledger rows read this step: L315's iff
(C-side left, three T-side kills right, used right-to-left only), L526's
{1,2}-cycle statement, L527/L528 quantifying only over divergent orbits
(vacuous under Lemma S), L529 direct — all match the certificate legs
exactly; cited tiers match the live ledger throughout. (c) Fresh
byte-copy re-run of the merged battery in my scratch
(`NODE/tmp/review/rerun_127_3/`, main.py digest 4a9aac7f…8567 and
normal_form.py b7b52483…8455 matching the merged sources): exit 0 twice,
results.json sha256 1d20fdb8…d74 both runs — byte-identical to RESOLVE's
two recorded merged runs (four identical runs total); printed payload
read (18/18 + 10/10 mutations fail-closed, decoder only_double_fiber
[0,1] over 131,040 residues, case split 18,609 A / 1,829 confirmed B /
9,339 undecided-never-witnesses, corner exact-vs-truncated). (d) My own
independent script written from the page's definitions alone
(`NODE/tmp/review/` heredoc, no inherited code): the smallest case-B
rung z = 7, N = 7 fully re-derived (word 1110100, k = 4, c = 73, D = 47,
y = T^7(7) = 5 by forward orbit, coset of b enumerated directly, minimum
5, non-principal, descent 5 < 7); K_B's z = 3, 4, 5 odd-parts-below-seed
= {1} confirmed to height 60; the (84,53) corner by pure integers; and a
FRESH Lemma C instance neither record exhibited — z = 27 (t = 70,
N = 72, k = 42): b = 2^72 exactly and D = 3^k(z−1) + c_w confirmed.

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.3` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin; ATTACK model attribution
unavailable from step rows (CONVERGE's recorded gap; not inferred).
RESOLUTION verdict: FILE — my audit concurs. CONVERGE's C1–C6 all HELD
with precisions I confirmed are now carried ON the merged page
(orbit-freeness as vocabulary fact; (K1) redundancy; twin-test
non-discrimination; stopping-time novelty repair). Breakthrough flags:
none, concurring with both records — the honest headline is the normal
form + classical-vehicle identification (clarifying, not a new kind).
The weakening loop on this family: closed downward by §10, blocked
upward at K_B by Lemma M's parity; usable predecessors (large-z or
height-bounded variants) recorded as outlook, not built.

**Addendum — audited-state fingerprint.** Token `4f55e4129663af59a58ffe5d7cbfa60bd86f4475`,
computed after the filing (estate copied hash-verified: page
f9ab6366…9871, main.py 4a9aac7f…8567, normal_form.py b7b52483…8455),
the hyphen-dangle lint repair on the filed page, the generated-view
regeneration (`wiki update --path math` added the new lead's parent
index link row; `tools ledger` no-op — no claim row touched), the
in-place green proof from the filed location (system python3, exit 0,
18/18 + 10/10 mutations, results.json digest 1d20fdb8…d74 identical to
all prior runs, output git-ignored per the fleet-wide
`**/evidence/output/` rule), gates (ledger --check, reflint,
display-gate 5,327 files 0 offending, wiki update+lint clean on math/
wiki/helm and memory), the memory fold, and the post-mortem were on
disk. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the full 80-leg touched-evidence battery was NOT run
end-to-end (127.2 precedent — a long-running battery racing COMMIT's
staging is the recorded hazard); the global gates ran green in full and
THIS iteration's claim-bearing leg ran green in place from the filed
location. Evidence outputs are deterministic, byte-stable, and
git-ignored, so no tracked file moved after the token — `git status`
verified at exactly the filing surface (leads/_index.md modified, the
new lead directory untracked, plus memory/plans outside the hashed
surface). Completion outlook per the plan: send the p7 landed-candidate
radio and weigh `fractal node finish` — requirement 1 is satisfied
three times over and the seed-corpus queue is empty.

## 127.4

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Sat Aug 1 05:39:33 UTC 2026.

**Central claim:** the close-out state the plan demands is on disk —
HEAD (`de936277`, the purge commit landed at PLAN) is byte-identical to
the last pre-junk commit `bc6e647d` across the ENTIRE worktree; the full
node gate battery is green on this exact commit (exit 0, 80 evidence
legs, `gate battery: all green`); completion requirement 1 stands
satisfied three times over (three families filed on the L315 ladder,
three p7 landed-candidate radios in the sent log); the iteration's
remaining docket is requirement 2 ceremony only.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete, all from my own commands this step with printed
output read: (a) `git diff --name-only bc6e647d HEAD` → zero paths
(whole tree, not just `math/`), and `git show --stat` on
`dc55e9ce`/`de936277` prints the exact inverse pair (+25615/−1 against
+1/−25615 on the same 46 files); (b) I recomputed the attack-artifact
digests — `gate_battery.log` and `gate_meta.txt` reproduce
`artifact_manifest.txt` byte-exactly, `post_cleanup_tracked_diff.txt`
hashes to the SHA-256 of the empty string (verifiably empty, not
reportedly empty) — and read the log directly: `gate battery: all
green` exactly once at line 4949, 80 `=== evidence leg:` rows, all
three of this lane's filed legs among them, `gate_exit_code=0`,
`wall_clock_seconds=2495`; the `set -euo pipefail` + terminal-echo
structure makes the log self-certifying (CONVERGE's V3 argument,
re-walked); (c) the battery was independently reproduced by CONVERGE
(2417.05 s, identical 80-leg set diffed, exit 0) — two full green runs
on this commit, so I did NOT run a third (deviation from the generic
REVIEW test.sh instruction, deliberate: both records instruct against
it — a third run costs ~40 min and re-manufactures the `final_output/`
residue whose purge is this iteration's central claim); instead I ran
the six-gate global prefix fresh myself at 05:38Z — `tools ledger
--check` (`lemmas.md is up to date.`), `tools reflint` (`No reference
issues found.`), `tools display-gate` (`files swept: 5328 … offending:
0`, the clean-tree denominator), `wiki lint` on math (`No issues found
(537 notes)`, the clean-tree count), wiki, helm (`No issues found.`) —
six for six, exit 0, printed output read; (d) the sent log read this
step carries the three p7s (65B4BFD0, A69A115A, 5C415763) and
CONVERGE's parent-owned-findings radios (6BA6DB36, 3FDECFA5, 04C87BC6,
7200F2A9, A9345068) — nothing left unradioed.

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.4` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin; ATTACK model attribution
unavailable from step rows (CONVERGE's recorded gap — the activity
schema carries no model column; not inferred). The iteration's two lead
findings are CONVERGE's, at `Computational evidence`, adopted at
standing: the `dc55e9ce` payload reconstructed to the file
(36 driver outputs + 9 wiki-manufactured `_index.md` + 1 induced index
edit, three independent counters closing exactly) and the fleet-wide
`.gitignore` under-coverage (18 of 130 `math/` output dirs escape; 13
law-conforming nested-probe homes, 5 illegal home names) — both
parent-owned, both radioed, the staged repair
(`tmp/converge/promote/evidence_output_home_repair/STAGED_EDIT.md`)
carried at recommendation ESCALATE, deliberately NOT applied by this
seat (shared repo-root config + four of five renames under leads this
lane does not own). No mathematical claim was posed this iteration (the
plan's lens-inapplicable declaration, endorsed by CONVERGE V15): no new
rung, no tier language beyond the citations verified in CONVERGE V10
(fourteen rows, zero over-claims against the live ledger).

**Addendum — audited-state fingerprint.** Token `62a08465c1fd9e6da2a272ab640056bcd2286372`,
computed after the memory drain was applied (12 edits to status.md,
byte-identical to RESOLVE's simulated preview), the optional
present-tense touch-up landed on the coset page (line 55, "will be
stated" → "is stated" — the only tracked non-memory delta this
iteration adds beyond the already-committed purge), the wiki gates ran
green on both roots (`wiki update`/`lint` memory: 1 link desc
regenerated, no issues; `wiki update --path math`: nothing to update;
`wiki lint --path math`: no issues, 537 notes; `tools ledger --check`:
up to date; `lint.sh` exit 0), and the post-mortem was appended to the
plan. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the battery is confirmed twice this iteration (ATTACK
2494.76 s + CONVERGE 2417.05 s, identical 80-leg sets, both exit 0);
per the plan's own fallback branch (measured wall-clock 41.6 min > the
20-min gate) do NOT run it a third time — a third run re-manufactures
the parent-lead `final_output/` residue. Re-run the global-gate prefix
only (REVIEW ran it green at 05:38Z on this exact surface), verify this
token byte-for-byte, commit, post the outbox line (p4, no new p7 owed;
saved queue verified empty), and `fractal node finish` with the plan's
stated reason. If any `final_output/` residue appears in the interim:
`rm -rf` it before staging — never `wiki update` over residue (it
adopts the junk; CONVERGE V14).
