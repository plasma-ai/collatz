---
name: theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals/_proof
desc: |
  Reduced positive return fractions give automatic square ideals, while their normalized norm elements are integral exactly at denominator one.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals/_proof

***

**Verification record.** Author-recorded, tier 0.

Write R=3c(3c+d). Its 3-adic valuation is one, so Delta>1 and F is
quadratic. Direct expansion gives Norm(gamma)=(6c+d)^2-4R=d^2.
For an odd prime p|d, R=9c^2 modulo p is a nonzero square. Hence p
cannot divide s or Delta; it is unramified and splits in F. At the two
primes above p the values of gamma are 0 and 12c modulo p. Precisely
one vanishes, since p is prime to 6c.

Unique factorization of integral ideals, together with Norm(gamma)=d^2,
therefore places the entire valuation 2v_p(d) on one prime above p.
No other prime occurs. Taking half of each exponent constructs an
integral ideal a with (gamma)=a^2 and Norm(a)=d. Its class squares to
one. This is an automatic relation for every fraction in the statement,
not an additional condition selecting ordinary cycles.

If gamma/d is an algebraic integer, its rational trace
2+12c/d is an integer. Coprimality gives d|12, and d prime to 6 gives
d=1. Conversely d=1 makes gamma an integral norm-one unit. This
criterion detects precisely the original denominator condition.

## Principality counterexample

Take c=101,d=47. Then Delta=4242,s=5, and

    gamma=653+10 sqrt(4242), beta=521-8 sqrt(4242),
    Norm(beta)=-47,
    gamma=beta^2 (320573+4922 sqrt(4242)).

The last factor is an integral norm-one unit, as direct multiplication
and its norm verify. The ideal a=(beta) is principal of norm 47, but
47>1 and gamma/47 is not integral. This is an actual literal unit-3
rational cycle, with word (1,2,2,2) and states

    (101,175,143,119)/47.

All states exceed one. Multiplication by 47 gives a cycle with offset
47, not an ordinary unit-offset cycle. This counterexample concerns
individual-row principality; it says nothing about an as-yet-unsupplied
simultaneous ideal invariant of every row.

## Reduction of the return fraction is essential

For w=(1,2,3,2), the raw numerator and conductor are C=133,D=175,
with common factor 7. The field of sqrt(3C(3C+D)) is Q(sqrt(4674)).
Here 7|D but 4674=5 modulo 7 is a nonsquare, so 7 is inert. Thus the
same splitting assertion before reducing C/D is false. Reducing gives
c=19,d=25, to which the theorem does apply.

A positive multiplier-three exponent word has odd numerator and
conductor, both prime to three; so does its reduced fraction. The
positive sign ensures the numerator and conductor represent a positive
row, and the coefficient three is used in the displayed norm element.
For an ordinary source d=1, its ideal is already trivial and this
argument forces no proper full unit index. All counterexamples above
are rational or changed-offset cycles. The evidence rechecks their
exact rows and 494 reduced-denominator prime occurrences in a finite
word domain; the theorem itself is the norm and splitting proof.
