---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_tapes
title: Integer points of the two-block tape language
desc: Real interval geometry, the two-place series identity and factor-complexity bounds, with the positive integer exclusion and proposed transfer arguments distinguished.
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# Integer points of the two-block tape language

Write F for blocks 110 and 1110, and F-circle for infinite F tapes
with infinitely many blocks 1110. An actual positive source with such
a tape diverges: each complete block has multiplier at least 9/8 and
positive additive term. Every 1110 start has depth 3 and is pd, since
no later depth exceeds 3. Thus L528 would exclude positive integer
F-circle sources. The reverse reduction and strict weakness relative
to L528 are unproved.

The [[theory/g2_divergence/L4718_block_real_attractor/_index|real interval and periodic-point lemma]]
gives the inverse attractor J=[-5,-19/11] and the sole integer
periodic F source -5, using only block 110. Sign reversal preserves
the positive 3x-1 cycle 5,7,10. Absence of further periodic points
does not exclude a negative divergent F source. Therefore excluding
positive F-circle sources is not identified with the stronger
exclusion of all nonzero signed integer sources.

## One series in two completions

Let d_j be the positions of odd steps, o_t their count before t,
p_t=3^o_t, and 2^t x_t=p_t n+B_t. Direct expansion gives

$$\frac{2^t x_t}{3^{o_t}}
=n+\sum_{j<o_t}\frac{2^{d_j}}{3^{j+1}}.$$

For every infinite tape with infinitely many ones, the series
converges 2-adically and its sum is minus the tape's 2-adic seed:
its partial sums give exactly the nested seed congruences. On F
the same series converges in the real numbers, since each complete
block has 2^(d+1)/3^d<=8/9. These are two different limiting operations.
For an actual positive source the real left-hand side tends to
n+S_infinity, whereas its 2-adic limit is zero. Real growth alone
is not the justification for the latter limit; integrality of every
actual x_t, or the nested congruences, is.

For an eventually periodic F tape the tail is a geometric series
whose ratio contracts in both completions, and both sums equal the
same rational number. The all-block 3 example gives sum 19/11 and
seed-19/11. No such equality is proved for an arbitrary aperiodic
tape. A bound linking the two values would be additional arithmetic
input, not a consequence of writing the same summands twice.

The whole real attractor being an interval rules out only restrictions
that place the entire attractor in a proper smaller real window. It
does not rule out windows depending on binary cylinders or useful
correlations between the real and 2-adic values. No general negative
transfer theorem is inferred from this interval calculation.

A real-window comparison gives a separate exact dictionary. Put
g_j=floor(lambda*(3/2)^j) and f_j=lambda*(3/2)^j-g_j. If
0<=f_j<1/2 for all j, writing e_j=g_j modulo2 gives
g_(j+1)=(3g_j+e_j)/2 and f_(j+1)=(3f_j-e_j)/2. Iterating the
latter relation backwards yields

$$f_j=\frac13\sum_{h\ge0}(2/3)^h e_{j+h}.$$

At an odd g_j, its window condition f_j<1/2 is equivalent to
f_(j+1)<1/4. This identifies a real-window restriction on an orbit
of a different rounded map. It is a comparison, not a reduction
between that window problem and positive integer F realization.

## Complexity and quantifier limits

The [[theory/g2_divergence/L4717_orbit_factor_complexity/_index|factor-complexity floor]]
excludes sufficiently low-complexity parity or block tapes from
divergent positive integer orbits. Its proof uses distinct integers
in a common binary residue class and a real height bound. It does
not supply a low-complexity upper bound for every F tape or actual
integer orbit, so the remaining distance to the positive integer
exclusion is unchanged by that declared-class result alone.

Uncountability of the formal F language does not prohibit an arithmetic
exclusion of the countable positive integers. Indeed the
[[theory/g2_divergence/L4711_integer_congruence_envelope/_index|integer-sensitive envelope theorem]]
already gives unbounded quality at the noninteger phases; they
satisfy that desired conclusion rather than refuting it. Neither
cardinality nor a density-zero observation supplies the actual
integer exclusion.

A family of finite congruence banks can have a pointwise exhaustion
proof: the sets {n:3^R does not divide n} exhaust all positive
ordinary integers although each omits a residue class. Conversely,
positive finite realizers in each successive hole need not be one
integer in every hole. The source-dependent
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance|carry-bank construction]]
must settle its own quantifiers; its current finite covers do not
settle them in either direction.
