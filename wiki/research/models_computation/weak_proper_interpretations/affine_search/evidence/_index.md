---
name: research/models_computation/weak_proper_interpretations/affine_search/evidence
desc: "Optional numerical producers with explicit search restrictions and no success-as-proof contract."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:13:17Z
---

# research/models_computation/weak_proper_interpretations/affine_search/evidence

[[research/models_computation/weak_proper_interpretations/affine_search/_index|..]]

[[research/models_computation/weak_proper_interpretations/affine_search/evidence/produce_covariance.py|produce_covariance.py]]: ...

[[research/models_computation/weak_proper_interpretations/affine_search/evidence/produce_singular.py|produce_singular.py]]: ...

[[research/models_computation/weak_proper_interpretations/affine_search/evidence/produce_tail.py|produce_tail.py]]: ...

***

These optional tools require NumPy, SciPy, and, for rational covariance
reconstruction, SymPy from the prepared repository environment. They write
only to ignored `output/`. No tool here is a verification entry point.
Their floating searches, finite cutoffs and time limits cannot establish
infeasibility. A proposed exact witness must be retained with a claim and
checked by its separate `evidence/main.py`.

Run `uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/affine_search/evidence/produce_tail.py`
for complete-window tail-filtered affine fitting. It uses dimensions two
and three, all n=2,...,64, m=1,...,48, translation drift fixed to e1,
or odd eigenvalues (mu,-1/2,...) with mu=1.1,1.5,2. Its time cap is
three minutes; the fixed drift normalization is a design restriction.

Replace the filename by `produce_singular.py` for dimensions two, three,
and four with the last row of F zero and the last drift component one.
It adds the first three norm-plateau tests, uses 12 starts per dimension,
and is normally under one minute. These two first tests produced 36 local
attempts each without a successful fit; that observation is not a theorem
and need not be stable across numerical environments.

`produce_covariance.py` searches native source edges through 8192 for a
positive period-three covariance witness, then attempts exact rational
reconstruction of its finite support. It normally runs within one minute.
The accepted 34-edge witness and its solver-free checker live with L8285.
Discovery output is never a substitute for running that checker.
