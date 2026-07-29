---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict, reason, and the
  audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T13:44:34Z
updated: 2026-07-29T13:44:34Z
---

# audits

One entry per iteration, appended by REVIEW; each entry takes exactly one
later addendum (the audited-state fingerprint).

## 4.1

Model stamp: Claude Fable 5 (`claude-fable-5`), effort xhigh — the attached
REVIEW seat.

Timestamp: 2026-07-29T13:43:59Z

Central claim audited: **both pointwise deciders of the posed forced-window
composite are dead — the local L557/3^q route by scale (A5: for a short run,
3^tau < 2^j, so every representative lies below the block and no windowed
minimum bound of any strength can contradict the endpoint inequality), and
the global D7b route by anchor coincidence (C1: the window minimum is
attained at r = 0 and IS the orbit datum h_n < 2^{j+1}, so the pinch's two
sides are one integer, and the family as specified contains 37 tuples
realized by convergent orbits) — hence the plan's TARGET (one-gap reduction
on the tier-1 band) is refuted, and the surviving requirement is a
non-finitary, divergence-only family cut (C5).**

Verdict: **SURVIVED** — not refuted by this pass.

Reason, concretely: (i) I walked A5's argument independently — tau <= d-1 <
log2 j for a short run's subword, and the doubling induction 3^{r+1}/3^r =
3 < 4 <= 2^{2^{r+1}}/2^{2^r} anchored at 3 < 4 gives 3^tau <= 3^r < 2^{2^r}
<= 2^j; the maximal-beta form follows in one line. Sound. (ii) I walked C1 —
under D7b's own no-wrap hypothesis (D21) the window representatives 2^r h_n
strictly increase, so the minimum sits at the anchor r = 0 and equals the
orbit's own datum; the intended contradiction is definitionally absent. I
probed the one candidate crack — whether GPW-DIV's "sufficiently late"
qualifier could cut the 37 convergent witnesses out of the family — and it
does not reopen the route: clause 1 is per-event and kills the pinch at the
divergent orbit's own events regardless of the cut. (iii) Fresh re-run,
this session, in `tmp/review_scratch/`: `c1_c4_rerun.py` (digest
e90e4659..., byte-equal to `converge/promote/main.py`) printed all nine
`[PASS]` lines and `all C1-C4 checks passed` — C1's three lines (53/53
min-at-anchor; largest h/2^{j+1} = 0.9341; 37 convergent witnesses) match
the convergence record's quotes exactly, judged from my own printed output.

Chain integrity: all three records carried the current `4.1` stamp;
CONVERGE's and RESOLVE's model stamps match the deployed step pins
(claude-opus-5, claude-fable-5); ATTACK's served model verified by CONVERGE
against the codex rollout (gpt-5.6-sol, no drop). No record failures this
iteration.

Scope notes: A1–A10 verdicts and C1–C5 are CONVERGE's and were re-verified
by RESOLVE (byte-identical instrument re-runs plus argument walks); RESOLVE's
RES-1..RES-4 land at candidate-proof rung with exhaustive finite evidence
(`res_checks.py`, 20 PASS, including two self-corrections recorded with
their falsifying runs). One recorded discrepancy stands harmless: CONVERGE's
quoted `main.py` summary line says "C1-C3" where the script on disk (digest
matched) prints "C1-C4" — a cosmetic pre-final-edit capture; every
substantive PASS line is byte-identical. Nothing in the product claims an
unconditional divergence kill; no tier above 0 is asserted anywhere in the
staged drafts; L581–L584 remain unspent.

**Fingerprint addendum.** Audited-state token:
`f8fe9a2d6f974c3ab8845e1015ab43230889a0c8`, computed after all REVIEW
writes (filings, door frontier, roadmap, label corrections, memory fold,
post-mortem) with the exact command:

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 4.2

Model stamp: Claude Fable 5 (`claude-fable-5`), effort xhigh — the attached
REVIEW seat.

Timestamp: 2026-07-29T17:16:36Z

Central claim audited: **RESOLVE's FINDING R2 — clause (ii) of the
windowed_minimum_bound door bar is a theorem at width W+1: on every positive
T-orbit that is not eventually periodic, with T_W infinite (CT_W), the
supercritical count satisfies limsup_{N∈T_{W+1}} ν(N) = ∞, hence
limsup_{N∈T_{W+1}} S(N) = ∞ and the strict candidate Ψ^{sc}_{r,W+1} fires —
divergence consumed exactly once through L326(iii) (tier 1); the DIV-face
kill thereby reduces to clause (iii) (SC_HIRC at width W+1) alone** — with
the subsidiary adjudication that RESOLVE's FINDING R1 correctly refutes
CONVERGE's claimed MIN-GAP ⟺ clause (ii) equivalence.

Verdict: **SURVIVED** — not refuted by this pass.

Reason, concretely: (i) I walked the R2 proof independently at every step:
Lemma 0 (an all-even tail is a strictly decreasing infinite sequence of
positive integers; even steps halve A, so tame times propagate to odd tame
times); Lemma 1's maximality argument (the last time above 2^{W+1} must step
by 1/2 — a 3/2 step contradicts lastness or overshoots the tame arrival —
landing in (2^W, 2^{W+1}] exactly); the exhaustiveness of the three case
families on the bounded sequence (a_i); case 1b's uniformity (ε = L/10
separates L+ε from (3/2)(L−ε)); and case 2b's single divergence consumption —
L326(iii)'s argmax bound grows like p^{8/9} while R at any fixed time is
finite, so limsup R = ∞, the A=R bridge at odd points holds by the identical
factorization, and the crossing lemma converts CT_W plus unbounded A into
infinitely many visits to T_{W+1}\T_W. Distinct values on an integer orbit
that is not eventually periodic (a repeat closes a cycle) license
L326(iii). Sound.
(ii) I adjudicated the R1 disagreement myself from the logic: T2
(S ≤ B on T_W ⇒ ratio ≤ 3B) is ¬σ ⇒ ¬ρ, the contrapositive of
ρ ⇒ σ — CONVERGE's "both directions" displayed one implication twice; the
mechanical schedule (ratio < 9 bounded, S → 1658.2 along record highs,
V1/B1–B3) refutes the converse at word level. RESOLVE right; CONVERGE's
equivalence claim refuted as stated; MIN-GAP ⇒ (ii) survives.
(iii) Fresh re-run, this session: `resolve_checks.py` printed 15/15 [PASS]
and OVERALL PASS, exit 0, including both mutation controls firing (MC1
narrow-band crossing failure witness (1,0,1,2); MB1 non-record deficient-ν
endpoint N=3) — the crossing lemma, term bounds, harvest recursion, L325(c)
bridge, and schedule regeneration all reproduce under my own run. Numbers
match RESOLUTION.md's quotes exactly.

Chain integrity: all three records carried the current `4.2` stamp;
CONVERGE's and RESOLVE's model stamps match the deployed step pins
(claude-opus-5, claude-fable-5). ATTACK's served model is NOT VERIFIED
(the activity row carries no model column — CONVERGE's recorded gap; the pin
is codex/gpt-5.6-sol); recorded as a chain gap, not a record failure — the
stamp discipline the records could carry, they carried.

Scope notes: CONVERGE's own two attack passes are self-superseded inside its
record (pass 1 vacuous on the face; pass 2 BURN — re-derivation of
L326/L259/L325(a)(e) at weaker constants, caught by its own SENTINEL
re-read and booked honestly); the surviving CONVERGE product is the three
design fences F-A/F-B/F-C and the C2b mechanism-empty consumer note, all
standing on cited tier-1 rows. ATTACK's C1–C5 hold at their rungs per
CONVERGE with my spot-checks; C1 is tautological by F-A (ATTACK said so
itself); the HIRC/1IRC honesty (restatement vs overstrong) is right.
R2's theorem is labelled candidate proof awaiting adversarial audit,
tier 0 — no higher rung is asserted anywhere and none is earned by this
in-thread pass; the fresh-context verify leg is staged below. L582–L584
remain unspent; L581 is spent by this REVIEW's filing (the mint decision
is movement two's, recorded there).

**Fingerprint addendum.** Audited-state token:
`f2049f8063d19c58cfbd77c25274736c464f14a8`, computed after all REVIEW
writes (the L581 filing, the door program record, the map flips, the g0
repair, the ranking, the grave, the reopening-condition strengthening,
label corrections, memory fold, both post-mortems) with the exact command:

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
