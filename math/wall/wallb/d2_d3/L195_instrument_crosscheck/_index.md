---
name: wall/wallb/d2_d3/L195_instrument_crosscheck
desc: |
  L195 (door-2 instrument): a fresh exact evaluator — shortcut map,
  nu2, arbitrary-length window increment data with exact remainder,
  the s1/s2/s2a schedules computed exactly, symbolic a + b log2(3)
  arithmetic — agrees MATCH-EXACT on (o, D, h0, h1) with the
  canonical evaluator (L167's, imported at run time, never copied)
  on 371 seeded-random + 192 kill-family windows; the endpoint
  identity 2^k x_k = 3^o x_0 + cp is asserted per random window.
  Proved; map: T, q = 3.
tags: []
sources: []
id: L195
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING (door 2 of the wallb build, carried by every
  claim of this stratum): the MARF potential over template (m, U) is
  R(x) = alpha log2 x + sum_{u in U} beta_u nu2(u(x)) +
  gamma_{x mod 2^m}, with U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1},
  m in {0, 2, 4} (m = 4 in committed profiles), B1 := beta_{x+1},
  B0 := beta_x; a growing-window certificate for a schedule k(.) is
  a triple (R, delta > 0, n0) with R(T^{k(x)}(x)) - R(x) <= -delta
  for EVERY x >= n0; L3 := log2 3 is carried symbolically (exact
  pairs a + b L3 with rational a, b; every sign decided by an exact
  integer power comparison behind a fail-loud size cap), and L3 > 1
  by the enclosure 84/53 < L3 < 485/306, re-proved from
  2^84 < 3^53 and 3^306 < 2^485 at every run; floats appear nowhere
  on a claim-bearing path. CLAIM (the instrument): the fresh
  implementation of this calculus — the map, nu2, arbitrary-length
  window increment data (odd-step count o; increments D_u =
  nu2(u(x_k)) - nu2(u(x_0)) per u in U_PRIMARY; endpoint residues
  h0, h1 mod 2^m; the exact remainder cp >= 0 with
  2^k x_k = 3^o x_0 + cp), the schedules s1: k(x) =
  floor(c log2 x) computed exactly as the largest K with
  2^(Kq') <= x^(p') for c = p'/q', s2: k(x) = c nu2(x+1), and s2a:
  k(x) = a + c nu2(x+1), and the L3-symbolic arithmetic — agrees
  MATCH-EXACT on the fields (o, D, h0, h1) with the canonical
  evaluator (L167's, imported from its evidence home AT RUN TIME
  and never copied) on 371 seeded-random windows (400 seeded
  attempts minus the orbits hitting 1, where the x - 1 read would
  hit nu2(0); skipped windows are excluded, never asserted; members
  to 2^201, window lengths to 64, m in {0, 2, 4}) and 192
  kill-family windows (3 t-values x 4 w-values x 4 families x 4
  lengths, reaching window lengths to 182 and members to 2^230);
  the endpoint identity 2^k x_k = 3^o x_0 + cp is additionally
  asserted on every compared random window — an internal
  consistency check the canonical evaluator does not provide. This
  discharges the mechanical-gate duty for a candidate class that
  emits no certificates: door 2's bar verdicts stand on this
  instrument's window data. The two implementations are
  structurally distinct (the fresh core derives o from the parity
  word and carries the exact remainder cp; the canonical evaluator
  counts odd steps directly and carries no remainder), and the
  never-copied run-time custody of the canonical side is part of
  the claim: agreement between independently written evaluators is
  the content [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T02:35:00Z
updated: 2026-07-24T02:19:39Z
---

# wall/wallb/d2_d3/L195_instrument_crosscheck

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L195_instrument_crosscheck/_proof|_proof]]: Proof of L195:
the window-calculus identities behind the fresh evaluator (endpoint identity by
induction, schedule exactness from the defining inequalities, symbolic-sign
soundness from integer power comparison), and the finite cross-check against the
canonical evaluator that instantiates the claim.

[[wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/_index|evidence/]]:
Machine evidence for L195: the vendored fresh evaluator slice (map, nu2, window
data with exact remainder, schedules, symbolic L3 arithmetic, kill-family
constructors) cross-checked match-exact against the canonical evaluator,
imported at run time from L167's evidence home (never copied) — 371
seeded-random + 192 kill-family windows, endpoint identity per random window,
enclosure and schedule exactness. Exact arithmetic; quick = full, < 5 s.

***

**Significance.** Door 2 of the wallb build (growing windows k(x),
escape coordinate fixed K — a closed door; see the
[[wall/wallb/d2_d3/_index|lane index]] for the door's verdict table
and obituary surface) asked whether window length growing with the
start defeats the fixed-K no-decrease kill L167. Its candidates emit
no certificates, so the mechanical-gate duty binds on the evaluator
instead: every bar verdict of the door (L196, L197, the sweep L198,
the structure rows L199 and L200) is computed by one instrument, and
this claim is that instrument's warrant. The design separates the
two failure surfaces: the fresh core is a from-scratch second
implementation of the window calculus, and the canonical evaluator —
L167's, the kill's own — is imported at run time from its evidence
home and never copied, so a defect would have to be REPLICATED
across independently written code to survive the match-exact
comparison. The exact remainder cp, which the canonical evaluator
does not carry, gives each compared window an internal integer
identity (2^k x_k = 3^o x_0 + cp) that ties the parity-word route to
the odd-count route.

**Conventions.** Window data is read at the window's two endpoints
only: o is the number of odd steps among x_0, ..., x_{k-1}; D_u is
the endpoint increment of nu2(u(.)); h0, h1 are the endpoint
residues mod 2^m. nu2(0) is undefined — families and random windows
pin every read u(x) away from 0, and the random leg skips (never
asserts) orbits that hit 1, where the x - 1 read would vanish. The
kill families named in the counts are the four of L167's certificate
(climb anchor 2^t(2w+1) - 1, its jump 2^j (2^t(2w+1) - 1), the
descent 2^t(2w+1), and the jump-x variant 2^j z with
3z = 2^(t+1) wt - 1).

**Scope.** The claim is exactly the exhaustive agreement on the
compared battery plus the per-window endpoint identity — a finite,
re-runnable proposition. It asserts nothing about windows outside
the battery except through the design fact that both implementations
are deterministic total functions of (x_0, k, m); the battery is
chosen to cover the door's operative windows (the kill families at
bar scale) and a seeded-random spread across scales to 2^201 and all
three template moduli. The stated "members to 2^201, lengths to 64"
describes the random leg; the family leg reaches lengths to 182 and
members to 2^230 (the deeper reach is the battery's, not a separate
claim).

**Area frame.** [[wall/_index|The wall chapter's mechanical-gate duty
discharged at the instrument itself: every bar verdict of door 2 rests
on one evaluator, warranted by match-exact agreement between
independently written code paths — and the verification channel is
carried as exactly one report plus one demandable attestation, never
flattened into more]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence re-runs the full battery in exact arithmetic (< 5 s, quick
and full identical) with the counts 371 and 192 and both reach
maxima asserted, importing the canonical evaluator from L167's
evidence home at run time — the custody design stated in the claim.
Verification channel, carried honestly: the row survived an
independent fresh-context adversarial verification charged to refute
it (the pooled verification report of record, shared with
L196/L197/L199: counts re-derived
from code, the skip condition checked unable to mask mismatches, the
endpoint identity verified, and a from-scratch THIRD implementation
agreeing with both sides on 244 fresh windows to ~2^201 — refutation
failed, no defect); a second confirmation exists only as an
orchestrator-recorded attestation with no separate artifact filed,
the record flagging that artifact as demandable per its own terms —
the two legs are carried as exactly that, one report and one
recorded attestation, not flattened into "dual-confirmed". Two
cosmetic findings against the prior evidence estate (a stale
provenance label in its committed artifact and a non-reproduced
custody-pin hash in a docstring, both metadata-only) do not exist in
this rebuilt estate: the operative import here is the live path, and
no pin hash is asserted. Tier 0 as filed: authored here;
verification ceremonies belong to the area manager.

## Roadmap

- [x] Proved: the fresh evaluator agrees match-exact with the
  canonical evaluator (imported at run time, never copied) on
  371 seeded-random + 192 kill-family windows, with the endpoint
  identity 2^k x_k = 3^o x_0 + cp asserted per random window; door
  2's bar verdicts stand on this instrument.
- [x] Evidence green: the full battery re-run in exact arithmetic,
  quick = full, < 5 s.
- [x] Survived the pooled independent fresh-context adversarial
  verification (a from-scratch third implementation agreed on 244
  fresh windows); tier 0 as filed — authored here.
- [ ] The second confirmation exists only as an orchestrator-recorded
  attestation with no separate artifact filed, flagged demandable per
  its own terms.
- [ ] Area-manager verification ceremony against the pooled report of
  record; tier stands 0 as filed until then.

**Next:**

1. Demand the flagged attestation artifact or carry the leg as a bare
   recorded attestation forever — the record's own terms make it
   demandable.
2. The ceremony: the pooled report of record is filed and the tier
   grade is the area manager's to warrant.
