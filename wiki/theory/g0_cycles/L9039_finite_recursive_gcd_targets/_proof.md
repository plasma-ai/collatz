---
name: theory/g0_cycles/L9039_finite_recursive_gcd_targets/_proof
desc: "Exact-gcd targets and signed-height certificates for all 206 retained binary classes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9039_finite_recursive_gcd_targets/_proof

***

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|exact
inputs and checker]] retain all complete words and divisor chains. The
domain is precisely the 206 presentations of the named fixture; its
77 cells and class count are checked before replay. No additional range
is inferred from the fixture.

First reduce the source to its primitive root u and set E=sum(u)-length(u).
Choose a nonbinary positive tail v of length k and sum k+E with
gcd(Phi(v),D(u))=gcd(N(u),D(u)); set t=1^(length(u)-k)v. The tail
identity proves the gcd transport since powers of two are units modulo D.
Repeat t with the source multiplicity. The checker verifies each retained
target, every rotation, every full-divisor prime factor and every suffix-Phi
chain modulo each root prime power, including primes outside the source gcd.
A search success banner or leaf-search bound is not a premise.

The second construction uses the profiles in the
[[research/g0_cycles/recursive_denominator_targets/signed_tails|signed-tail
identity and dynamic program]]. Rerunning the one-pulse constructor at each
primitive root's minimum rotation succeeds 188 times; the zero-pulse repair
succeeds on all other 18. The checker independently recomputes every
complete target, charge, gcd and original primitive rank. It then compares
the retained witnesses with the constructor output. Source rotations do
not change gcd or primitive rank. Repetition is restored after construction.

The first one-pulse failure is 122, whose zero-pulse repair is 113 with
profile (1,1,0), numerators 23 and 19, and D=5. Boundary 22 is excluded:
N=D=7 and its only nonbinary targets 13,31 have numerators 5,11.

These finite certificates prove the stated witnesses. They do not give
termination of a tail search or existence of a profile for arbitrary
primitive ordinary sources with g=D. The
[[theory/g0_cycles/L9040_ordinary_signed_tail_selector/_index|ordinary selector]]
is open separately.
