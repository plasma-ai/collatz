---
name: theory/g0_cycles/L2468_bounded_return_seed_obstruction/_proof
desc: "Complete periodic-seed reduction and exact certificates that rule out every finite completion in the stated domain."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2468_bounded_return_seed_obstruction/_proof

***

Let F_e(x)=(3^e x+e)/2 for shortcut bits e in {0,1}. Write an affine
state as

    sigma_(d,m)(x)=(a/b)3^(-d)x+m/(b3^max(d,0)),
    gcd(a,b)=1, a,b positive odd and prime to three.

The literal target bit after source bit e is f=e+m modulo two.
The unique next state satisfies sigma_next F_e=F_f sigma. Put
d'=d+e-f. The integral next carry is m'=R/2, where

    R=3^e m+b3^d' f-ae                       if d>=0,d'>=0;
    R=3m+b-3ae                               if d>=0,d'<0;
    R=3^f m+bf-a3^(-d')e                     if d<0.

Parity makes R even. These identities are checked by rational affine
composition in the evidence. No later carry or depth bound is imposed.

## Complete P-periodic seeds

P=110 fixes -5 and has multiplier 9/8. If a state returns after r P
blocks, its target has 3r shortcut steps and 2r odd steps: equality
of slopes forces these counts. Every periodic target value is negative
since its numerator is positive and 2^(3r)-3^(2r)<0. At x=-5 the
value sigma(-5) has denominator dividing b times a power of three.
The target-cycle conductor is prime to three, so that power cancels.
Write sigma(-5)=-z/b, z a positive integer. The target shortcut map
then becomes z->(3z-b)/2 for odd z and z->z/2 for even z.

Its primitive native cycle also has shortcut/odd count ratio 3/2.
If its least odd state is z_min, multiplying its odd rows gives

    2^(3/2)>=3-b/z_min,
    z_min<=b/(3-2^(3/2))<6b.

Thus every P-periodic seed comes from a native cycle encountered at
an odd start below 6b. The evidence resolves each of these finite
starts, retains every cycle with the required ratio, and checks
all its phases. Conversely such a native phase z gives the seed

    m=5a3^max(-d,0)-z3^max(d,0).

After an integral number of P blocks its value at -5 and its slope
both return, hence the affine state returns. The evidence explicitly
checks that return; cycles of P-period two at b=17, four at b=29,
and three at b=31 are included. With the stated a,b,d ranges there
are 23949 seeds, including the unique identity state.

## Two infinite-escape certificates

Evaluate a reached state at -5 and continue with P. If the evaluated
value v is greater than -1, both target branches keep it in that
half-line. A negative value in (-1,0) strictly increases under either
branch, so cannot be periodic unless it leaves the negative interval.
A positive periodic value is incompatible with counts 3r,2r; a zero
periodic value has only zero target bits, also incompatible with the
slope return. Thus the affine state cannot eventually be P-periodic,
and its forward P orbit is infinite.

Alternatively suppose two P probes have the same value at -5 but
different affine states. Their slopes differ, since a value and a slope
determine an affine map. Equal rational values have identical forced
future target parity itineraries. Over the repeated probe circuit the
slope is multiplied by a fixed nonunit power of three: powers of two
cancel because source and target lengths agree. Repeating that circuit
gives infinitely many distinct slopes and therefore states.

For every nonidentity seed, exact forward search under the four macros
finds one of these two certificates after at most two macro inputs
and within 24 P probes. The complete counts are 22772 half-line
certificates and 1176 repeated-value/different-slope certificates.
Every searched seed must produce a certificate; a state cap or an
unresolved native trajectory makes the check fail. Therefore any
forward-closed set containing such a seed is infinite, independent
of its allowed later carries, state count, or memory.

## Why this is not ordinary-source coverage

The free four-macro grammar permits P repeated arbitrarily many times.
At an actual ordinary P/Q boundary put U=(x+5)/4. Since a P step
maps U to 9U/8, an ordinary P^j segment forces 8^j to divide U.
A source maximum X therefore gives 4*8^j<=X+5. A dictionary that
depends on that source height and forbids longer runs is not closed
under the free grammar used above.

Likewise a run of k exponent-one rows gives x+1 divisible by
2^(k+1), while a run of k exponent-two rows gives x-1 divisible by
2^(2k+1). Their logarithmic run bounds do not authorize arbitrary
concatenation of bounded runs. Unbounded seed parameters and
source-dependent languages remain unproved cases.

This is a formal obstruction, not an ordinary cycle exclusion. Its
seed census explicitly preserves the positive 3x-b native cycles,
including those relevant to the 3x-1 controls. The 5x+1 controls have
a different multiplier and are not ruled out. H19 nesting and open
ordinary continuations are also outside the assertion.
