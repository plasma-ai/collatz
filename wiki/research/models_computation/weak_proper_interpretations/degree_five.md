---
name: research/models_computation/weak_proper_interpretations/degree_five
desc: "Why bounded leading-context tests miss mixed coefficients, and how the all-degree tensor argument closes that gap."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T19:30:38Z
---

# research/models_computation/weak_proper_interpretations/degree_five

***

Let P=c_empty+sum_(1<=|p|<=5)c_p N_p over {f,t,0,1,2}.
The top pure-t constraint alone permits c_(t^5)=0 while a lower pure-t
coefficient is positive and mixed degree-five coefficients remain. The
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|all-degree collapse theorem]] excludes that possibility under
all canonical contextual inequalities: every positive-degree coefficient
is zero. Thus no exact degree-five weak proper point can exist.

## Why the finite necessary cone is insufficient

The finite-context scheme uses every prefix/suffix of length at most two,
with empty prefix for B and empty suffix for D. Its leading rows use
single repeated-block prefix/suffix seeds of length at most two, with
fourth differences for the count-changing carries and third differences
for the count-preserving carries. This produces 5921 finite rows and
2505 leading rows. Numerical failure to express -c_(t^4) in that cone
with c_(t^5)=0 is not an exact feasible primal witness or a global
degree-five counterexample.

Single repeated blocks produce symmetric powers of letter-count vectors.
They do not identify arbitrary ordered top tensors. L5309 instead allows
arbitrarily many ordered blocks, varies their lengths independently, and
extracts the coefficient using each block once. The four count-changing
carry differences then identify binary letters and ternary letters in
each position. An exact squeeze through the t^N-to-2^N conversion removes
all the resulting type coefficients. This proves the degree reduction
without solving a larger finite linear program.

## Reproduction scope

`evidence/produce.py` generates the stated finite and leading scheme and
runs a numerical dual search. It remains optional discovery code, not an
evidence checker. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/evidence/produce.py 5 2 --target-degree 4 --timeout 90
```

Its outputs are proposed multipliers or numerical statuses in ignored
storage. `evidence/util/reconstruct.py` can reconstruct proposed rational
multipliers. The retained quartic evidence independently reconstructs its
accepted rows and identities. Neither that finite evidence nor numerical
infeasibility is a premise of the all-degree proof.

The construction continues with order-sensitive matrix products and
[[research/models_computation/weak_proper_interpretations/matrix_construction|block properness and spectral tails]], not higher subsequence degree.
