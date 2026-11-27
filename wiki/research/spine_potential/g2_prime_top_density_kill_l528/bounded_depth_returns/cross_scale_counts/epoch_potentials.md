---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/epoch_potentials
title: "Affine epoch deposits and a logarithmic potential obstruction"
desc: |
  Exact replenishment families prevent a linear log-and-valuation potential
  with a bounded correction from improving the elementary P5 past coefficient.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Affine epoch deposits and a logarithmic potential obstruction

***

**Standing.** Author-recorded mathematics and finite evidence. No
independent review is claimed. The uniform counting estimates and L528 remain
open. The [overview](_index.md) states the complete sketch and its gaps.

The coordinates, complete marginal sets, and band labels are defined in
[the counting constructions](windows_counts.md). All counts deduplicate
ordinary integers; no word multiplicity or independent-residue law is used.

Put `n=z+4`, centering the depth-two affine fixed point z=-4. The inverse maps are

    n -> (8/9)n,                 depth two,
    n -> (16n+36)/27,            depth three.

Depth two is available iff `9|n`; depth three iff `n=18 mod27`. A continuing
backward epoch begins with

    n=3^(2m+2)h,  3 does not divide h,

In forward time, depth two means `8|n` and sends n to 9n/8;
depth three means n=12 modulo 16. In particular a pure depth-two segment
with l_f future blocks and l_b past blocks through one positive anchor obeys

    8^(l_f) 9^(l_b) divides n,  hence 8^(l_f) 9^(l_b)<=n.

This uses the coprimality of the ordinary integer's binary and ternary
divisibilities. It says nothing by itself about segments containing depth three.

At an inverse depth-three choice, n has ternary valuation two. Higher even
valuation 2m+2 first forces m depth-two steps. An odd valuation instead gives
forced depth-two steps followed by termination. After the forced m steps,
the depth-three choice is available precisely when 8^m*h=2 modulo three;
the competing depth-two choice then leads to a dead end.

Such an epoch consists of m forced depth-two steps and a depth-three step
when permitted. With
`w=2^(3m+2)h+1`, its endpoint is `n'=4w/3`. The additive deposit must be retained in the exact logarithmic descent:

    log2(n/n') = m log2(9/8)+log2(27/16)
                 -log2(1+1/(2^(3m+2)h)).                  (E)

Writing v=v3(w) gives v3(n')=v-1. Another depth-three epoch can be
reached only when v is odd and at least three. Its parameters are then

    m'=(v-3)/2,  h'=4w/3^v,  n'=3^(2m'+2)h',

with the next unit congruence still required. The present epoch has odd
cost 2m+3. These exact maps do not impose an independent 1/27 survival law.

For the ordinary step `z=68 -> g_3(z)=40`, n goes from 72 to 44. The actual
decrement is about 0.710493, not `log2(27/16)=0.754888`.

### Ternary replenishment is unbounded on valid integer steps

For any odd v>=3 choose a positive c, bounded by 127 and not divisible by
three, with

    c 3^v = 49 mod64,
    h=(c 3^v-1)/4,  z=9h-4.

The congruence gives `h=12 mod16`, and `h=2 mod3`. Thus z has depth three,
the inverse depth-three step is permitted, and

    v2(z+4)=2, v3(z+4)=2,
    g_3(z)+4=4c 3^(v-1),
    v2(g_3(z)+4)=2, v3(g_3(z)+4)=v-1.

Both endpoints are positive P5 anchors. Arbitrarily large ternary valuation
is created in one epoch while its real shrinkage tends to the fixed factor
16/27. This is a family of exact witnesses, not a random valuation model.

There is a complementary family with `n=9*2^r*h`, r arbitrarily large,
where bounded odd h is chosen with `v3(4*2^r*h+1)=1`. It has input valuations
`(v2,v3)=(r,2)` and output valuations `(2,0)` under the same valid step.

### Consequence for a natural pointwise drift proof

Suppose a proposed potential is

    Phi(z)=kappa log2(z+4)+a v3(z+4)+b v2(z+4)+H(z),

where H is uniformly bounded, and it is to pay every inverse odd cost:
`Phi(z)-Phi(g_d(z))>=d` on every valid positive P5 step.

The unbounded ternary-replenishment family forces `a<=0`; otherwise its
potential difference tends to minus infinity. The unbounded binary-release
family forces `b>=0`. Now apply the telescoped inequality to the m-step
pure depth-two chain starting at `n=8*9^m`, which remains in D and ends at
`n=8^(m+1)`. Its cost is 2m, so

    m[kappa log2(9/8)+2a-3b]+O(1) >= 2m.

Consequently

    kappa >= 2/log2(9/8) = 1/(log2(3)-3/2).

Thus this potential class cannot improve the trivial logarithmic coefficient.
This is a precise failed implementation of the proposed epoch drift argument,
not a refutation of MP, transfer operators on distributions, or adaptive
multi-epoch charging. A bounded extra residue term cannot fix this class,
because the proof already allows arbitrary bounded H.

Every finite prescribed epoch pattern is realizable by positive ordinary
integers. Concatenate the desired inverse depths, compute `(J,K,C)`, and
solve

    z=C*2^(-J) mod3^K,  z=8 mod16.

Every sufficiently large lift realizes the word. The depth-three exits force
the prescribed exact epoch valuations. This proves why a pointwise assertion
of a fixed 1/27 survival loss is unavailable: after conditioning on the full
integer, survival is deterministic. It does not refute a carefully specified
average over integer intervals. Four irregular epoch patterns are generated
and replayed in [the structural checker](evidence/_index.md).

**Failure point: open.** To prove MP below 3.974 one still needs a cumulative
bound on replenishment along one chain, paying the real size of its free
parts. The local potential fails exactly as above. A sample with no chains
having `past(z)/log2 z>=6` says nothing about that universal obligation.
A finite geometric-looking epoch sample would likewise not disprove
every eventual periodic-shadow assertion.
