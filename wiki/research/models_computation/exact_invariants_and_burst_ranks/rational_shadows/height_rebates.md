---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/height_rebates
title: "Height charges and a binary digit gap"
desc: "The precise scopes of logarithmic-height failures and the unsupplied digit bound met by an arbitrary-constant repair."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:13:18Z
---

# Height charges and a binary digit gap

***

The number H below counts odd shortcut steps. The prefixes under
discussion stay at or above their positive source N, so they occur
before first descent and before absorption.

[[theory/models_computation/L5118_subunit_logarithmic_rebate_failure/_index|L5118 proves]] that for every gamma<1 and every
finite K there is such a prefix violating both proposed bounds

    H <= log2 N + gamma*log2(H+1)+K,
    H <= log2 N + gamma*log2(log2 N)+K.

The proof installs repeated w_g tails behind one adjustable leading
return. It does not exclude gamma>=1 with arbitrary K, nor a larger
coefficient of log2 N. [[theory/models_computation/L5119_unit_logarithmic_rebate_counterexample/_index|L5119 supplies an explicit
positive-integer counterexample]] to gamma=1,K=0 in the first bound.

## An exact remaining digit estimate

For h=3+36ell, put N_h=(680*2^h-13)/9 and G=3^36. After w_h and
a further OOE, the integer y satisfies

    y+1=17*(5*3^(h+2)+1)/16.

The next odd run has length q=v2(5*3^(h+2)+1)-4. The entire prefix
has H=h+q+4 odd steps. All of it stays above N_h.

There is a unique alpha in Z_2 given by compatible finite solutions
of 1215*G^alpha=-1. Indeed v2(G^(2^j)-1)=j+4, so each binary
digit of the exponent is determined uniquely by the next congruence.
For each ordinary ell>=0 this same lifting identity gives

    q=v2(ell-alpha).

Alpha is irrational: if alpha=a/b in lowest terms belonged to Q,
then b would be odd, and raising the defining equality to b would
give 3^(36a)=(-1/1215)^b. These are rational numbers with opposite
real signs, so their images in Q_2 cannot be equal.

On this prefix family alone, the existence of a uniform additive
constant K in H<=log2 N_h+log2(H+1)+K is equivalent, up to changing
the constant, to

    v2(ell-alpha) <= log2(ell+1)+O(1).             [GAP]

For necessity, the height bound implies q<=log2(h+q+5)+O(1),
since log2 N_h-h is bounded. If q<h+5, this gives
q<=log2(h+1)+O(1); if q>=h+5, it gives q<=log2 q+O(1), so q
is bounded. Use h=3+36ell. Conversely the displayed digit bound
makes q-log2(H+1) bounded above and yields the height bound.

This asks for bounded zero runs in alpha's binary expansion. An
integer ell<2^q with q=v2(ell-alpha) is a truncated residue whose
next nonzero digit lies at position q; its previous highest nonzero
digit controls log2(ell+1). If ell>=2^q the desired inequality is
automatic. These two cases prove the stated interpretation.

Irrationality alone does not bound zero runs. The retained finite
certificate disproves the zero-constant normalization and supplies no
universal digit estimate. Even a bound for this one alpha would not
control all the changing centers of arbitrary literal return words.
The digit assertion is an unsupplied input to a stronger quantitative
supplier, not an asserted necessary premise for qualitative Collatz.

For a fixed h and the repeated tail w_3, the exact maximum tail length
is floor((v2(9775*3^h+459)-4)/7), finite because its numerator is a
positive ordinary integer. This fixed-word payment cannot simply be
reused when the word and its center change. The original-source
switching budget in the [whole-conjecture sketch](_index.md) remains
open, with no strictly weaker keystone assertion.
