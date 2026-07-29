---
name: g1_tower/L428_shared_break_ledger
desc: |
  L428 (depth production is 2-adic self-tuning — the shared G0/G1
  break ledger): via THEOREM U (L379), H1 is equivalent to the
  anchor stream (m_k, d_k) of a positive T-orbit self-tuning into
  ever-deeper 2-adic cosets, coset depths tending to infinity; the
  stream is forced perpetually fresh (L378 no frozen mantissa, L381
  LOCK zero carry freedom). Closed on cycles by the ledger identity, open on
  divergent orbits — the missing object is the rate law. Open
  composition claim. Map: T.
tags: []
sources: []
id: L428
statement: |
  DEPTH PRODUCTION IS 2-ADIC SELF-TUNING — the shared G0/G1 break
  ledger. Via THEOREM U (L379), H1 (the tower horn: a positive
  shortcut-T orbit diverges with anchor depths TENDING to infinity
  along pd times — eventually always past every depth bound, not
  merely unbounded — the hypothesis L527 negates) is EQUIVALENT to
  the anchor stream (m_k, d_k) of a positive shortcut-T orbit
  self-tuning into ever-deeper 2-adic cosets: taking v_2 of the hop
  identity m'*2^{d'+v} = 3^d*m + (2^v - 1) gives d_{k+1} + v_k =
  v_2(3^{d_k}*m_k + 2^{v_k} - 1), so pd depths tend to infinity iff
  m_k = 3^{-d_k}(1 - 2^{v_k}) mod 2^{d_{k+1}+v_k} at coset depths
  d_{k+1} tending to infinity (the demand met eventually always,
  not merely infinitely often) — each step one line from a proved
  row, checkable by any reader; THEOREM U is quantifier-free per
  hop, so the depth-side quantifier transfers to the coset side
  verbatim. The tuning stream is forced perpetually FRESH: no frozen
  mantissa (L378's consecutive-germ zero law forbids m' = m at
  consecutive deep points) and zero carry freedom at deep arrivals
  (L381 LEMMA LOCK). The break ledger is therefore a SHARED G0/G1
  object — closed on cycles by the ledger identity
  Sum v_i = W + X > (L3 - 1)*D, with the all-deep (n_1 = 0)
  sharpening Sum v_i > W + (L3 - 3/2)*D (both L379 THEOREM
  S-dagger), open on divergent orbits as a
  recurrence demand — and coset-minimum increments pay both faces at
  once. NAMED MISSING OBJECT: the divergent-side window-ledger
  demand law — nothing bounds the RATE at which a divergent orbit
  may self-tune. Scope honesty: uses only THEOREM U and the ledger
  identity from L379 — its dagger set and E1 are cycle statements.
  [map: T]
status: open
depends_on: [L378, L379, L381]
created: 2026-07-23T23:30:00Z
updated: 2026-07-29T15:46:34Z
---

# g1_tower/L428_shared_break_ledger

[[g1_tower/_index|..]]

[[g1_tower/L428_shared_break_ledger/doors/_index|doors/]]: The one door of L428:
the divergent-side window-ledger demand law — the named missing object, its
candidate instruments (coset minima, the lock-pinch [d2] price, the L305 stretch
meter), and what the door is not.

[[g1_tower/L428_shared_break_ledger/leads/_index|leads/]]:
The claim's lead folder: durable graded observations on the shared
break ledger — the two-completion pin (L561's dictionary from
kernel minima to the demanded 2-power form), the re-anchoring
nexus (one minted law discharges the rate law's un-cross-wired
wall/g1_tower filings), the cross-break rate mint (the nexus's law
with L351's break-crossing flow: L527's two needs, one filing),
and one-purchase-both-horns (five links pay both horns of L529).
Tier-0 by construction; one directory per idea.

[[g1_tower/L428_shared_break_ledger/routes/_index|routes/]]: Routes of L428: the collar-inertness consumption design -- on the
thin collar the effective two-log and n-log bounds cap gap and
next depth (the 2-power skeleton can never finance clearance), the
stem closed exactly by LTE, with the constant instantiation as the
posed sub-problem.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the
shared break ledger as the tower program's cycles-divergence
bridge: the one demand instrument both faces read]].

## Significance

The ledger row is the bridge between the cycles face and the
divergence face: it reads
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s
hop identity as a statement about ALL positive orbits — depth
production is a 2-adic coset-membership demand at growing moduli —
and then pins the demand as perpetually fresh via
[[g1_tower/L378_consecutive_germ_empty/_index|L378]] (the mantissa moves)
and [[g1_tower/L381_u2_collar/_index|L381]]'s LEMMA LOCK (no carry
freedom). On cycles the demand closes into the proved ledger
identity; on divergent orbits it stays open as a recurrence demand.
The same coset-coherence object is priced from the 3-adic completion
elsewhere in the corpus; where those estates land, the
two-completion pin is recorded there — this row carries the
tower-face (2-adic) form.

## How to verify

The equivalence is assembled from one-line legs, each on a proved
claim of this area: take v_2 of THEOREM U's identity (L379 _proof.md),
check the coset-membership rewrite is exactly the divisibility it
states, then check the freshness legs against L378's statement and
L381's LEMMA LOCK regime. The ledger-identity constants are quoted
verbatim from L379's THEOREM S-dagger.

## Current standing

Open. The statement is pinned on the TENDING form of H1 — anchor
depths tending to infinity along pd times — matching the repaired
horn of [[spine_potential/L527_g1_tower_kill/_index|L527]], whose
kernel-backed do-not-weaken warning governs this row: the
merely-unbounded form overlaps H2 instead of partitioning against
it, the dichotomy pinned on the weak horn is a classical tautology,
and a G1 kill formalized against it would register false progress
(the defect exhibit is preserved in L527's proof file). The
statement was re-pinned to this form from an earlier wording that
used the weak horn. The equivalence is assembled from proved
one-line legs but has had no independent adversarial pass as one
statement; the gap is purely qualitative on the divergent side —
there is no rate law. The
NAMED MISSING OBJECT is the divergent-side window-ledger demand law:
no claim of this area bounds the rate at which a divergent orbit may
self-tune, and any progress on coset-minimum increments transfers to
both faces at once. The missing object, the candidate instruments
already in the corpus (coset minima, the lock-pinch [d2] price, the
L305 stretch meter), and what the door is not are stated exactly at
[doors/demand_rate_law](doors/demand_rate_law/_index.md). The
cross-completion pin (the 3-adic
word-determination leg) cites estates outside this area and is
recorded here as prose only, not as a dependency. The row carries no
evidence estate of its own: every consumed identity is
machine-checked on its home claim, and the v_2 rearrangement is one
checkable line. Promotion path: a
cheap fresh pass on the equivalence as one statement; the successor
task is minting the demand law itself — the door above.

## Roadmap

- [x] The equivalence is assembled from proved one-line legs (v_2 of
  L379's THEOREM U; freshness by L378's zero law and L381's LEMMA
  LOCK) and pinned on the TENDING form of H1, matching L527's
  repaired horn.
- [x] Closed on cycles by L379's ledger identity; the break ledger
  is a shared G0/G1 object.
- [ ]
  [[g1_tower/L428_shared_break_ledger/doors/demand_rate_law/_index|demand_rate_law]]
  — the named missing object: any bound on the rate at which a divergent orbit's
  anchor stream self-tunes into deeper cosets.
- [ ] The equivalence has had no independent adversarial pass as one
  statement.

**Next:**

1. A cheap fresh pass on the equivalence as one statement — the
   row's stated promotion path.
2. Mint the demand law from the instruments already in the corpus
   (coset-minimum increments, the lock-pinch [d2] price, the L305
   stretch meter); progress transfers to both faces at once.
