---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns
title: "Complete zero-exit returns and the two boundary ranks"
desc: "An ordinary finite-component reduction isolates two unhandled return boundaries; their first tested returns descend, while complete excursion control remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete zero-exit returns and the two boundary ranks

***

The target is still
[[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|the unrestricted shifted-gcd inequality]]
G<=2q. The present route acts only on coupled ordinary paths in the cell
(delta,d)=(3,5). It does not handle the separate integer return component,
crossing-free heights, or every other cell.

## Held links

The
[[theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_index|exact zero-offset tail]]
reduces the first odd low exponent at S(4,0), S(6,0) and S(8,0) to four.
All later exits retain the full common ordinary input; a repeated pair
signature does not prescribe its next residue class.

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|The complete return reduction]]
provides the following author-recorded links.

1. The signatures S(1,40) and S(2,855) have complete coalescing covers.
   Their recurrent maps are (243u+80)/256 and (243u+180)/256, on
   u=144 and u=132 modulo 256 respectively. Ordinary integer descent
   excludes infinite use of either branch; the other exits are covered.
   Their rational fixed pairs at 80/13 and 180/13 remain valid controls.
2. A specified twelve-state component has complete input covers. Every
   internal edge decreases R(l,a,u)=2^l*u. It therefore reaches a
   coalescing consumer or one of two boundary states,
   B1=S(8,6400640) and B2=S(8,10394775).
3. Two infinite ordinary paths at S(4,0), after their finite common
   coast, have odd low input w=873 modulo 131072. Five more rows
   reach B1 with low value (243w+50005)/131072. This is a complete
   source reduction, not a bounded prefix census.

The complete covers comprise 644 cylinders. The proof uses ordinary
integrality when it terminates the coast and when it rules out infinite
strict descent. The denominator-13 rational pairs survive their closing
rows and demonstrate why the same conclusion cannot be asserted for
rational coordinates.

## Missing return inequality

Let H consist of the twelve internal states and B1,B2. The proposed
remaining statement is:

> Every permitted positive ordinary excursion starting at B1 or B2 and
> ending at its first subsequent visit to H has strictly smaller R.

This is open. If it holds, the complete internal covers imply that no
primitive ordinary cycle contains a pair in H: its equal-clock pair
itinerary is periodic and must return, while the rank strictly decreases
at each sampled visit. A coalescing consumer is impossible for distinct
phases. This implication uses periodicity to supply a return. It does
not require every infinite excursion to return, a stronger assertion
that is neither proved nor needed for this cycle-only consumer.

Together with the held source reduction, the proposed inequality would
exclude S(4,0) on a primitive cycle. The complete source reductions at
levels 6 and 8 remain separate gaps. The inequality is not asserted
equivalent to, or strictly weaker than, the global shifted-gcd target.

The retained first tests have 24 exact ordinary return cylinders from
B1 or B2 to H. Every tested map satisfies the guarded rank inequality
on its whole positive input cylinder. These are nonexhaustive tests.
Neither source has a complete return partition, and the tested maps
supply no bound on later excursions or on the length of a first return.

A pointwise extension is false. The admissible boundary input u=2 at
B1 has one permitted exponent-one row on both paths, giving
S(8,9600960) with low input 3. The rank increases from 512 to 768.
This boundary input is reached by the positive ordinary S(4,0) input
873, with low word (4,1,1,7,4). Its next low row after the increase is
forbidden, so it is a finite prefix and not a return or cycle. A valid
repair must compare the complete excursion with its source, including
the physical rows and its actual congruence domain.

## Next construction and scope

Retain the two boundary sources and their exact original input domains.
For an excursion u'=s*u+c from level l to level j, the desired rank
certificate is

    2^j*s-2^l < 0,
    (2^j*s-2^l)*u_min+2^j*c < 0,

where u_min is the first positive input in that excursion's complete
cylinder for which both physical paths are positive. The first tests
verify these inequalities; the open construction must control every
first return, including those beyond all retained cylinders. Signed
reference rejection can bound a local valuation, but it does not by
itself provide that complete excursion argument. A repeated signature
or a first-repeat contraction supplies neither completeness nor closure
under switching.

The sign-changed, multiplier-five and offset-five/59 cycles keep their
exact rows. The q5 word (1,1,3), q13 and q47 controls keep their
shifted gcds. The ordinary path
169->32->48->72->108->162->243 is still nonclosed and its next exponent
is forbidden. All these tests are retained with the complete-cover
evidence. No density, independent family of residues, or 2-adic fixed
point is used as an ordinary closing sequence.

Even a proof of the full shifted-gcd inequality would supply only the
named all-phase exclusion with q<M and minimum greater than one:
that class has G>=2M>2q. The further bridge placing every hypothetical
integer cycle in that class or supplying a valid residual certificate
remains open.
