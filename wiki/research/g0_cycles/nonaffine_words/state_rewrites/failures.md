---
name: research/g0_cycles/nonaffine_words/state_rewrites/failures
desc: "Exact failures of unchanged-anchor normalization, extra-cut supply, finite state splicing, and four-map source selection."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T23:10:10Z
---

# research/g0_cycles/nonaffine_words/state_rewrites/failures

These controls distinguish a conditional integer consumer from a uniform
ordinary supplier. Carry notation is that of
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|weighted trace admission]].
Every finite assertion below has its exact inputs in the
[[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|local evidence]].
The failures do not refute L526 or all non-affine operations.

## An unchanged source anchor cannot return sooner

Let a primitive source have equal halves u,v of counts (t,R), with
unit-rational boundaries x,y. Put a=3^t, D=2^R-a and delta=y-x.
The proposed exact-value carry correction obeys

\[
 C(u)-a\delta=Dy.
\]

If this value were C(f) for a word of counts (t,R), its fixed point
would be y. Positive-exponent words at an odd rational phase prescribe
the literal unique branch sequence, so y would return to itself after
t steps. The source sends y to the distinct phase x in t steps. This
contradiction proves that exact-value normalization at this unchanged
anchor is impossible. Reshuffling signed coefficients cannot repair it.
An integer offset changes the anchor and escapes this obstruction, but
then closing-word membership is again an input.

The forcing-191 beta control has delta=-2 and coefficient 1-3delta=7;
its coefficient is integral. It does not share gamma's nonintegral
delta=-358/67. The failure is the primitive-return contradiction, not
a universal nonintegrality assertion.

## Half agreement and missing independent cuts

Suppose u=PXQ and v=PYQ have common counts (t,R), with distinct X,Y of
counts (n,B). Concatenation gives

\[
 C(u)-C(v)=2^{\sum P}3^{|Q|}(C(X)-C(Y)).
\]

If E=2^R+3^t divides the left side, then E divides C(X)-C(Y), since
gcd(E,6)=1. The carries are distinct odd integers: equality would
contradict uniqueness of the carry decoder. Thus their difference has
absolute value at least 2E. The range width of carries at (n,B) is

\[
 W(n,B)=2(2^{B-n}-1)(3^{n-1}-2^{n-1})
       <2^{B-n+1}3^{n-1}.
\]

The endpoints put all excess clock in the last or the first exponent;
each intermediate prefix sum lies between those endpoints. Comparing
2E>2^(R+1) with this width gives

\[
 \sum P+\sum Q<(n-1)\log_2(3/2)-1.
\]

Full ordinary admission supplies E cancellation; some rational sources
also have it. A changed-forcing integer source alone supplies only
E|d(C(u)-C(v)), which is weaker. The inequality is not a blanket
obstruction to state-dependent rewrites.

An E-cancelled source can have no geometrically independent half cut.
At (t,R)=(13,21), take

\[
 u=(1,1,1,1,1,1,1,1,1,2,3,1,6),\qquad
 v=(5,1,1,1,1,2,4,1,1,1,1,1,1).
\]

Its actual period is 26, conductor 502829 and unit minimum
1528787/502829>3. Only cuts 0 and 13 have half total 21; their
boundary differences are -10 and 10. Applying the agreement bound at
every cut therefore supplies the same condition twice. This defeats
an extra-cut argument using only E cancellation and size. A joint
ordinary D,E argument remains open.

There is also a useful mod-3 restriction. If C(u)+C(v)=2^s C(f),
the sum is not divisible by 3. Each summand is congruent to 1 or -1,
so C(u) and C(v) agree modulo 3. With E cancellation, the unit boundary
difference is a multiple of 6. It need not have absolute value 6;
the retained path input includes a difference of 18.

## Three equal pieces do not automatically give a shorter carry

For three pieces of counts (t,R), put a=3^t,b=2^R and
E_3=b^2+ab+a^2. The source determinant is (b-a)E_3, with coprime
factors. If c_0,c_1,c_2 are the carries, full E_3 cancellation is
equivalent to

\[
 E_3\mid a(c_0-c_2)+b(c_1-c_2).
\]

The boundary equations give sum(c_i)=(b-a)sum(x_i), but do not make
the sum an actual shorter carry. For (t,R)=(7,12), the pieces

\[
 (1,1,3,1,3,2,1),\quad(5,2,1,1,1,1,1),\quad(1,2,1,3,2,1,2)
\]

give a primitive period-21 source of conductor 1909, with full E_3
cancellation and unit boundary differences (-2,6,-4). Its carry sum
fails the (7,12) decoder. Its unit minimum is 1085/1909, so this
control does not meet the ordinary minimum condition. A cyclotomic
factor identity alone supplies no ordinary exclusion.

## Finite state splicing and unequal arcs

The retained sixteen equal-clock paths consist of twelve joint positive
paths at (15,24) and four expanding paths. Including exchanged copies
gives a graph of 198 states and 236 directed edges. Exhaustive reachability
finds no state-to-exchange path that avoids every equal-slope state.
This is an obstruction only for that finite graph. The unequal-clock
dictionary in
[[theory/g0_cycles/L2818_chain_free_state_descent/_index|L2818]] is a
successful extension outside it; no general state-graph rigidity follows.

For an arbitrary two-arc source, let the counts be (k,B) and
(K-k,A-B), and put p=3^k,q=2^B,r=3^(K-k),s=2^(A-B),
D_u=q-p,D_v=s-r,D_s=qs-pr and j=(y-x)/2. The exact rows are

\[
 dC(u)=D_u x+2qj,\quad dC(v)=D_v x-2rj,\quad
 D_v dC(u)-D_u dC(v)=2D_s j.
\]

For an integer source, a proper-cut target is integral exactly when
D_u divides j, since D_u is odd and coprime to q. Its anchor is
x+2qj/D_u. These equations restate complete source closure; they do
not force that divisibility, positivity or nonconstancy. The
[[theory/g0_cycles/L2813_literal_cut_splice_admission/_index|cut/splice admission theorem]]
retains the proper-cut consumer and its positive native prime witness.

## Four affine anchor rules terminate on explicit rational controls

At each source phase x test

\[
 2x-5d,\quad4x-3d,\quad(x+5d)/2,\quad(x+3d)/4.
\]

Keep only positive odd anchors of the same native conductor, and run
their literal dynamics for the original actual period. Accept only a
closing nonconstant orbit of smaller original (period,maximum) rank.

For w=(1^12,2,3,7), at unit rational forcing the rule 4x-3 at phase 1
gives (2,1,2,1,2,1,2,1,4,1,1,1,1,1,3). Its actual period and clock
remain 15 and 24, its full conductor remains q=2428309=13*186793,
and its maximum drops from 2188171493/q to 224001521/q. The rule
2x-5 at phase 3 gives a rotation of the same target. Its canonical word is

\[
 f_0=(1,1,1,1,1,3,2,1,2,1,2,1,2,1,4).
\]

Its minimum is 27389611/q>11. All four rules at all fifteen phases
give exactly two positive closing moves, both inverse moves to the
larger source. There is no accepted descent from f_0 in this class.
Retaining the full conductor does not conflict with the bounded-pair
obstruction L2392; this is not an ordinary target.

The alpha control similarly reaches the terminal word
(1,1,1,2,1,3,1,1,2,3), of conductor 499, minimum 7517/499 and
maximum 30311/499. The native 3x+5 cycle (23,37,29) is already
terminal: its two closing moves lead to the larger cycle through 49.

Choosing a source maximum does not fix the selector. On a positive
integer cycle its exponent is at least 2, so (x+5d)/2 is an odd
integer there; if the exponent is 2, (x+3d)/4 is also odd integral.
Yet all four peak rules fail to return at the source period on the
three- and five-block mixed sources of L2818, whose unit minima exceed
18 and 70. On the eight-block coprime output of L2819, with minimum
above 44, the one closing peak rule gives a larger maximum. The same
absence of peak descent holds on its sixteen- and thirty-two-block
outputs. Full ordinary integrality might supply other information;
size and these affine anchors alone do not.

## A full-modulus failure when the size condition is omitted

The beta halves are

\[
 u=(1,1,2,3,1,2,2,1,2,2,5,1),\qquad
 v=(4,2,3,2,1,1,2,1,1,2,2,2).
\]

They have counts (12,23), D=31*1327*191, E=8920049, full E
cancellation, conductor 191 and unit minimum 47/191. A target at
forcing 191 would require 41137=31*1327 to divide its carry. Among
all 705432 words of counts (12,23), 22560 carries are divisible by
31 and 540 by 1327, but none by their product. Thus primewise
cancellation is not the required simultaneous word membership. The
[[theory/g0_cycles/L2821_size_conductor_supplier/_index|size-sensitive supplier]]
includes the size assumption, so beta alone does not refute it.
The distinct forcing-125 source in
[[theory/g0_cycles/L2821_size_conductor_supplier/_refutation|the complete refutation satisfies that assumption]]:
its primitive counts are (74,118), its half counts (37,59), its full
conductor 125 and its normalized minimum 899/125>3. Complete
plus-factor cancellation holds, but all possible target minima below
6221 fail. Thus the size-sensitive native strengthening is false.

## Controls and the remaining repair

The literal controls include 3x-1 through 5 and 17, negative unit
cycles through -1,-5,-17, 5x+1 through 13 and 17, and changed positive
forcings. None of their original primitive words is accepted by the
even-list dictionary. The fixed ordinary point remains a non-strict
fixed output. For the unequal-clock P,N identities, substituting
multiplier 5 gives nonzero defect pairs (1974562,1479286) and
(249017114,184404126). Their multiplier-three equations do not carry
unchanged to that map. The positive families require d,D>0, so do not
exclude positive 3x-1 or negative unit cycles.

The failed inverse and mechanical projections with residual denominators
7,3,139 remain in the
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|word-inverse controls]].
No native or rational failure here is promoted into a counterexample
to an integer-only supplier.

The repairs change the target anchor and construct its word together
with the source tracks; expanding blocks remove a bounded-size defect
of purely contracting dictionaries. Weighted states remove equal-half
cuts, and even exchange lists allow coprime counts. The remaining
input is still an ordinary source selector. L2821's native conductor
inclusion is refuted; its q=1 instance remains an open ordinary
half-source input. At forcing 125, changing counts permits a
period-three target of conductor 5, but that example supplies no
uniform selector. Recognition or exclusion outside all admitted state
paths remains open in the other case. No established implication of these partial results
to a recognized published open problem is known.
