---
name: theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence
desc: "Full native original-price witnesses, signed-carry replay, and complete inverse cycle chains in every phase."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:41:44Z
---

# theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence

[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_index|..]]

[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) with `uv run --no-sync python` from the repository
root. It uses exact integers, `tools.Checker`, and the retained paired-refill
word certificate by its repository path. It runs below a minute on one CPU
and reads no cached output. The optional quick flag has the same coverage.

The five (r,t,s,b) fixtures are (37,1,2,1), (37,1,3,30),
(38,2,10,300), (80,1,2,33), and (150,2,5,100). Each is constructed
on the full native source progression, retaining n,h and both actual
words. At all b+1 source endpoints the checker exhausts the three
inverse cycle chains until their first invalid odd inverse, with no
length or weight pruning. It verifies their common minimum and its
failure to pay n. Source and head parity, the full ternary reserve,
and the disjoint native controls are checked separately.

The finite witnesses calibrate the proof; they do not justify its
unbounded quantifiers by extrapolation.
