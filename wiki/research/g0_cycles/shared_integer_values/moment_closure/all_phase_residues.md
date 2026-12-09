---
name: research/g0_cycles/shared_integer_values/moment_closure/all_phase_residues
desc: >-
  All-phase rational residues give an exact integer recurrence and shifted-gcd
  obstruction; arbitrary permitted finite prefixes remain realizable.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/shared_integer_values/moment_closure/all_phase_residues

***

Consider a primitive positive rational unit cycle n_i/d in common reduced
odd form, with minimum greater than one, and require

    M=2^delta-1, gcd(d,6M)=1, 1<d<=strip23(M),
    n_i=-d modulo M at every phase.

Here strip23 removes all factors two and three. This is a comparison problem
about whole cycles. One initial residue or unrelated residue lifts do not
satisfy it. No fixture meeting every displayed condition is supplied here.

[[theory/g0_cycles/L2180_all_phase_prefix_realization/_index|L2180]] proves
the exact ordinary integer coordinate form

    n_i+d=2M u_i, e_i=1+delta k_i,
    2^(e_i)u_(i+1)=3u_i+d(2^(delta k_i)-1)/M.

For u>=1 set A=3M u-d and s=v_2(A). The row is admissible exactly when
s is a multiple of delta. Its successor is

    u'=((A/2^s)+d)/(2M),  e=1+s.

The condition d<M, which follows from the displayed denominator restrictions,
makes n/d>1 automatic for positive u. Thus this is an exact search in shared
ordinary integer values, with a genuinely global return still needed.

## What is checked

The retained evidence covers delta=3,...,11, every admissible d, and every
seed u=1,...,20000. There are 960 parameter pairs and 25,601,342 newly
visited states. No cycle occurs, and no path reaches the 10000-step or
10^15-value guards. Every accepted edge is checked against its literal
numerator row. The search caches settled paths; a newly explored path length
is not a bound on a seed's total lifetime. No bound on a possible fixture's
minimum follows from these finite seeds.

The primitive cycle (211,323,491,743,1121)/13, word (1,1,1,1,4), satisfies
the all-phase residue at delta=3, minimum greater than one and gcd(13,42)=1.
It fails d<=7. The cycle (65,121,205,331)/47 with word (1,1,1,4)
is a second exact near control: it satisfies the same size, coprimality
and all-phase conditions at delta=3, but 47>7. Its rows and reduced
denominator are checked directly. The denominator bound is therefore a
real additional hypothesis, not an expendable convenience.

## Global condition and a failed local repair

For any reduced positive rational unit cycle let

    G=gcd_i(n_i+d), H=gcd_i(e_i-1).

L2180 gives G even, gcd(G,d)=1, H>0 and G|2(2^H-1). A fixture in the
stated domain would satisfy G>=2M>2d. The estimate G<=2d for every
positive rational unit cycle of minimum greater than one would therefore
exclude it. **That estimate is open here.** It is neither inferred from
the divisibility nor presented as an independently confirmed weaker keystone.

The complete 428 rotation classes with K<=8, 3^K<2^E<4^K and minimum
greater than one have maximum G/(2d)=3/5, at (19,31,49)/5 with word
(1,1,3). This is a first test of the proposed bound, not its proof.

An elementary odd-return contraction fails already at delta=3,d=5:

    u: 169 -> 32 -> 48 -> 72 -> 108 -> 162 -> 243,
    e: 4,1,1,1,1,1.

All displayed numerators 14u-5 are positive, exceed five, are coprime to
five and equal -5 modulo seven. The odd-to-odd return expands. Its next
exponent is two and exits the class, so this is not a countercycle.

More strongly, L2180 constructs every finite word with e_i=1 modulo delta
in ordinary numerators with the exact denominator d, positivity and every
phase residue. The construction solves one dyadic congruence and a coprime
CRT condition, then translates to make every value positive. A forbidden
finite allowed prefix cannot supply the needed exclusion. Closing the word
requires the extra equality (2^E-3^L)u_0=d C, still unproved.

This barrier does not preclude adaptive value bounds or global cycle
certificates. The exact remaining input is a closed-return argument using
more than any fixed collection of permitted prefixes. It supplies no general
unit-offset recurrence theorem for the
[[research/g0_cycles/shared_integer_values/moment_closure/_index|whole-target
moment construction]].
