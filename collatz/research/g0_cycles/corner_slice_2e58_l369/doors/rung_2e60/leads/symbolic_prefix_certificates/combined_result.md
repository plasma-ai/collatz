---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result
desc: |
  Fixed-word minima through h55, a separate h50 terminal-tail optimum,
  exact depth-three band exclusions, and the remaining finite-coverage gap.
  Composed author results with explicit input, grammar and standing limits.
tags: []
sources: []
created: 2026-09-13T13:10:00Z
updated: 2026-09-13T13:21:26Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result

The finite products establish exact representation bounds and additional
local exclusions in the fixed corner cell. They do not close the 2^60 door,
the full first-order window, the m = 92 target, or the Collatz conjecture.
The new carrying claims L720–L724 are author-recorded at tier 0. Their
premises retain their own standing; composing them supplies no new tier.

## Definitions and implication directions

Fix K = 205632218873398596256 odd-to-odd blocks and
A = 325919355854421968365 halvings. Write

    T' = (3^K-2^K)/(2^A-3^K),
    F = floor(T') = 11235001691093021257301.

The exact-word products cover the odd slice S_h = (F,F+2^h], with
h in {50,54,55}. Their candidate set X_h is the complement of the fixed
safe PINCH classes. A clipped support C(a,m;l,u) contains every integer
l<x<=u congruent to a modulo 2^m. Exact-word forcing requires m>=c_n+1,
where c_n is the sum of its n valuation letters. DIP is checked at its
smallest actual member; BUDGET at its largest. Depth n counts odd blocks.
Both retain their proper-prefix and remaining-tail guards. The affine
offset R_n and budget debt W_n obey different recurrences and are kept
separate in the proof and consumers.

The [[theory/g0_cycles/L369_corner_slice_2e58/_index|tier-1 L369 result supplies the finite constants, safe PINCH predicate and DIP/BUDGET soundness]].
Containment, exact support occupancy, pairwise disjointness and total
occupancy prove a finite partition. PINCH and the uniform certificate
inequalities then exclude cycle minima on its certified part. All three
slices already lie in L369's held 2^58 interval; their certificate products
improve representation knowledge without increasing that held height.

Crossing depth is different: it counts jumps in c_j-j, which can occur
many odd blocks apart. In the band calculation the symbol F denotes the
rational T' above. The [[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|L720 finite band theorem fixes that convention and proves the depth-three exclusion]].
It consumes L2's cycle equation and L369's nonnegative crossing expansion.
It does not consume L620's probability law or a Haar-to-finite transfer.
The band and slice counts concern different sets and are not added together.

The [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 cycle-approximation framework]] supplies background to the cell reduction.
Its additional Lean constructions cover the positive and negative product
bounds, the stated approximation implications and convergent obligations.
They preserve the actual odd-count, proper-prefix and reduced-fraction
hypotheses. L3 remains at its retained tier 1: no new statement registration,
whole-statement fidelity audit or Tier 2 upgrade accompanies these constructions.

## Attained finite representation bounds

The necessary fixed-word compatibility relation is

    x == y mod 2^max(b(x),b(y)),   b(x)=c_(n_*(x))(x)+1,

where n_*(x) is the first legal pointwise firing depth. A maximal-threshold
representative has a clique as its remaining closed neighborhood. Greedy
removal therefore gives a clique partition and a matching independent set.
Each representative requires a distinct object and at least its first-depth
number of letters. BUDGET persistence, uniform shallow DIP above F, and
interval trimming turn these lower bounds into a legal disjoint family.
The [[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|L721 proof establishes simultaneous fixed-word object and explicit-letter minima]].

| h | candidates | minimum fixed-word objects | minimum explicit letters | constructed singleton objects | isolated-vertex singleton floor |
| --- | ---: | ---: | ---: | ---: | ---: |
| 50 | 332 | 153 | 6953 | 112 | 107 |
| 54 | 581384 | 27960 | 1362548 | 22717 | 19294 |
| 55 | 3841302 | 122317 | 6045462 | 103896 original; 102337 clipped alternative | 86911 |

The fixed PINCH entries are excluded from these orbit-object counts. Each
complete family has residual zero. At h55 the lower basis contains
x = 11235028115271563870207, whose first legal firing has depth 177 and
cumulative valuation 260. Every complete fixed-word family therefore needs
maximum depth at least 177 and maximum modulus exponent at least 261; both
retained h55 families attain these maxima. The singleton figures are upper
constructions and a lower bound, with no singleton optimum claimed.

The [[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|L722 terminal-tail grammar instead fixes n-1 exact letters and a final threshold a_n>=e]].
Its forcing exponent is sum(p)+e, without the extra bit fixing the final
odd quotient. Its own compatibility and clipping proof attains the matching
lower bounds. The retained h50 product has 96 objects, 4420 exact-prefix
letters and 4516 total valuation parameters, including one final threshold
per object. It has 67 singleton supports. Only h50 has a retained tail
construction; the conditional soundness and attainment argument at h54/h55
is not an additional numerical product.

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/_index|public route assessment isolates the necessary 153/96 graph bounds, endpoint obstruction and finite-continuation distinction]].
Its retained evidence checks 341 bounded starts in 20 checks; the endpoint
mutation is rejected. The separate checked h50 tail family realizes its
96-object discriminator, improving on 152 in that precise grammar. This
uses only the five-file public assessment and the separately checked
retained h50 tail family with its own basis. No other construction is
used or validated here. Two or three finite sizes imply no asymptotic storage,
object-count or running-time law.

## The h55 input contract and a nonzero residual

The [[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete h55 input construction retains the exact PINCH complement and every D/B witness]].
Its immutable pair contains 3841302 records: 15 DIP, 3841287 BUDGET and no S.
Complete replay checks both finite censuses, the ordered stream and all
supplied witnesses, with 134989325 odd blocks and maximum D/B depth 177.
The metadata occupies 24826 bytes; the stored gzip stream 30573343 bytes,
decoding to 88227490 bytes. Construction code and historical provenance are
retained separately from fresh acceptance; successful discovery need not be
repeated to check the product.

Wire v2 binds each family to that exact pair by hashes, sizes and record
count. The [[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/h55_contract|checker contract defines complete input traversal and D/B-only maximum-depth accounting]].
An S record supplies neither a pointwise exclusion nor replayed odd blocks;
an all-S stream has maximum D/B depth 0. A separately proved symbolic D/B
support can still certify its members. Conversely, a valid pointwise D/B
input witness does not erase its owner's symbolic residual R. Neither kind
of accounting is substituted for the other.

The [retained capped family](clipped_partitions/evidence/assets/capped_2e55.json)
illustrates the distinction on the actual h55 input pair. Its 5 DIP objects cover 6
candidates and 37 BUDGET objects cover 872071; 22 residual supports cover
2969225. It has 64 orbit objects including R, 1432 stored letters, maximum
prefix depth 70 and maximum modulus exponent 92. The original 18346-byte
asset is retained unchanged. Both production consumers return
`ACCEPT PARTIAL residual=2969225`. Of those residual members, 9 have retained
DIP witnesses and 2969216 have retained BUDGET witnesses; they remain in R.
A positive construction residual asserts neither a cycle nor failure of
other certificates. No R or S record becomes a pointwise exclusion by filing.

The producer and separate checker both accept the complete h55 families;
the checker rejects the wrong retained h54 input pair. The complete 54-control
checker suite,
exact fixture reconstruction, original h50/h54 production regressions,
producer input controls and complete H checks have distinct coverage.
The checker construction did not meet strict construction isolation. These
are author/shared-premise results, with no retroactive independent label.

## Storage and lower-bound custody

The [bound clipped alternative](clipped_partitions/evidence/assets/clipped_2e55.json.gz)
changes only format and input_binding from its frozen unbound source. The
[binding record](clipped_partitions/evidence/assets/clipped_2e55.binding.json)
records compressed and decoded sizes and hashes. Reversing those two wire
changes reproduces the original source bytes and SHA256; every support,
word, clipping endpoint, occupancy, constant and mathematical conclusion
is unchanged. It is a different upper family from the original producer
asset, with the same optimal object and letter costs and 1559 fewer singletons.

| h55 representation | stored bytes | decoded bytes |
| --- | ---: | ---: |
| original producer JSON | 30070513 | 30070513 |
| bound clipped alternative, gzip | 3859223 | 30070791 |
| one shared incompatible basis, gzip | 943356 | 2440078 |
| mandatory retained input pair | 30598169 | 88252316 |

The [one shared basis](clipped_partitions/evidence/assets/clipped_2e55.basis.json.gz)
serves both complete upper families; its compressed SHA256 is
`db5d8bec425a5f2791ccd240bd76e16b4c1d2c8f1cd6c1a5f4af6b6ebc62078b`.
Default evidence checks both uppers against that basis and runs both full
production consumers on the alternative and capped family. The input pair
remains compulsory. These component sizes do not claim a smaller total
software/evidence collection or a minimum encoded size.

The lower-basis pass recomputes 6045462 first-depth blocks at 122317 points.
The separate isolation pass checks 154761 distinct points, 7323842 blocks
and 44144 candidate-pair tests. These are per-leg counts, not total execution
work: upper forcing, complete input traversal and other consumers are
additional. In particular the small capped asset still requires the whole
input traversal. Construction cost, certificate size, lower-bound witness
size and validation cost are separate quantities.

## Finite band exclusion and the phase limitation

L720 classifies the whole first-order r=20 band of 537027836109 candidates
with zero unclassified occupancy. Exact finite construction yields
230153615701 firings by crossing depth 1, 452598119648 by depth 2, and
501465628781 by depth 3. The new increment is 48867509133; 35562207328 remain
nonfiring for that depth-three test. They are not asserted to survive other
tests. Its uniform D_3+2E_3<=1190 and j_3<=339<K give the needed threshold
H_3 on the actual band. The default 47-check construction includes finite
exhaustion, an independent rectangular recount and occupied-leaf endpoint
checks; it does not enumerate every point of this large band.

The [[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|L723 moment bound is conditional on the stated independent geometric phase law]].
For positive independent h_i and delta_j with mass 2^-k at k, and the exact
alpha sum in that claim, it gives

    Pr[alpha_nu<=1] <= min(1,(79/50)(43213/50000)^(nu-1)).

It proves almost-sure eventual alpha growth under that law, without an exact
asymptotic exponent or a warrant for numerical dynamic-programming results.
The [[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_index|direct L724 counterexamples consume no L620 premise]].
The rational 2-adic phase -8531/8019 has alpha_nu<16/33 at every depth.
At fixed d=K-r the late-crossing cylinder has positive normalized Haar mass
2^(-(d-1)) and fails H at every depth. Its first positive integer 2^K-1
lies beyond the examined bands when K>75. Thus a Haar statement, a
thresholded certificate and occupied finite integer coverage are different
statements, with different hypotheses.

The [[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/_index|frozen repaired-statement report and eight-job replay preserve their exact examined subject]].
The report records refutation-failed on (A)–(D), refuted-as-stated on the
universal Scope gloss, and unverified numerical DP provenance. Filing its
unchanged report, keeper, 33-file package and seven rules does not grade it,
rewrite its findings or transfer its scope to these new claims. Independent
grading remains a separate, unsupplied record. The new conditional moment
bound and direct counterexamples are author mathematics at their own standing.

The remaining target needs complete finite coverage on its actual domain,
with occupied supports and valid proper-prefix or crossing-threshold guards.
The held small-slice partitions and partial band exclusion supply reusable
pieces of that problem. A phase-survival mass, the existence of a smaller
finite grammar, or a bound on stored objects does not supply the missing
coverage or the larger door's exact reported-gap inputs.
