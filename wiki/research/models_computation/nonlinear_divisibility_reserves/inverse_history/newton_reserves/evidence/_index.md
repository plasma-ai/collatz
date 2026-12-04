---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence
title: "Exact evidence for Newton reserves"
desc: "Seven deterministic legs replay native dictionaries, root histories, bounded-switch exception domains, counterexamples and controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Exact evidence for Newton reserves

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py
```

The default and `--quick` execute all seven legs. `--part` names one
leg and visibly narrows coverage. Runtime is under a minute; all
arithmetic is integer or Fraction. The same obligations survive
`python -O`. Dependencies are the repository environment and the
retained original control-cycle fixture in the parent evidence owner.
Inputs resolve relative to files, not a private checkout. Output is
disposable under ignored `output/` and is never an input.

| Leg | Exact coverage and purpose |
| --- | --- |
| normal_form | Every binary word of lengths 2 through 9, one native coset source each: 7172 literal edges and 8192 closed-band checks per language; four control cycles, halt rejection, supplied GE chains and q=2 controls |
| newton | Alternating actual-root prefixes, finite-difference identities, positive-square and polynomial-normalization failures; linear-root failure and q=2 controls |
| root_reserve | 2015,1376,2044 distinct short roots plus constant, alternating, Thue-Morse and switch-creation prefixes; 16434,11786,16645 literal edges; native k^2 and switched-sum first tests; exact 4/3 control |
| current_size | Complete root-to-edge reconstruction of the increasing Xi counterexample |
| max_reserve | Rational symbolic constants and complete small-root complements for the bounded-switch theorem; 504,345,508 short-root first tests plus five long words; conditional GE clock constants |
| current_envelope | All-input floor constants and guard constants; separate native first tests; exact equal-rank 9/8 witness and 13/8 amplitude counterexample |
| forcing | Genuine GE root and seven-edge prefix, integer relaxation, exact first nonbinary reconstruction and failed relaxed floor |

`assets/witnesses.json` retains the complete native current-size
counterexample and the forcing example's genuine prefix and exact
failure data. The scripts reconstruct them rather than trusting their
presence. Each finite path cap is a hard failure if reached.
The bounded-switch root ranges are the complete finite complements
of the analytic proof in
[[theory/models_computation/L9919_max_newton_reserve/_index|L9919]].
The remaining root sets are first tests only, never evidence of an
unbounded floor. Universal implications are proved on the claim pages
L9918-L9923, with their premises left explicit. The battery awards no
independent review, formal standing or termination result.
