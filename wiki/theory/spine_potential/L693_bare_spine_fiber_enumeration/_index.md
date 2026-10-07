---
name: theory/spine_potential/L693_bare_spine_fiber_enumeration
desc: |
  L693: reading-only fiber enumeration on bare spines. On any cofinal
  admissible (LC) spine the readings plus the public rung schema
  enumerate the exact seed fiber — the lift filter is exact at every
  depth, validity equals realizability (Koenig), bonding is injective
  and stabilizes, and the fiber is a run of consecutive integer
  translates of size at most min lift count. Finite binary support is
  constant on every fiber; the exceptional census is exactly empty.
  No orbit content, no kill.
tags: []
sources: []
id: L693
statement: |
  A spine is a family of rungs `L = ((A_j, K_j))_{j>=1}` with `A_j`
  strictly increasing, `K_j >= 1`, `M_j = 2^{A_j}`,
  `D_j = |2^{A_j} - 3^{K_j}|`, every rung admissible (`1 < D_j < M_j`,
  so `D_j` odd); cofinal when `A_j -> infinity`; write
  `M_j = Q_j D_j + S_j`, `0 < S_j < D_j`.  For `z in Z_2` the readings
  are `r_j(z) = [D_j (z mod M_j)]_{M_j} mod D_j`, with exact lift count
  `l_j(r) = Q_j + [r < S_j]`; the ladder condition (LC) is
  `Q_j + Q_{j+1} < M_j` at every consecutive pair.  "From the readings"
  means: from `(r_j)_j` together with the public rung schema
  `(A_j, K_j)` — a naked residue determines nothing.  (i) FINITE
  CORRECTNESS: the lift-filter sets `E_1 = {[D_1^{-1}(r_1 + t D_1)]_{M_1}
  : 0 <= t < l_1(r_1)}`, `E_{j+1} = {[D_{j+1}^{-1}(r_{j+1} +
  t D_{j+1})]_{M_{j+1}} : 0 <= t < l_{j+1}(r_{j+1}), reduction mod
  M_j in E_j}` equal exactly the prefix-compatible residue sets
  `{R in Z/M_J : r_j(R mod M_j) = r_j, j <= J}` at every depth `J` —
  no hidden lift index is guessed.
  (ii) VALIDITY AND STABILIZATION (cofinal admissible (LC) spine): an
  infinite reading is realized by at least one `z in Z_2` iff every
  `E_J` is nonempty (Koenig); reduction `E_{J+1} -> E_J` is injective;
  `|E_J|` is nonincreasing, positive, eventually constant, and past the
  final drop every surviving prefix extends uniquely to an infinite
  thread; the threads are exactly the fiber `F_L(rho) = {z in Z_2 :
  (r_j(z))_j = rho}`, a run of consecutive ordinary-integer translates
  of size at most `min_j l_j(r_j) <= min_j ceil(M_j/D_j)` (the
  translate-run structure and size bound are L690's Lemma 1 and
  Theorem 2).  (iii) SUPPORT CONSTANCY, EMPTY CENSUS: finite binary
  support (`z in Z_{>=0}`) is constant on every fiber, and the
  exceptional census is exactly empty — a straddling fiber would need
  `-1` and `0` to share one rung reading, but `r(0) = 0` while
  `r(-1) = S != 0` at every admissible rung.  NOT claimed: no orbit
  statement, no kill, and no claim that a finite observer recognizes
  the stabilization stage (the source lead's Theorem 6 boundary is not
  part of this row). [map: keyhole coordinate; no orbit content]
status: proved
tier: 0
depends_on: [L690]
created: 2026-08-01T06:15:00Z
updated: 2026-10-07T20:43:14Z
---

# theory/spine_potential/L693_bare_spine_fiber_enumeration

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/_index|derivation/]]: Tier-0 lead: on any cofinal admissible (LC) spine the residue
readings alone enumerate the exact seed fiber by a cross-rung lift
filter; infinite binary support is constant on every fiber; and the
four tape shells admit coordinate-only iff-components with no lift
index and no tight rung.  A provably-(LC) cofinal spine inside the
lossy band discharges the spine hypothesis.  The S-dominance
shortcut is refuted, so the maximal-size keeper stays the exact
conditional.

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/evidence/_index|evidence/]]: Dispatcher into the bare-spine lead's reconstruction certificates:
the 26-check bare-spine certificate and the shared-nothing
independent group check, run in place with real exit codes.

***

## Significance

The keyhole reading family on a bare spine — no tight rung, no lift index —
carries exactly a fiber of consecutive integer translates, and the fiber is
*enumerable from the readings alone*.  This is the machinery that lets shell
statements be re-quantified over readings and fiber members (L694), and it
fixes what the coordinate cannot do: nothing here reads an orbit.

## Proof

Theorems 1, 2 and 4 of this claim's
[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/_index|derivation package]],
proved there in full: finite correctness by rung-wise
invertibility of the odd `D_j` modulo `M_j` and induction; realizability by
Koenig's lemma on the finitely branching nonempty tree plus cofinality;
injective bonding from (LC) (`|delta| <= Q_{J+1} < M_J` forces `delta = 0`);
the translate-run structure and size bound by [[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]]'s Lemma 1 and Theorem 2
(read live at `proved | 0`); support constancy because fiber members differ
by ordinary integers and a straddle would need `-1` and `0` in one fiber,
killed at every rung by `r(0) = 0 != S = r(-1)`.  The content survived the
compositions package's independent hostile verification at these clauses,
on the record at
[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/_index|derivation/evidence/verify/]].

## Scope and sign-site

Pure coordinate mathematics; the `+1` is spent nowhere and no orbit is
read.  Consumers quantifying orbit predicates over fibers spend the sign at
their own transfer identity (L694 does exactly that, conditionally).

## How to verify

```sh
python3 evidence/main.py
```

The dispatcher runs the shared derivation package's `main.py` (bare-spine certificate,
26 checks, exhaustive residues and fibers through `2^19`) and
`independent_check.py` (shared-nothing group check) in place, bare
python3, outputs under the package's gitignored output homes.

## Current standing

Proved, tier 0 — author-recorded.  Clause content survived one independent
hostile verification cycle (graded on the shared derivation package's
verify surface); this card/statement pairing has not itself been audited.
On 2026-10-07 the statement's `E_{j+1}` set-builder was corrected from
`{... : reduction mod M_j in E_j}` to `{... : 0 <= t < l_{j+1}(r_{j+1}),
reduction mod M_j in E_j}`, restoring the lift range the derivation's
`U_{j+1}(t)` carries (derivation, "Reading-only reconstruction", (RF)).

## Roadmap

- [x] Exact statement; exhaustive finite certificates; independent cycle over
  the source clauses.
- [ ] Fresh-context adversarial audit of this card's statement pairing.
- [ ] Kernelize (i)-(ii): the lift filter and the (LC) injectivity are
  finite case analysis plus one Koenig argument.

**Next:**

1. An independent reviewer adversarially audits the card-to-derivation
   correspondence (naturally beside the shared package's repaired Theorem 6
   sentence).
2. Kernel target after that audit.
