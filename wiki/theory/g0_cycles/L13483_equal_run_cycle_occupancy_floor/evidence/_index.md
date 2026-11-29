---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence
desc: |
  Exact checks of each step of the occupancy floor's proof, the circuit
  recurrence, the address, occupancy and walk lemmas and the count, on
  every integer cycle of the maps 3x+q with the claim's circuit
  structure in a finite census, with one control.
tags: []
sources: []
created: 2026-11-29T07:15:20Z
updated: 2026-11-29T08:18:16Z
---

# theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index|..]]

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/_index|verify/]]: Independent verification records for L13483: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted on its conditions), the record L13483's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py

The full run takes about 10 seconds; `--quick` runs a smaller census in
under a second. Exit status 0 means every check passed.

**Why the maps `3x+q`.** No positive cycle of the shortcut map is known
in the family of [the claim](../_index.md), so the claim cannot be
tested on an instance. Every step of
[the proof](../_proof.md) up to the bound `N <= 2^j` of its section 3
holds, with q in the places its last section names, for the maps
`x -> (3x+q)/2` on odd x with q odd and positive; the later steps,
which show that the cap `2^k` is not active and derive the two
inequalities, use `q = 1`. Those maps have integer cycles with the
same circuit structure: k
odd steps, then `l` or `l+1` even steps. Each primitive gap word whose
cycle is positive has exactly one such cycle with elements prime to q,
for one q. The run checks
the proof's steps on all of them in a finite range.

**What is checked.** All arithmetic is exact integer arithmetic.

1. The circuit recurrence against the map T itself: on 4000 random
   windows (run lengths 2 to 14, one to six circuits), the least
   residue the recurrence prescribes starts k odd values and then
   exactly the prescribed number of even values, circuit after circuit.
2. On every primitive gap word of length 3 to 13 with a positive cycle,
   for run lengths 2 to 9 (71293 words): the recurrence with q; that
   the circuit starts are distinct; Lemma 1 with its exact exponent,
   and the extra bit of the proof's remark; Lemma 2; both inequalities
   of Lemma 3; and the count of section 3 in the form the proof's last
   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`. On this census neither the count
   check nor the Lemma 2 check meets a case in which it could fail. At
   every level j with `2^j < m`, every cycle has
   `a_min + 1 > 2^(j lam)`, so the count names no position. Wherever two
   or more `a_i` lie below `2^(j lam)`, no two circuit starts are
   followed by the same j letters, so the Lemma 2 bound holds whatever
   the values are.
3. A control, with content for run lengths 2 and 3 only, where `l = 1`:
   two bits beyond the exponent of Lemma 1 are not fixed by the next j
   letters. Some pairs of circuit starts with the same next j letters
   differ there, so for those run lengths the address check is sharp.
   For `k >= 4` the control separates nothing: the recurrence at index
   `i + j` gives `3^k a_(i+j) = q` modulo `2^l`, so the next j letters
   fix `l >= 2` bits of `a_i` beyond the exponent of Lemma 1.

**Scope.** These are finite checks of the steps of a proof that holds
for all run lengths and all cycle lengths. They do not prove the claim,
and no cycle in the census is a cycle of T itself: the run prints the
number of words with `q = 1`, which is zero.
