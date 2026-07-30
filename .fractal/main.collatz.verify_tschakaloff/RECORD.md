# Tschakaloff audit record

- Verdict-bearing report: `REPORT.md`, final line after the `Independence`
  section.
- Independent attack inventory and ordering proof: `attack_list.md` and
  `attack_list.freeze` (pre-audit commit `b0b38b50`).
- Structurally disjoint keeper leg:
  `harness/verify_tschakaloff.py`.
- Exact rerun and deliberate failing inputs: `harness/README.md` and
  `REPORT.md`, “Structurally disjoint reproduction leg”.
- Frozen-evidence reruns and per-leg failing inputs: `REPORT.md`, “Named
  check 6 — frozen evidence, printed outputs, and failing inputs”.
- Execute-side self-check (detached seat, recorded before the attached
  audit ran): `memory/audits.md`, entry
  “claude-fable-5 — 2026-07-30T14:22:28Z — 52.1”. Its fresh artifacts are
  under `tmp/audit/`.
- Attached report audit: `memory/audits.md`, entry
  “claude-fable-5 — 2026-07-30T14:34:07Z — 52.1 (attached AUDIT seat)”,
  verdict SURVIVED; its fresh reruns are under `tmp/audit/` (including
  `keeper_fresh.stdout`).

The report is contract-complete through parts (a)–(e) and Independence. The
attached audit did not refute it. The final math-wiki, reference, ledger,
frozen-evidence, and disjoint-harness gates all printed their required
results; only the authorized local commit, radio announcements, and node
finish remain.
