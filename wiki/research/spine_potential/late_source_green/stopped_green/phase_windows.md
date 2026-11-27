---
name: research/spine_potential/late_source_green/stopped_green/phase_windows
desc: "Exact lift and collision identities accompany explicitly finite floating tests of dense, sparse, and positive versus negative horizon laws."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# research/spine_potential/late_source_green/stopped_green/phase_windows

***

The exact least-residue lift is in the proof of
[[theory/spine_potential/L11969_partial_sum_green_consumer/_index|L11969]],
and the early collision criterion and Haar moment calculation are
[[theory/spine_potential/L11977_residue_green_moment_limits/_index|L11977]].
These identities retain the complete original laws. The tests below
are floating diagnostics, not certificates or uniform theorems.

Call a level o dense when binom(K,o)>=3^o. A proposed positive
cover of the dense levels already has excessive ratios in finite
tests: kappa^K max_y mu_dense(y)/nu(y) is about 8.37,10.69,94.06
at K=9,12,22, against allowance 0.9. At K=22 the exact level-o
counts include maximal multiplicities 176,228,240,121,38 at
o=4,5,6,9,12. Thus even the populated levels cannot simply be
declared pointwise flat. No asymptotic growth rate is inferred.

The corresponding dense L2 ratios divided by dense mass are about
3.9,4.6,4.4,4.4,6.1 at K=9,12,16,20,22. This bounded finite
panel is not a uniform L2-flatness theorem. A Holder repair that
continually raises the future moment eventually reaches exponent
at least one, where the free strict contraction is unavailable.
The actual signed source/future pairing remains the missing input.

At K=12,16,20,22 the floating L11977 criterion passes respectively
through s=7,11,15,17. Beyond every destination band its low-band
factor fails exactly. Consequently extending the early finite
window alone cannot pay the complete late future.

Sparse-level images can look regular for many further steps: at
K=16,22 their normalized future-moment ratios stay near one through
age 64. Replacing the positive lift 3^o+rho by rho-3^o keeps the
same residue counts and tilt weights but has very different late
futures. At age 200 the tested positive ratios are approximately
0.304,0.616 and the negative ratios about 3.35e8,1.75e7. The
negative lift contains -1, with expanding multiplier 3/2. These
samples locate a needed integer-slice distinction; they do not
prove an all-band positive estimate.

The finite domains and all scripts are retained under this owner's
evidence. From the repository root, run the optional diagnostic
producer with `--phase-tests` to reconstruct K=6,...,22 density
panels, K=12,16,20,22 collision windows, and K=16,22 sparse and
two-slice futures. Its numerical output is disposable. The exact
Green theorems and finite packets do not depend on those floating
comparisons.
