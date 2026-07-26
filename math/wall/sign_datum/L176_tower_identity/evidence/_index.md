---
name: wall/sign_datum/L176_tower_identity/evidence
desc: |
  Machine evidence for L176 (exact arithmetic, exit 0 = green;
  --quick ~0.1 s, full ~0.5 s, 15 checks): the tower identity and
  rho identification at every node of both-sign trees (full: depth
  6, letter fence 12), the pullback equivalence on a cut grid, the
  N = 121 exhibit, the N = 13 and N = 11 witnesses with the
  least-witness sweep, the generation-1 degeneracy, and both
  c = -1 mirror witnesses.
tags: []
sources: []
created: 2026-07-23T21:07:18Z
updated: 2026-07-24T04:07:19Z
---

# wall/sign_datum/L176_tower_identity/evidence

[[wall/sign_datum/L176_tower_identity/_index|..]]

[[wall/sign_datum/L176_tower_identity/evidence/main.py|main.py]]:
Exact-integer verifier (15 checks, exit 0 = green, ~0.5 s full /
~0.1 s --quick): the tower identity 3^r v_r = 2^E N - c R(w) and the
rho identification at every node of the both-sign backward trees
(full: depth 6, letter fence 12), the pullback equivalence on an
(i0, b0) cut grid, the N = 121 exhibit and the N = 13 / N = 11
witnesses with the least-witness sweep over all odd N < 200, the
generation-1 degeneracy, and both c = -1 mirror witnesses.

[[wall/sign_datum/L176_tower_identity/evidence/verify/_index|verify/]]:
Independent second verification route for L176: a blind reimplementation of the
rig from the statement alone -- backward tree, closed-sum channel, channel
recursion, tower identity, pullback equivalence on (i0, b0) grids, and the raw
face-discrepancy A recomputed from chain values -- swept over 990,551 nodes,
both signs, in-fence and deliberately past the statement's fences, zero
failures. Shares no code with main.py; same law (deterministic, exact
arithmetic, exit 0).

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s, full ~0.5 s, 15
checks) checks, in order: the tower identity 2^E N - c R = 3^r v and
the rho identification at every node of the both-sign backward trees
(full: depth 6, letter fence 12); the pullback equivalence on a cut
grid; the N = 121 exhibit; the N = 13 and N = 11 witnesses with the
least-witness sweep; the generation-1 degeneracy; and both c = -1
mirror witnesses.

Mutation-coverage disclosure: this suite's checks bind the identity
and pullback at named witnesses and swept trees, but a
pullback-tower inflation (c 2^{i0+1} R in place of c 2^{i0} R) is
NOT detectable at the N = 121 exhibit alone -- the flip window
3^{b0+r} N in [2^{i0}(3^r v - R), 2^{i0} 3^r v) is empty over
i0 <= 12, b0 <= 8 there (R = 5 is too small); the first flip
appears at N = 11, word (1, 2). Detecting that class of error needs
a root/word grid sweep, which the independent enumeration in
[verify/](verify/_index.md) carries.
