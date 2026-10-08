---
name: theory/wall/wallb/d2_d3/L195_instrument_crosscheck
desc: |
  L195 (door-2 instrument): a fresh exact evaluator (exact window
  increment data, the s1/s2/s2a schedules, symbolic a + b log2(3)
  arithmetic) agrees MATCH-EXACT on (o, D, h0, h1) with the canonical
  evaluator (L167's, imported at run time, never copied) on 371
  seeded-random windows + 192 kill-family comparisons (156 distinct
  windows); the endpoint identity
  2^k x_k = 3^o x_0 + cp is asserted per random window. Seeded-random
  membership is reproducible via one MT19937 binary-float comparison.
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
  2^84 < 3^53 and 3^306 < 2^485 at every run. All window-data,
  schedule, and L3-symbolic calculations are exact; no float enters
  any of those calculations or sign decisions. CLAIM (the
  instrument): the fresh implementation of this calculus — the map,
  nu2, arbitrary-length window increment data (odd-step count o;
  increments D_u = nu2(u(x_k)) - nu2(u(x_0)) per u in U_PRIMARY;
  endpoint residues h0, h1 mod 2^m; the exact remainder cp >= 0 with
  2^k x_k = 3^o x_0 + cp), the schedules s1: k(x) =
  floor(c log2 x) computed exactly as the largest K with
  2^(Kq') <= x^(p') for c = p'/q', s2: k(x) = c nu2(x+1), and s2a:
  k(x) = a + c nu2(x+1), with s2/s2a asserted as schedules only for
  nonnegative-integer parameters a,c (so k is a nonnegative
  integer), and the L3-symbolic arithmetic — agrees MATCH-EXACT on
  the fields (o, D, h0, h1) with the canonical evaluator (L167's,
  imported from its evidence home AT RUN TIME and never copied) on
  371 seeded-random windows. Corpus selection uses seed-pinned
  MT19937 (seed 20260713), including a binary-float comparison
  `rng.random() < 0.5` that chooses start parity; corpus membership
  and its asserted count are therefore float-selected but
  deterministic and reproducible. From 400 attempts the guard
  `1 in orbit(x0,k)` excludes 29 windows whose orbit touches 1:
  16 end at 1, where the endpoint x - 1 read would hit nu2(0), and
  13 end at 2 with all endpoint reads defined but conservatively
  excluded by the same guard. Skipped windows are excluded, never
  asserted. Compared members reach 2^201, window lengths reach 64,
  and m lies in {0, 2, 4}. The instrument also agrees on 192
  kill-family comparisons (3 t-values x 4 w-values x 4 families x 4
  lengths; 156 distinct windows, the jump-x member being independent
  of w; reaching window lengths to 182 and members to 2^230);
  the endpoint identity 2^k x_k = 3^o x_0 + cp is additionally
  asserted on every compared random window — an internal
  consistency check the canonical evaluator does not provide. This
  discharges the mechanical-gate duty for a candidate class that
  emits no certificates: door 2's bar verdicts consume this
  instrument's compared window data as their data provenance. No
  universal correctness of untested windows is asserted. The two
  implementations are structurally distinct (the fresh core derives
  o from the parity word and carries the exact remainder cp; the
  canonical evaluator counts odd steps directly and carries no
  remainder), and the never-copied run-time custody of the canonical
  side is part of the claim: agreement between independently written
  evaluators is the content [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T02:35:00Z
updated: 2026-10-08T01:49:46Z
---

# theory/wall/wallb/d2_d3/L195_instrument_crosscheck

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_proof|_proof]]: Proof of L195: the window-calculus identities behind the fresh
evaluator (endpoint identity by induction, schedule exactness from
the defining inequalities, symbolic-sign soundness from integer
power comparison), and the finite cross-check against the
canonical evaluator that instantiates the claim.

[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/_index|evidence/]]: Machine evidence for L195: the vendored fresh evaluator slice
(map, nu2, window data with exact remainder, schedules, symbolic
L3 arithmetic, kill-family constructors) cross-checked match-exact
against the canonical evaluator, imported at run time from L167's
evidence home (never copied) — 371 seeded-random + 192 kill-family
windows, endpoint identity per random window, enclosure and
schedule exactness. Exact arithmetic; quick = full, < 5 s.

***

**Significance.** Door 2 of the wallb build (growing windows k(x),
escape coordinate fixed K — a closed door; see the
[[theory/wall/wallb/d2_d3/_index|lane index]] for the door's verdict table
and obituary surface) asked whether window length growing with the
start defeats the fixed-K no-decrease kill L167. Its candidates emit
no certificates, so the mechanical-gate duty binds on the evaluator
instead: every bar verdict of the door (L196, L197, the sweep L198,
the structure rows L199 and L200) consumes compared window data from
one instrument, and this claim records that finite-battery data
provenance. The design separates the two failure surfaces: the fresh
core is a from-scratch second implementation of the window calculus,
and the canonical evaluator — L167's, the kill's own — is imported at
run time from its evidence home and never copied, so a defect would
have to be replicated across independently written code to survive
the match-exact comparison. The exact remainder cp, which the
canonical evaluator does not carry, gives each compared window an
internal integer identity tying the parity-word route to the
odd-count route.

**Conventions.** Window data is read at the window's two endpoints
only: o is the number of odd steps among x_0, ..., x_{k-1}; D_u is
the endpoint increment of nu2(u(.)); h0, h1 are the endpoint
residues mod 2^m. nu2(0) is undefined. The random guard skips (never
asserts) every window whose orbit touches 1. Of its 29 skips, 16 end
at 1, where the endpoint x - 1 read vanishes, and 13 end at 2 with
all endpoint reads defined but are conservatively excluded by the
same guard. The kill families named in the counts are the four of
L167's certificate (climb anchor 2^t(2w+1) - 1, its jump 2^j
(2^t(2w+1) - 1), the descent 2^t(2w+1), and the jump-x variant 2^j z
with 3z = 2^(t+1) wt - 1).

**Scope.** The claim is exactly the exhaustive agreement on the
compared battery plus the per-window endpoint identity — a finite,
re-runnable proposition. The seeded-random membership is part of the
claim-bearing battery and is selected reproducibly by the disclosed
binary-float parity branch; every subsequent calculation and every
sign decision is exact. It asserts nothing about windows outside the
battery except through the design fact that both implementations are
deterministic total functions of (x_0, k, m); the battery is chosen
to cover the door's operative windows and a seeded-random spread
across scales to 2^201 and all three template moduli. The stated
"members to 2^201, lengths to 64" describes the random leg; the
family leg reaches lengths to 182 and members to 2^230. Its jump-x
member is built at one wt per t, independent of w, so its 12 windows
recur at each of the four w-values: the 192 comparisons cover 156
distinct windows.

**Area frame.** [[theory/wall/_index|The wall chapter's mechanical-gate duty
discharged at the instrument itself: every bar verdict of door 2 rests
on one evaluator, warranted by match-exact agreement between
independently written code paths — and the verification channel is
carried as exactly one report plus one demandable attestation, never
flattened into more]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence re-runs the full battery (< 5 s, quick and full identical)
with the counts 371 and 192 and both reach maxima asserted, importing
the canonical evaluator from L167's evidence home at run time. Its
window calculus is exact and its MT19937 corpus selector and
conservative skip guard are disclosed above. Tier 0 as filed:
authored here; independent verification of this narrowed whole
statement remains to be done. On 2026-10-07 the statement's
family-leg count was corrected from 192 kill-family windows to 192
kill-family comparisons over 156 distinct windows (the jump-x member
is built at one wt per t, independent of w), per the family-leg loop
of evidence/main.py. On 2026-10-07 the proof's section 1 inductive
step was corrected from tripling only the main term to cp_{j+1} =
3 cp_j + 2^j, and its remark that cp >= 0 exactly when o is counted
correctly was replaced by the uniqueness of o in the identity (an
undercount leaves cp positive).

## Roadmap

- [x] Proved: the fresh evaluator agrees match-exact with the
  canonical evaluator (imported at run time, never copied) on
  371 seeded-random windows + 192 kill-family comparisons (156
  distinct windows), with the endpoint
  identity asserted per random window; door 2's bar verdicts consume
  the compared data as provenance.
- [x] Evidence green: the full battery re-run with the seed-pinned
  float corpus selector disclosed; quick = full, < 5 s.
- [x] Schedule domain and skip inventory fenced explicitly: s2/s2a
  parameters are nonnegative integers; the 29 skips split 16 ending
  at 1 and 13 ending at 2.
- [ ] Fresh-context verification of the narrowed whole statement;
  tier stands 0 as filed until then.

**Next:**

1. Re-run a fresh-context whole-statement verification against the
   narrowed scope and grade the row against its result.

## Verification record (grade of record)

The independent verification pass on this row returned
**refuted-as-stated against its pinned statement**: the pinned
version's literal no-floats clause contradicted the seed-pinned
MT19937 binary-float comparison that selects the seeded-random
corpus. The finite evaluator agreement itself — the claim's content —
**survived disjoint reproduction**. The statement above carries the
repair the verdict orders, made before the grade: the exactness clause
is scoped to the window-data, schedule, and L3-symbolic calculations,
and the float corpus selector is disclosed in-statement as
deterministic and reproducible. Status stays proved, tier stays 0;
the row is ready for regrade against the repaired statement.

No report of this verification is retained in the tree, so the record names
no UTC date of the examination and no paths it examined: it stands
undated, and its verdict is carried here as author-recorded.
