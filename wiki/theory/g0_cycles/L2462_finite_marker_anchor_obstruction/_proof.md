---
name: theory/g0_cycles/L2462_finite_marker_anchor_obstruction/_proof
desc: "Complete author argument with its exact hypotheses, dependencies and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2462_finite_marker_anchor_obstruction/_proof

***

**Proved at author scope.** Let states be sigma(x)=lambda*x+beta,
lambda>0 a rational 2-adic unit and beta a rational 2-adic integer.
Use L2458's forced literal transitions, O=1 and Z=10:

    lambda'=3^(f-e)lambda,
    beta'=(3^f beta+f-lambda' e)/2,
    f=(lambda*e+beta) mod 2.

For any finite initial set S and finite terminal set T not containing
identity, there are positive n,m,l such that

    O^n Z O^m Z O^l

takes no state of S into T. No bound on the intermediate states is
assumed. This is stronger than merely applying L2458 to a finite
forward-invariant set.

### Finite-preimage escape lemma

For a fixed source bit and a specified output bit the preceding state
is uniquely determined by the following state. A bit transition has at
most two preimages, and a fixed finite word has finitely many preimages
of any finite set.

An O orbit that repeats a state is eventually O-fixed. Indeed its slope
never increases, and a target zero divides that slope by three. An
O-periodic orbit therefore has no target zero. Its affine intercept
recurrence then has multiplier 3/2 and cannot have a nonfixed periodic
point. The fixed states are

    sigma_lambda(x)=lambda(x+1)-1.

Let L(S) be the finite set of O-fixed limits actually reached by states
of S. If a fixed suffix v takes every member of L(S) outside T, then
O^n v takes S outside T for all sufficiently large n: every nonsettling
O orbit is injective and eventually avoids the finite preimage v^(-1)T.
This lemma does not presume an algorithm deciding which rational O
orbits settle.

### Two Z excursions leave only identity among fixed limits

Z takes sigma_lambda to

    tau_lambda(x)=lambda*x+(lambda-1)/2,
    tau_lambda(-1)=-(lambda+1)/2.

If lambda<1, this probe value lies above -1. Both target branches
preserve (-1,infinity), so repeated O cannot reach an O-fixed state,
whose value at -1 would be -1.

If lambda>1 and repeated O reaches an O-fixed state of slope lambda',
let e be the number of target zeros before it does. Negating the probe
gives a path from z0=(lambda+1)/2 to 1, all at least 1. Its odd branch
(3z-1)/2 cannot decrease z there; an even branch divides by two.
Consequently e>=1 and

    lambda <= 2^(e+1)-1,
    lambda'=lambda/3^e <= 1.

For e>=2 the last inequality is strict, by
2^(e+1)-1<3^e; for e=1 equality requires lambda=3. Lambda=1
is already identity and remains so. It follows that

    L(Z L(Z L(S))) is contained in {identity}.

Use the escape lemma first to choose l, then m, then n. The intermediate
suffixes are fixed when each earlier exponent is chosen. This proves
the displayed finite-set avoidance theorem. Taking n=m=l is not part
of the theorem.

### Exact marker consequence and its limit

Fix a marker M over O,Z and a finite set S of states allowed immediately
after every occurrence of M. Suppose a proposed dictionary supplies a
nonidentity closed state walk for every primitive positive-conductor
formal binary source. Intermediate states may be unbounded.

Apply the theorem with terminal set M^(-1)S minus identity, which is
finite. Obtain an escaped factor u. A source containing M u M cannot
have the proposed nonidentity closed walk: after the first M its state
is in S, but u cannot reach a predecessor of an allowed state after the
second M. Identity is absorbing and cannot repair a nonidentity closed
walk. Append a sufficiently long unique Z run to make the full word
primitive and its conductor positive. The O's in u retain A<2K.

Thus finite marker anchors cannot supply *all formal binary sources*.
This does not prove that an ordinary countercycle contains M u M.
One cannot instead assume that a marker-free language is closed
under O and Z; the finite-endpoint argument avoids that assumption.

**First tests.** The [local evidence](evidence/_index.md) checks 299 nonidentity rational unit
states, including odd denominators. For that specified finite set the
word O^2 Z O^2 Z O^2 already avoids the same terminal set. The exact
Z/O fixed-limit examples include slopes 7/3 -> 7/9 and 5 -> 5/9;
they show why a second Z excursion is needed. A bounded scan alone is
not the universal proof.

The same evidence realizes a padded escaped factor on an actual
ordinary positive path, with K=28,A=50, starting at
1125900310114195571431 and ending at 22876800648904342351. Every
intermediate value exceeds 10^6. More generally a finite bit word has
one residue class modulo 2^A; lifting that class arbitrarily high makes
every value of its finite path arbitrarily high. Therefore local
ordinary integrality and a minimum floor do not exclude the factor.
The missing restriction would have to use complete cyclic closure.

### Fixed dyadic phase changes do not give a finite-dictionary escape

There is a further author reduction for a *finite* dictionary of
positive rational affine states, without the unit-slope assumption.
On a closed literal walk, v2(lambda)=d is constant. If d=-r<0, set

    tau_i = sigma_i F_(source[i,i+r))^(-1).

It maps x_(i+r) to y_i and has unit slope. If d=r>=0, set

    tau_i = F_(target[i,i+r)) sigma_i;

it maps x_i to y_(i+r) and has unit slope. The new intercept is
2-adically integral because both endpoints are 2-adic integers. The
transition identities continue to hold with the indicated cyclic phase
shift. A finite original dictionary yields finitely many such states,
since it has bounded r and only finitely many length-r bit words.

L2458's finite forbidden-factor argument applies to their union. If the
normalized walk is identity, the original target is a cyclic phase
shift of the source and cannot improve its primitive exits or minimum.
This closes a finite phase-change loophole; it does not cover an
unbounded collection of phase offsets or an ordinary-only source law.
The 510 phase words through length eight and the two reverse-shift
states in L2458 normalize exactly in the same evidence.

**Scope.** A fixed finite set of marker states, or a finite
dictionary enlarged by fixed phase shifts, is not the missing universal
formal supplier. A genuinely unbounded anchor family or a proved
ordinary-only language restriction remains outside this result. Neither
is supplied merely by saying that the source is ordinary.
