---
name: research/models_computation/automatic_order_compatibility/minplus_construction/evidence
desc: "Portable exact failures, literal calibration inputs, a path certificate and finite min-plus construction programs."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# research/models_computation/automatic_order_compatibility/minplus_construction/evidence

[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|..]]

[[research/models_computation/automatic_order_compatibility/minplus_construction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/main.py`.
Full and quick modes have identical coverage, normally under a minute.
The program checks all four finite models on their stated samples, their
first failed edges, the sparse support hole and completion, the full
191-source packet and its actual seven calibration paths and finite Q
chains. It replays the exact rational certificate excluding the fixed
50-state word structure. Python integer/rational arithmetic and Z3 linear
coefficient extraction are used; no optimizer runs. Nothing is written.

The input models were obtained by bounded, dense or fixed-policy
min-plus synthesis. They are retained as exact arithmetic examples, not
as global ranks. Their source lists and enlarged inputs are all in
`assets/`. The packet constructor checks that the retained list is exactly
the union of the stated extra sources and the actual guarded path sources.

The finite synthesis programs in `util/` are discovery tools. They write
only to the explicitly supplied `--out` path; use ignored `output/` or
other working storage. Their outputs need separate replay before becoming
evidence. Run them with the repository's ordinary Python environment:

- `dense_search.py --sources <packet> --states 3 --coordinates 2 --rounds 1 --timeout 180000 --out <output>` tests unrestricted dense natural costs. The same dimensions cover sparse finite-sample fits by the completion lemma.
- `policy_search.py --anchor <model> --sources <packet> --timeout 45000 --out <output>` fixes the anchor's actual minimizing paths and retains all optimality inequalities. An anchor is either a bare parameter list, a dictionary with `parameters`, or a synthesis report with a successful record. The dense anchor is `wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/assets/dense_model.json`.
- `support_search.py --completion <choice> --timeout 60000 --out <output>` tests the stored sparse pair with unbounded natural costs and finite ends on the 41-source input. Choice -1 keeps its original support; 0, 1 or 2 adds one missing outgoing edge; 3 adds all three. These five tested instances are infeasible. A new unknown answer supplies no infeasibility evidence.
- `simulation_search.py --help` exposes the finite sufficient source/quotient cone template, including its native base, halving control, support and coefficient bounds. A successful output must satisfy the independent finite replay supplied with L7712.

The three claimed results have their own complete entry points:
[[theory/models_computation/L7710_exact_minplus_word_quotients/evidence/_index|exact word presentations]],
[[theory/models_computation/L7711_run_and_budget_feature_balances/evidence/_index|positive feature balances]],
and [[theory/models_computation/L7712_minplus_source_quotient_certificate/evidence/_index|the finite simulation control]].
Their proofs identify the all-word implications and limits. None of these
checks proves edge inclusion for every positive Collatz input.
