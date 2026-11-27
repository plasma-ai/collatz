---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/limitations
desc: "Precise limits of packet converses, split-conductor payment and common-residue rigidity."
tags: []
sources: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/limitations

***

## A full-period certificate is not every short dictionary

In native coordinates with odd offset k, a closed target has Y=k*C_v/D_v. If its boundary is a positive combination of source integers with common coefficient denominator N and gcd(N,D_v)=1, then Y is integral. Its normalized coordinate y=Y/k has reduced denominator dividing k; it need not be an ordinary integer. Actual value cancellation can also pay a target when coefficient coprimality fails.

Conversely, a same-clock target boundary in the strict source hull and localized affine source lattice admits positive weights and an accepted full-period packet: full-period moments are identical, and carries are D*x_j/k. This does not prove realization in every prescribed shorter dictionary. At offset5, source122 has states(23,37,29), while target131 has states(31,49,19). Weights(1/3,1/2,1/6) give31. The whole three-letter packet is literal, but one-step source moments are only2 and4 and cannot give the target moment8. The target's maximum is larger; the example refutes the dictionary converse, not a maximum-descent claim.

## A split identity can lose a conductor factor

For a split w=b r, put X=C_b D_r-C_r D_b. Direct substitution gives

    2^sum(b) X=D_w(C_b-D_b*x), x=C_w/D_w.

Thus D_w|X follows from ordinary source integrality. For a target at the same block clocks, however,

    D_w|X' iff D_w|D_b*C_target
            iff D_w/gcd(D_w,D_b)|C_target.

It is equivalent to full target integrality only when gcd(D_w,D_b)=1. A positive-conductor counterexample is

    b=11113213, r=31311112,
    D_b=1631, D_w=24062143, C_w=380524129,
    X=-48124286=-2D_w, x=25793/1631.

Here X is nonzero and D_w|X, but x is not an integer. Nonzero X must also be established before taking X'/X as a slope. Neither this identity nor a single occurrence of one block type rules out a separately constructed integral target.

## Common residue rigidity has a nondegeneracy hypothesis

For an unpaid prime p, write H locally as (a*x+b)/p^v in primitive p-integral coefficients. If a is not a unit, no p-integral input is paid. If a is a unit, its paid residue r_H is unique modulo p^v. Literal common conjugacy forces

    D_i*r_H=C_i modulo p^v

for every source type i. If any D_i is a unit, the common root is unique independently of H. More generally let t=min(v,min_i v_p(D_i)). If the simultaneous equations are solvable, their solution set is a coset modulo p^(v-t), of size p^t. In particular all source C_i,D_i zero modulo p^v leave every residue possible.

On source types1115,1151 the source maps are identity modulo 5, yet the three common maps below have different paid residues and no unpaid denominator primes beyond5.

| H(x) | Target types | Paid residue modulo 5 |
|---|---|---:|
| (31x+1)/30 | 1124,1241 | 4 |
| (31x+19)/60 | 1133,2132 | 1 |
| (9x+13)/20 | 2213,1241 | 3 |

The exact checks reconstruct these counterexamples. On the older121,131 parse the block conductors-11 and5 are units modulo 19, so its paid root10 remains rigid. Coarsening to source blocks that act identically modulo a prime changes this hypothesis. [[theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_index|L9127 realizes full residue coverage in this exceptional regime]], with all other acceptance obligations included.

## What the failures leave open

A positive real packet, a paid coefficient denominator, a literal target carry, a closed target and a strict full-maximum bound are separate conditions. The retained bounded-nonreturn and native-hull examples apply at their stated scopes. None is an exhaustion of actual ordinary source-conditioned selectors. The finite common-map obstruction in L9129 leaves different parses, boundary maps and nonlocal source comparisons available. Their source payment and cyclic selection still need proof.
