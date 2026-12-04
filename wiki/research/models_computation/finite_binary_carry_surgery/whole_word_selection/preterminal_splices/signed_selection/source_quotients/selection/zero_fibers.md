---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/zero_fibers
title: "Rotation-coupled full zero fibers"
desc: "Exact fixed-modulus recursion and primitive rotation balances isolate the missing absolute zero-fiber estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Rotation-coupled full zero fibers

***

For a temporal word w with odd positions s_0<...<s_(k-1), define
S(w)=sum_j 3^(k-1-j)*2^s_j, so its affine action is
(3^k*x+S(w))/2^p. Define f_(p,k)^D(r) as the number of words of type
(p,k) with S congruent to r modulo the specified positive odd D. The
argument r is a residue class; impossible types have count zero.
A primitive ordinary unit cycle
of type (p,k) contributes p distinct rotations to f_(p,k)^D(0), because
every rotated equality is S_i=D*x_i with x_i an ordinary integer. Thus

    primitive unit source => f_(p,k)^(2^p-3^k)(0) >= p.    (R)

For a repeated display only its least-period number of rotations is distinct;
one must apply (R) at the least period. The terminal family demonstrates why
this rider matters.

A possible replacement proof of L526 would establish

    f_(p,k)^(2^p-3^k)(0) < p
    whenever 2^p>3^k and p<2k.                           (Z)

This is target-equivalent, not a weaker keystone: a counterexample cycle at
its least period violates it, while L526 makes all those zero fibers empty.
It therefore follows from the full Collatz conjecture. No recognized external open-problem implication
is known. A bound on the maximum fiber at *every* residue would be a stronger
sufficient auxiliary; its implication from the full conjecture is not known and it is not
substituted for the target.

For the reverse direction, D|S gives a positive integer starting value
S/D. The rotation identity below makes every rotated numerator divisible
by D, so every cyclic phase is integral. Integrality of consecutive
phases forces each prescribed branch parity because the offset is odd.
Thus every zero word is an actual ordinary unit cycle. Its positive
excess excludes the terminal cycle and its repetitions. Consequently
the target makes the entire indicated zero fiber empty.

First test: every one of the 22 nonterminal-shape types through p=20 has
maximum fiber below p. The top-type test through p=24 also
has this property outside the terminal type. These are exact finite checks,
not a uniform estimate. The native 3x-1 controls at 5 and 17 each supply their
full primitive p rotations in their actual zero fiber, as do the 5x+1 controls
at 13 and 17. Replacing their map constants by the plus-three ones would be
invalid. For rational unit controls S is nonzero modulo the full divisor,
so (R)'s ordinary-unit premise is absent. Native offset sources generally
have zero only modulo D/gcd(D,d), not modulo D.

### Attempt at a proof, and its exact stall

Splitting by the first bit gives an exact fixed-modulus recurrence. Let
bar2 denote the inverse of 2 modulo D. For K>0,

    f_(L,K)^D(r) = f_(L-1,K)^D(bar2*r) + f_(L-1,K-1)^D(bar2*(r-3^(K-1))). (F)

The K=0 branch is the all-even word; the L=0 boundary is one at (K,r)=(0,0)
and zero otherwise. The evidence compares (F) with independently generated
numerators at zero, one and the maximal fiber for all tested types through
p=14. All comparisons agree.

Direct induction on the critical pairs does not close: both children retain
the *original* D, rather than 2^(L-1)-3^K or 2^(L-1)-3^(K-1). Thus an
induction hypothesis restricted to critical moduli is unavailable at exactly
the two terms needed. Bounding them separately by total word counts gives
only C(p,k), which is far larger than p. Factoring D and counting the zero
fiber separately at each factor is refuted by the exact (10,6) example in the counting analysis.
Using maximal fibers instead supplies no theorem about their size at large p.

The unresolved mathematical input is a bound on the *coupled fixed-modulus
terms* in (F), or a rotation-compatible alternative, strong enough to keep
the full zero fiber below p. The recurrence and tests expose this input but
do not prove it. A universal bound for generic weighted subset sums has not
been assumed. There is no claim that small observed fibers persist forever.


## Rotation and primitive components

Fix p,k with D=2^p-3^k>0 and 0<k<p. Let Z=f_(p,k)^D(0), and let Z_b be
the number of these zero words beginning with the literal prefix b. The
modulus remains the entire D in all the formulas in this section.

### Exact coupling

For a first bit e and its left rotation Rw, the numerator obeys

    2 S(Rw) = 3^e S(w) + e D.                         (R1)

For e=0 this follows by removing the leading factor 2 in S; for e=1,
write S(w)=3^(k-1)+2 S(v) and S(v1)=3 S(v)+2^(p-1).
Since D is odd, (R1) makes the zero fiber rotation invariant. Counting
ones, zeros and adjacent pairs over this invariant set gives

    p Z_0 = (p-k) Z,        p Z_1 = k Z,
    Z_01 = Z_10,            p (Z_11-Z_00) = (2k-p) Z.  (R2)

For the last identity, each cyclic word has #11-#00=2k-p; rotation
invariance distributes the pair counts equally over the p positions.
This does not require a word to be primitive. In particular p/gcd(p,k)
divides Z, but p need not divide Z. The terminal power type (4,2) has Z=2.

For an arbitrary prefix b of length ell containing h ones, concatenate
b and v. The whole numerator identity is

    S(bv) = 3^(k-h) S(b) + 2^ell S(v).

Consequently

    Z_b = f_(p-ell,k-h)^D(-3^(k-h) S(b) / 2^ell),      (R3)

where division denotes the inverse of 2^ell modulo D. Impossible prefix
types have count zero. Formula (R3) keeps the two terms of (F) coupled,
rather than treating their residues as independently distributed.

Write E=2k-p>0. If a primitive unit source of type (p,k) exists, its p
different rotations imply Z>=p. Hence (R2) forces simultaneously

    Z_0 >= p-k,       Z_1 >= k,       Z_11 >= E.        (R4)

A strict opposite inequality for either of the first two children is
equivalent to Z<p at this type. Z_11<E is another sufficient estimate.
No one of these strict inequalities has been proved in general. They
name the precise children that a successful fixed-modulus estimate must
bound, not an induction hypothesis already available.

### Powers and the primitive hypothesis

Let P_(p,k) count primitive zero words at their own critical modulus.
Then

    Z_(p,k) = sum_(a | gcd(p,k)) P_(p/a,k/a).           (R5)

Indeed if w=v^a, the numerator and critical divisor of v are multiplied
by the same integer geometric sum. Thus D(w)|S(w) iff D(v)|S(v).
Every word has a unique primitive root, proving (R5). Each P_(p,k) is
divisible by p. This prevents a displayed repetition from being counted
as p different phases. It does not estimate any primitive component.

### First tests and exact failure point

The local evidence verifies (R1)-(R5), every prefix of length
at most three, and the original fixed-modulus recurrence on ten specified
types: terminal powers; unit (5,3) and (10,6); native offset-5 versions;
the two nonterminal 3x-1 controls; and the common (7,3) type of the two
5x+1 controls. The native equation d S=0 mod D is checked via the exact
effective modulus |D|/gcd(|D|,d), never substituted for D at d=1.
All checks pass. For 3x-1 the zero counts are 3 and 11; for 5x+1 the
zero count is 14, comprising the two primitive seven-cycles. These are
not accidentally excluded. Unit terminal powers have Z=2, while their
primitive count is zero beyond period two.

At (p,k,d)=(5,3,5), all ten words are native integral, Z_0=4,
Z_1=6, Z_11=3, Z_00=1, and every coupling holds. At (10,6,5), the ten
zero words are precisely repetitions from the preceding type, with no
primitive word of length ten. The balances themselves therefore neither force
smallness nor imply primitive existence. This is a counterexample to
using balance alone for a native bound; it is not a unit counterexample.

**Open input:** an upper estimate for one of the *coupled* full-D
children in (R3), using the particular positive unit critical modulus,
strong enough to contradict (R4). The induction from (F) still leaves
the critical-modulus family at its first recursive step. The ratios in
(R2) repair the independence error but do not provide the missing absolute
bound. Replacing these children by total word counts, maximal fibers, or
separate prime-modulus counts has no justified implication. The target
remains the zero-only assertion Z<p for every D>0,p<2k, equivalent to
L526 by the primitive-source consumer and vacuity; it is not a weaker keystone.


The [counting limits](counting_limits.md) explain why sparse average occupancy and separate prime factors do not bound this fiber. The [local evidence](evidence/_index.md) checks all stated finite types without extrapolating a uniform estimate.
