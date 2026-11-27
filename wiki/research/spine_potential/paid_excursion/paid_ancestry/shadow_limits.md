---
name: research/spine_potential/paid_excursion/paid_ancestry/shadow_limits
desc: "A cubic conditional Haar bound leaves the ordinary-integer tail-selection bridge open; negative inverse shadows remain finitely checked."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:46Z
---

# research/spine_potential/paid_excursion/paid_ancestry/shadow_limits

***

If endpoints z and c are congruent modulo 3^K, they admit the same
integer inverse parity words with at most K odd steps. For a word
of length t and o odd steps, the ancestor is (2^t z-B)/3^o;
admission is an endpoint residue modulo 3^o. Liveness is a property
of the word. Positivity of an admitted inverse is automatic from a
positive endpoint. Distinctness must still be checked: word counts
are not always counts of distinct ancestors.

The exact first test at c=-1 through K=56 has only the live words
1,11,...,1^56. It uses 4655066 search states and integer debt pruning.
The assertion for **all K is open**. In the reflected positive 3x-1
map U, the shifted identity is

    (y_t-1)/lambda_t=y_0-1-sum_(even j<t) 1/lambda_j.

An incoming live path reaching 1 merely needs at least y_0-1 even
steps; that is not a contradiction at unbounded length. The unary
cycle does not by itself classify every possible incoming live word.
The separate positive shadow at 91 in L9023 has a complete finite
tree, so its stated bounded-transport theorem does not require this
unproved all-length negative-shadow assertion.

Let H_K on Z_3 count the empty word plus all admitted live backward
words with at most K odd steps. Its Haar moments are finite sums over
3^K residues. At K=8 the first three moments are approximately
1.908855, 5.565310, 24.217955. The exact conditional excess means on
z=-1 modulo 3^j, j=1,...,8, are

    722/729, 685/729, 212/243, 65/81, 19/27, 5/9, 1/3, 0.

The finite moments do not supply an infinite bound by themselves.
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|L9024 supplies a separate carry proof of every finite Haar moment and a cubic conditional mean bound]].
Writing F(K)=1+K(K+1)(2K+1)/18+K(K+1)/2, it gives H_K<=F(K),
an exponentially small Haar word tail, and
E[H | z=c mod 3^o]<=F(32o)+483/17 for every residue c.
The finite multiplicity proof counts actual integer predecessors in
an interval of length at most o/3, with the full affine carry kept.

Even all finite Haar moments do not, by themselves, select small
values at ordinary positive integers. A counterexample to the
inference from an L2 bound is

    f(z)=sum_(n>=1) n * 1_(z=n mod 3^(2n)).

It is nonnegative and lower semicontinuous on Z_3. Minkowski gives
||f||_2<=sum n/3^n=3/4, and more generally
||f||_p<=sum n*3^(-2n/p)<infinity for every finite p>=1, but
f(n)>=n for every positive ordinary n. Its conditional means are
also polynomially bounded: at precision o the terms with 2n<=o
total at most floor(o/2)(floor(o/2)+1)/2, and the remaining
conditional mean is at most sum_(2n>o) n*3^(o-2n)=O(o+1).
Each fixed ordinary integer belongs to finitely many of these balls:
for large n the nonzero difference n-z has magnitude below 3^(2n).
Thus ordinary positive averages diverge despite the Haar bound.
This example is not the actual ancestry function and does not refute
an argument using an additional uniform ordinary-integer tail bound.

The [[research/spine_potential/paid_excursion/paid_ancestry/integer_tail|native integer-tail argument]]
does not require an all-length classification of the negative shadow.
The complete payments alone fail for every uniform constant by
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025]].
The full mixed supplier remains open: its extra ancestry would force
polynomially many long-excursion originals and divergent capped eighth
ordinary-integer moments by
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|L9026]].
The available small-cutoff moment bound does not contradict that
consequence. The conditional infinite-word Haar tail is paid, but
interchanging the ordinary-endpoint limit with the word-tail limit
still needs an arithmetic input. No all-C mixed refutation is inferred.
