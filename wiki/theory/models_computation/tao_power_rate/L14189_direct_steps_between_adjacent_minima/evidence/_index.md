---
name: theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence
desc: |
  Check the competing paths, the short blocks of label increments
  and the residue classes used in the frequency estimate for
  adjacent phase minima.
tags: []
sources: []
created: 2026-12-22T21:31:44Z
updated: 2026-12-22T21:39:25Z
---

# theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/main.py
~~~

Allow a few seconds. The default run and `--quick` do the same
calculation. The [program](main.py) uses Python integers, exact
fractions and the repository checker. All inputs appear in the
program and the [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|proof of L14189]].

* Section 3. Compare the four pairs of words at their common
  endpoints. Enumerate direct runs of length zero through four on
  costs $1,2,4$ after switches of sizes one through three, applying
  the stated restrictions to recover the list through defect two.
* Sections 4 and 5. Check the five updates of the competing path,
  the three affine continuations of $11$, including both choices
  of last costs for an even endpoint, and the comparison at step
  20 in $101010$. Two evaluations determine an affine identity.
* Sections 6 and 7. Pull back final residues to the starting site,
  check the four classes of cost three and the action of $WUU$ on
  the two classes modulo 256. For each of the five even input
  classes before $L$, check the prescribed prefix, the remaining
  low bits at each actual step and the offset or phase comparison.

The proof justifies the ranges, the transfer from each residue to
all its lifts, the grouping of blocks and the limiting arguments.
The program checks no instance of an additional cycle or escape.
