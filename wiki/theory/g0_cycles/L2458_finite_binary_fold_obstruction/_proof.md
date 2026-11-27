---
name: theory/g0_cycles/L2458_finite_binary_fold_obstruction/_proof
desc: "The complete author argument, precise coverage and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2458_finite_binary_fold_obstruction/_proof

***

This is a construction-class theorem, not a cycle exclusion. Put O=1 and Z=10 in shortcut bits. A state is an affine
map sigma(x)=lambda*x+beta with lambda>0 a rational 2-adic unit and
beta a rational 2-adic integer. The exact transition consumes a
source bit e and emits the forced target bit f, with

    sigma' F_e = F_f sigma,
    lambda'=3^(f-e) lambda,
    beta'=(3^f beta+f-lambda' e)/2.

All coefficients and all intermediate states are retained. For a
complete O or Z block the next boundary state belongs to S.

**Theorem.** Every nonempty finite state set S closed under both O
and Z contains the identity map. For a set with one fixed normalized
slope class lambda=a/(b*3^d), a,b odd and prime to three and
gcd(a,b)=1, this forces a=b=1. Every O-fixed state in such a set is
either x or 3x+2. No bound on memory, state count, carry, multiplier
or odd denominator is assumed.

The same obstruction includes rational odd denominators as a
possible full-binary repair. It
does not rule out rational folds on the smaller P,Q alphabet.

## O limits

During repeated O, lambda either stays constant (target bit 1) or
divides by three (target bit 0). Finiteness and positivity imply
that only finitely many target zeros occur. Thereafter the value
y=sigma(-1) evolves by y -> (3y+1)/2 in a finite set. Since
y+1 is multiplied by 3/2, it must be zero. Thus every state
eventually reaches an O-fixed state

    sigma_lambda(x)=lambda(x+1)-1.

No assumption on rational Collatz convergence is being used.

## A lower bound at every O-fixed state

Since lambda is a 2-adic unit, sigma_lambda emits 10 on input Z.
The next state is

    tau_lambda(x)=lambda*x+(lambda-1)/2,
    tau_lambda(-1)=-(lambda+1)/2.

If lambda<1, the latter value is greater than -1. Both real branch
maps x/2 and (3x+1)/2 preserve the strict half-line (-1,infinity),
so repeated O can never reach another O-fixed value -1. This
contradicts the preceding paragraph. Hence every O-fixed slope is
at least one.

## A sharp upper restriction from Z followed by O

Suppose lambda>1. Starting from tau_lambda, iterate O until an
O-fixed state with slope lambda' is reached. Let e be the number
of emitted target zeros. The slopes give lambda'=lambda/3^e.
The probe orbit begins at -(lambda+1)/2 and ends at -1. It never
enters (-1,infinity), since it could not then return. On negating,
it is a finite dual orbit from z0=(lambda+1)/2>1 to one, all
of whose values are at least one. Each odd step (3z-1)/2
does not decrease z; each even step divides z by two. Therefore

    z0 <= 2^e,    lambda <= 2^(e+1)-1.

Here e>=1: without an even step a value greater than one cannot
reach one. The lower bound lambda'>=1 also gives lambda>=3^e.
For e>=2, 3^e>2^(e+1)-1 (base e=2, then induction). For e=1
the two inequalities force lambda=3 and lambda'=1. The resulting
O-fixed state is the identity. If the original O-fixed slope
was one, it was already the identity. This proves the theorem.

The whole universal argument uses only O, one Z, and O again.
The long transit scans, the -5/-7 probes, and a Z-period census
are unnecessary for this theorem.

## Identity need not be the only state

The assertion that S itself must be the singleton identity is false.
The finite set {x,3x+1,3x+2} is closed:

| State | O output and next state | Z output and next state |
| --- | --- | --- |
| x | 1, x | 10, x |
| 3x+1 | 0, x | 00, x |
| 3x+2 | 1, 3x+2 | 10, 3x+1 |

Z^2 sends all three to identity. This is not a nontrivial cyclic
supplier. In particular the 3x+2 state can be recurrent under O
alone, so 'every nonidentity state is transient' is also too strong
unless the input language is qualified.

## Escape words and exact scope of the coverage consequence

For any finite candidate state set remove identity. The remaining
set contains no nonempty subset closed under O,Z, by the theorem.
Append an escape word for one currently surviving state; repeat.
After at most the original number of states, every start has either
left the allowed set or reached identity. Identity is absorbing.
Thus a finite collection of finite normalized dictionaries has a
finite forbidden factor u: a cyclic binary word containing u has
no nonidentity closed state walk in any dictionary. Append O and then a sufficiently long Z run. Its unique longest
Z run ensures primitivity, and the O symbol ensures A<2K; enough
Z symbols make Delta positive.

This proves failure of uniform **formal-language** coverage. It does
not prove that an ordinary countercycle contains the forbidden
factor. All missing formal words may be nonintegral. An ordinary
source restriction, an infinite family, or a different operation
remains logically possible. Nor does a finite state set alone
provide one-turn closure for other source words.

## Phase shifts outside the normalized unit class

The dyadic map sigma=(3x+1)/2 has the one-state identities
sigma F_O=F_O sigma and sigma F_Z=F_(01) sigma. On every complete
binary source its target is a one-bit rotation. Its coefficients
are not 2-adic integral, so it is outside the theorem.

The even-slope two-state set {2x,(2x-1)/3} is also closed under
O,Z. It implements the reverse one-bit shift. These maps have
nonunit slopes. Neither phase-shift dictionary saves exits or
changes the minimum of a completed cycle. They refute extending
the identity statement to all rational affine maps without a
phase qualification.

## Controls and implications for the whole argument

The theorem does not exclude an orbit. Under x -> -x its proof
transports to 3x-1, and its dual probe explicitly respects the
fixed cycle through one. It assumes neither that the cycles through
five or seventeen disappear nor that arbitrary ordinary paths
coalesce. H19 nesting, normalized aliases and L2918 are untouched.
The comparison maps require their own native affine rows; the
positive 5x+1 cycles through 13 and 17 remain outside any asserted
ordinary exclusion.

For L526 the consequence is a decision between live suppliers:
no finite rational-unit dictionary can close the full formal
binary alphabet by itself. Increasing a fixed memory census cannot
produce that universal object. It can still produce restricted
milestones or form an infinite source-dependent family. The
ordinary full-source implication and all nonbinary coverage stay
open. No weaker-keystone classification is asserted.

**Verification record.** Author proof. The evidence checks exact affine
identities and the scoped counterexamples, not the universal quantifier.
No independent review is recorded.
