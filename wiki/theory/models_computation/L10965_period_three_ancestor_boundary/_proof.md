---
name: theory/models_computation/L10965_period_three_ancestor_boundary/_proof
title: "Period-three cores obstruct fixed finite inverse regularizers: argument and scope"
desc: "A complete 68-state product protects periodic cores; exact guarded searches delimit fixed-depth and adaptive ancestor tests."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Period-three cores obstruct fixed finite inverse regularizers: argument and scope

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

In the fixed-family theorem, the necessary inverse depth depends on v_3(c),
the 3-adic valuation of the coefficient of the growing power of two.
Fixed collars make this harmless.
Growing collars may make it unbounded. The all-one family
3^R*2^m-1 demonstrates this, but for R>=2 it has a smaller unit ancestor
and cannot be an exact cap maximizer. Its adaptive repair, with
R+m=1 mod 6 and ancestor (4*(2^(R+m)-1)-1)/3, remains valid. The period-three
boundary does not remove that repair.

A sharper test within the same binary frame is

    n_(R,m)=(3^R*2^m-1)/7,
    R>=2 even,  m>=1,  m+R/2=0 mod 3.             (7)

These are ordinary odd units: 3^2=2 mod 7 gives integrality, and n=2 mod 3.
For R>=2 they are 5 mod 9, so the valuation-one inverse is a multiple of
three and does not pay a unit maximum. Their low binary tail has period three.

Here is an explicit complete finite monoid that protects those tails. For
each binary pattern v of length 1<=p<=3 take a component with 2p cyclic states.
At phase i, the expected digit v_(i mod p) advances to i+1 mod 2p; the other
digit resets to state zero. Each component is complete and strongly
connected. Take the diagonal direct sum of all 14 components (68 states).

Every word having one of these periods is rigid in the product monoid.
In its matching component, initial states 0 and p remain distinct when
the expected word is read. At the first wrong digit both reset to zero and
can never separate. Therefore no different word has the same transformation.
This proves rigidity without assuming that each entire component acts by
permutations. At width 12 an exhaustive check finds 148 rigid words in total;
all the required period-at-most-three words are among them.

For any fixed finite set F of inverse paths of depth at most d, choose
R>d. For each valid path, (7) gives an ancestor

    z = (2^A*3^(R-d')/7)*2^m + r_F,  d'<=d,

where r_F is fixed and its reduced denominator divides 7. The word of z
therefore consists of a period-at-most-three core and bounded end pieces.
For fixed R and F, the editable fraction at every fixed width tends to zero
as m grows. This proves failure of a fixed finite inverse regularizer on
arbitrary inputs for this complete product monoid. It does not prove that
these inputs can maximize a payer, or refute an adaptive regularizer.

`evidence/util/period_three_boundary.py` checks 12 ordinary sources with R=18,20,22 and
m approximately 90,180,360,720, and every depth-four path with valuations
at most four. There are three such paths per source. The number of editable
width-12 blocks remains between two and three at the long samples; the largest
fractions at m near 720 are 1/31,1/21,1/21. The limiting statement above is
proved algebraically, not inferred from this table.

### Contracting-center first test

One possible repair would eliminate growing-cancellation sources by a
contracting inverse path at their rational periodic center. This is an
auxiliary rational calculation, not a replacement of the ordinary orbit.
`evidence/util/rational_centers.py` tests all 28 distinct 3-adic unit centers

    -a/(2^p-1) in [-1,0),  p<=6,

using all positive valuations and every path of depth at most 16. It
discards only paths whose total cost, even followed by valuation-one edges,
cannot reach 2^A<3^j before the depth bound. Twelve centers contract in
at most two steps. Sixteen, including -1/7 and -1/5, have no such path
through depth 16. No assertion at arbitrary depth follows.

The -1/7 test has a literal ordinary consequence. For R>=17 in (7), n and
-1/7 have the same residue modulo 3^17. This determines the integrality and
unit guards through depth 16. Hence no such ordinary path has multiplier
less than one. For any depth j<=16 and any valuations, the affine correction
satisfies

    B/2^A = sum_(i=1)^j 3^(i-1)/2^(a_1+...+a_i)
           <= (3/2)^j-1.

If the multiplier is greater than one, it is at least 1+3^(-j), since
2^A and 3^j are distinct integers. For n>2*9^16 these inequalities imply
that the resulting ancestor is greater than n. All 12 tested sources meet
that bound. Thus they have no smaller unit ancestor at depth at most 16,
and in particular none of shorter binary length. They are not thereby
proved compatible with all maximality constraints: a larger ancestor can
still lie inside the same length cap.

### Adaptive denominator steering survives its first test

Instead of asserting that some shallow path contracts, increase depth past
the 3-adic cancellation R. `evidence/util/adaptive_period_three.py` minimizes total
valuation cost exactly at depth R+4 on eight instances of (7). It permits
all positive valuations. A finite upper bound comes from the always
available valuations at most four; the memoized state contains the current
residue modulo 3^(remaining depth+1), so all terminal unit guards are kept.
Every retained minimizing path is replayed on its one ordinary source.

| R | depth | minimum total valuation | witness length overhead | editable width-12 fraction |
|---|---|---|---|---|
| 2 | 6 | 12 | 2 | 1 |
| 4 | 8 | 18 | 5 | 9/10 |
| 6 | 10 | 20 | 4 | 1 |
| 8 | 12 | 25 | 6 | 10/11 |
| 10 | 14 | 30 | 7 | 1 |
| 12 | 16 | 30 | 4 | 1 |
| 14 | 18 | 34 | 5 | 1 |
| 16 | 20 | 39 | 7 | 1 |

Here m is 120,121 or 122 as needed for the guard. Length overhead belongs
to the displayed minimum-valuation witness; the code does not assert that
this is the minimum possible binary length. The eight passes do not prove
uniform overhead or uniform density in R or m. They do show a concrete
adaptive repair beyond the finite-depth obstruction and justify keeping
that repair live.

**Exact remaining input.** Under payment and maximality, obtain a family of
literal ancestors of length at most L+C, with C independent of L, carrying
a fixed positive neutral-edit density. The depth may grow. On (7), the
denominator strategy needs enough depth past R and a uniform bound on
A-j*log_2(3) (or an alternative source comparison providing the same bounded
length overhead). The eight optimized witnesses neither prove nor refute
such a bound. Arbitrary o(L)-break words also require a way to regularize a
positive fraction of their total length, not merely one short run.

The adaptive mechanism is a concrete unresolved continuation. A finite
passing test does not prove that growing cancellation can be overcome with
uniform overhead. The rational centers are auxiliary congruence data, never
substitutes for an ordinary positive orbit. Larger ancestors inside the same
length cap also constrain a payer maximum; the finite-depth statement does
not settle those constraints.
