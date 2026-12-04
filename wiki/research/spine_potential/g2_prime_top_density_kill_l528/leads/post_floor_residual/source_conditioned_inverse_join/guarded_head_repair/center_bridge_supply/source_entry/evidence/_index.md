---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence
desc: "Complete finite integer-source pools, guarded AP preludes and literal variable blocks calibrate the still-open first-entry implication."
tags: []
sources: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T17:59:44Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence/census.py|census.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence/main.py|main.py]]: ...

***

The optional [finite first-gain census](census.py) has a separate entry point:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence/census.py
```

It covers every one of the 524288 original starts congruent to three
modulo four in $[2^{21},2^{22})$. `--quick` instead checks 2048 starts
in $[2^{13},2^{14})$ and omits the full-domain numerical pins. The full
mode may take several minutes and up to 2 GiB. It needs only Python,
the repository `tools` package and `util/gain_census.py`, and writes
no retained output. Every failure is nonzero even under `-O`.

At each possible side-entry endpoint, positive carry bounds every
strict-gain donor. If a gaining donor path has a prefix with clock below
one, deleting that prefix increases the remaining clock and leaves a
source inside the same physical bound. Repeating this deletion gives a
noncontracting-prefix donor. Thus following every source in the bound
only to its first coefficient contraction suffices for a gain-existence
test when the required side clock is at least one. Smaller thresholds
are paid by the empty side head immediately. Every enumerated source
reaches this contraction; an exhausted safety bound fails.

The original empty head is a separate candidate at its first coefficient
contraction. In the full domain, 46417 starts acquire a gain this way
that a side-only test omits, all exactly at first descent. None of these
omissions changes survival strictly before descent. The exact pairs
(original survivors, still gain-free survivors) at horizons
$5,30,60,80,100,130,145$ are respectively
$(262144,131225),(25060,6483),(4074,998),(1337,349),$
$(443,117),(134,36),(72,17)$. These are finite conditional counts,
not an infinite survival claim or a refutation of eventual forcing.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/evidence/main.py
```

The default and `--quick` run the same full check, normally under one
minute and below 1 GiB. Only Python and the repository `tools` package
are needed. Integers and fractions are exact; checks remain active
under `-O`. Inputs are the specified literal source numbers, not
scratch files or saved output.

`util/first_entry.py` enumerates every positive source $m<J_H$ for
$(n,H)=(27,59),(1567,7)$ and every unit source in that pool for
$(31,56)$. Each source trajectory is closed at a repeated state;
an unresolved time brake fails. The checker verifies the entire
incoming guard, the first-entry side and invariant relative clocks.
These complete finite pools establish the named first gains only.

`util/ap_cost.py` checks six AP/all-odd preludes at endpoint seven,
their source-height cost and the 27/31 gain-versus-tie distinction.
`util/variable_blocks.py` checks actual block recurrences on 27,31,1567
and two five-map controls, the length-nine variable-word witness,
and five repetitions of that fixed word with separately computed
positive original representatives. These are never treated as one
fixed source. `util/arithmetic.py` supplies literal affine replay.

The projective and dense relaxed statements have separate executable
owners at L6036 and L6037. The source-mass identities are mathematical
arguments on the research page; no finite census is offered in place
of their missing lower forcing estimate.
