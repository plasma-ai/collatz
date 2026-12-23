---
name: theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence
desc: |
  Enumerate the first equal-count meetings at distance four,
  compare both prefix duration bounds and replay the three
  examples at depths 38, 46 and 50.
tags: []
sources: []
created: 2026-12-23T03:08:07Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence

[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence/main.py|main.py]]: ...

***

Run the [program](main.py) from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence/main.py
~~~

Allow a few seconds. Both the default and `--quick` run the full
calculation using Python integers and the shared evidence harness.
All inputs are in the program. The
[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_proof|proof of L14431]]
reduces the sharp depths to the following finite checks.

* **Section 4.** Lift every admissible block word through 16
  blocks. At each level $a$ check the number $2^a$ of distinct
  representatives and compare each start with the start four
  larger at every shortcut date through $3a$ or first success.
  Check the complete list of successes and their first dates,
  counts and endpoints. The partner has no word restriction.
* **Section 5.** At every prefix length $p$ through four with
  the deadline and through six without it, enumerate all $2^p$
  words. Search inverse gaps using the respective duration
  bounds $3p+4$ and $4(2p+1)-2$. Compare the strict threshold
  by clearing positive denominators. Check the complete lists
  of failing words, including the empty lists.
* **Section 6.** Read the three words directly and check their
  odd counts, final states and eligible positions of four
  consecutive $110$ blocks. Check the first meetings for the
  shifts $+4$ at $Z$ and $-1,-3$ at $X$. At depth 46 check
  the first nine gaps to $q$ and the first synchronization of
  $2v$ and $2v-7$ at step 70.

The computation does not prove the sign argument or the
optimizer duration bound. Those deductions and the transfer
from residues to all positive lifts are in the proof.
