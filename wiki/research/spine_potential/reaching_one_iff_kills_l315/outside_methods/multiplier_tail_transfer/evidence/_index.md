---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence
desc: |
  Exact guarded surgery, prescribed shadows, affine-state costs and complete
  signed and positive control tails. The checks do not decide natural H1.
tags: []
sources: []
created: 2026-10-21T10:49:15Z
updated: 2026-10-21T10:49:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence/main.py|main.py]]: ...

***

The checker supports the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/_index|multiplier transfer attempt and its scoped failures]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence/main.py
```

The full run uses exact integers and fractions, one thread, and normally a
few seconds. It requires the repository's Python environment and offers no
reduced mode. The checks also run under `python -O`.

The finite domains are all 1920 two-odd operations at depths twelve through
71 and odd cores one through 63, covering all eighteen depth phases; 1408
instances of the source's single-odd operation; all 510 parity words of
lengths one through eight in the prescribed-shadow construction; and 25
instances of the synchronous and equal-one-count affine degeneration.
For a shadow length `L`, the tested depth is the least `d=13 mod 18`
with `d>=34(L+1)`. The affine controls use `r=0..24` and the least
depth in that same phase satisfying `d>=21(6+2r)`.
Every branch of the actual modified trajectories is checked. The universal
construction and bounds are proved on the owning page.

The shadow checks verify the exact geometric-cutoff inequalities and the
initial odd-run coverage at every claimed source pd time. Those inequalities
control the entire future, independently of termination. They do not assert
pd for the output words. The positive depth-103 control instead runs both
trajectories to their repeated final cycle and computes future score maxima
over one period, which bounds all later periods. Exhausting its specified
10000-step limit fails that required certificate.

`assets/controls.json` retains the exact signed input pair and closed paths,
the positive pd input, and the finite meeting input. The signed paths were
found by an exploratory bounded search; replay checks each transition and
the final cycles without repeating that search. Source `-1` has infinite
depth. The other cycle's maximum depth is four at `-17`, proving a cofinal
bounded-pd subsequence. This is a counterexample only to signed H1 transfer.

The positive pair and meeting are terminating diagnostic inputs, not natural
H1 examples. No census of meetings or finite lookahead is used as evidence
for the open positive-natural H1-preservation law. These author checks
confer no independent verification tier.
