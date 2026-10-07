---
name: theory/g0_cycles/L717_one_defect_uck_exclusion/_proof
desc: |
  Composition of the one-defect Wronskian closure with Hercher's
  published small-minimum exclusion, including the hit-to-cycle
  bridge and the distinction between necessary and actual divisibility.
tags: []
sources: []
created: 2026-09-07T12:56:34Z
updated: 2026-10-07T20:12:46Z
---

# theory/g0_cycles/L717_one_defect_uck_exclusion/_proof

***

This is the author-recorded proof composition for
[the claim](_index.md). The full algebra remains in the canonical
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|Wronskian transfer derivation]]
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|uniform closure proof]].

## Transfer and the large-m cover

Use the claim's notation and put `s=m-1`. For a word u, write
`D(u)=2^{sum u}-3^{|u|}`. Concatenation gives
`rho(uv)=3^{|v|}rho(u)+2^{sum u}rho(v)`; the resulting rotation
congruence, with `gcd(6,Delta)=1`, makes divisibility by Delta
invariant under cyclic rotation. It suffices to consider `w=C'C^s`.

Set

    D = 2^{k+h}-3^k,    D' = 2^{k'+h'}-3^{k'},
    r = 3^k-2^k,    r' = 3^{k'}-2^{k'},    W = r'D-rD'.

The distinct-circuit hypothesis gives `W!=0` by the exact valuation
formula in the transfer derivation. Both conductors are nonzero.
The specialized transfer is

    D rho(C'C^s) = r Delta + 3^{sk} W.

Thus an actual hit `Delta | rho(w)` implies `Delta | W`.
The converse needs an additional condition: when `j=W/Delta` is
an integer,

    Delta | rho(C'C^s)    iff    D | r+3^{sk}j.

The sign cover is therefore applied first to the necessary
Wronskian divisibility:

- If `D,D'<0`, then `Delta<0`, outside the statement.
- If `D,D'>0`, transfer Theorem A gives `Delta>|W|>0`
  for every `m>=2`, excluding `Delta | W`.
- In either mixed-sign stratum, the uniform closure proof excludes
  `Delta | W` for every `m>=92`.

The last step consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's strict
effective irrationality measure]] at tier 1, read live, to obtain

    1 < 2^A/Delta < 2^{10} K^{14}.

Under `Delta | W`, the transfer supplies the integer
`V=D(rho(C'C^s)/Delta+1)=2^{k+h}-2^k+3^{sk}j`, whose exact
valuation is `v2(V)=k'`. The magnitude bound `2^{k'}<=|V|`
makes the width bound effective in the mixed-sign cases. The
positive repeated-conductor case also uses transfer Theorem B's
first-positive-cell restriction. The two unbounded-parameter
contradictions for `s>=91` are proved on the closure page;
no bounded census replaces them.

## Actual hits with at most 91 circuits

It remains to exclude actual hits when `2<=m<=91`.
Suppose `x=rho(w)/Delta` is a positive integer. Composition of the
prescribed affine steps `t -> (3t+1)/2^{e_i}` gives

    x_K = (3^K x+rho(w))/2^A = x.

All intermediate values are positive dyadic rationals. If one first
has negative 2-adic valuation, then `3t+1` has that same negative
valuation, and each subsequent division by `2^{e_i}` decreases
it. Such an orbit cannot return to x. Hence every iterate is an
integer. An even iterate would make the next iterate nonintegral,
so every iterate is odd. Since the following iterate is odd,
`e_i=v2(3x_i+1)` is exact. The hit is consequently a genuine
positive cycle of the odd Collatz map.

For comparison with Hercher, use the shortcut map
`T(t)=t/2` for even t and `T(t)=(3t+1)/2` for odd t.
The circuit `(1^{k-1},h+1)` gives k consecutive odd shortcut
steps followed by h consecutive even steps. Both runs are
nonempty, and each circuit contributes one local minimum.
The traversal therefore has m local minima; its minimal cycle
has at most m, even if the traversal repeats a shorter cycle.

The cycle is nontrivial. The trivial odd cycle has only exponent 2.
For the displayed word to consist entirely of 2's, both circuit
pairs would have to be `(1,1)`, contrary to their distinctness.
Hercher's published exclusion of nontrivial positive cycles with
at most 91 local minima therefore rules out the remaining hit.
Rotation invariance returns the conclusion to every b0.

This small-m step excludes actual `Delta | rho(w)` hits. It does
not assert that every mixed-sign cell satisfying `Delta | W`
is impossible for `m<=91`; the additional conductor divisibility
above remains necessary for ordinary integrality.

## Source standing and evidence

[[../library/hercher_2023_no_mcycles_91/_index|Hercher's retained source card]]
supplies Theorem 23 (arXiv:2201.00406v3, pp. 15-16, the held copy;
published in *Journal of Integer Sequences* 26 (2023), Article 23.3.5),
with Definition 5's local-minimum count.
It is consumed as published, at claims-checked standing. The
small-m step inherits the verification floor X_0 of Definition 4
and the Simons-de Weger bounds used by the published proof.
The library records the printed Theorem 21 proof issue and the
corpus's L183 repair; that record does not provide proof-verified
standing for the whole source or reverify its C++ computations.
L183 is recorded here as a source qualification, not as a
separately consumed premise. These small-m source inputs are
not used by the `m>=92` Wronskian argument.

The retained
[Wronskian evidence driver](../../../research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer/main.py)
and its
[exact bounded-domain specification](../../../research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer/assets/cover_spec.json)
remain in their canonical homes. The
[route evidence entry point](../../../research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/main.py)
reruns the associated probes. They support the identities and
finite checks at their documented scope; the universal conclusion
is the proof composition above, at author-recorded tier 0.
