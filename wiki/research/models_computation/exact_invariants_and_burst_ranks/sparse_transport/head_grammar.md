---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/head_grammar
title: "Literal head grammar and its uncovered positive tail"
desc: "Countable smaller-source certificates, summed correction costs, exact coverage failures and a later-endpoint continuation."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T19:37:36Z
---

# Literal head grammar and its uncovered positive tail

***

Use the [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|sourced transport sketch]]
and H(j,v)=2^j v-1. A legal head is a literal positive integer path to
an actual forward relative of H(x). A smaller partner supplies an exact
signed correction, but does not remove the original positive atom. All
results on this page are author-recorded.

## Three complete rule domains

The shifted head of
[[theory/models_computation/sparse_transport/L5155_shifted_head_transport/_index|L5155]]
has domain 2^(r+22)v=10211081 mod 3^14 in D and maps into D with
height ratio below 2^22/3^14 and correction norm at most eight. It
retains every excess ternary valuation. Its v=1 domain is
r=19 mod 3188646. This is a smaller-H certificate, not necessarily
a decrease of the source rank 2^r v^2.

The unbounded excursion family of
[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_index|L5156]]
uses t=2^j v, d=v3(t-2), u=(t-2)/3^d and s=v3(2+4^d u).
The coupled guard s>=d>=1 yields the word O^(d+1) E (OE)^(d-1),
cost d and height ratio below (8/9)^d. Its domain is exactly
t=2-2*3^d*4^(-d) mod 3^(2d); its incoming map is injective. Positive
v=1 classes exist for every d and every excess s-d. A finite list
of fixed heads has thus been replaced by a proved countable family.

A third rule, proved in
[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_proof|L5157's rule calculation]],
uses 9^k dividing t+4. Set q=(t+4)/9^k and p=pi(8^k q-5).
Then Q^k p=x and H(p)+1<(8/9)^k t, with correction norm k.
For the maximal choice k=floor(v3(t+4)/2), the complete incoming list
at p=(h,w) is obtained from

\[
1\le k\le\left\lfloor\frac{v_2(3^{h-2}w+1)}3\right\rfloor,
\quad q=\frac{3^{h-2}w+1}{2^{3k-2}},\quad t=9^kq-4,
\tag{1}
\]

retaining exactly those entries with v3(q)<=1 and reconstructed core
x=(v2(t),t/2^v2(t)). The range makes q a multiple of four; its ternary
test is exactly maximality. The target identity
3^(h-2)w=2^(3k-2)q-1 proves necessity and sufficiency.

This third map is not injective. For every m>=1, let
p=pi(16*8^m-5). The m distinct core sources
x_i=pi(16*9^i*8^(m-i)-5), 1<=i<=m, have maximal k=i and all
map to p. Their weights must add. Arbitrary unequal-time multiplicity
occurs within this one explicit family.

## Why the record is attached to the original source

Unrestricted backward reseeding can create an artificial cycle. The map
"one Q step, then all A/B and shifted-head reductions" has the exact cycle

\[
(4,28735)\to(2,145471)\to(2,163655)
\to(6,11507)\to(4,28735).
\tag{2}
\]

Its last edge passes through (1,2097151), (20,1), (19,1), and then
the shifted head. The four Q-time lags are 1,1,1,-3 and sum to zero.
The original states terminate under actual Q. Thus the nonnegative-clock
result of L5151, proved for A/B reductions only, cannot be extended by
silently adding backward heads.

[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_index|L5157 repairs this supplier]]
by keeping actual Q time between resets and a separate decreasing height
record for each original label. The total weighted correction norm is at
most 8J(a)/log(9/8), even with all three countable rule families.
Its all-time occupation difference is bounded by twice that amount.
At a coalescence, labels keep their separate records and their projected
positive masses add. No fixed envelope for the new forcing is needed.

This is a bounded-error transfer of the energy problem. After a label's
last admitted reset it can still follow an uncontrolled positive Q tail.
The open link is a sublinear estimate for the entire projected occupation,
or a global head producer sufficient for termination induction. Neither
finite correction cost nor finite-panel termination supplies that link.

## A finite catalogue cannot cover both fixed root modes

For a fixed literal inverse head of length e with q odd letters and
forward carry B, a partner rooted at H=t-1 or F=3t-1 has the form

\[
y=\frac{2^e t-c}{3^q}\quad\hbox{or}\quad
y=\frac{3\,2^e t-c}{3^q},\qquad c=B+2^e\ge3^q.
\tag{3}
\]

The coefficient bound follows by applying the formal affine branches to
-1: both send [-1,infinity) into itself. Suppose the leading coefficient
alpha of t is less than one. If the head's ternary domain contained
t=2, the same inverse word would be legal at the positive endpoint 1
or 5. Its resulting positive integer would be at most 2alpha-1<1,
a contradiction. Thus every such cylinder excludes t=2.

Given a finite catalogue, let D be at least the greatest depth of its
ternary cylinders. Every sufficiently large odd
r=1 mod 2*3^(D-1) has 2^r=2 mod 3^D and is excluded by every head.
Finite small exceptions cannot cover this infinite family. This is a
barrier only to finite contracting catalogues rooted at H or F.
It does not exclude the depth-dependent family above, other forward roots,
or an additional ordinary-integer argument.

## The depth-dependent family also leaves an exact branch uncovered

For r=1+2*3^(d-1)m with m=1 mod 3, let t=2^r. Then the excursion
parameters have u=2 mod 3 and s=0. At the last inverse OE stage,
n_d=1+4^d u is a multiple of three greater than H. Every further
inverse step on that branch is a doubling; it cannot produce a smaller
source. The least examples have r=3,7,19,55,163,487,1459,4375.
The shifted head succeeds at r=19, so this branch failure is not a
barrier to all certificates at those sources.

Nor can a fixed periodic inverse block at one fixed positive virtual
ancestor of 5 consume arbitrary ternary depth. Write it as
V(n)=(A n-B)/M with A=2^e, M=3^q, q>=1. Then
D_n=(A-M)n-B evolves as D_(V(n))=A D_n/M. If every repetition is
integral, M^k divides D_n for all k, so D_n=0. The block would be
a literal positive cycle. No ancestor of 5 can lie on a cycle: it
reaches 5 and then 1, whereas 1 never returns to 5. This rules out
that fixed-integer periodic construction, not depth-dependent or
aperiodic inverse paths. The shifted word's inverse trace at 5 is
5,10,20,13,26,17,11,7, after which its next odd inverse is illegal.

## A later-endpoint continuation with an explicit first test

Use Z=(3^(r+1)v-1)/4 after the original complete burst and one more
shortcut step. The complete incoming split in
[[theory/models_computation/sparse_transport/L5158_later_endpoint_shadow/_index|L5158]]
has p_b=(2^(b+1)Z-1)/3 for every even b>=0. For b>=4 an integer
3x-1 complement proves that a smaller-source head requires more than
r odd letters and pays a growing suffix-even/padding budget. The b=0
and b=2 branches are kept separately; b=2 includes the shifted head.

The finite first test replays 3948 legal integer shadows and all padding
choices b=0,2,...,12 at r=3,5,7,11 and v=1,5. It also keeps the
boundary witness r=3,v=1,b=6,y=2695 with head 11101000. Its odd
count is r+1 and its complement is 107/3. Thus the missing operation
is an exact representation of the first fractional crossing, not a
rounding or deletion of that carry.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|guarded inverse constructor]]
implements this fractional crossing at a fixed odd budget, using an exact
first-crossing bound on all even tails. It agrees with exhaustive small
forward-source oracles and recovers W at r=19 as well as same-unit
ladder witnesses at later roots. The full arithmetic progression is
retained when new ternary digits are required.

The coupled guard exposes the larger excursion domain in
[[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162]]:
the literal excursion formula holds for all s>=0, and 4s>=3d pays
norm d under the eighth-power original-record guard. This includes
(d,s)=(4,3), which is outside the s>=d family above. The old charge
test is not reused unchanged. Global production and residual energy
decay remain open; the exact low-secondary branch (d,s)=(4,1) survives
both the stated frozen-endpoint search and the single-incoming-fiber repair.
