---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/progress_order
title: Two-window progress orders on the exact integer state
desc: |
  Tests a well-founded order on full integer states across two pd
  windows. Clock-capped labels make the state exact, and H1 is D3
  tending to infinity at every time. An order exists on an orbit at
  some threshold exactly when H1 fails there, so only a proved descent
  inequality supplies progress. Coordinate and binary-weight ranks
  rise on positive controls. Binary subsequence simulation fails at
  every clearance floor; exact prefix order has an infinite antichain.
tags: []
sources: []
created: 2026-10-21T18:22:22Z
updated: 2026-12-05T03:44:34Z
---

# Two-window progress orders on the exact integer state

***

This page tests a proposed supplier for the demand link of
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|the
pd-threading sketch]]. The proposal is a well-founded order on the
complete integer state at pd anchors that drops across every two
consecutive pd windows while all clearances stay above a fixed
threshold. Such an order would bound the marked returns of a sustained
passage, and TENDING with the pd-anchor recurrence would then
contradict H1. The windows keep every non-pd anchor and its carry, the
actual banks and the one fixed source.

The page proves three facts about the proposal and tests two ranks and
a proposed finite-basis construction. Clock-capped labels make the
integer state system exact
(Lemma O1), and H1 is equivalent to D3 tending to infinity at every
time (Lemma O2). An admissible order exists on an orbit, at some
threshold, exactly when H1 fails on that orbit (Proposition O3). So an
existence alone supplies no proof of descent.
Coordinatewise monotone ranks rise on an exact positive family
(Proposition O4). So does the binary weight of the orbit value, a
carry-sensitive candidate whose floor TENDING raises (Lemma O5 and
Failure O6). Binary subsequence order fails to transport through the
full two-window arithmetic at every clearance floor (Proposition O7).
Its exact-prefix repair has an infinite antichain even among positive
controls with three marked pd anchors (Proposition O8).
All arguments are author-recorded by Plasma AI, tier 0.
Neither G_H nor G_L of the sketch moves.

## The exact state

Use the route's conventions: a positive orbit `x_k=T^k(n)`, `y=x+1`,
depth `a_k=v2(y_k)` and score `B_k=3a_k-2k`. Canonical anchors `r_i`
have depth `d_i`, odd bank `m_i`, exit `e_i=r_i+d_i` and gap
`g_i=r_(i+1)-e_i>=1`. THEOREM U of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379 (tier 1)
supplies the exact integer hop]]

    2^(g_i+d_(i+1)) m_(i+1) = 3^(d_i) m_i + 2^(g_i) - 1,                 (H)

and Lemma P of the sketch composes (H) across a pd window with all of its
non-pd anchors.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)
supplies the clearance recursion, its closed anchor form and the
pd-anchor recurrence]]. Its clause (C) gives

    Q_i = max(0, 3 d_(i+1) - 2 g_i, Q_(i+1) - 2 (d_(i+1) + g_i)).        (C)

A system carrying only (H) and (C) along the integer state could assign
labels to `Q` that are not the whole-future clearances. The cap below
removes that freedom.

**Lemma O1 (clock-capped labels are exact).** Let `q_i>=0` be integers
attached to the anchors of one positive orbit. Suppose that they satisfy
(C) with `q` in place of `Q`, and the cap `2^(q_i)<=y_(e_i)^3`, for every
`i`. Then `q_i=Q_i` for every `i`. The true clearances satisfy (C) and
the cap.

*Proof.* Every step has `y_(t+1)<=(3/2)y_t`, and `2^(a_t)<=y_t`. Hence,
for `t>=s`,

    3 a_t - 2 (t - s) <= 3 log2(y_s) - c (t - s),    c = 2 - 3 log2(3/2),    (K)

and `c>0` because `27<32`. Unrolling (C) from `i` to `j>i` gives

    q_i = max(0, max over i<l<=j of [3 d_l - 2 (r_l - e_i)], q_j - 2 (e_j - e_i)),

because `d_(l+1)+g_l=e_(l+1)-e_l` and every discarded term is negative.
By the cap and (K) with `s=e_i` and `t=e_j`, the last term is at most
`3log2(y_(e_i))-c(e_j-e_i)`. By L577(B) the true `Q_i` is
`max(0, max over l>i of [3d_l-2(r_l-e_i)])`, and (K) makes every term
with `r_l-e_i>3log2(y_(e_i))/c` negative. A positive orbit has infinitely
many anchors. Choosing `j` with `e_j-e_i` beyond that bound gives
`q_i=Q_i`. The true clearances satisfy (C) by L577(C), and
`Q_i=D3(x_(e_i))<=3log2(y_(e_i))` by (K) with `s=t=e_i` and every later
`t`. ∎

The same bound fixes a finite horizon. The integer certificate
`3^5=243<256=2^8` gives `c>1/5`. If `y_0<2^b`, (K) therefore gives
`3a_t-2t<0` for every `t>=15b`, so `D3(x_0)` is attained
before time `15b`. A finite truncation of the state system therefore
needs that horizon from its current value; a shorter prefix with free
terminal labels is not exact. Lemma O1 removes a future-label oracle
from any state-machine argument. It supplies no descent.

**Lemma O2 (H1 at every time).** Let `p_j` be the pd anchors of a positive
orbit, with depths `delta_j`, exits `e_j` and clearances `Q_j`. Then
`5D3(x_k)>=3Q_j` for every `p_j<=k<p_(j+1)`, and `D3(x_(e_j))=Q_j`. Hence
H1 holds if and only if `D3(x_k)` tends to infinity as `k` runs through
all times.

*Proof.* If `p_j<=k<e_j`, the run point `k` has depth
`u=delta_j-(k-p_j)>=1`. Scores decrease along the run, so
`D3(x_k)=max(3u, Q_j-2u)`, and `3u<3Q_j/5` forces `Q_j-2u>3Q_j/5`. Let
`e_j<=k<p_(j+1)` with `Q_j>0`. A first maximizer `t*` of `B` over times
`t>=e_j` has `3a_(t*)=Q_j+2(t*-e_j)>0`, and it is a pd time. Its block's
anchor scores higher and lies after `e_j`, so `t*` is itself a pd anchor
after `p_j`. It cannot lie after `p_(j+1)`, since `p_(j+1)` is pd and
precedes it. So `t*=p_(j+1)`, and `D3(x_k)>=B_(p_(j+1))+2k>=Q_j`. If
`Q_j=0` the bound reads `D3>=0`. The exit value is the definition of
`Q_j`. Hence `(3/5)liminf Q_j<=liminf D3(x_k)<=liminf Q_j`, and L577(E)
equates H1 with `Q_j` tending to infinity. ∎

Along an orbit `D3(x_k)=max(3a_k, D3(x_(k+1))-2)`, so `D3` rises by at
most two per step, and `D3(x)<=3log2(x+1)` by (K). H1 asks the orbit to
stay above every fixed level of `D3` from some time on, at even steps as
well as inside runs. This removes the sparse-time form of the
confinement noted by
[[research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|the
Mahler decoupling lead, which names that sparse form as its gap]], at
the level of quantifiers only: the every-time condition is a 2-adic
bound on the future envelope, with unbounded look-ahead, not a
confinement of fractional parts to a band. No decoupled dynamics on a
bounded alphabet follows from it.

## What an order must bound

Fix `V>=0`, and call a pd anchor marked when its clearance exceeds `V`.
A V-passage is a maximal run of consecutive pd anchors that are all
marked. Its length is a positive integer or infinity. For a marked pd
anchor `p`, let `lambda_V(p)` count the marked pd anchors from `p` to
the end of its passage. For a pd anchor `p`, its marking and
`lambda_V(p)` depend only on the value `x_p`. An
admissible V-order is a function `rho` from marked pd anchors to the
nonnegative integers such that

    rho(p_(j+2)) <= rho(p_j) - 1   whenever p_j, p_(j+1), p_(j+2) are consecutive and marked.

This is the acceptance condition of the two-window construction. The
rank may read the whole integer state, the fixed source and every
intervening anchor and carry.

**Proposition O3 (an order is the count it bounds).**

1. Every admissible V-order satisfies
   `rho(p)>=floor((lambda_V(p)-1)/2)`. In particular no admissible
   V-order exists on an orbit with an infinite V-passage.
2. On an orbit whose V-passages are all finite, `rho=lambda_V-1` is an
   admissible V-order that drops by one at every marked step.
3. For a positive divergent orbit the following are equivalent: H1
   fails; for some `V` every V-passage is finite; for some `V` an
   admissible V-order exists.
4. Suppose one threshold `V0` serves every positive orbit. The statement
   that every V0-passage is finite implies L527, and also excludes
   divergent orbits with `V0<liminf Q_j<infinity`, which lie outside
   L527's excluded class. A bound `rho<=C_(V0)(N)` at a passage's
   first source `N=x_p+1` gives length at most `2C_(V0)(N)+2`.
   This is a finite source-dependent count, not necessarily the
   logarithmic count posed in the sketch's open interface 4.

*Proof.* (1) Along a passage `p_0, ..., p_(lambda-1)`, iteration gives
`rho(p_0)>=rho(p_(2t))+t>=t` whenever `2t<=lambda-1`. (2) Within a
passage `lambda_V(p_(j+1))=lambda_V(p_j)-1`. (3) By L577(E), H1 fails
if and only if, for some `V`, infinitely many pd anchors are unmarked.
L577(F) supplies infinitely many pd anchors, so this holds if and only
if every V-passage is finite; then (1) and (2) apply. (4) An orbit with
`V0<liminf Q_j<infinity` fails H1 and has an infinite V0-passage.
The source bound and item 1 give `floor((lambda-1)/2)<=C_(V0)(N)`,
hence `lambda<=2C_(V0)(N)+2`. ∎

So the order framework restates its target. On one orbit an admissible
order at some threshold is the failure of H1 there. With a threshold or
bound independent of the orbit it is the stronger uniform count. TENDING
enters only in item 3, where its eventually-every quantifier turns a
finite V-passage into a contradiction. The inequality that proves the
descent must come from the integer arithmetic, and only such an
inequality would move the sketch. The two orders below each have a
natural reason to descend; both fail.

## Monotone coordinate ranks

**Proposition O4 (a positive family with rising coordinates).** For
`d>=4` let

    w_d = 1^d 0 1^(d+1) 0 1^(d+2) 0 1^(d+3),    O = 4d+6,    L = 4d+9,

append `3O` even letters, and let `n_d` be the least positive realizer of
the resulting word of length `M=L+3O`. The orbit of `n_d` has pd anchors
at times `0, d+1, 2d+3, 3d+6`, pd for the whole future, with depths
`d, d+1, d+2, d+3` and clearances `3d+1, 3d+4, 3d+7, 0`. Its banks
satisfy `m_0<m_1<m_2`. From the first pd anchor to the third, depth,
bank, clearance and record margin `5d-Q` all rise, and the three anchors
lie in a V-passage for every `V<3d+1`.

*Proof.* The length-`M` parity bijection realizes the word, and `n_d` is
odd. Its terminal value `z=T^M(n_d)` satisfies `1<=z<3^O`, because
`n_d-2^M` is a negative integer with the same first `M` parities and
terminal value `z-3^O`, and the shortcut map keeps negative integers
negative. The anchor scores are `3d`, `d+1`, `-d` and `-3d-3`. Run
points score below their anchors, and the appended even times score
`-2t<=-2L`, below `-3d-3`. Beyond time `M`, (K) from `z` and
`(z+1)^3<=27^O<64^O` give scores below `-2L`. So the four anchors are pd
for the whole future, with the stated clearances; the last one is zero.
Each hop has gap one, so `m_(i+1)=(3^(d+i)m_i+1)/2^(d+i+2)>m_i` because
`3^4>2^6`. The record margins are `2d-1`, `2d+1` and `2d+3`. ∎

No rank that is nondecreasing in the depth, bank, clearance and record
margin, or in any subset of them, drops across this transition. Since
`d` is arbitrary, this holds at every threshold. The same construction
with more increasing depths, separated by single even steps and
followed by three times as many even steps as odd letters, defeats a
fixed-length window multiset ordered by these coordinates. Each control
has a final zero clearance and is not an H1 orbit. Its seed changes with
`d`, so it says nothing about the passages of one fixed seed.

## A carry-sensitive weight

**Lemma O5 (binary-weight ledger).** Write `s(z)` for the number of ones
in the binary expansion of `z>=1`. Along a positive orbit an even step
leaves `s(x)` unchanged. An odd step at `x=2^a mu-1`, with `a>=1` and
`mu` odd, changes it by `s(3mu)-s(mu)-1`. At an anchor of depth `d`,
`s(x)>=d`. Consequently

    s(x_k) = s(n) + sum over odd steps t<k of [s(3 mu_t) - s(mu_t) - 1].

*Proof.* `x/2` has the same ones as `x`. For `x=2^a mu-1` the low `a`
bits are ones, above the bits of the even number `mu-1`, so
`s(x)=s(mu)-1+a`. The odd step gives `T(x)=2^(a-1)3mu-1`, of weight
`s(3mu)-1+a-1`. ∎

The ledger is carry-sensitive: `s(3mu)-s(mu)=s(mu)-c(mu,2mu)`, where
`c(mu,2mu)` counts the carries of the binary sum `mu+2mu`. It charges one
unit per odd step against the weight gained by tripling, and TENDING
raises its floor: at the pd anchors of an H1 orbit
`s(x_(p_j))>=delta_j`, which tends to infinity. If the weight at marked
pd anchors dropped across every two marked windows, it would be an
admissible order, and Proposition O3 would exclude infinite passages.
If the bits of `3mu` behaved like fair coins independent of those of
`mu`, the gain would average half the bit-length increase, about
`log2(3)/2` per tripling over a long history. This uniform model
predicts a loss of about `1-log2(3)/2` per odd step.

**Failure O6.** The proposed deterministic decrease fails on actual
integers; the uniform model gives no per-orbit inequality. On the family of
Proposition O4 the anchor weight at the third pd anchor exceeds the
weight at the first already at `d=4`, where it rises from 42 to 56. It
rises at 189 of the 197 values `d=4, ..., 200`, including `d=200`, whose
control is a V-passage for every `V<=600`. So no threshold up to `600`
forces a two-window weight decrease. The bank contributes
`s(m)-1` to the anchor weight, and the exact ledger supplies no bound
on its change. A normalization such as `s(x)-log2(x)/2` is unbounded
below on the ambient positive integers. A lower bound on its
restricted marked domain would itself need proof; none is supplied.

A second limitation is global. By Lemma O5 and `s(x_k)>=1`, every
positive orbit has
`sum over odd steps t<k of [s(3mu_t)-s(mu_t)-1]>=1-s(n)`. So every
orbit, convergent or divergent, averages tripling gains of at least
`1-(s(n)-1)/O_k` over its first `O_k` odd steps, above the uniform-model
value once `O_k` is large. A bound below one on the average gain along
late sustained passages would exclude infinite V0-passages. It would be
a statement about the binary digits of the integers `3^j mu` that arise
in an orbit, of normality type. No available theorem supplies it. The
two-base digit theorems recorded at
[[research/g2_divergence/coset_minimum_reduction_l568/leads/stewart_two_base_engine/_index|the
Stewart two-base lead, for comparison only]] bound digit counts from
below, the opposite direction.

## Binary subsequence simulation

A different construction would compress the integer-state family by
ordering finite binary tapes. Write `u <=sub v` when the usual binary
expansion of `u` is a subsequence of that of `v`, allowing deletion of
digits but no reordering. The proposed use needs this order to respect
the complete guarded transition across two marked pd windows. In
particular, if the two sources have the same window words and pd
labels, their target tapes must remain ordered. Even this necessary
condition fails. No theorem about well-quasi-orders is needed for the
counterexample.

**Proposition O7 (failure at every clearance floor).** For every
`d>=4`, there are positive integers `n<n_plus` whose first four canonical
anchors are whole-future pd with depths `d,d+1,d+2,d+3` and clearances
`3d+1,3d+4,3d+7,0`, such that

    n <=sub n_plus,     T^(2d+3)(n) not <=sub T^(2d+3)(n_plus).

The two sources have equal depth, clearance and record margin, and the
bank of `n_plus` is larger. At the targets the binary weight strictly
decreases when passing from `n` to `n_plus`. Thus adding those numerical
coordinate comparisons to the proposed tape order does not repair its
transport. The sources are different positive realizers; this is a
counterexample to the proposed uniform simulation, not a claim about
two states reachable from one fixed seed.

*Proof.* Let `w=w_d`, `O=4d+6`, `L=4d+9` as in Proposition O4. Write

    2^L T^L(n)=3^O n+A,
    t=2d+3,  R=2d+1,  S=2d+5,  a=3^R,  b=3^S.

Here `t` is the third anchor, `R` counts the preceding odd steps and
`S` counts those in the remaining suffix. Let `A_tail` be the affine
carry of that suffix, so

    2^(L-t) T^L(n)=b T^t(n)+A_tail.

All these are exact word carries, not independently chosen endpoints.
The last letter of `w` is odd, so `A` is coprime to 3.

Let `h` be the least integer with `2^h>a` and put `u=2^h-a`.
Then `1<=u<a`. Since `R` is odd and at least 9, `a=3^R=3 mod 8`;
it cannot equal `2^h-1`. Thus `u` is odd and at least 3, and has at
least two binary ones. Choose

    z=u b+2,       1<=z<ab=3^O.

The integer `z` is odd and coprime to 3. Choose `H>=3O` satisfying

    2^(L+H) z = A  (mod 3^O),
    M=L+H,       n=(2^M z-A)/3^O.                         (S1)

Such an `H` exists because 2 generates the units modulo `3^O`. For
completeness, the order is `2*3^(O-1)`: the order modulo 3 is 2,
and cubing `1+3^k c`, with `3` not dividing `c`, raises the exact
3-adic valuation of its difference from 1 from `k` to `k+1`.
Induction gives the stated order, equal to the number of units.
Adding a multiple of this order makes `H>=3O`.

For a word of length `L` and odd count `O`, its nonnegative carry
obeys `A<3^O 2^L`; this follows by induction from `A'=A` at an even
letter and `A'=3A+2^L` at an odd letter. Consequently `0<n<2^M`.
The complete affine equation

    2^M z=3^O n+A

forces the parities `w 0^H`: reduce modulo two for the first parity,
apply its branch, divide by two and repeat. Thus `n` is the least
positive realizer of that word. Set

    z_plus=(z+3^O)/2,     n_plus=n+2^M.

Then `z_plus` is an integer with `1<=z_plus<3^O`, and
`2^(M+1)z_plus=3^O n_plus+A`. So `n_plus` is the least positive realizer
of `w 0^(H+1)`. The leading bit of `n_plus` merely precedes the padded
binary expansion of `n`, proving `n <=sub n_plus`.

Both completions satisfy the whole-future certificate of Proposition
O4: `(z+1)^3<=27^O<2^(2H)`, and likewise for `z_plus` and `H+1`.
All four pd flags and clearances therefore have their asserted
whole-future meanings. In particular the first three anchors are
marked at every floor `V<3d+1`.

At time `t`, put `K=M-t`. The suffix identity gives

    T^t(n)=u 2^K+r,     r=(2^(K+1)-A_tail)/b,
    T^t(n_plus)=(u+a)2^K+r=2^(h+K)+r.                    (S2)

The remainder `r` is integral. Also `0<r<2^K`: the carry bound
`A_tail<b 2^(L-t)` and `2^(H+1)>b` give positivity, while `b>=3`
gives the upper bound. Thus the two target weights are
`s(u)+s(r)` and `1+s(r)`. The former is strictly greater, which
precludes subsequence embedding. The shared low parity word gives
the same source depth and labels, and `n_plus>n` gives its larger bank.
This proves every assertion. ∎

The long exponent in (S1) is an explicit finite construction, not a
search for a divergent orbit. It can be obtained by lifting an
exponent modulo `2*3^(k-1)` through `k=1,...,O`, testing three
extensions at each lift, then adding periods. The proof uses no
statistical assumption on digits. The checked small controls also
include the same `d=4` word with `H=66` and `H=69`, for which direct
binary-string comparison already fails; their exact integers are
reconstructed by the evidence from `d,H`.

## The exact-prefix repair

The first repair is to keep the congruence information that binary
deletions lose. On states `(n,ell)`, use the order

    (n,ell) <=pre (n',ell')
       iff ell<=ell', n<=n', and n'=n (mod 2^ell).          (P1)

The precision `ell` is part of the state, not a fixed finite modulus.
This transports a prescribed parity prefix while that prefix lasts.
However, it cannot supply the proposed well-quasi-order compression.

**Proposition O8 (an antichain inside the positive marked domain).**
For every `d>=4`, the domain of positive sources whose first three
canonical anchors are pd and have clearances `3d+1,3d+4,3d+7` contains
an infinite antichain for (P1), with each state's precision realized
by its actual parity prefix.

*Proof.* Keep `w=w_d`, `O,L` as above. For each `j>=2`, take the least
positive realizer `n_j` of

    w 0^j 1 0^H,       H=3(O+1),       ell_j=L+j+1.        (P2)

It exists by the parity-cylinder bijection and starts odd. Its final
value `z_j` satisfies `1<=z_j<3^(O+1)`, by the positive and negative
completion argument of Proposition O4. The appended tail therefore
bounds all still later scores below `-2(L+j+1)`. The additional
depth-one anchor at `L+j` has score `3-2(L+j)<-2L`, since `j>=2`.
Thus the original four anchors retain the same whole-future pd flags
and clearances, including zero at the fourth.

For `j<k`, the two parity words first differ at time `L+j`.
The parity-cylinder bijection says their seeds are not congruent
modulo `2^(L+j+1)=2^ell_j`. Hence (P1) cannot compare the `j` state
below the `k` state. The reverse comparison fails since
`ell_k>ell_j`. This gives an infinite antichain, at an arbitrarily
high marked clearance floor by increasing `d`. ∎

This refutes the proposed exact-prefix order's finite-basis step,
not every refinement of a binary order. Fixing the original source
as an additional tag does not make these different sources
comparable; it leaves a separate, unproved compression or descent
problem on the states reachable from that source. Neither order has
produced a bound on that one source's passage.

The two constructions use different capabilities and fail at
different implications. Deleting bits permits comparison but does
not preserve the actual affine successor. Exact prefix precision
preserves the specified finite word but admits the antichain (P2).
A successful replacement would need a different arithmetic
comparison with a proved transport law and a proved finite-basis or
descent argument. The word-state encoding alone supplies neither.

## Post-mortem and the next construction

**Where the attempt broke.** By Proposition O3 the order framework is a
restatement of the target, or of the stronger count law. The two candidate
ranks both rise on exact positive
two-window passages, with whole-future pd flags. The coordinates rise
because the hop identity itself enlarges the bank on these passages.
The weight ledger leaves the bank contribution uncontrolled. The
guards were kept: the full integer state, the fixed source of each
control and every anchor of every window.

**Retry or revise.** A descent proof that applies to every 2-adic
state is impossible. The escape schedule, with depths `d, d+1, d+2, ...`
separated by single even steps, is the parity word of a unique 2-adic
integer. Along it every anchor is pd and the clearances `3d+1, 3d+4, ...`
tend to infinity, so that point carries an infinite V-passage for every
`V`, and the argument of item 1 of Proposition O3 excludes an order
along it. The descent inequality must therefore consume the positivity
of the integer state. The controls prove failures only for the
coordinate ranks, the tested weight descent and the two specified
comparison constructions. They do not classify all digit-sensitive
or signed orders. In particular, reading high bits is not itself a
mathematical obstruction to a different rank.

The binary-tape replacement fails its full arithmetic transport at
every clearance floor, by O7; both compared sources and all pd labels
are actual. Retaining exact prefix precision instead loses the
finite-basis property, by O8. Neither failure gives a positive
divergent counterexample or excludes all well-founded methods. No
replacement comparison or descent inequality is currently supplied.
Lemma O1 and Lemma O2 remain usable exact-state links, and the
fixed-source finite-return theorem remains open. Repeating the
abstract order-existence statement would not advance that theorem.

**Reopening condition.** A proved descent inequality would reopen the
framing. One example is a bound below one, with a margin, on the
average tripling gain of Lemma O5 along every sustained passage beyond
some threshold. Another is any currency, bounded below or with a floor
that TENDING raises, whose drop across two marked windows is proved
from the integer arithmetic on all positive integers, not only in the
uniform model. Neither is in view. No payment in the stretch and exit
currencies of L578 or L579(vi) is produced, no whole-H1 Psi follows,
and nothing here rests on L578 or L580.

The exact checks are legs 23 and 24 of the route's
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/_index|evidence]].
Leg 23 tests Lemma O1 on the orbits of seeds below 2000, with labels
propagated from a far anchor and an uncapped mutation, Lemma O2 and
Lemma O5 on the same orbits, and the family of Proposition O4 at
`d=4, ..., 200`. Leg 24 checks the symbolic construction (S1)-(S2),
direct finite subsequence counterexamples, and instances of the
antichain (P2). Its symbolic checks do not allocate the enormous
positive seeds of (S1); the proof establishes their existence and
whole-future properties. All computations are finite controls, not
a divergent-orbit law.
