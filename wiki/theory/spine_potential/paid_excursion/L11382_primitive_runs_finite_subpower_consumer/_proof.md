---
name: theory/spine_potential/paid_excursion/L11382_primitive_runs_finite_subpower_consumer/_proof
title: "Argument for L11382"
desc: "A logarithmic primitive run bound yields subpower finite stopping and bounded finite-part ordinary moments without a uniform source price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L11382

***

The run assumption is the open
[[theory/spine_potential/paid_excursion/L11383_primitive_logarithmic_run_bound/_index|PR bound]],
not a theorem imported by the proof. Put Z=z+1. Positive carry and
c(V)>1 give y<z at the primitive's actual source y.
By [[theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer/_index|L11381]],
for each fixed eta>0 its maximum state satisfies

    log2(M+1)<=D_eta exp(eta b) log2 Z * Z^(eta a).

Actual divisibility bounds each odd-run length by log2(M+1).
Halving bounds each even-run length by log2 M. There are at most R
runs of either kind, including partial terminal runs. Therefore

    L(V)<=2R log2(M+1)
        <=C_(eta,a,b)(1+log Z)^2 Z^(eta a).        (1)

For any epsilon>0 choose eta=epsilon/[2 max(1,a)] and absorb the
logarithmic square into Z^(epsilon/2). All constants are chosen
before varying either the source or the word. This proves the
primitive subpower assertion. The subpower equivalence in
[[theory/spine_potential/paid_excursion/L11379_primitive_finite_stopping_equivalences/_index|L11379]]
then proves the finite-stopping assertion, using its published
two-logarithm input. No uniform source price is needed.

For the moment conclusion, use the ordinary finite-precision parity
tail retained in
[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030's proof]]:
with a_0=483/500 and T=floor(log2 X),

    X^(-1) #{1<=n<X:sigma(n)>t}<=2a_0^t
    for integers 0<=t<=T.                         (2)

This component of that proof uses actual residue counting, not its
source-price hypothesis. Infinite sigma is permitted in the set in
(2). Let epsilon_0=-log2 a_0>0. For fixed p>0 take
gamma=epsilon_0/(2p) in the finite subpower bound. Every finite
sigma under X is at most Y_X=B_gamma(X+1)^gamma. Summation by
layers for values up to T and the full bound for the remaining
finite values give

    F_p(X)<=2 sum_(t>=0)[(t+1)^p-t^p] a_0^t
              +2a_0^T Y_X^p.                     (3)

The series converges; the last term is O(X^(-epsilon_0/2)).
Thus F_p is uniformly bounded. An infinite sigma is omitted from
F_p, never assigned a finite value. The full ordinary moment follows
only if all sigma values are separately known finite.

The dependence of C_r on r in L11381 is uncontrolled. Consequently
(1) does not permit eta to vary with z to conclude a polylogarithmic
bound. Nor does a bound restricted to finite sigma rule out one
infinite sigma. All conclusions retain the author standing of
L5196 and the stated source and tail inputs. Native minus's positive
cycles illustrate the danger of discarding this finite-domain
qualification; native five cannot use the positive-three premise.
