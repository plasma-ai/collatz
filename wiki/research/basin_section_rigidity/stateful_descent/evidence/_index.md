---
name: research/basin_section_rigidity/stateful_descent/evidence
desc: Exact finite policy replay, packet counterexamples, complete height-window components, native basins, and unrestricted earliest-merge tests.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# research/basin_section_rigidity/stateful_descent/evidence

[[research/basin_section_rigidity/stateful_descent/_index|..]]

[[research/basin_section_rigidity/stateful_descent/evidence/main.py|main.py]]: ...

***

Run the full deterministic evidence from the repository root:

    uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/evidence/main.py

The driver uses Python integer arithmetic, `Fraction`, and the repository
`Checker` harness. Expected runtime is seconds to a minute. It writes no
files. Every failed guard, cycle, or exhausted cap raises an error,
including under `python -O`; no unknown trajectory is assigned a basin.

The finite coverage is:

- Both reflection cases on 10000 odd indices below 20000, with path maxima
  in the descending case, and fifty exact section-normalization equalities.
- The named policy fixtures, both rejected increasing blocks, and every
  $6\pmod9$ input below 10000. Each output is replayed as a common future.
- All four native basin witnesses, with complete trajectories through a
  repeated state and the claimed cycle minimum, including each target and 1.
- Repeated packets at $r=1,2,3,5,6,9,10,20,40,80$; delayed packets at
  $r=1,2,4,10,20,40,80$. Every possible probe is checked at each prefix
  state. The tested inputs also receive replayed eventual certificates.
- The twenty least positive diagonal CRT starts for each $1\leq H\leq80$,
  yielding 1600 guarded policy certificates without unresolved inputs.
- Exact affine-budget updates; four counterexamples to $k\geq h+2$;
  general and case-A peak windows for $h=1,\ldots,8$ with attaining paths;
  fourfold windows for $H=5,6,8,12$; and diagonal windows for
  $H=12,18,24,40,60,80,120,180$. Each window is a complete connected
  sublevel component, with closure checked under every possible edge.
- Integer cylinders for words $(oP)^r o^L$, with $r=0,1,2,3$ and
  $L=5,10,20,40$, checking exact branches and the delayed-peak formula.
- The complete smaller-orbit union through 200000, the five named merge
  witnesses, their depths and owners, the final vertex count, and maximum
  necessary odd-run count 28.

The required exact inputs and witness tuples are retained in `main.py`;
the CRT and packet formulas regenerate their integer starts. There is no
cached success artifact. The helper checks support the finite statements
and attack the interfaces of
[[theory/models_computation/L5054_odd_run_reflection/_index|L5054's reflection]],
[[theory/models_computation/L5055_bounded_depth_rank_excursion/_index|L5055's
delayed cylinders]],
[[theory/models_computation/L5056_guarded_descent_height_barrier/_index|L5056's
height bounds]], and
[[theory/models_computation/L5057_delayed_packet_compensation_failure/_index|L5057's
packet constructions]]. Their infinite conclusions rest on their proofs.
The tests establish no global convergence, uniform unrestricted run
bound, asymptotic stopping rate, or finite exact section dimension.
