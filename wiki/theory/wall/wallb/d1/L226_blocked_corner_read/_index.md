---
name: theory/wall/wallb/d1/L226_blocked_corner_read
desc: |
  L226 (structure read: the blocked-corner family under R_A1): the
  r = 4 family with fixed tail (1, 8, 26) — partner realized but
  outside the shift isomorphism's range, undercutting the
  Phi-transported minimum by exactly 3^4 2^(2t) — is INVISIBLE to
  R_A1's germ(-1) channel: germ-quiet staircase span,
  back-propagation-only D3 (exact W2(i) identity), strictly
  negative span response. Lemma-P exclusion and the VR1
  two-numerator test bind the lane. Map: T + INTO-1 chains, q = 3.
tags: []
sources: []
id: L226
statement: |
  q = 3 throughout; T is the 2-branch map; chains are INTO-1 odd
  chains in orbit order — 3 v_i + c = 2^(e_i) v_(i+1) with exact
  letters e_i = v_2(3 v_i + c), ending at v_r = 1 — with class
  (r, E), E = sum e_i, and chain numerator
  nu = sum_i 3^(r-1-i) 2^(s_i) (s_i the partial letter sums), so
  that 3^r v_0 + c nu = 2^E exactly (the shared tools package fixes
  the map definitions; every committed sign decision is an integer
  comparison). R_A1 and D3 are the candidate of L194. This is a
  STRUCTURE row: replay plus read, NO minimality claim — the
  family's per-residue minimality legs (enumeration at small t
  plus a proved congruence) belong to their source row L216 and
  are cited as theirs, never re-verified here.
  THE FAMILY (replayed at t = 1..10 plus the t = 87 structural
  member): SOURCE chain (c = -1, class (4, 2t+8)), word
  (2t+5, 1, 1, 1), v_0 = (2^(2t+5) + 1)/3 riding the 1-loop
  (v_1 = v_2 = v_3 = 1), nu = 27 + 608*2^(2t). PARTNER chain
  (c = +1, class (4, 2t+35)), word (2t, 1, 8, 26), REALIZED with
  the t-uniform fixed tail (v_3, v_2, v_1) =
  (22369621, 1908874325, 1272582883) — only e_0 = 2t varies with
  t — nu* = 27 + 527*2^(2t). PHI-IMAGE of the source under the
  shift isomorphism (last letter +3^(r-1) = +27): word
  (2t+5, 1, 1, 28), the SAME numerator nu (the last letter enters
  only E, never nu), the partner's class (4, 2t+35), realized as a
  c = +1 chain. THE UNDERCUT: nu* < nu with gap 3^4 2^(2t) EXACT
  and residue-match depth exactly 2t (v_2(nu - nu*) = 2t): the
  +1 class's realized minimum among these chains is attained by a
  non-Phi-image chain strictly below the Phi-transported -1
  minimum. "BLOCKED" reads precisely: Phi adds 27 to the last
  letter and letters are >= 1, so the partner's last letter
  26 <= 27 has NO Phi-preimage — outside the shift isomorphism's
  RANGE, not unrealizable (the partner is exhibited). C2'a
  bookkeeping (nu == c 2^E mod 3^r) is checked on every chain as a
  consumed invariant, never re-derived.
  THE STRUCTURE READ (what R_A1 sees): (1) the family is INVISIBLE
  to R_A1's germ(-1) channel — the +1-side germ coordinates of the
  source v_0 are SHALLOW at every t (v_2(v_0 + 1) = 2,
  v_2(v_0 - 1) = 1) while the family's depth 2t+5 lives at the
  MIRROR germ arrival v_2(3 v_0 - 1) = 2t+5 (the -1 chain's first
  letter; the source collapses into the 1-loop in one 3x-1 step).
  (2) The T-orbit of v_0 is a germ-quiet staircase: T(v_0) =
  2^(2t+4) + 1, odd values x_j = 3^j 2^(2t+4-2j) + 1 descending by
  4 x_(j+1) = 3 x_j + 1 per odd step, every staircase point with
  v_2(x + 1) = 1 (presents 3 v_2(x+1) <= 6 on the span, = 6 only
  at v_0); D3 on the span is BACK-PROPAGATION ONLY from the
  post-family continuation — the exact identity
  D3(v_0) = max(6, D3(bottom) - 2 jend) (bottom the last staircase
  odd value 4*3^(t+1) + 1, jend its T-index), machine-checked at
  every replayed t — and R_A1's span response
  24 Delta log2 x + 5 Delta D3 from v_0 to bottom is STRICTLY
  NEGATIVE. (3) READ: the family's twin-separation runs through
  (first-letter arrival depth, last-letter parity) — mirror-germ
  arrival structure plus the Lemma-P bookkeeping channel — not
  through any (r, E) or bounded-residue coordinate; the family is
  one germ-arrival parameter riding a rigid congruence tail.
  LEMMA-P EXCLUSION (consumed, BINDING on the lane's rows): any
  functional reading of the last letter e_(r-1) mod 2 on
  INTO-1-anchored data is a SIGN-DECODER — bookkeeping, not
  content (the parities here: e_3 = 1 odd at c = -1; 26 and 28
  even at c = +1); every sigma-variance leg must exclude or
  explicitly control the last-letter-parity channel.
  VR1 MANDATORY TEST CASE (pre-positioned): any residue-conditioned
  floor on this lane evaluates BOTH numerators — the realized-min
  608-form and the blocked-undercut 527-form — and states which one
  its reading returns per residue class; a floor silently returning
  the Phi-transported form is refuted by this family at every t.
  CAPS LOUD: replay range t = 1..10 plus the t = 87 structural
  member (source v_0 >= 176 bits); beyond is fence — the source
  row's own minimality fence (enumeration t <= 3 plus proved
  congruence) is cited as theirs. q = 3. Every quantitative leg is
  machine-checked in exact integer arithmetic by this claim's
  evidence [map: T + INTO-1 chains, q = 3]
status: proved
tier: 0
lean: Collatz.L226.claim
depends_on: []
created: 2026-07-24T02:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/wall/wallb/d1/L226_blocked_corner_read

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L226_blocked_corner_read/_proof|_proof]]: Proof of L226: chain identities and both numerators by direct
computation; the Phi transport and the exact undercut gap; the
blocked read from the isomorphism's range; the germ coordinates
and the staircase; the W2(i) back-propagation identity; the
strictly negative span response; and the two lane fences
(Lemma P, VR1) with their reasons.

[[theory/wall/wallb/d1/L226_blocked_corner_read/evidence/_index|evidence/]]: Machine evidence for L226: chain replay of the source, partner,
and Phi-image at t = 1..10 + 87 with exact letters and margin
identities (nu = 27 + 608·2^(2t), nu* = 27 + 527·2^(2t)), the
exact undercut gap 3^4 2^(2t) with residue-match depth 2t, C2'a
bookkeeping, the parity channel, germ shallowness, the
germ-quiet staircase, the W2(i) identity, and the strictly
negative span response. Exact integers in every verdict path.

***

**Significance.** The lane's structural counterexample factory, read
under the lane's own candidate. The blocked-corner family shows that
per-residue minima do NOT transport along the shift isomorphism: the
+1-side minimum is attained by a chain Phi cannot reach, undercutting
the transported -1 minimum by an exact power gap. Reading that family
under R_A1 (the candidate of
[[theory/wall/wallb/d1/L194_ra1_admission_bar/_index|L194]]) yields the row's
two permanent disciplines. First, the family is invisible to the
germ(-1) channel — its depth is mirror-germ, its span is germ-quiet,
and D3 sees it only by back-propagation — so R_A1 neither pays nor
profits on the family span: the span response is strictly negative, a
descent the candidate prices correctly for the boring reason (value
drop, no depth). Second, the two lane-binding fences: the Lemma-P
exclusion (last-letter parity is a sign-decoder — any future
sigma-variance argument that reads it is doing bookkeeping, not
discovering content) and the VR1 test case (any residue-conditioned
floor must name which numerator it returns, because the family refutes
silent Phi-transport at every t). Both fences are cheap to state and
expensive to violate; they exist so later rows fail loud instead of
silently building on transported minima.

**Conventions.** INTO-1 odd chains in orbit order: the chain relation
is 3 v_i + c = 2^(e_i) v_(i+1) with exact letters (each e_i is the
full 2-adic valuation), v_r = 1, class (r, E), and the margin identity
3^r v_0 + c nu = 2^E defines the chain numerator. The shift
isomorphism Phi maps c = -1 chains to c = +1 chains by adding 3^(r-1)
to the last letter, preserving nu and the first r-1 letters. D3 and
the response comparator are L194's objects (certified stopping rule,
exact integer comparison). The structure source L216 (the
blocked-corner family's home, with its minimality legs) is cited as a
bare id — a read, not a proof-chain consumption; at this row's
original filing that source carried a provisional tier tag that later
resolved upward, so nothing here ever rode on a stale
status.

**Scope.** Replay plus structure read only: no minimality claim at any
t (the source row's fence — enumeration t <= 3 plus proved congruence
— is its own), no claim about the family beyond t = 87, and no
sigma-variance content — the row's yield on that channel is precisely
the exclusion fence. The read is (3, +1)-side under T with the mirror
germ named; q = 3.

**Area frame.** [[theory/wall/_index|The wall chapter's transport separator
caught in one family: per-residue minima refuse to transport along the
sign-shift isomorphism (the +1-side minimum is attained by a chain Phi
cannot reach), and the row's two fences exist so later rows consume the
sign datum loudly instead of building on silently transported minima]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)): every
formula — integrality, exact letters, both numerators, the Phi
transport, the gap, the germ coordinates, the staircase, the W2(i)
identity, the negative span response — is machine-checked at every
replayed t by this claim folder's evidence (167 executed checks full,
92 quick, exit 0 both). D3 is not O(1) on the whole orbit window: the
machine refutes that, since the continuation's own small-value depths
back-propagate through the identity. The claim is the span-structural
form (back-propagation-only D3, the max(6, D3(bottom) - 2 jend)
identity). The declaration named in the `lean:` field,
`Collatz.L226.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states the family, transport, undercut, germ,
staircase and W2(i) legs for every t >= 1 and the span response at
the replayed members. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded. Verification channel (stated so successors can
price it): the card is recorded by its author (tier 0), and no
independent adversarial verification is retained. A fresh-context
re-verification that re-derived every formula by hand and re-ran the
machine leg exactly, finding no defect, is described here without a
retained record (paths, date, verdict), and a second confirmation
exists only as an attestation with no artifact filed; neither confers
a tier. The row leaves no open door: its open ends are the lane's
fences (Lemma-P, VR1), binding disciplines rather than approaches.

## Roadmap

Closed — nothing open on the mathematics; a replay-plus-read row whose yield is the two
lane-binding fences, and no door exists.

- [x] Proved as stated: every formula machine-checked at every
  replayed t (167 checks full, 92 quick, exit 0 both), with the
  honest D3 repair disclosed and the repaired span-structural form
  standing.
- [x] Tier 0 with the channel disclosed: a fresh-context
  re-verification (every formula re-derived by hand, machine leg
  re-run, no defect) and an attestation, neither with a retained
  record; no independent adversarial verification is retained.
- [x] The Lemma-P exclusion and the VR1 two-numerator test bind the
  lane's future sigma-variance and residue-floor rows — disciplines,
  not approaches, so they carry no door here.
- [ ] `evidence/main.py` ends `main()` with a bare `checker.summary()`. That
  call returns the verdict line; it neither prints it nor sets the exit
  status, so the program exits 0 when a check fails. Ending with
  `sys.exit(checker.finish())` would close this.
