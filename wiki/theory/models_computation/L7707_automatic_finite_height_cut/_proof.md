---
name: theory/models_computation/L7707_automatic_finite_height_cut/_proof
title: "Proof of the sparse finite-height cut"
desc: "Finite-fibre pumping and dense expanding cylinders exclude complete productive components of the height language."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:11Z
---

# Proof of the sparse finite-height cut

***

Let R be a synchronous relation on canonical least-significant-first
positive binary words with fresh right padding,
irreflexive and transitive, with R(n,T(n)) for every n>1, including 2->1.
Write R in the descent direction. Define

    A={x: {y:R(x,y)} is finite}.

Then A is a regular language of canonical binary words, and there are
C>0 and alpha<1 such that

    #{x<=X:x in A} <= C*X^alpha.

Moreover A is exactly the set of elements with finite R-height. Thus,
if R is also well founded, a density-one set of its elements has ordinal
height at least omega. An ordinary natural-valued stopping-time rank therefore cannot be obtained by assuming that this height is finite.

## Finite fibres and regularity

Use canonical least-significant-first words and fresh right padding, with
the canonical-domain guard included in the relation DFA. If that DFA has
s states, an accepted pair with |y|>|x|+s repeats a state after the x
track has ended and while y still supplies bits. Pump that suffix cycle.
The source remains x and the target stays a canonical positive integer,
since the guarded run remains accepting. The fibre is then infinite.
Consequently

    x in A and R(x,y) imply |y|<=|x|+s.             (3)

The infinite-fibre predicate is regular: mark the states from which
arbitrarily long accepting paths labelled (pad,bit) are possible. This is
a productive-cycle test in a finite graph. While reading the source word,
guess the target bits synchronously and, when the source ends, test whether
one of these marked states has been reached. An infinite fibre must contain
targets longer than the source, so this loses no witness. Complement within
the canonical positive domain to obtain A.

## No complete productive component

Suppose a DFA for A has an accessible strongly connected component C in
which both binary transitions of every state stay in C, and from which
acceptance is possible. Such acceptance lies in C. Let u reach C.

Choose an expanding Collatz periodic 2-adic centre rho whose low binary
prefix is u. This uses the expanding-centre construction of L7600: prescribe the
parities of u and append enough odd letters. Its literal repeated block
has length l, multiplier lambda=3^k/2^l>1, and rational centre rho<0.
These algebraic assertions are re-derived from the affine word formula;
rho is only a finite-cylinder parameter, not an allowed orbit start.

For arbitrarily large M, follow the first M digits of rho in the DFA for
A. The state is still in C. Append a bit one, then a path in C to an
accepting state. The resulting canonical positive integer x_M belongs to
A, satisfies x_M=rho mod 2^M, and is at least 2^M. Its appended path has
length bounded by the DFA size. Put t=floor(M/l). The first t repeated
blocks are literal integer blocks, all their sources exceed one, and

    y_M=T^(t*l)(x_M)
       =lambda^t*x_M+(1-lambda^t)*rho
       >lambda^t*x_M.

Transitivity gives R(x_M,y_M). As t tends to infinity this contradicts
(3), whose length-distortion constant is independent of x_M. Only one
finite ordinary integer is used in each contradiction instance.

Therefore every accessible productive strongly connected component in
the DFA for A has a state with a binary transition leaving that component.

## A power saving in word counts

Let d be the DFA size. In each productive component, from any of its
states some word of length at most d leaves that component. Under uniform
binary letters this gives exit probability at least 2^-d in each block
of d letters. A path of length L staying in one component has probability
at most a constant times (1-2^-d)^(L/d). A path visits at most d
components in the acyclic condensation graph. Splitting L among those
components costs only a polynomial in L. Thus the number of accepted
words of length L is at most

    polynomial(L)*2^L*(1-2^-d)^(L/d).

Absorbing the polynomial into a slightly larger exponential gives
C0*r^L for some r<2. Sum over lengths up to floor(log_2 X)+1 to obtain
the stated bound with some alpha<1. If the language is finite, choose
any alpha in (0,1) and enlarge C.

## Finite height is exactly finite fibre

Finite fibre implies finite height because a strict transitive chain
from x cannot repeat and stays in that finite fibre after its first step.

Conversely, if x has finite height h, then every y with R(x,y) must
reach one in at most h literal Collatz steps. Otherwise those compulsory
edges create a chain too long below x. The shortcut map has at most two
positive predecessors at each integer: 2y and, when it is an odd integer,
(2y-1)/3. Hence only finitely many positive integers reach one in at most
h steps. The entire fibre lies in that finite set.

## Controls and limitations

The construction of expanding periodic centres and the finite-fibre
pumping argument also apply to the signed and quinary controls, choosing
large positive representatives when a centre is positive. Their actual
cycles already forbid an irreflexive transitive all-edge relation, so the
theorem does not imply their convergence. Its target-specific premises
are ordinary halted integer edges and the exact affine cylinders.

For a single repeated block, density across *all* binary cylinders is
absent. The automatic order (v2(n+10),n), ordered lexicographically
downwards, contains Q:8y=9x+10 and is well founded. Its finite-height
part consists of odd n, which has positive density. This does not
contradict the theorem: that order does not contain every Collatz edge.
It is a calibration against incorrectly replacing distinct-block
compatibility by repeated-block pumping.

No corresponding exclusion of omega^2 or higher ordinal cuts is proved.
The automatic comparison itself remains unconstructed.
