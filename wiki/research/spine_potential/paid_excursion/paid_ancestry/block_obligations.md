---
name: research/spine_potential/paid_excursion/paid_ancestry/block_obligations
desc: "Two required positive block exclusions normalize to original-paid ceiling orbits with carries zero and one."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# research/spine_potential/paid_excursion/paid_ancestry/block_obligations

***

The following two positive-integer exclusions are required instances
of L529, in addition to the
[[research/spine_potential/paid_excursion/paid_ancestry/ge_language|GE language]].
Neither is proved here. Each block has a multiplier greater than one
and positive additive carry, so an infinite positive itinerary diverges.
All statements below about normalization are elementary author
calculations; they confer no independent verification on a separate
bridge or on an integer-avoidance conjecture.

| Words | Full affine maps | Native source residues | Original change of variable |
| --- | --- | --- | --- |
| 110; 101 | (9x+5)/8; (9x+7)/8 | 3; 1 modulo 8 | v_0=(m+5)/2 |
| 11110111000; 11110110100 | (2187x+2363)/2048; (2187x+2491)/2048 | 2031; 1647 modulo 2048 | v_0=(m+17)/128 |

In the first pair every block boundary is odd, so x=2v-5. In the
second pair every block starts with the same seven parity bits
1111011, which require x=111 modulo 128. Thus x=128v-17 at every
boundary. Both transformations are integral at the actual initial m,
not chosen independently for later finite prefixes. Substitution gives
respectively

    8v_(n+1)=9v_n+e_n,             e_n in {0,1},
    2048v_(n+1)=2187v_n+e_n,       e_n in {0,1}.

These identities require admission to the NEXT block. For example
2031 realizes the first eleven-bit word and ends at 2170, but
(2170+17)/128 is not integral; that one block cannot be extended to
an infinite itinerary. Likewise 1 realizes 101 but ends at 2, which
is not an admitted next block boundary. The single-block controls
are retained to prevent loss of this boundary cost.

Conversely a positive integer sequence satisfying either recurrence
gives the corresponding literal positive blocks by the displayed
affine source transformation and congruences. In the 9/8 case an
admitted positive v is 0 or 7 modulo 8, so v>=7 and 2v-5>0.
For the second pair v>=1 gives 128v-17>0. Since each e is nonnegative
and less than its denominator q, these are exactly the positive
ceiling orbits v_(n+1)=ceil(pv_n/q) whose carries stay in {0,1}.
This is an ordinary integer restriction, not just a binary symbolic
realization or a rational-base interval condition.

For either pair put rho=p/q, d=p-q and

    S_n=(1/p) sum_(j>=0) e_(n+j) rho^(-j),      0<=S_n<=1/d.

Then v_n=(v_0+S_0)rho^n-S_n. If equal carry factors of length k
occur at i<j, subtract their full affine compositions. Coprimality
and increasing positive states yield

    q^k divides v_j-v_i>0,
    q^k <= v_j-v_i < (v_0+1/d)rho^j.

Thus the factor complexity p_e(k) of any hypothetical one-original
itinerary must satisfy

    p_e(k) > (k log(q)-log(v_0+1/d))/log(rho).

This gives the explicit source price; it excludes low enough
complexity, not arbitrary binary codes. Eventual periodicity is also
impossible: an eventually repeated period has affine multiplier P/Q>1
and nonnegative carry B. Integrality of all its repeats forces the
fixed point v=-B/(P-Q)<=0, contrary to positive v. Neither conclusion
settles the unrestricted positive carry language.

The same published full-complexity conjecture described in the proof
of [[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020]]
would, at p=9,q=8 or p=2187,q=2048, require q^k distinct length-k
carry factors in a positive ceiling orbit. The two-symbol restriction
has at most 2^k, so that conjecture implies these exclusions too.
This is a conditional direction for these instances, not a theorem
being assumed, a converse, or an implication to the full mixed supplier.

There is also a direct implication to the published generalized
Z-number problem. Following
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas and Mossinghoff, Lower bounds for Z-numbers, Math. Comp. 78 (2009), Section 2]],
a Z_(p/q)-number is a real theta>0 with
{theta(p/q)^n}<1/q for every n>=0. For either of the two parameters
above, write theta rho^n=g_n+f_n with g_n integral and 0<=f_n<1/q.
Then

    e_n=q g_(n+1)-p g_n=p f_n-q f_(n+1),
    -1<e_n<p/q<2.

Thus the integer e_n is 0 or 1. After one fixed finite shift, g_n
is positive and large enough for the displayed native source
transformation, yielding a divergent positive block orbit. Therefore
excluding that block language implies nonexistence of Z_(9/8)-numbers
or Z_(2187/2048)-numbers, respectively. In particular L529 implies
both nonexistence statements. This argument re-derives the needed
integer/fractional-part step and assumes no unproved paper theorem.
It asserts no converse and no consequence for the classical 3/2
Z-number problem. Its scope is exactly these two parameters.

For the first language,
[[theory/spine_potential/paid_excursion/L11400_nine_eighths_interval_consequence/_index|L11400 gives a further conditional implication]]:
its exclusion would force
limsup {xi(9/8)^n}-liminf {xi(9/8)^n}>=2/17 for every xi>0,
and would exclude eventual confinement to any [s,s+1/8) with
0<=s<=7/8. The proof translates a consecutive integer carry pair
to {0,1} after one fixed source shift. It is not a proof of the
block exclusion or a claim of a strongest literature bound. At the
other native parameters the additional phase modulo p-q must still
be paid; the translation is not automatic.

The route's unproved original-source rank price would exclude both
instances. To see the fixed-original scope, the coefficient at block
boundaries grows geometrically, and the finitely many within-block
multipliers are bounded away from zero. The full coefficient walk
therefore tends to infinity and has a global minimum at one finite
time. Starting once at that actual positive orbit value gives a
single unchanged source whose entire subsequent path is live. Its
normalized carry has a convergent geometric sum. The price consumer
would bound its coefficient, contradicting geometric growth. This is
a conditional exclusion using the open price, not a proof of that
price or permission to reset sources as the horizon changes.
Thus the global mixed supplier also implies the two stated Z-number
nonexistence assertions, through this fixed-original consumer.

Odd runs have length at most three in the first language and at most
four in the second. These bounded runs are not an arithmetic upper
price. Native negative three can admit nonpositive fixed points after
the normalization; the positivity argument is indispensable. Native
five changes all block multipliers and carries, so none of these
three-specific identities transports without recalculation.

The exact finite normalization and next-block controls are run by
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/evidence/_index|the native evidence]].
The remaining target is explicit in each case: exclude a positive
integer ceiling orbit whose entire carry word stays in {0,1}, keeping
the displayed v_0 paid by its one actual initial m.

[[theory/spine_potential/paid_excursion/L9029_full_width_native_block_controls/_index|The full-width controls]]
realize every finite binary carry pattern with complete positive
admission, and give finite words forcing both sides of the signed
arc[-1/p,1/p]. They refute a uniform finite-pattern reduction to
width1/p. A universal width2/p exclusion is itself false at3/2.
These are precise finite or different-parameter obstructions; they
do not exclude an infinite code at one unchanged positive original
in either required language.

The exact infinite converse is
[[theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence/_index|L11386's phase-constrained arc theorem]].
For the first language its phase is automatic; for the second it is
q a_n-e_n=0 modulo139, where a_n is the nearest integer and
e_n is the indicator of a negative centered error. GE has phase106
modulo115 after v=V-1. The theorem retains the original interval
and uses the infinite future to remove zero and endpoint errors.
It proves no exclusion. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|complete block attack]]
separates this equivalence, the failed binary-arc transfer, and a
proved polynomial consumer whose integer-lifting cost remains open.
