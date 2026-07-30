---
name: audits
desc: Attached-audit verdict ledger for the verifier's report and harness.
tags: []
sources: []
created: 2026-07-30T06:50:24Z
updated: 2026-07-30T06:50:24Z
---

# audits

- **EXECUTE candidate presented for attached AUDIT — L575:**
  `refuted-as-stated`. The canonical mathematical fence survived, but the
  pinned `evidence/util/gap_bound.py:24` necessity sentence says \(s_2\ge150\);
  exact certified-bracket arithmetic gives the attained \(J=2\) G2 threshold
  \(s_2=139\). Central rerun:
  `python3 harness/L575/statement_strength_attack.py --controls --repo-root .`.
  This is the product under audit, not the attached AUDIT verdict.

- **Claude Fable 5 (claude-fable-5), attached AUDIT.** 2026-07-30T06:58:19Z.
  Label `40.1`. Central product: `report/report.md` (header + independence +
  L575 parts (a)–(e), pre-adjudication verdict `refuted-as-stated`) with
  `harness/L575/`. Verdict: **SURVIVED** — not refuted by this pass, never
  "verified". Reasons, each from output produced fresh in this seat:
  (1) contract clause-by-clause: header block, four independence facts as
  command output, all 16 checklist modes filed item-by-item, three weakest
  steps re-derived (the (c)1 fence trichotomy, (c)2 run/carry/element laws,
  and (c)3 integer floors re-checked by hand in this audit), strongest attack
  exhibited with exact witnesses, (e) read from the live parent bytes;
  verdict words spelled in full everywhere. (2) Fresh reruns in
  `tmp/audit/`: `python3 harness/L575/main.py --repo-root .` exits 0 with all
  five legs PASS and figures matching the report (491,520 triples =
  442,380 + 49,140; caps 114@26/190@74/49/138@114; tail false@144 true@145;
  27 author PASS rows = 15 + 12); `--controls` prints exactly five
  `CONTROL FLIPPED` lines with the report's witnesses plus the explicit
  `CONTROL REJECTED AS DECORATIVE` for the plan's nonflipping `X*+1`
  mutation; both statement-attack runs reproduce the ±margins
  digit-for-digit and the 150→139 correction control flips. No leg passes
  regardless — each control names the input that makes it fail. (3) Byte
  confirmation from the pin, not the harness: `gap_bound.py:24` says
  "Theorem G needs s_2 >= 150" while lines 163–175 of the same frozen file
  compute the exact threshold 139 ("not a necessity"); `independent_caps.py:167`
  fires only at `>= 3^s(n+2^m) + 2^(s+m)`, one denominator lenient, as
  reported; parent ledger at `60088d04…`, SHA `54497dcb…`, zero
  `standing: stale` occurrences; extraction digests 5011c8c0/b4dc318c/3d3bb92b
  match. (4) The classification EXECUTE asked this seat to attack — filing
  the ROW as `refuted-as-stated` on a false pinned-artifact necessity
  sentence while the canonical proposition survived — is canon-consistent:
  the mission's row-1 brief places every "requires Y" sentence in audit
  scope, the verify checklist makes reproducibility notes claim surfaces
  with demotion on sight wherever found, and the report states the exact
  scope of what fell in its opening paragraph with no tier motion. Adjudication
  of repair-versus-demotion is the commissioner's, as the report itself says.
  No tracked-file label correction was needed (verdict not REFUTED; the only
  tracked surfaces are untouched corpus files).

- **Fingerprint (audited-state token), recorded after all writes:**
  `041d23e8310863fac747291ca3cb367b9050f7b4`, produced by exactly:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool3/.fractal/main.collatz.g0.verify_corner_pool3`
  (so the hashed surface is the tracked project diff — empty — plus the
  untracked `harness/` and `report/` files, memory and the node tree
  excluded).
