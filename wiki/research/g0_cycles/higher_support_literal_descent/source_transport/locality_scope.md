---
name: research/g0_cycles/higher_support_literal_descent/source_transport/locality_scope
desc: "Local-ring uniqueness and periodic-strand slope constraints do not imply a universal selector obstruction."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/locality_scope

***

Fix a word w and a prime p not dividing `6D(w)`. Its rational cycle lies in
`Z_(p)` and is already the unique solution of the source equations there.
Every residue modulo every power of p is fixed by the word. Consequently a
fixed p-integral linear calculation on that cycle needs no additional
p-integrality assumption on its input. This elementary statement is true.

It does **not** follow that the restriction `D(w)|C(w)` supplies no information
about a word selected from w, or that an ordinary-source-dependent choice of
coefficients cannot force a target numerator congruence at another prime.
The restriction is global: it selects a subclass of words and actual positive
integer values. The unique rational cycle of the *same* word is the same
object, so comparing it with an "ordinary version" of that word does not
provide an independent countermodel to a selection implication. A formal
restriction on what selectors may use would have to be stated and proved;
the local calculation supplies none.

L2561 is a useful precise warning. The offset-59 source

    w=(1,3,2,1,1,2,5,1,1,4,7), D_w=268258309,
    v=(1,1,1,1,1,5),         D_v=295=5*59

has normalized source root 1/59 and target vector
`(133,229,373,589,913,1399)/59`. The target is an integer multiple of the
actual source root at every phase; all target rows close. Five does not
divide D_w but cancels in the target numerator. At forcing 59 both cycles
are ordinary. The exact replay checks this example. It refutes a necessary
target-determinant-prime-containment rule, not L526. Calling the cancellation
"intrinsic" is a description of the calculation, not a no-selector theorem.

The denominator-intersection statement is useful without that overreach. If a literal target
is represented by a dyadic source combination divided by odd W and
`gcd(W,D_v)=1`, then its reduced denominator divides both D_v and the source
conductor. This transfers full integrality from an ordinary source. The
challenge is constructing a suitable literal representation and changed
target, not assigning each cancelled prime to a proof-theoretic category.

The determinant lattice law gives `gcd(D_v,D_w) | gcd(2^N-1,3^N-1)` for nonzero
`N=|aK-Ak|`. The product logarithm gives

    N < K*k/(3*ln(2)*min(m_v,m_w)).

For nonmerging, nonsplitting strands with nonzero weights that return by a
permutation, coefficient periodicity forces matching slopes. Indeed, rewriting
a strand across s source steps and one target step multiplies its weight by
3^(1-s)2^(E-v). Around a closed strand cycle of T target steps, the 3-adic
exponent forces net source advance T. Closing its source phase forces T=LK;
the 2-adic exponent then gives LA=(T/k)a, hence a/k=A/K. Constants that
are transported separately do not change this weight constraint.
Allowing a seam, source relations, or splitting/merging terms is not covered
by this periodic-strand argument. The coprime run-contraction construction
closes literally with unequal slopes.

The `2^(o(A))` bound from L1055 has `a<A` as a hypothesis. For a general
lower-period target this does not follow just from `k<K`; the alternative
`a>=A` only yields a size restriction from the logarithmic inequality.
For D>1 coprime to 6, define N_0(D)=lcm(ord_D(2),ord_D(3)). The
elementary unconditional bound is N_0(D)>=log_2(D+1), because
D divides 2^N_0(D)-1. No square-root lower bound or theorem that every
fully congruent target is logarithmically short is established here.

Here N=|aK-Ak|, the source counts are (K,A), the target counts (k,a),
and m_w,m_v denote positive minima. For the determinant law, combine
2^A=3^K and 2^a=3^k modulo their gcd; this gives both 2^N=1 and 3^N=1.
For the logarithmic bound, sum log_2(1+1/(3x_i)) over each positive unit
cycle and bound log(1+u)<u. These elementary statements do not constrain
an unspecified class of all source-conditioned selectors.


The [[theory/g0_cycles/L2561_fresh_determinant_prime_transfer/_index|fresh-prime construction]] supplies the exact warning above. The
[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_index|proper-prefix determinant-intersection bound]] is cited only at its stated
scope, with its source and ineffective-constant qualifications. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/_index|supplier sketch]] makes no proof-theoretic locality assumption.
