---
name: theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify
desc: |
  Adopted keeper harnesses from two fresh-context whole-row
  verifications of L247, both charged to refute, both
  refutation-failed. Historical-pin legs: author-route rerun, a
  disjoint forward-affine route, adversarial backward-lemma attacks.
  Gate B legs at the repaired bytes: backward algebra, exhibit
  fixtures by an affine primitive, the T/C fence, gamma orientation
  with the +1 sign-site mutation, a disjoint forward route. Exit
  0 = all legs green.
tags: []
sources: []
created: 2026-07-27T14:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/_index|..]]

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/README.txt|README.txt]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247_backward_algebra.py|l247_backward_algebra.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247_disjoint_forward.py|l247_disjoint_forward.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247_fixtures.py|l247_fixtures.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247_gamma_sign.py|l247_gamma_sign.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247_tc_fence.py|l247_tc_fence.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/l247lib.py|l247lib.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/leg_a_author_rerun.sh|leg_a_author_rerun.sh]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/leg_b_forward_affine.py|leg_b_forward_affine.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/leg_c_lemma_attacks.py|leg_c_lemma_attacks.py]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/report.txt|report.txt]]: ...

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L247 statement at frozen pin
`9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`, reading committed bytes only
(`git archive` from the pin, never a working tree). Adopted here
verbatim by the commissioning manager, with one location-adaptation in
`leg_a_author_rerun.sh`: the repo root is resolved via
`git rev-parse --show-toplevel` and scratch goes to a temp directory
where the seed layout used node-dir paths. The graded report is
preserved beside the legs as `report.txt`; it, `README.txt` and the
docstrings of `leg_b_forward_affine.py` and `leg_c_lemma_attacks.py`
are the verifier's documents, edited in place under convention 9 to
name the author branch and the verification vehicle by role and to
reduce the report's independence section to its facts (the
no incoming-message subscriptions, no message received, the four isolation
facts) without the original's messaging command names, counts and step
names, with their subject revision, paths, read scopes, checks,
findings and verdict unchanged. The same role wording is applied to
the `run_all.sh` header, `README.txt` and the docstring of
`l247lib.py`. Revision
`9c3fef71fe7d43a7af769ad3548a15c6e2575d9d` is not in the repository's
history. The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_9c3fef71/`: `_index.md.txt`, `_proof.md.txt`,
`doors__index.md.txt`, `doors_finite_u_extension__index.md.txt`,
`doors_margin_events__index.md.txt`, `evidence__index.md.txt` and
`evidence_main.py.txt`, each mapped to its original path in
`provenance.json` there; the author program that leg A replays is the archive
in `../assets/frozen_author_rerun/`.

**What it re-establishes.** The committed exhibits reproduce from
pinned bytes — including the fact, load-bearing for the (c)-leg
reconciliation, that the 200/2001/20011-bit forward cross-validation
exhibits named in L247's statement are committed under L246's evidence,
not L247's own (leg A runs both evidence legs and asserts the
statement's numerics verbatim); a structurally disjoint forward-affine
route yields both-ends-2mod4 chains with r up to 21 above n0 = 2^60
with every hop re-verified and the response telescope exact and
beta-independent (leg B); and the backward-construction lemmas survive
adversarial attack — backstep legality, unit-child steering, the
deep-drop dichotomy, no deep-deep-deep run (leg C).

**Verdict context.** The mathematics verdict is refutation-failed at
this harness's own pin, where the dependency check FAILS: the statement
text there cites L301 and L246, both refuted as stated, and the headline
clause rides tier-0 L196/L200. These legs are a historical-pin audit,
not the live row's verification — the live row rests on the Gate B
whole-row report against the repaired bytes frozen at
`516e138917a80a8d9eecd321dd40236f87efafa1`, whose adopted legs sit
beside them here and for which this harness and `report.txt` were the
warm start.

**Gate B legs.** `l247_backward_algebra.py`, `l247_fixtures.py`,
`l247_tc_fence.py`, `l247_gamma_sign.py`, `l247_disjoint_forward.py` and
their shared core `l247lib.py` are adopted byte-for-byte from the
isolated verify channel of the L247/L248 batch,
commissioned to refute the whole displayed row frozen at pin
`516e138917a80a8d9eecd321dd40236f87efafa1` and reading committed bytes
only. Their disjoint route never executes a backward step: it enumerates
forward hop trajectories from fresh deterministic 2-mod-4 starts and
evaluates every hop by a one-shot affine-window evaluation, where the
author's exhibits come from a mod-9-steered backward constructor. The
verdict is refutation-failed; the commissioning grade removed the
obsolete `standing: stale` marker and retained **tier 0**, because
clause (e)'s current reading still fails on tier-0 L196, L200 and L558.
These legs warrant no promotion. The author-evidence rerun leg of that
channel is deliberately not adopted: `../main.py` already is that leg.
Revision `516e138917a80a8d9eecd321dd40236f87efafa1` is not in the
repository's history. The reviewed pages at it are preserved as plain
files under `../assets/frozen_subject_516e1389/`: `_index.md.txt`,
`_proof.md.txt`, `doors__index.md.txt`,
`doors_finite_u_extension__index.md.txt`,
`doors_margin_events__index.md.txt`, `evidence__index.md.txt`,
`evidence_main.py.txt`, `leads__index.md.txt`,
`leads_backstep_rotation_coding__index.md.txt`,
`leads_backstep_rotation_coding_evidence__index.md.txt` and
`leads_backstep_rotation_coding_evidence_main.py.txt`, each mapped to
its original path in `provenance.json` there. The `DIGEST_R12` and
`DIGEST_R16` constants in both frozen `evidence_main.py.txt` copies are
sha256 digests of the computed r = 12, 16 chain-start integers, the
expected values of the deterministic constructor, not digests of any
file.

**Running it.** `bash run_all.sh` (exit 0 = all legs pass; exact
integer arithmetic; per-leg rerun instructions in `README.txt`).
