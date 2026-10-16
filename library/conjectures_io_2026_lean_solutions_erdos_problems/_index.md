---
name: conjectures_io_2026_lean_solutions_erdos_problems
title: "Conjectures.io (2026): sixteen Lean solutions of Erdős problems, replayed"
desc: |
  Records sixteen Conjectures.io Lean solution files by URL and SHA-256 and
  keeps the kernel replay of each on the repository's pinned toolchain. One,
  a covering-congruence proof built on the periods of 2^n modulo the moduli
  of the cover, is context for representations by powers of 2, the L527
  covering-congruence lanes and the corpus's Lean work.
tags: []
sources: []
license: reserved
created: 2026-10-14T02:00:00Z
updated: 2026-10-15T23:40:39Z
---

# Conjectures.io (2026): sixteen Lean solutions of Erdős problems, replayed

[[_index|..]]

[[conjectures_io_2026_lean_solutions_erdos_problems/evidence/_index|evidence/]]: Keeps the kernel replays of sixteen Conjectures.io Lean solutions on the
repository's pinned toolchain; the solution files themselves are fetched by
URL.

[[conjectures_io_2026_lean_solutions_erdos_problems/source_record|source_record]]: Lists the sixteen Conjectures.io records whose Lean solution files were
replayed, with each file's URL, size and SHA-256, and the terms that keep
the files out of the library.

***

Conjectures.io publishes Erdős problems as Lean tasks, each pinned to a
formal-conjectures statement, and pays for kernel-checked solutions that pass
its review. This card records sixteen solution files, listed in the source
record, and keeps their replays.

**The files.** Each solution is one Lean source file served by Conjectures.io
at `https://conjectures.io/results/<record id>/solution/download`. The
[source record](source_record.md) lists
the sixteen records with each file's URL, size and SHA-256.

**Holding terms.** The library holds none of the files. Conjectures.io's terms
of service (<https://conjectures.io/terms>, effective 13 August 2026, read
2026-10-14) leave ownership with the submitter and license the files to
Conjectures.io alone, so the term recorded is `reserved`; the source record
quotes the clause. A reader fetches each file by its URL and compares its
SHA-256 with the source record.

**The replays.** [evidence/verify/](evidence/verify/_index.md) keeps the replay
driver, the formal-conjectures ports to the pinned toolchain and one dated
receipt per record. All sixteen replays passed.

**Read status.** The files were rebuilt and replayed in the kernel, not read
as proofs. Each receipt's statement check reads what the replayed target
states; nothing else in a file was reviewed.

## Bears on

**Bears on.** One record only: `244ff2d0`, the Grechuk variant in the source
record, whose replayed target states that infinitely many even numbers are
not a prime plus at most three powers of 2. The file proves it by a covering
system on the exponent: every residue modulo 720 lies in one of 28 classes
n = r (mod m), each paired with an integer q > 1 for which 2^m = 1 (mod q),
so that 2^n is periodic modulo q (its lemmas `two_pow_mod_period`,
`cover_system` and the `CoverCert` certificates). That makes it context for the corpus's
representations by powers of 2 and for its covering-congruence lanes: the
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|odd-frame periodic relaxation lead]],
which carries relaxations of covering systems at odd moduli, and the
literature sweep of the
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|pair rigidity saturation route]],
which has covering congruences among its lanes. As a Lean file replayed in
the kernel on the repository's pinned toolchain, it is also a worked example
for the corpus's Lean work. The file was replayed, not read as a proof, and
no corpus page consumes it. The other fifteen records have no tie to the
corpus.
