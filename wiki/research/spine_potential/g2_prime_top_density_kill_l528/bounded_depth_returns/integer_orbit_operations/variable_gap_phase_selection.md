---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_phase_selection
title: Original-source prices for changing negative-cycle phases
desc: Complete ternary payment and actual phase departures, with a coalescent exclusion of the original guard and exact limits on later original prices.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:29:12Z
---

# Original-source prices for changing negative-cycle phases

***

The target remains L528. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|variable-gap sketch]]
seeks a smaller positive source with a divergent H2 orbit. Conditional
graphs already supply actual arithmetic companions on their languages;
the missing implication is coverage of one hypothetical ordinary source.
All arguments on this page have author standing only.

## The fixed choices and their exact failures

[[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|L4853]]
connects P(x)=(17x-15)/32 and Z(x)=17x/32 to Q(x)=(17x-95)/32.
The original P(n) acquires an arbitrarily long odd burst on the input
1(111100)^r, but Q(T(n))=(51n-173)/64 follows (110110)^r instead.
The Q phase has literal returns to both P and Z, so it is a complete
conditional repair, not just a new endpoint formula.

The two originals nevertheless fail jointly at the negative rational
-35/3: after one input step it follows the negative -17 cycle, while
both outputs reach -1. The additional source (51n-493)/64 maps that
input phase to its own -17 cycle. Stripping an available ternary factor
from the first repair gives (17n-271)/64. These are distinct originally
paid choices, not states that may be interchanged within one fixed output.

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|L4854 supplies one explicit joint failure of all four]].
Ordinary convergent inputs have complete envelope 15, all four originals
are smaller positive integers, and all four output envelopes become
arbitrarily large. Every input prefix multiplier through the exhibited
bursts is at least one. The inputs can also be zero modulo three, so the
last candidate is already maximally normalized at that initial phase.
These controls decide against a uniform same-cut selector from this menu.
They say nothing against later exits or all possible phase choices.

## General source payment for a negative-cycle phase

The following algebra is exact and conditional on the stated actual
prefix and guards. Suppose a word u of length t and weight s sends the
negative rational

    z=-A/(17*3^e),       e>=1,  3 not dividing A,

to c=-C/17, where s>=e. Suppose c and a negative integer -b have
literal periodic words of equal length and equal weight. Let the actual
ordinary n follow u, and put x=T^t(n). The complete source identity is

    17x+C=3^(s-e)(17*3^e*n+A)/2^t.

Indeed it follows by subtracting the affine identity at z from the one at
n. The parenthesized numerator is a ternary unit. Hence exactly s-e
ternary factors are available, independently of any later binary word.

For integers 0<=j<=s-e and h>=0, the phase map

    H_j(x)=(17x+C)/(2^h*3^j)-b

intertwines those two periodic words. Their linear multipliers agree and
H_j maps one fixed point to the other, proving the affine word identity.
The binary guard 2^h divides 17x+C is an independent obligation. At the
maximal ternary payment j=s-e the original output is

    m=(17*3^e*n+A)/2^(t+h)-b.                  (1)

It is an ordinary positive descent precisely when it is integral and

    b < (17*3^e*n+A)/2^(t+h) < n+b.           (2)

Thus the relevant leading price is 17*3^e/2^(t+h), not the local slope
17/(2^h*3^j). The original prefix cannot be discarded. When e=0,
additional factors v3(17n+A) may be available; they depend on this source
and must be checked rather than inferred from the finite past.

This is a source-specific use of ordinary divisibility. A formal rational
shadow alone neither makes (1) positive nor supplies its binary guard.
Nor may one prescribe a later input word by choosing a new finite lift.

## A fully paid application and its actual conditional continuation

[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|L4855]]
applies (1) to the common shadow behind L4854. Here

    e=9, t=20, s=14, h=5, C=1037, b=17,
    A=17*295171, c=-61.

Exactly five ternary factors are available. The ordinary original is

    m=(334611n-565407437)/33554432.

The actual 25-bit guard makes n=31435423 modulo 33554432; the smallest
such n gives m=313463. Thus m is positive and less than n/100 throughout
this source class. Without the five ternary divisions the complete entry
coefficient would exceed one. This pays a prefix that the unnormalized
operation does not pay.

The phase has an exact eleven-step loop and an explicit 92-step return to
P. With that actual return followed by L4853's actual P path, one original
output carries divergence and H2. The finite check replays 64 positive
ordinary inputs through the whole entry, phase loops and return. Neither
the return's construction nor those inputs forces it on an arbitrary n.

For a least divergent H2 original, this acquisition class has a stronger
resolution. [[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858]]
gives h=(6561n+2817)/8192<n with T^7(h)=T^20(n) for every original
beginning A=11111011100011111100. The G guard is a subcylinder of A,
so all its later exits are excluded by this different originally paid
common future. No unrestricted transport assertion for m_G follows.

## Exact first-departure coordinates for the fixed G original

These identities describe the same actual original pair even outside
the stated return language. They do not form a finite graph for its whole
future. Let m=m_G(n), k=v2(m+17), and u0=(m+17)/(17*2^k). Then

    n=(2^(k+25)u0-295171)/19683,
    m=17(2^k u0-1),
    2^(k+25)u0=295171 modulo 19683.

Indeed m+17=17(19683n+295171)/2^25, and the original binary guard
makes its quotient integral. Thus u0 is a positive odd integer and a
ternary unit. Conversely a positive odd u0 and k>=0 satisfying this
congruence give a positive ordinary n on the guard. The only zero-m
possibility k=0,u0=1 fails the congruence. The original strict bound
m<n/100 follows from 33554432-1700*19683=93332>0 and
1700*19683>295171.

At input time 25 the aligned pair is

    T^25(n)=2187*2^k u0-17, m=17*2^k u0-17.

Both agree with the negative V-cycle center -17 modulo exactly 2^k.
Write k=11r+ell, 0<=ell<11, s=7r+s(V[:ell]), u=3^s u0, and put

    b=(17,25,37,55,82,41,61,91,136,68,34).

Subtracting the affine identity at that center during the same k literal
bits gives the actual departure pair

    T^(25+k)(n)=2187u-b_ell,
    T^k(m)=17u-b_ell, v2(u)=0, v3(u)=s.

Their difference 2170u has binary valuation one. They share the next
parity bit, opposite the center's bit, and their following bits differ.
This is an actual first-departure statement, not an installed return.
The unbounded loop count remains in s and in the original-source price.

For any actual subsequent input word w of length t and weight q, with
carry C(w), the original forward floor is exactly

    (3^(s+q+16)-2^(k+25+t))u0
      >=19683(3^q b_ell-C(w))-2^t*295171.

This follows by substituting the two displayed original formulas into
T_w(T^(25+k)(n))>=n. It provides no control of the unrestricted future
of the same output 17u-b_ell. The
[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_index|loop-inserted ordinary counterfamily]]
shows that arbitrarily long finite forward floors and full input envelope
15 still allow unbounded same-cut output envelopes. Component minimality
excludes its originals by the separate h above.

## Why retaining the input prefix is not a late repair

There is a simple independent limit on one proposed payout. If two distinct
ordinary positive n,m have the same first t parity bits, then
2^t divides n-m. Therefore 0<m<n requires 2^t<n. An operation that leaves
an arbitrarily late original input prefix unchanged cannot make a smaller
positive original output. Pulling a local phase back through that same
prefix merely disguises this binary obstruction. Output prefixes may be
different, as they are in the constructions above, but must belong to the
same already chosen original m or to a proved finite original-source set.

## The next global implication

A precise consumer is available. If n is a least divergent H2 source,
it would suffice to find actual certificates with t_j tending to infinity,
ordinary 0<m_j<n, and

    T^(r_j)(m_j)=P(T^(t_j)(n)),
    D_(m_j)(r_j)<=W

for one finite W. Only finitely many original m_j occur. One repeats
with unbounded displayed endpoint values, hence its ordinary orbit diverges:
otherwise a repeated bounded value would make it eventually periodic.
The same subsequence of complete depth bounds gives H2 by
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's bounded-envelope characterization]], contradicting
leastness. This consumer does not supply either the endpoints or the depth
bounds. In particular, equality to P at one cut does not determine the
output's later depth envelope.

For changing cycle phases outside the excluded original class, the exact
price (1) must still precede actual returns or cofinal complete-depth exits
for those same originals. Three independent gaps remain:

- **Paid actual entries:** a hypothetical H2 tape must supply suitable
  prefixes and binary guards satisfying (2). A constructed word family
  proves no occurrence theorem.
- **Actual continuation:** a controlled carry return is a permitted word
  cylinder, not a choice of the existing input's future. The unrestricted
  output may leave every finite coefficient bank.
- **Full-depth selection:** a paid point relation does not bound its whole
  future envelope. L4854 defeats the tested fixed menu; any adaptive or
  later-exit argument must establish its own uniform bound.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/_index|source-conditioned exit argument]]
records the analogous independent obligations and a more general completion
consumer. The formula here addresses its entry price in a specific
variable-phase family, not its unrestricted supplier. No strictly weaker
keystone or whole-L528 result is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_half_source|primitive half-source continuation]]
is an actual next test with acquisition already paid for every odd n.
Its surviving branch and terminal case still require divergence and full
H2 or a different smaller original. Applying the local A merger later
requires 6561T^t(n)+2817<8192n; L4858 proves its exact failure examples
and the nonintegrality of an unchanged-prefix pullback after an odd step.
Enlarging a fixed word catalogue does not supply these missing implications.
