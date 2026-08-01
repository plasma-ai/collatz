---
name: audits
desc: Audit-seat verdicts on each iteration's central product.
tags: [verification]
sources: []
created: 2026-08-01T00:34:28Z
updated: 2026-08-01T00:34:28Z
---

# audits

## Claude Fable 5 (claude-fable-5) — Sat Aug 1 00:33:54 UTC 2026 — 143.1

**Central product:** the verdict-bearing report `memory/report.md` (with the
four disjoint reproduction legs under `memory/harness/lot_{w,k,d,e}/`)
delivering candidate package verdicts W/WSTAR refutation-failed, K/KAPPA
refuted-as-stated, D/DICHOTOMY refuted-as-stated, E/BUNDLE refuted-as-stated
on the four-lot docket frozen at `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`.

**Verdict: SURVIVED** — not refuted by this pass.

**Reason, from checks run fresh in `tmp/audit/`:**

- Contract: the sixteen mandated second-level headings are present in
  order; (a)–(e) present and labeled per lot; all sixteen checklist items
  (eight canonical modes + eight named patterns from
  `wiki/nodes/verify.md`) filed item-by-item per lot with not-applicable as
  a verdict; the two pointed-elsewhere disciplines filed outside (b);
  header block carries vehicle/branch/pin/rooted paths; independence
  section carries the four isolation facts, the empty subscription table,
  and the empty inbox-UUID list; verdict words spelled in full throughout;
  no tier assertion anywhere.
- Refutation exhibits verified against pinned bytes and re-derived by this
  seat's own hand: K — (VII′) says verbatim "the target is −ν(w), and the
  enemy's demand is that it be a non-negative *integer*" while the page's
  own Setting (`ν(w) = lim(−C_N 3^{−O_N})`, L601's convention) forces
  ν(w) = n ≥ 1 on a positive realizing seed (cylinder identity), so the
  target is sign-flipped; seed 1 gives −ν = −1. D — the route face (and
  the principal preamble echo) crosses BOTH place sets with the moving
  lattice `g_k·Z[1/6]²`, but every `g_k` is a `GL_2(Z[1/6])` automorphism
  (det `3^{a_k}/2^k` an R6-unit, inverse entries in Z[1/6]), so that
  object is constant while the principal Theorem B/C machinery defines the
  contentful S₂ object over `Z[1/2]` (`L_k := g_k R_{S_2}^2`); seed-3
  one-step witness checked by hand. E — the pinned SUPPLY-ZERO proof
  display `k_N < n/2^N + 1` is strict and fails at seed 2, N=1
  (hand-derived q_1=0, h_1=2=2^1, k_1=2=n/2+1, equality); the corollary's
  "equivalently iff eventually q_N is even at every odd letter…" drops the
  eventual-negativity condition of its own preceding clause — hand-checked
  w=1^∞: C_N=3^N−2^N, q_N=0, h_N=+1 forever, lock holds, unique realizer
  −1.
- Legs re-run fresh at their exact report commands with true exit-status
  capture: all four canonical runs exit 0 printing the stated sentinels
  and counts (W 240/239 margins 12/1 512/512; K 4096/4096, residues
  [255,511,1023,2047,4095], fixed seed −5; D 75 certificates; E seed-2
  equality + all-ones diagnosis); all four named mutations exit 1 printing
  their named failure sentinels — no leg is decoration. (An initial
  "exit 0" reading on two mutations was this seat's own pipeline artifact
  — `$?` after `cmd | tail` — corrected by re-running with direct status
  capture; the harness behavior was correct throughout.)
- Disjointness datum verified at the pin: wave5 K harness is a
  common-denominator/closed-multiplicity route and wave5 D harness a
  Minkowski residue-box `Fraction` scan, exactly as the report names them;
  the new K leg enumerates input residues through the forward integer
  cylinder recurrence with modular inversion, the new D leg does
  localization-unit/ideal arithmetic with no minimization — no shared bug
  class. Drivers are stdlib-only, exact integer/`Fraction` arithmetic, no
  float tokens, no frozen-code imports.
- (e) readings verified against the live ledger at this seat: L260 tier 2,
  L577 tier 1, L31/L146 tier 1, L683 tier 2 (live row supersedes the
  commissioning datum's tier 1 — the report says exactly this), L600/L601
  tier 0 handled as conditions with the dual reading filed on K's (VI).
- Isolation re-read from command output at this seat: merge-base still
  `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`; pin resolves as `commit`;
  worktree carries only the node's own untracked seed; subscriptions and
  inbox both empty. `wiki lint` on memory: no issues.

W's refutation-failed rests on exhibited attacks (boundary-margin algebra
re-derived by this seat: `3D_{j+1}−5q_j−4 = q_j+6j+2 > 0` and
`5a ≥ 4q_j+6j+2`; the short-guard mutation shows the guard law is
load-bearing), not on agreement.

**Audited-state fingerprint (recorded last, after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
claim-bearing corpus surface carries no tracked diff and no untracked file
outside the excluded node tree. Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave7/.fractal/main.collatz.research.verify_wave7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave7/.fractal/main.collatz.research.verify_wave7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(run with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave7/.fractal/main.collatz.research.verify_wave7`)
