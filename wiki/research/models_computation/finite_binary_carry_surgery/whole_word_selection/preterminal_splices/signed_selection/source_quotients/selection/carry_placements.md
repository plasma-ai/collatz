---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/carry_placements
title: "Distributed carries and their complete costs"
desc: "Cyclic integer deficits, optional placements and complete proper-arc certificates preserve the unit-source existence gap."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Distributed carries and their complete costs

***

[[theory/models_computation/L9632_source_winding_carry_graph/_index|L9632]] gives the complete finite graph for
every source winding and every admissible local insertion count. Its proof
derives the valuation rule, all native phases, the full divisor and the
strict source cap. Graph nonemptiness at every hypothetical unit source
remains open. The examples below distinguish that input from a rational
contraction or a native success.

For a positive native 3x+d source write its actual labels x_i and bits e_i.
Insert r_(i+1) copies of J=01 after original letter i. Then

    J(z)=2d+(3/4)(z-2d).

Let y_i be the target input at original letter i, after its preceding
insertions, and define h_i=(x_i-y_i)/2. If both source and output are native,
their equal original parity makes h_i an integer. Literal composition gives
the complete coupled row

    2*4^r h_(i+1)
      =(4^r-3^r)(x_(i+1)-2d)+3^r*3^(e_i)*h_i,
    r=r_(i+1).                                           (C)

No source label or residue is free. All subscripts are cyclic. For a strict
pointwise descent the finite ranges are

    1 <= h_i <= floor((x_i-1)/2).

Conversely, integer h_i in these ranges satisfying every cyclic row construct
all target endpoints. The original branch maps to
x_(i+1)-3^(e_i)h_i; the following J^r maps to y_(i+1). Positive offset and
positive y_i ensure positivity. Integer endpoints of each binary word with
odd branch multipliers force every intermediate integer and the prescribed
parity, by the denominator argument of
[[theory/models_computation/L9604_preterminal_splice_lattice/_index|L9604]]. Thus (C) pays full native
closure, not just a gcd factor. At a unit source with all x_i>2, the pure-J
comparison of [[theory/models_computation/L5203_safe_terminal_placements/_index|L5203]] pays the complete height, including inserted phases.
Also 2k'-p'=2k-p>0, so an integral unit output cannot be terminal.

For unit candidates the total R=sum r_i has the source-derived finite bound

    (6/5)^(k+R) <= 2^(2k-p).

It follows from the product formula and odd target labels at least three.
This is an exact integer test 6^(k+R)<=2^(2k-p)*5^(k+R); no guessed radius
is needed. The ranges and the rows form a finite, fully correlated arithmetic
decision problem. They do not establish nonemptiness.

### First test, including the maximum and ordinary seed cost

The distributed-placement calibration has complete source

    w=(0011101101011011)^2, d=29441,
    v=(00110110110011011011)^2.

Insert J before original positions 4,9,20,25. The complete native source has
maximum 2095090<2^32 and the complete native target has maximum 433132.
Every source cut is below its displayed Q, yet all 32 cyclic rows (C) have
strictly positive integral h_i. The evidence reconstructs every native label,
bit, row and cap. For example its initial h values are
826200,413100,206550,309825,492432. The second sixteen rows repeat.

This is not a counterexample to the contiguous lemma: the four insertions
interrupt the retained source display. It is an exact counterexample to
extending that lemma to arbitrary distributions merely from M<Q.

This output also has a signed proper-arc certificate retaining the actual
source arc 0:2095090->1047545, which starts at its maximum. A displayed target
word at its minimum 108283 has final 0 removed to give

    U=1101101100110110110,
    Delta=517135, J=485725254370,
    h=939262 in (3200750/9,1047545).

Every phase row C_j-B_j*h lies strictly in (0,2095090). The displayed target
is a repetition; no least-period increase is asserted. Canonical completion
is priced at this precise displayed U: native exponent 62650 and ordinary
unit-prefix exponent 145599. Their respective full prefix maxima are

    (729*2^62650 - 23845683778560)/136048896,
    (729*2^145599 - 809948160)/136048896.

The evidence verifies every prefix and their maximum. It does not replace these
costs by the small target height or divide a native cycle into a unit one.

Exact failure point of this repair: deriving a nonzero integer solution of
(C) from a complete hypothetical unit source. D|S gives source closure, not
integrality of the rational solution for an arbitrary placement. The cyclic
product is less than one and determines a unique rational deficit vector;
it does not round that vector to an integer solution. Independent rounding
breaks the adjacent rows. This input is unknown for unit sources, not false
on a known one. It is a direct form of the existing pure-J supplier, which
remains within the broader signed-splice construction.


## Optional choices at a prescribed deficit

On the complete offset-235 source

    w=11100,       x=(893,1457,2303,3572,1786),

inserting J after original letter 2 gives

    v=1110100,     y=(365,665,1115,1790,895,1460,730).

The deficits at the retained letters are (264,396,594,1056,528).
At the third letter, both r=0 and r=1 are locally admissible. Choosing
r=0 gives the next deficit 891, which has no legal continuation at the
following original letter. Choosing r=1 gives 1056 and closes the cycle.
Hence the policy "take r=0 whenever it is available" is **false** as a
complete decoder for a prescribed starting deficit. This does not show
that every starting deficit fails under that policy. Retaining all
valuation choices repairs this specific failure; it does not prove that
one branch always closes.

The full divisor and proper-arc certificate are

    source D=5, S=19;       target D'=47, S'=73;
    retained source arc 0: 3572 -> 1786;
    U=111010,  Q_U=64, A_U=81, S_U=73;
    Delta=47, J=66787, h=J/Delta=1421;
    893 < h < 1786;         source maximum 3572 > target maximum 1790.

The interval is the intersection of every positive phase and strict
upper-cap inequality in the signed proper-arc decoder. Every displayed
target phase is native integral. The target has least period seven and
excess one. Canonical seed accounting at this U gives native exponent
60, ordinary unit exponent 30, and respective whole-prefix maxima

    (27*2^60 - 101520)/648,
    (27*2^30 - 432)/648.

Their endpoint exponents are 54 and 24. These actual costs are separate
from the small target maximum. The signed native seed shift is
(46720-2^60)/5184<0 and is integral. No claim of a cheap seed is made.

For every positive odd t the literal source, target, offset, h and open
interval scale by t: d=235t, J=66787t, h=1421t. This is a parameterized
native divisibility certificate, because 235=5*47 supplies both critical
divisors. It does not transfer to offset one. Indeed the normalized
target minimum is 365/235<3. At unit scale a nonterminal target with
E=1 and four odd steps would violate the previously proved bound
6^4<=2*5^4 (1296>1250). This calibration cannot be used as evidence
that the same type admits a unit target.


## Exact failures and controls

The complete graph at w=0101011011011,d=233 has 24236 vertices,
16128 edges and no directed cycle. A rank at most 15 decreases on
every edge. Thus a generic positive-offset nonemptiness theorem is
false for this class at every winding, in agreement with
[[theory/models_computation/L9629_native_all_period_height/_index|L9629's stronger complete-height obstruction]].
It does not refute the unit-source statement.

Local ordinary unit data alone do not ensure an outgoing edge:
9->14 with h=1 gives 7->11, but the next original bit is even and
no J can start at 11. The missing input is the entire closed unit
source, not generic local integrality. Likewise fixed-odd-count prefix
order fails: at (p,k)=(8,5), 248 follows 00011111 to 242 while
249 follows 10110110 to 238. Nonexpansion fails at (5,3), where
25 follows 10110 to 22 and 28 follows 00111 to 26. All these are
actual unit prefixes below 2^p with D>0,p<2k, not cycle counterexamples.

A proposed first-coefficient-dip descent proof is the full coefficient
stopping conjecture. [[theory/models_computation/L22_sigma_chi_agreement/_index|L22]] proves only its stated bound chi<=30, and
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003]] records the extension to chi<=5754 at author standing.
The unbounded conjecture is not adopted as an assumption or claimed
to follow from full Collatz. The 5x+1 controls return exactly at their
first dip (7,3), refuting a generic odd-map version of strict descent.

The unit terminal cycle and its powers have excess zero and fail the
graph's minimum condition. Rational 19/5 and 5/7 lack ordinary source
labels. The two 3x-1 controls violate positive d; 5x+1 has J multiplier
5/4 and lacks the contraction used here. Their original all-r insertion
exclusions are preserved: first divisor magnitudes 47,37,11,2465,971,971
exceed numerator magnitudes 14,2,4,2224,36,48 respectively, and grow
strictly thereafter. The [source-quotient controls](../controls.md)
and the [evidence](evidence/_index.md) retain those exact inputs and the
ordinary seed 11011010 with exponent 158 and endpoint 2^150.
