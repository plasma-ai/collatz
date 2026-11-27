---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence
desc: Replayable exact integer controls for L3786-L3791 and finite searches testing the open separated cycle-loss bound.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/main.py
```

The default runs every declared check below and exits nonzero on a failed
guard. `--quick` omits the structured searches and partition enumeration;
it retains every proof-oriented control and the full finite potential
certificate. The checks use the shared `tools.Checker` harness and remain
active under `python -O`. Fresh diagnostic transcripts go to ignored
`output/`; a transcript is not a verification record.

The owning [research account](../_index.md) states the conditional L527
consumer. The universal elementary arguments are in the claim proofs for
[[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786]],
[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787]],
[[theory/g1_tower/L3788_terminating_deep_pd_runs/_index|L3788]],
[[theory/g1_tower/L3790_positive_generalized_cycle_loss/_index|L3790]] and
[[theory/g1_tower/L3791_residue_log_potential_obstruction/_index|L3791]].
They have author standing only. No finite check proves the
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|open unbounded
cycle estimate]], an infinite H1 source, or L527.

| Program | Exact retained scope |
| --- | --- |
| `util/separated.py` | Complete positive-word normalization, full integer coefficient charges, 800 deterministic random fixtures, 24 ramp prefix/gap choices, and explicit merge, phase-inversion and source-absorption controls. The random fixtures themselves have no merges or absorptions. |
| `util/eventual_separation.py` | Twelve prefixes from three fixed full-word sources, h=2,3,5, with shallow initial exceptions, exact absorbed clocks and coefficient overhead. |
| `util/terminating.py` | Nine modularly constructed terminating words: theta=2 with k=1..4, theta=3 with k=1..3, theta=4 with k=1..2. Exact word, banks and pd scores; the terminal power of two certifies the long tail. |
| `util/source_and_potential.py` | Thirty-six paid entry/closing controls; the seven-edge cycle repeated 1,2,4,16 times with all prefix valuations; matched residue families h=2,3,5 and moduli 1,5,8,35,97 at three exponent increments each. |
| `util/finite_certificate.py` | Recompute the seven exact cycle edges and the integer mean-loss inequality; verify every generalized edge among 171 banks prime to 6 at most 511, 2<=K<=128 and every admissible D>=2 via its maximizing D. |
| `util/structured.py floor` | Original sources 1,7,27,97; separation thresholds 256,384,512; D from s through 8s and requested K within eight of the nearest aD. Check each integer successor and the exact floor C^1000<=2^(951K). The floating center selects this finite search window only. |
| `util/structured.py greedy` | Greedy positive smooth remainders of 2^N-3^P, N=512,1024,2048,4096,8192, separation choices 8,32,64,128,256; merge all phase violations and check the resulting full row and integer banks. |
| `util/partitions.py` | Both 12/16-term words and every positive/signed grouping in the bounded classes specified in [controls](../controls.md), with full primitive charges and zero-subsum checks. |

`assets/positive_cycle.json` supplies exact integer edges, whose tolls and
identities are recomputed. `assets/finite_potential.json` supplies only the
proposed integer potential and its declared finite domain. Every potential
inequality is recomputed; no stored success or floating approximation is
used. `util/bootstrap.py` imports the adjacent complete-word utilities from
`joint_clock_loss/evidence/util/`, which are retained in this same corpus.
The shared exact guard module rejects failed conditions rather than relying
on Python assertions.

The structured floor search finds no first-step hit in its declared window.
The greedy class tests collapse to one coefficient under their tested
separation constraints. All finite partition scores are reported as
floating diagnostics; they do not exclude every signed or rational map.
The positive cycle gives a strict lower slope, and the finite potential an
upper slope inside one box. Extending either as banks and exponents grow
is the open arithmetic task.
