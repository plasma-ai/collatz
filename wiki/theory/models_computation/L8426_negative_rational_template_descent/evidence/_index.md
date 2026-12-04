---
name: theory/models_computation/L8426_negative_rational_template_descent/evidence
desc: "Exact analytic-tail inequalities, gap reduction, all expanding cores and partial windings, literal ordinary-input guards, and native controls."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:47:02Z
---

# theory/models_computation/L8426_negative_rational_template_descent/evidence

[[theory/models_computation/L8426_negative_rational_template_descent/_index|..]]

[[theory/models_computation/L8426_negative_rational_template_descent/evidence/main.py|main.py]]: ...

***

[main.py](main.py) reconstructs the complete finite reduction and
guard remainder, with an additional unpruned check for whole
windings. It also retains the ordinary run-count and 27 coverage
controls, and a bounded first test of the open single-winding
first-crossing extension. The entry point uses exact integers and fractions, has no
quick mode, and retains its checks under optimized Python. It does
not verify Rhin's theorem or confer independent standing.
