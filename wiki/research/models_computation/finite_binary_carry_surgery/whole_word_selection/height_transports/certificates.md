---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/certificates
title: "Exact positive, factor and signed transport certificates"
desc: "Whole-word inputs, full divisors, all-phase maxima, and native phase quotients for two-phase mixtures, torsion carries, factor replacement and signed repairs."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Exact positive, factor and signed transport certificates

These are ordinary cycles of the shortcut map T_(m,s), with even branch
n/2 and odd branch (mn+s)/2. Their offset certificates are not transferred
to unit offset by division. Every phase is reconstructed and checked by
the adjacent evidence entry point.

## Unit-factor replacement carrying an unpaid divisor

The source word 10011011001100111 has (p,k)=(17,10),
D=72023=7*10289 and S=634459. At s=10289 its phases are

    90637,141100,70550,35275,58057,92230,46115,74317,116620,
    58310,29155,48877,78460,39230,19615,34567,56995.

Its height polynomial is H=(1+x^7)R, with
R=1+x^2+x^6+x^8+x^14. Modulo the entire D, theta=6753,
1+theta^7=36014 and gcd(36014,D)=1. Replace 1+x^7 by 1+x.
The literal decoder gives 10101011001110011, numerator S'=497623,
and phases

    71089,111778,55889,88978,44489,71878,35939,59053,93724,
    46862,23431,40291,65581,103516,51758,25879,43963.

Both source and output numerators have gcd 7 with D. The offset pays
10289, and the factor 7 is actually inherited from the source. Every
phase is native and the complete maximum drops from 141100 to 111778.
The formal-factor corollary in
[[theory/models_computation/L9586_positive_height_transport/_proof|L9586's full-modulus proof]]
explains the transfer. A width decrease alone is not used as a cap proof.

## Complete two-phase tests

The exact algorithm and finite range are
[[theory/models_computation/L9587_two_phase_divisor_selector/_index|L9587]].
The following table exhausts all relative phase directions and all
positive rational two-phase weights on each listed source. Counts refer
to directions or weights, not distinct target cycles.

| m,s,source phase | directions | adjacent-power exclusions | candidate weights | power failures | native divisor failures | native descents |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3,235,893 | 2 | 0 | 2 | 0 | 0 | 2 |
| 3,13,131 | 14 | 14 | 0 | 0 | 0 | 0 |
| 3,71,3985 | 16 | 16 | 0 | 0 | 0 | 0 |
| 3,149,667 | 25 | 24 | 1 | 1 | 0 | 0 |
| 3,991,6481 | 25 | 25 | 0 | 0 | 0 | 0 |
| 3,2617,10339 | 8 | 8 | 0 | 0 | 0 | 0 |
| 3,10289,19615 | 9 | 9 | 0 | 0 | 0 | 0 |
| 3,-1,5 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3,-1,17 | 6 | 3 | 3 | 3 | 0 | 0 |
| 5,1,13 | 2 | 0 | 6 | 0 | 4 | 2 |
| 5,1,17 | 2 | 0 | 2 | 0 | 2 | 0 |
| 3,1,1 | 0 | 0 | 0 | 0 | 0 | 0 |

At offset 235 the canonical source phase is 2303 and partner is 1457.
The weight t=2/3 has denominator dividing their difference -846. It
gives word 10101 and phases 1739,2726,1363,2162,1081, with maximum
2726<3572. This is distinct from the original terminal-insertion
certificate with maximum 2060.

At offset 13, the different source with canonical word 10001111 admits
t=6/7 between phases 1121 and 743, difference -378. It produces
10100111 with phases 797,1202,601,908,454,227,347,527, below source
maximum 1688. Equal-coefficient averaging alone would miss this weight.

For the larger native 5x+1 control, t=4/5 mixes 83 and 33, difference
-50, and reaches the actual smaller cycle through 17 with maximum 108.
The smaller control has two power closures, both failing the exact
ordinary phase divisor. This is a useful distinction between power
closure and native integrality.

## Genuine threefold carries

The parameterized construction is proved in
[[theory/models_computation/L9588_threefold_height_carries/_index|L9588]].
For base (5,3), modify position 1 with the third copy high. The gaps are
(1,3,1,1,3,1,3,1,1), giving word 110011100110011, D=13085,
S=99559 and minimal native offset 13085. Its complete maximum is
240364. The target primitive cycle is
96829,151786,75893,120382,60191, with maximum 151786.
This small example's offset pays all of D.

The stronger example uses base (46,29), full type (138,87), modified
positions (1,6,11,18,23), high-copy choices (1,2,3,2,3), and exponent
1 at every unmodified position. L9588's gap formula reconstructs the
entire source. Its exact integers are

    D=25191233797866452294221617288770376677557,
    S=13880151649108576383065730937673518751864993,
    gcd(D,S)=157,
    s=160453718457748103784851065533569278201,
    min(source)=30106598300793496803492053475460297504367,
    max(source)=199016709366209101122752185414299380403212,
    max(target)=132629728828383359292173125889833867126370.

Here gcd(s,157)=1 and min(source)>5s. The exact generator, rather than
a cached phase list, is the compact witness input. The evidence checks
every reconstructed phase and that the target primitive type is (46,29).

## Signed repair and full numerator valuations

For the offset-13 source through 131, canonical word
101000011110011111101101, the target through 319 has multiplier

    P=(57151+2706x-15645x^2-2127x^3+19419x^4)
      *(1+y+y^2)/713737.

The denominator is coprime to D=2428309. The first phase numerator is
397551509=713737*557. The target primitive phases are
319,485,734,367,557,842,421,638. Every numerator division is exact;
the source largest odd phase is 1853 and the least odd-phase cap slack
is 1853-557=1296. The complete maximum drops from 2786 to 842.

For the offset-10289 source above, take the polynomial numerator with
coefficients in increasing x degree

    (671,-144,68,363,199,474,517,472,271,-449)

and denominator q=4445. Here gcd(q,D)=7. Nonetheless the first phase
numerator is 281853005=4445*63409 and every phase numerator is divisible
by q. The decoded word is 10101011010101101. Its primitive cycle,
rotated to its minimum, is

    28811,48361,77686,38843,63409,100258,50129,80338,40169,
    65398,32699,54193,86434,43217,69970,34985,57622.

The source largest odd phase is 90637 and the least odd-phase cap slack
is 27228. The complete maximum drops from 141100 to 100258. Rejecting
all denominators sharing a factor with D would lose this valid repair.

For both signed certificates, writing P=F/q and FC=qC', the checked
conditions are q dividing every component of FU and
0<(FU)_j<qC'_j max(source odd phases). The full native decoder is also
checked. Signs do not receive the automatic positive-mixture cap theorem.

## What the examples leave open

The [[theory/models_computation/L9589_positive_height_transport_obstructions/_index|positive-cone exclusions]]
apply to these very sources, although the signed certificates succeed.
This identifies a concrete repair of that method's failure. It does not
force a target word or its signed slack inequalities from an arbitrary
unit source. Ordinary integrality of one source, not formal height
compression or rational contraction, is the remaining required input.
