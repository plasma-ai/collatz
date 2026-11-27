---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paired_suppliers
title: Paid predecessors and primitive forms on paired histories
desc: A normalized paired head has an explicit gain 9/8 predecessor, while fixed-source kernel tests leave the full entry-price and cofinal useful-form suppliers open.
tags: []
sources: []
created: 2026-10-28T14:43:26Z
updated: 2026-10-28T14:43:26Z
---

# Paid predecessors and primitive forms on paired histories

***

The [ordinary-source sketch](source_supply.md) retains **GE_bin** as an
open subtarget: exclude a positive ordinary integer whose complete
shortcut parity word lies in `{1101110,1110110}^N`. These notes give an
explicit local predecessor and finite tests on three complete positive
histories. They do not exclude GE_bin or supply the general H2 argument.
All results here are author-recorded.

## The exact recurrence and the remaining exclusion

After a complete block, the next head has x=36m+31. With epsilon=1 for
1101110 and epsilon=0 for 1110110, its recurrence is

$$128m'=243m+106+\epsilon. \tag{1}$$

The two allowed starting classes are m=87 and m=18 modulo 128,
respectively. The state m=0 does not make even one transition, so the
infinite exclusion is unchanged by using positive m. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/_index|rational-base dictionary]]
retains this fixed integer as a restricted ceiling-map source and derives
its real confinement interval. A real orbit in that interval alone
allows four deposits, 105 through 108, rather than the two in (1).
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|source applicability analysis]]
explains why the inspected fractional-part and rational-base results do
not imply stopping.

L528 implies GE_bin because every hypothetical positive paired history
diverges and has cofinally bounded-depth pd times. This implication does
not by itself establish strict weakness. The generalized Z-number form
also gives no hardness reduction to Mahler's problem. Neither a
strictly weaker keystone nor such a hardness theorem is asserted.

## A paid predecessor at every normalized head

For m>=0, put n=36m+31 and a=32m+27. Then

$$3a+1=2(48m+41),\qquad 3(48m+41)+1=4n. \tag{2}$$

Both odd factors are odd, so the odd-step exponents are exactly (1,2).
Thus a reaches n with multiplier 9/8. Appending k actual paired blocks
of that same n gives a witness reaching its state at time 7k, with
5k+2 odd steps and multiplier

$$Q=\frac98\left(\frac{243}{128}\right)^k. \tag{3}$$

This construction pays the full prefix from n. In particular a search
with at most 2k+8 inverse odd steps cannot even contain this witness
when k>2. A finite non-hit at that horizon is not an all-length
obstruction to a paid merger.

It does not discharge the sketch's minimum-source supplier. Restricting
the minimum to sources that *start* at paired heads loses closure under
(2): m=18 gives n=679 and a=603, with a=0 modulo 9 rather than 4.
The class of sources eventually entering a paired tail is closed under
inverse prefixes, but its minimum may have a prefix before its first
head. If that prefix has multiplier P_t, the local gain 9/8 is sufficient
only when 9/8>P_t. No such bound is held. Gains beyond the entire entry
price, or a bound on that price, remain necessary for this construction.

## The fixed-source kernel test

The exact
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/_index|paired supplier evidence]]
uses n=36m+31 for the following three retained finite realizers. The
[least-seed calculation](../phase_failures.md) supplies their provenance;
this test does not repeat that minimization.

| Blocks K | m |
| ---: | ---: |
| 12 | 2920730981538732438103 |
| 24 | 20127668544328291988181674056598127396565591 |
| 36 | 174224152747756474283323988432649966342519024263431618650347791831 |

Each unchanged positive source is followed through its paired prefix and
on to the 1,2 cycle. The first visits to 1 occur at shortcut times
530,1189,1544. Each source fails the next paired transition. These are
three complete convergent histories, not all words of length 36.

At block anchors 0,1,floor(K/2), choose r in {8,12,18,24,36} when
anchor+r<=K, and set d=floor(3r/5). Write c_j for each block deposit
in the x coordinate divided by 243. The saturated integer kernel
consists of degree-at-most-d polynomials Q with

$$[z^k]Q(z)\sum_{j\ge0}c_jz^j=0\quad(d<k<r). \tag{4}$$

The coefficients through d define P. With z0=128/243, the source-zero
quotient is

$$G(z)=-\frac{x_0+\sum c_jz^j}{128-243z},
\qquad g_j=-\frac{x_{j+1}}{243}. \tag{5}$$

Its coefficients satisfy

$$[z^d]QG=-\frac{243^d}{128^{d+1}}
\bigl(x_0Q(z0)+P(z0)\bigr). \tag{6}$$

This follows by summing the coefficient recurrence
128g_j=243g_(j-1)-c_j, with 128g_0=-x_0-c_0.
If the evaluation vanishes, (4) propagates the zero quotient
coefficients through r-1. A zero form is never counted as a nonzero
integer bound.

For a local primitive form a*x_t+b, use 2^t*x_t=A_t*n+B_t to pull
back to (a*A_t,a*B_t+2^t*b), and divide its complete gcd g. Its guaranteed
primitive precision is M_local+t-v2(g). The test checks this exact
divisibility and the nonzero integer height inequality

$$2^{v_2(An+B)}\le n(|A|+|B|). \tag{7}$$

No anchor restarts the price at its local source. Exact integer HNF and
LLL transformations check saturation and preserve the kernel lattice.
The weighted form of (5) is used for control histories whose seven-bit
blocks have different odd counts.

| K | Banks | Primitive forms | Source-zero forms | Best guaranteed surplus | log2(n) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 3 | 8 | 0 | 25.6464 | 76.4767 |
| 24 | 9 | 34 | 0 | 67.8019 | 149.0220 |
| 36 | 12 | 53 | 0 | 88.6927 | 221.8962 |

The surplus is guaranteed precision minus log2(|A|+|B|); decimals only
label exact integer calculations. All 95 forms are nonzero at the
specified source, and none reaches its contradiction threshold. Their
behavior across different sources is not cofinal growth on one source.
The best form in each case has coefficients of the same sign, which
proves that particular form nonzero on every positive integer. A uniform
bound for a sufficiently cheap such form remains open. Rank two alone
allows same-sign combinations without bounding their extra height.

## Inverse searches and controls

At anchors k in {0,1,2,4,floor(K/2),K}, the evidence searches inverse
odd histories with exponents 1 through 8, first to depth 12 and then to
2k+8. The full required price is (243/128)^k. The bound
Q_current*(3/2)^remaining prunes only branches unable to pay it.
No search reaches its declared 50,000-node cap. Paid witnesses are
replayed with exact valuations; negative results refer only to these
bounded domains. All 18 inherited witnesses (3) are separately replayed.

For 3x-1, the literal paired deposits are -251-36epsilon with slope
243/128. For 5x+1 they are 1087+100epsilon with slope 3125/128. Their
normalized rational-base maps differ, as the dictionary explains.
The same weighted quotient test uses the signed cycles through 5 and
17 and the first 1,200 quinary shortcut steps from 7. At r=8,12, the
signed source-zero counts are (2,5) and (1,3), respectively. The cycles
survive because zero forms yield no contradiction. No repetition in a
finite quinary prefix establishes infinite divergence. Its nonzero
forms obey (7), so these algebraic identities alone are not a
sign-free exclusion.

The unresolved supplier must use the unchanged ordinary source to
produce cofinally useful nonzero forms after full content and prefix
costs, or a merger exceeding its entire entry price. The local
predecessor and these finite kernels supply neither infinite input.
