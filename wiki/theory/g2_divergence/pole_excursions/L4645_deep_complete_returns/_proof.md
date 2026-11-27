---
name: theory/g2_divergence/pole_excursions/L4645_deep_complete_returns/_proof
title: "Expanding complete returns at arbitrarily large full depth: proof"
desc: "Exact argument, ordinary guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T18:57:00Z"
updated: 2026-10-27T19:05:18Z
---

# Expanding complete returns at arbitrarily large full depth: proof

***

## Closed word and terminal guard

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original words, stagger and price identity]]. By [[theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_index|L4640's exact complete return]], Q=Q117 has length L=1344, common input/output weight 848, and multiplier

    M = 3^848/2^1344 > 1.

It starts and ends at (J,c)=(0,-208), has positive J in its strict interior, and has input full envelope at most 18 with boundary value zero when completed with a zero terminal envelope. Its output odd runs have length at most four, hence every internal output witness is at most 12.

After k copies, append an exact output odd run of length h. At the pole one has x+208=206(y+1), so it suffices to force v2(x+208)=h+1. Follow the signed -208 input orbit for h+1 parity bits, flip the next bit, and append a terminal one. The signed orbit begins

    -208,-104,-52,-26,-13,-19,-28,-14,-7,-10,-5,-7,...

and eventually repeats parity `101`. Agreement for h+1 bits and disagreement at the next bit is exactly the required valuation. The appended one does not change it. This constructs a finite binary cylinder, not the future of a previously fixed arbitrary source.

The signed initial word has envelope zero at its start: its first odd run begins at offset four and has length two, and all subsequent runs of length at most two start late enough. The final flipped bit and appended one affect only a bounded terminal run. For h>=16 their witnesses cannot raise the initial envelope above zero. With a zero full envelope at the word's terminal cut, the entire shadow has full input envelope at most 18. Thus every preceding Q boundary has full input depth zero, and the whole Q chain has full input depth at most 18.

## Ordinary original completion and payment

Prepend the original B/U acquisition, the retained departure and one R0 return to reach (0,-208). Insert sufficiently many initial common U blocks. Their multiplier is 2187/2048>1. The fixed acquisition and R0 have finite prefix losses. Repeating Q117 adds no unbounded prefix debt because its complete multiplier exceeds one. The signed shadow has an eventually expanding `101` period, multiplier 9/8, with uniformly bounded loss over partial periods; the final two bits lose at most a factor four. Consequently sufficiently large initial padding pays every prefix of the chosen finite word. This assertion does not require the particular padding used by the examples below to work uniformly.

The input word ends in one. [[theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_index|L4613 supplies arbitrarily large ordinary convergent completions with the exact original residue n=6 modulo 103]] and a terminal full depth of zero. Its proof chooses a cofactor at most 927 and compatible powers of two modulo 3^O and 103. Every division is therefore an ordinary integer division, and the companion m is the original 36-step affine companion throughout. For a sufficiently large completion exponent, 0<m<n.

At each Q boundary the exact price identity is

    K_m(s) = gamma*(K_n(t)+207/P_n(t)),
    gamma = 3^25/(206*2^36) < 3/50.

All displayed prefixes satisfy P_n>=1. The even-step price increments are 1/P_n, so K_n(t)<=n+1+t. For the fixed finite word, choose n sufficiently large to make the boundary prices less than (n+1)/10. Monotonicity of K_m pays intervening cuts up to each such boundary. Only the input completion's convergence is used; output convergence is unnecessary.

## Full future and the failed correction

Choose h>=16 so that

    3h-2kL > max(W,12).                              (1)

At the last Q boundary s_k, D_m(s_k)>=3h. Any still later witness can only increase that full depth. Within every Q interval all local witnesses are at most 12, while the propagated final witness exceeds 12 everywhere by (1). The recurrence D_s=max(3d_s,D_(s+1)-2) therefore gives exactly

    D_m(s_i) = D_m(s_k)-2(k-i)L,
    D_m(s_(i+1))-D_m(s_i) = 2L = 2688.               (2)

The ordinary positive height bound makes each full D finite, even without output convergence. Thus (2) is an identity for the actual full future, not a truncated envelope. It also proves D_m>W at every cut of the chain.

At both ends of each return the other three arguments of F are J=0,c=-208,D_n=0. If F is nondecreasing in D_m there, (2) makes its increment nonnegative. The H_lambda increment is log2(M)>0 independently of lambda. Hence the stated corrected potential strictly increases, at arbitrarily high no-exit thresholds. This refutes that monotonicity rule, not all cumulative charges or all depth corrections.

## Exact finite witnesses and controls

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/evidence/_index|The evidence owns and reconstructs these three original positive pairs]], with padding p=512. The source changes between rows.

| Q copies | h | Lower full output depth throughout | Full output depths at successive boundaries |
| --- | --- | --- | --- |
| 1 | 1024 | 384 | 384, 3072 |
| 2 | 2048 | 768 | 768, 3456, 6144 |
| 3 | 4096 | 4224 | 4224, 6912, 9600, 12288 |

The checker certifies both full-depth arrays by finite height cutoffs, replays every actual parity bit and original prefix multiplier, and checks the original boundary prices. No convergence assumption is needed by this replay. The all-parameter construction rests on the preceding argument and L4613, not on this table.

The unchanged Q coefficient identity has a nonzero residual for each of 3x-1 and 5x+1, as checked from the full affine words. The positive height bound also uses the 3x+1 odd-step factor 27/32<1. These are the specific arithmetic inputs; finite transport alone would have cousins. No finite family supplies a divergent ordinary source or a universal actual-source occurrence theorem.
