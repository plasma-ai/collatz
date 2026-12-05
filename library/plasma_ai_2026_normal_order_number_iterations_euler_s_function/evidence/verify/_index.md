---
name: plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/verify
title: Verification records for the Euler-iteration formalization
desc: |
  This corpus's verification records for the held Lean formalization of
  Plasma AI's preprint on the iterations of Euler's function: the receipt of
  its rebuild, Comparator check and kernel replay, and the statement-fidelity
  audit of its three challenge statements with the audit's distinct grade.
created: 2026-10-14T20:39:30Z
updated: 2026-12-05T06:57:10Z
---

# Verification records for the Euler-iteration formalization

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/_index|..]]

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/verify/replay_receipt|replay_receipt]]: Build, Comparator check and kernel replay of Plasma AI's Euler-iteration
formalization at 4ea44bf on Lean v4.35.0-rc3, on 2026-10-19: Comparator
accepts its three theorems against the challenge, each replays in the kernel
from an empty environment, and each depends only on propext,
Classical.choice and Quot.sound.

[[plasma_ai_2026_normal_order_number_iterations_euler_s_function/evidence/verify/statement_fidelity/_index|statement_fidelity/]]: Accepted independent statement-fidelity audit, on 2026-10-14, of the three
statements in the Euler-iteration formalization's challenge file, with its
distinct grade: all three faithful, coverage partial, no tier awarded.

***

The records here check the formalization held in the
[archive](../assets/erdos_408_formalization.tar.gz) one step at a time. The
statement-fidelity audit compares the three statements of its
`Challenge.lean` with the questions and the theorem they formalize. The replay
receipt records the rebuild of the formalization, Comparator's check of the
three theorems against `Challenge.lean`, and their kernel replay from an empty
environment.

**Later change to the subject.** The replay receipt examined, on 2026-10-19,
the tree of [plasma-ai/erdos-408](https://github.com/plasma-ai/erdos-408) at
commit 4ea44bf without its `paper/` folder, and "the held archive" of its
Subject paragraph is the archive of that tree. The archive held at that path
is the tree at commit 8ff35f2 (2026-12-05 UTC), made by the same recipe, and
the replay was not run on it. The two archives hold the same 3,962 files, and
two of them differ, neither a Lean source nor a build file:

- `README.md` gains one sentence, on the formalization's registration in
  Palomar.
- `formalization.yaml` names Plasma AI in its author and
  responsible-maintainer fields.

The other 3,960 files are the same byte for byte: all 3,938 Lean sources,
`Challenge.lean` and `Solution.lean` among them, the build files
`lakefile.toml`, `lean-toolchain` and `lake-manifest.json`, and
`comparator.json`. No Lean source and no build file names either changed
file. The receipt's command, [replay.sh](../util/replay.sh), compares the held
archive with the public repository at 8ff35f2, where the run the receipt
records compared with 4ea44bf. The receipt stands as filed.
