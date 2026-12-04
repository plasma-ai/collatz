---
name: theory/models_computation/pair_trace/L6056_paired_pade_criterion/_proof
desc: "Adjacent canonical approximants prevent simultaneous evaluated vanishing; a simultaneous integer-height estimate remains necessary."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6056_paired_pade_criterion/_proof

## Paired normal approximants

For strictly increasing integer positions b_j, define the source series

    f(X)=sum_(j>=0) r^(b_(j+1)-b_1)*X^j,
    r=8/9, z=2/3,

with strictly increasing integer B-positions b_j. Its 2-adic value
determines q_* by the retained rational factor. The criterion applies to irregular schedules as well as the square control; it is conditional on the stated simultaneous height estimate.

Suppose rational polynomials P_n,Q_n and P_(n+1),Q_(n+1) have degrees
at most n and n+1 respectively, and formal errors

    Q_n f-P_n=O(X^(2n+1)),
    Q_(n+1) f-P_(n+1)=O(X^(2n+3)).

Their cross determinant has degree at most 2n+1 and order at least
2n+1, so

    P_n Q_(n+1)-P_(n+1) Q_n=kappa_n X^(2n+1).      (28)

When kappa_n!=0, (28) is nonzero at z=2/3. The two evaluated errors
cannot both vanish. This remains true after any nonzero rational
normalization of the two pairs. It avoids the requirement of identifying
one particular nonzero evaluated error; it does not guarantee either
individual error is nonzero. A singular or defective order is recorded,
not replaced by a putative normal pair.

Let (U_n,V_n)=c_n(P_n(z),Q_n(z)) be primitive integer pairs, with the
**complete** evaluated denominators cleared, and set
H_n=max(abs(U_n),abs(V_n)). Write Q_n=sum_j q_(n,j) X^j. The monotonicity
b_(j+1)>=b_j+1 gives the following error lower bound without using
evaluated nonvanishing:

    Theta_n = v2(c_n)+2n+1
                +min_(q_(n,j)!=0) [v2(q_(n,j))
                     +3*(b_(2n+2-j)-b_1)],
    v2(V_n f(z)-U_n) >= Theta_n.                   (29)

Proof: all formal coefficients through 2n cancel. For k>=2n+1 each
term c_n q_(n,j) r^(b_(k-j+1)-b_1) z^k has valuation at least the
corresponding term in (29). Raising k by one raises this lower bound
by at least four. The infinite sum converges 2-adically and cannot
have lower valuation. Cancellation can only raise it, including to
infinity. The c_n factor is essential; clearing only a chosen subset
of the source denominators would change the estimate.

**Paired criterion, proved conditionally.** If for an unbounded sequence
of such adjacent pairs kappa_n!=0 and

    min(Theta_n-log2 H_n,
        Theta_(n+1)-log2 H_(n+1)) -> infinity,       (30)

then f(z) is irrational. Indeed suppose f(z)=A/B. The two integers
A V-B U cannot both vanish, by (28). A nonzero one has valuation at
least its Theta (plus the harmless v2(B)) and absolute value at most
(abs(A)+abs(B))*H. Inequality (30) makes this impossible. This is an
ordinary integer size argument at the unchanged value, with both
sources of height paid.

At the first-test orders 1,...,8, the deterministic irregular schedule
has usable normal pairs (1,2) and (6,7), with conservative paired
valuation-minus-bit-height margins 6 and 22. L6047's fixed formal
schedule has pairs (3,4),(4,5),(5,6),(6,7),(7,8), with margins
52,52,64,70,82. The square control has all seven pairs and positive
growing finite margins. Every identity (28), every full integer
normalization and every lower bound (29) was checked exactly. These
numbers prove no asymptotic bound and do not exclude L6047's rationality.

The periodic B schedule gives the rational geometric series
1/(1-r^2 X). Its pair (1,1-r^2 X) and the distinct pair obtained by
multiplication by 1+X have zero cross determinant; no nonvanishing
conclusion is drawn. This is the required rational control.

**Repair of missing adjacent normal orders.** Consecutive formal
continued-fraction convergents in Y=1/X have polynomial cross
determinant a nonzero constant, by their two-column recurrence. If
their denominator degrees are d_i,d_(i+1), multiplying their columns
by X^d_i and X^d_(i+1) makes the determinant a nonzero multiple of
X^(d_i+d_(i+1)). Thus the same two-error argument works across degree
gaps as well. This is an algebraic option wherever those convergents
exist, not a claim that a source has enough paid convergents. The
polynomial recurrence does not supply an integer-height bound.
If a column has formal error order at least h_i, use the bound

    Theta_i=v2(c_i)+h_i
      +min_(q_(i,j)!=0)[v2(q_(i,j))+3*(b_(h_i-j+1)-b_1)]

when h_i exceeds the degree of Q_i. The same termwise proof as (29)
applies. The degree-gap criterion requires both columns' resulting
Theta_i-log2(H_i) to tend to infinity along the selected pairs.
The finite degree-gap tests give nonzero monomial determinants for
the irregular schedule's degrees (2,4) and (4,6), and for L6047's
degrees (1,3), of monomial degrees 6,10,4 respectively. Their conservative
paired margins are 12,16,30. These are tests of the gap repair, not
evidence of unbounded usable levels.

**Remaining Padé input.** The canonical paired construction fixes the
nonvanishing-selection issue at usable consecutive pairs, but the
cost of that restriction is precisely the unproved height/precision
estimate (30), or its degree-gap version. The general short-form
lemma supplies low heights in a larger family without this determinant
property. The canonical determinant supplies nonvanishing without
those height bounds. No theorem here places both features on unbounded
levels of an arbitrary actual positive-integer schedule. The existing
coprime and modular-selection obstructions remain relevant; no bigger
finite census is proposed as their replacement.

The entrance-coordinate relation is
q_*=(r^b_1/27)f(2/3), obtained by summing the inverse translations
at the B blocks in A=110, B=1110. It is an identity of the unique
2-adic source, not an identification with the real sum. A positive
integer source would give the rational value q_*=(n+5)/36.

## Standing and controls

The conditional implication and the error bound are author-recorded
proofs. No occurrence or height assertion (30) is proved for every
actual source. The periodic schedule has a rational geometric series
and zero determinant between copies of its rational approximant, so
it is not excluded. The Diophantine criterion alone distinguishes no
Collatz multiplier or intercept; its application needs the literal
source formula. There is no all-start JOIN conclusion.
