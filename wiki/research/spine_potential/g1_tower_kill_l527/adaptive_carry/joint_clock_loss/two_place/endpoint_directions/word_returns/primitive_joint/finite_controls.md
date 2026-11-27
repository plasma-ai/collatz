---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/finite_controls
desc: Exact integer sources, bounded partition and joint-center domains, named witnesses and sign controls.
tags: []
sources: []
created: 2026-10-28T19:46:33Z
updated: 2026-10-28T19:46:33Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/finite_controls

***

These are finite controls on complete words from specified ordinary positive integers. They check exact formulae and failed local selection rules; they are not infinite H1 realizations, optimality statements outside their stated search families, or contradictions to an ineffective asymptotic constant. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/_index|portable evidence]] reconstructs every source, word, full gcd and rational height.

## Exact input histories

All deep histories use threshold h=4 and stop normalization at the first absorbing segment. A prescribed word is realized by its least positive residue modulo the corresponding power of two. The constructor verifies the actual parity prefix before using it.

- Regular ramp: concatenate 1^d 010 for d=8,...,41. Keep its complete selected stretches inside that word: 33 edges, N=924.
- Shallow burst: concatenate 1^d 010 for d=4,6,10,16,24,6,8,12,13. Keep its eight complete stretches, N=119.
- Phase-four controls: x0=16M-1, with 81M=2^G(2^(D-1)-1)+1 and (D,G)=(126,181),(238,353). Continue each unchanged integer orbit; the retained histories have 30 and 45 edges, N=1214 and 2269. The small clocks labelling the controls are 6 and 8; their first retained clocks are 306 and 590.
- Fixed source: x0=2^25-1, with twelve retained edges and N=232.
- Interleaving control L1460: theta=4, a0=81, b0=32, I=a0^2+b0^2, J=a0+b0, T=a0^2+a0*b0+b0^2. The least nonnegative CRT solution M satisfies M=(b0^3-T)/a0^3 modulo 2*b0^3, M=-b0/a0^2 modulo I, M=1 modulo T and 3, and M=(b0-1)/a0 modulo J. Each division is a modular inverse. Starting x0=16M-1 and taking the first twenty letters gives three edges (D,K,C)=(4,5,1).

No bank from one row is joined to a bank from another. The ramp source itself has about 923.5 bits, so it is not a fixed-source asymptotic example.

## Positive partitions and word transport

For windows of at most sixteen edges, the partition census takes every nonempty binary carry mask, always retaining the source in group zero. Longer windows use periodic masks of period at most eight plus all terminal-interval masks. The full original window is used for every history; the last sixteen edges are also tested when applicable, and phase-four controls include the first two edges and the suffix starting at edge one. The best current defect is a finite objective, not the mathematical supplier.

Compatible two-color continuation checks both branches of L3814's exact gcd law before choosing the larger value of defect minus .01 times primitive height. Its final defects are approximately -1296.885, -145.903, -294.504, -581.555 and -0.177 on the ramp, burst, phase-four 6, phase-four 8 and fixed-source histories. It also fails to retain the interleaving optimum. This disproves the greedy rule as a useful optimizer on these fixtures; it does not exclude global selection.

All 2181 consecutive blocks of the six histories are replayed against the actual letters, including each terminal phase and the bound B_pq<=3^(L-zeta_q-1). At endpoint min(number of edges,12), every nonempty binary carry mask is paired with its one-bit changes, contiguous changes of lengths 2,3,5 clipped at the endpoint, and its complement when nonempty. Duplicate unordered pairs are removed. The resulting 355531 pairs check L3815's nonzero signed difference, exact overlap divisibility and word-toll bound. The 14460 packing checks extend each of the first 128 source choices at each prefix of at most twelve edges for up to six endpoints. General three-group partitions are additionally tested on the first min(number of edges,5) edges.

## Explicit joint centers

For each proper outer continued-fraction convergent b/r with r odd and 3 not dividing b, form Delta=r*m-b*M. Candidate source centers comprise 0, Delta/b, every convergent of Delta/b, and r*lambda-M for convergents lambda of M/r and m/b. Retain only positive centered banks. This family includes freely chosen source centers; it is not restricted to images of earlier word prefixes. All denominator reductions, gcds and the two heights are recomputed exactly. Candidates are deduplicated only within a primitive direction.

The unshifted family contains 1249443 pairs. The table records its exact-integer minimum W, displayed using logarithms. The last column is N-log2(W)-.01*h before the unknown additive theorem constant; even a positive entry is not a contradiction.

| History and window | Pairs | log2(W)/N | Margin before constant |
| --- | ---: | ---: | ---: |
| ramp [0, 33] | 303378 | 2.393156 | -1309.121898 |
| burst [0, 8] | 4651 | 2.118420 | -135.069456 |
| phase4_K6 [0, 2] | 16731 | 2.004868 | -345.858104 |
| phase4_K6 [0, 30] | 128784 | 1.229878 | -293.031670 |
| phase4_K6 [1, 30] | 77125 | 0.993480 | -3.355878 |
| phase4_K8 [0, 2] | 53382 | 2.164548 | -704.861304 |
| phase4_K8 [0, 45] | 422201 | 1.247560 | -586.841289 |
| phase4_K8 [1, 45] | 232808 | 0.994265 | -22.322213 |
| fixed_2pow25_minus1 [0, 8] | 2897 | 0.977838 | 1.535346 |
| fixed_2pow25_minus1 [0, 9] | 3316 | 0.974057 | 2.656502 |
| fixed_2pow25_minus1 [0, 12] | 4042 | 0.968460 | 3.103701 |
| interleaving_L1460_theta4 [0, 3] | 128 | 5.302591 | -64.843568 |

Shifted axes are (0,floor(S/2)), (floor(N/2),0), their joint shift, and (last K,first D), clipped below N,S. The burst, both phase-four histories and fixed source give sixteen axes and 1660435 pairs in all. Their best ratios are respectively 2.075845, 1.225020, 1.209260 and .949068. No quotient or gcd dividend is borrowed from another axis.

Three named exact witnesses are inputs in evidence/assets/joint_witnesses.json:

- Seed seven has bank path 1 to 7 to 1, N=9,S=5. For b/r=28/59 and p/q=1, qj=-3/59, Q=-1, full gcd 2 and W=118. Its e=gcd(59,2)=1 refutes the inference that an inner convergent automatically forces e=r.
- The shallow burst has q0=1997582/56689829 and qj=-38418848746948/56689829, r=476974388756415 and b=507368522473840515731011. It does force e=r. But W has log2(W)/N=2.118420, with the endpoint alignment and source price paid.
- The unchanged source 2^25-1 at N=232, shifted by (116,74), has q0=1/15, Q=-259382404537 and W=1913899220379930587615409826431991769577298979055638099924342538240. Its endpoint height has about 177.360589 bits and primitive point height about 186.232776 bits. This is a finite saving, not a cofinal sequence.

## Small-target and smooth-sum controls

For q0=-1/3^zeta0 and qj=-C_last/2^K_last, the explicit three-coordinate form and point give:

| History | Primitive form height in bits | Point height in bits | log2(W)/N |
| --- | ---: | ---: | ---: |
| ramp | 982.912 | 2233.826 | 2.395727 |
| burst | 143.058 | 269.705 | 2.235845 |
| phase-four 6 | 346.000 | 1226.863 | 1.095049 |
| phase-four 8 | 596.000 | 2273.248 | 1.102631 |
| fixed source | 45.624 | 236.248 | 1.163174 |

The varying large ramp sources do not satisfy a small-target hypothesis just because each source is a finite integer. An infinite path argument must fix one source first.

Greedily decompose 2^N-1 into largest available positive 2^u*3^v terms and add 1. For N=32,64,128,256,512,1024 the term counts are 7,12,23,37,58,104. All terms have outside part one, but every row has repeated binary valuations and no odd source choice leaves the required strict increasing binary and decreasing ternary staircase. Thus L1457's unrestricted smooth sums do not test complete primitive word groupings.

The seed-seven orbit is 7,11,17,26,13,20,10,5,8,4,2,1, with resets 4*7=27+1 and 128=9*7+65. The negative-offset cycle is 5,7,10,5, and the multiplier-five cycle is 1,3,8,4,2,1. Their signed controls 81-9-8=64 and 32=25+7 remain admissible. The exact inequality 3^60<2^99<5^60 verifies the closing coefficient's sign change.

The critical-clock arithmetic/phase/actual-word separation, the balanced-window domains and the Fourier support calculations are stated with their failure points on the excursion page. Their executable tests are retained with this same evidence owner.
