---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence
desc: |
  Exact stdlib evidence for the keyhole renderings. Integrality: the forward
  direction on every admissible pinned-spine rung, tail-zero sets computed
  rung by rung, the exhaustive 2^19 converse with no non-integral seed, the
  (S) check at every consecutive spine pair, and the spread-ladder existence
  certificate. Divergence-side predicates: exhaustive two-rung fiber
  partitions through 2^19, tight-fiber compatibility beside all eight
  non-degenerate pinned-spine rungs, the decoded-prefix exhaustion mod 2^15,
  the periodic H1/DIV* classifications on all 510 periods of length <= 8,
  the finite-reading witnesses with computed predicate splits, twin and
  ghost checks, the L568 integer-lift witnesses, an independent driver on
  fresh heights sharing no code, and two planted-mutation audits (twelve
  mutations) that must fail closed.
tags: []
sources: []
created: 2026-07-31T05:07:58Z
updated: 2026-07-31T18:13:22Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/main.py|main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/renderings_independent.py|renderings_independent.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/renderings_independent_mutations.py|renderings_independent_mutations.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/renderings_main.py|renderings_main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/renderings_mutations.py|renderings_mutations.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/spread_ladders_exist.py|spread_ladders_exist.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/verify/_index|verify/]]: The renderings steward's independent verification instruments, adopted
whole as the keeper legs: main.py runs the four structurally disjoint
independent verifiers (algebraic decoder/intrinsics, spread NatKR,
positional predicates, finite-reading impossibility -- no author code
imported or executed; exact integers and Fractions only, no floating
logs). report.md is the docket report of record (components D1-D9
over this lead and keyhole_coordinate_intrinsics at the frozen pin;
D1-D5, D8, D9 refutation-failed; D6/D7 refuted-as-stated, both
adjudicated and repaired by the owning lane); attack_notes.md carries
the full audit matrix. The pin grades the steward's freeze, not the
working tree.

***

`main.py` is stdlib-only, exact integers, and exits nonzero if any check
fails. Its exit-determining checks:

1. **Admissibility of the pinned spine.** Every rung of
   \((5,3),\ldots,(149,94)\) has odd \(1<D_j<2^{A_j}\); the zero seed's lift
   counts \(\ell_j(0)\) are printed.
2. **Forward direction.** \(r_j(n)=0\) for every natural \(n\le Q_j\) at
   every spine rung, and \(r_j(Q_j+1)\ne0\) at every rung — the threshold is
   sharp.
3. **Tail-zero cuts.** For every tail start, the initial segment
   \(\{0,\dots,\min_j\ell_j(0)-1\}\) vanishes at every deeper rung and
   \(\min_j\ell_j(0)\) does not — the cut is sharp at every start.
4. **Exhaustive converse.** Over all \(2^{19}\) seeds on
   \((5,3),(8,5),(19,12)\), the all-zero fiber is exactly
   \(\{0,\dots,6\}\) — no non-integral seed appears.
5. **(S) on the spine.** \(Q_{j'}<2^{A_j}\) at every consecutive pair.
6. **The two readings differ.** On tight rungs the residues of natural seeds
   leave zero already at \(n=2\); on spine rungs only at \(n=\ell_j(0)\).

`spread_ladders_exist.py` is stdlib-only, exact integers, every search
bounded up front, and exits nonzero if any check fails. It certifies the
spread section: the density windows \(Q\in[n,4n]\) are inhabited for every
target \(n\le64\) and recur (eight rungs listed at \(n=7\)); the greedy
ladder with targets \(n_m=m+1\) is admissible with (T)-growth, (S) and (LC)
at every junction; the master prefix — tight rungs, the pinned spine, and
spread rungs in one ladder — passes (LC) at every junction and its spread
tail's zero-residue naturals are exactly \(\{0,\dots,\min_jQ_j\}\); and the
approximation records \(K\le700\), found by exact ratio comparison, are the
convergent denominators \(1,2,5,12,41,53,306,665\) with
\(Q_i>q_{i+1}/2-1\) at every admissible record with a known successor.

`renderings_main.py` is stdlib-only, exact integers and fractions, and exits
nonzero if any check fails. Its exit-determining checks:

1. **Two-rung fiber exhaustion.** At \(A=5,8,12,16,19\) — all \(2^{19}\)
   residues at the top height — the pair \((r_{4,3},r_{A,1})\) partitions
   \(\mathbb Z/2^A\) into singletons plus the sole double fiber \(\{0,1\}\),
   with no oversized fiber.
2. **Spine compatibility.** Beside every non-degenerate pinned-spine rung —
   all eight of \((5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),
   (149,94)\); the degenerate \((3,2)\) has \(D=1\) and fails
   admissibility — the spine residue never cuts the tight two-rung fiber on
   the signed sample seeds.
3. **Decoded-prefix exhaustion.** All \(2^{15}\) seed residues decode to
   their own parity prefix (the \(\{0,1\}\) fiber to its canonical
   representative).
4. **Periodic classification.** All 510 periods of length \(\le8\) satisfy
   H1 \(\iff\) all-ones and DIV\* \(\iff 3^a>2^p\) (105 supercritical / 405
   not), by direct pd-phase and affine-multiplier computation.
5. **Finite-reading witnesses.** At \(A=5,8,19\): the eventually-one
   witness seed is negative, congruent to 1 modulo \(2^A\), its per-rung
   readings computed from the fraction independently agree with seed 1's
   readings, its exact scales strictly increase along the tail, and the
   H1/DIV\* split (false/false on seed 1's word, true/true on the witness)
   is computed from the periodic classifiers, not asserted.
6. **Twin and ghost.** Nine signed seed pairs decode by the same rule (the
   sole \(\{0,1\}\) canonicalization recorded), and the constant-one seed
   \(-1\) is admitted with supercritical multiplier — the L34 ghost is not
   falsely killed.
7. **The L568 lift witness.** \((D,b)=(13,1)\): same residue and
   \(\langle2\rangle\)-coset for \(b\) and \(b-D\), valuations 0 and 2.

`renderings_independent.py` shares no code with `renderings_main.py`: direct
forward grouping over all seeds at the fresh heights \(A=6,7,9,11,14,17\),
the cylinder-inverse bijection on all 8190 nonempty words through length 12,
independent finite-reading witnesses at \(A=6,11,17\), and the second L568
conductor \(D=5\).

`renderings_mutations.py` and `renderings_independent_mutations.py` plant
twelve content mutations between them (expected fiber, anchor conductor,
seed-1 period, ghost itinerary, twin negation, witness tail, spine reading
source, witness reading source; positioned numerator, cylinder sign,
eventual-tail fixed point, lift-loss conductor) and require every mutated
run to exit nonzero with a named failure.

All four rendering drivers take an optional JSON output path defaulting to
`output/` beside themselves.

Exact rerun:

```sh
python3 evidence/main.py
python3 evidence/spread_ladders_exist.py
python3 evidence/renderings_main.py
python3 evidence/renderings_independent.py
python3 evidence/renderings_mutations.py
python3 evidence/renderings_independent_mutations.py
```
