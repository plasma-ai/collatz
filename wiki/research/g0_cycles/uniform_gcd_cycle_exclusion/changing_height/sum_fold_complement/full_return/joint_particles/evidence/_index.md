---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence
desc: "Replayable exact checks of joint particles, local rays, complete flag minima and full-conductor transfers."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:35:05Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence/main.py|main.py]]: ...

***

## Contract and command

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence/main.py
```

The full deterministic check takes about a minute or less on a typical
development host and uses exact Python integers and fractions. It needs
the repository environment and no external solver, network, Lean build
or private input. There is no reduced-coverage mode. Failed arithmetic
obligations raise a nonzero exit even with Python optimization enabled;
the entry point uses the shared Checker and reports its finite scope.

## Exact inputs and reconstruction

The complete long source is rebuilt from the explicit words and original
forcing retained with
[[theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_index|L2373's complete construction]].
The constructor is `word_transport/evidence/util/dense_transport_completion.py`
under the full-return valuation/source-transport tree. Its original
forcing is the `active_sum_and_difference` entry of
`compensated_words/evidence/assets/complete_sources.json`, in the parent
owner of `word_transport/`. The exact mask183 input and its flag transport come from
[[theory/g0_cycles/L2379_complete_word_residue_interval_obstruction/_index|L2379's retained word-switch construction]],
implemented in `word_event_constraints/evidence/util/residue_switches.py`.
The H8 word and original flags are written explicitly in L10205; its
original forcing is recomputed as the least common denominator of all
literal rational phases. The same forcing is retained for every later
comparison. No cached coordinate file is read.

The H40 ray is rebuilt from L2378's explicit adjacent-flag path and the
stride in L10204. Other local controls use the retained
`ordinary_phase_charge/evidence/util/pair_maximum.py` and
`word_event_constraints/evidence/util/local_paths.py` constructors.
The H49 certificate is rerun through the retained `one_defect.py`
implementation. The evidence resolves all these imports relative to
its own path and the repository root. Required exact inputs are in the
corpus; none depends on a scratch directory or machine-local path.

## Checked clauses

- Every column of all three complete sources satisfies the integral particle recurrence, exact valuations, full half-numerator equations, positive band, ordinary inverse and drift identity. The lattice counter agrees with small direct counts and its displayed population/capacity bounds are checked as integers.
- Five exact local-ray samples preserve both actual denominators, all literal steps, high valuations and ternary tags. The proof of the ray for all nonnegative parameters is algebraic in L10204; finite samples do not stand for that proof.
- Every two-toggle increment is compared with the recomposed full signed numerator. Exact integral rank descent reaches the stated endpoints; all four-toggle neighbors at each endpoint are tested. The dynamic-program certificate covers every odd flag pattern on each long word. Attainment, normalized primitive period and original literal period are checked separately.
- The 32 H8 flag patterns are all recomposed. The one-phase bound that does not attain the full maximum is rejected as a certificate; the separate exhaustive comparison supplies its minimum.
- Every positive two-position transfer is tested against the COMPLETE unsigned residual, with the exact coverage count. The both-block repair rebuilds both full numerators, every inverse phase, literal transition, closing seam and original rank. New actual denominators are recomputed.
- The positive and negative native controls, multiplier-five controls, local transition, six small resets and the complete H49 certificate retain their original scope. No finite local window is treated as a closed source.

## Outputs and limitations

The generated `output/particles.json`, `output/flags.json` and
`output/transfers.json` are disposable exact reports. They are never read
as evidence inputs and are ignored by Git. The entry point rebuilds all
their mathematical data. A fresh clone needs no saved success output.

The checks support the exact statements of L10203-L10206 at author
standing only. The changed-forcing examples do not supply a forcing-one
source-conditioned operation. The local ray does not assert closure or
seed reachability. The state capacity supplies no occupancy theorem.
The global flag minima cover fixed words, not arbitrary word changes.
No E_min exclusion, whole-pillar proof, independent review or tier
promotion is claimed.
