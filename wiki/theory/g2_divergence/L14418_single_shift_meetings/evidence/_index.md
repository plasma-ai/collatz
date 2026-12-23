---
name: theory/g2_divergence/L14418_single_shift_meetings/evidence
desc: |
  Check the range at allowance ten and the shortcut images
  at step 128 of all positive starts through 172.
tags: []
sources: []
created: 2026-12-23T03:03:45Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14418_single_shift_meetings/evidence

[[theory/g2_divergence/L14418_single_shift_meetings/_index|..]]

[[theory/g2_divergence/L14418_single_shift_meetings/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14418_single_shift_meetings/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14418_single_shift_meetings/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use exact integers and the shared shortcut step, with no data
files. Check $172\cdot2^{10}<3^{11}<173\cdot2^{10}$ and
$T^{128}v\in\{1,2\}$ for every $1\le v\le172$.

This is the finite input to the
[[theory/g2_divergence/L14418_single_shift_meetings/_proof|exclusion for simple witnesses]].
The projection, the equivalences and the sampled bounds are
proved separately. This check tests no instance of escape or
of an additional cycle.
