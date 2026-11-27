---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_limits
desc: "Visible high carries, a failed initial-height truncation and a critical-rate comparison isolate the nonlinear row-coherence gap."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T14:21:53Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_limits

***

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/interfaces|Newton-coefficient test]]
gives a separate coherent finite-source obstruction: g=231303 on
101010 has Delta^5 K_0=-1. The
[[theory/models_computation/L11867_sharp_native_difference_threshold/_index|sharp source-sized threshold]]
retains derivative order instead of assuming unconditional positivity.
Its mixed-filter price does not prove a complete carry-boundary escape theorem.

The signed carry identity and rational 001 strip are established in
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_boundary|the carry boundary argument]]. The following limits
are author-recorded and retain the original integer in every finite witness.

## Visible high columns and periodic flux

Let A(k)=floor((k+4)/8), F(k)=k+A(k), k_(n,m)=A^m(K_n), and
C_(n,m)=k_(n+1,m)-k_(n,m)-k_(n,m+1). The exact Pascal identity is

    K_N=P_N+Flux_N,
    P_N=sum_m binom(N,m)k_(0,m),
    Flux_N=sum_(u<N,m<=N-1-u) binom(N-1-u,m)C_(u,m).

The initial row has finite support. P_N mod8 is periodic, not merely
eventually periodic: for fixed m>=1, binom(N,m) mod8 has a period
2^(3+floor(log2 m)), by the binomial addition identity. If Flux_N mod8
were eventually periodic, K_N mod8 would be. Native D_N=-K_N mod8,
represented in {-1,0,1}, would then be periodic. Its bounded binary
antiderivative e_N would be periodic too. Such a positive native tape is
excluded by the repeated-block divisibility. This conditional link is
proved; no periodic-flux estimate is supplied.

Kummer's criterion does not suppress all high columns. A cell (u,m)
is visible at N=u+m+1 with coefficient binom(m,m)=1. The retained
formal 001 carry strip has C_(0,m)=1 whenever m=3 mod5. For each such m,
take the least positive source of the first m+2 symbols of 001001... .
The entire determining prefix uses this one source. Its C_(0,m) is the
same as the rational strip: changing K_0 by 8^(m+1) cancels from C_(0,m).
The five-column rational table therefore proves the all-m family.
At N=m+1 this is a nonzero high-column contribution modulo eight.

The retained evidence checks m=3,8,...,63. The first source is g=9664,
word 00100. At m=63 the single positive source has 194 bits and realizes
all 65 determining symbols. These are finite paths, not an eternal
integer and not a varying-lift proof about one infinite source.

The complete finite evidence covers 2600 no-000
sources below 2^60 with lifetime at least 23. Their exact integer carry
traces contain 744275 nonzero Kummer-visible contributions across the
tested horizons. The maximal visible column reaches 19. On the one
longest source g=984228754703373248 it grows from 4 at N=5 to 19 at N=24.
Source-dependent asymptotic boundedness is not
refuted merely by these finite profiles; a uniform fixed-width finite
truncation is refuted by the all-m family.

There is also an exact asymptotic diagnostic. Each C_(n,m) is in
{-1,0,1}: write the difference as floor(a+b)-floor(a+c), where
b is a fractional part and c=4(1-8^(-m))/7 is in [0,4/7).
If all nonzero carries of an infinite positive growing trajectory lay
in columns <=M, Pascal propagation and

    sum_(u=0)^(N-1) binom(N-1-u,m)=binom(N,m+1)

would make K_N at most a polynomial of fixed degree. But a native
positive path has exponential growth r^N. Equivalently, uniformly
bounded Kummer-visible columns over all N are impossible for such a
hypothetical path. Proving that finite initial support forces that
boundedness would already require the missing native escape mechanism;
finite support by itself does not do so.

## Initial height does not truncate the signed residue

Discarding the combined contribution from columns beyond the initial
finite row fails, including after summing modulo eight.

    g=6481985825410616,
    maximal native word=01111001111100101110100,
    H=min{m:A^m(K_0)=0}=17,
    N=19.

At this horizon the sum of all Kummer-visible contributions with m>=H
is 1 mod8. Its sole nonzero contributing cell is

    (u,m,C,coefficient mod8)=(1,17,1,1).

This is the same original source before and after the boundary crossing.
It refutes the proposed zero-residue truncation, not every possible
source-dependent bound on the complete signed boundary flux.

## Coarse moving boundaries can grow at the native rate

[[theory/models_computation/L11865_critical_pascal_boundary_system/_index|L11865]] constructs a finite-row Pascal system with unit injections at
u_m=ceil(3m/log2(9/8)). Its bottom still has limsup growth 9/8.
The system fails k_(N,m)=A^m(K_N) already at (N,m)=(54,3), and
is not a native positive orbit. Thus a bound using only injection size,
finite support and boundary speed cannot supply a strict rate loss.

**Open:** use the exact rounded row, signed interior carries and native
bottom residue/sign condition together to force escape. No estimate of
that kind is supplied. A bound or cancellation rule based on those joint
conditions lies outside the stated comparison and finite counterexamples.
