---
name: theory/g2_divergence/pole_excursions/L4641_covering_burst_charge_counterexample/_proof
title: "One covering burst and complete clearing can still expand: proof"
desc: "Exact argument, ordinary guards, controls and limitations."
tags: []
sources: []
created: "2026-10-27T16:30:00Z"
updated: 2026-10-27T16:56:07Z
---

# One covering burst and complete clearing can still expand: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/evidence/_index|Shared evidence and its owned input files]] accompany this author proof. Paths beginning `evidence/` below are relative to that research package.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original conventions]] and [[theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_index|the complete Q pair]].

Start at (0,-208), run the closed Q head, U^72/U^72, and its seven-zero
closure. The complete Q part has length849, weight533, and returns to
(0,-208). Its multiplier is below one; the common-U interior replenishes.
Then take the literal output word1^5890^338. The odd part reaches
(200,-5), with C=4*3^200-206; the complete zero clearing reaches

    J=0, C=-914, c=707, beta=c+206=913.

The entire pair has length1776, common weight1122, and multiplier

    M=3^1122/2^1776>1.

The burst witnesses D_y>=1767-1698=69 at every clock of the preceding
849-step Q part. This is not a full-future H1 certificate: it says nothing
uniform about the later338 zeros. In particular it is not a counterexample
to a theorem assuming the output is H1 forever.

The exact input and output words are regenerated in evidence/util/burst.py and
stored in evidence/assets/fixtures.json. The final clearing input bit is1. At the
terminal boundary x=206y+913, so the *next* input bit must also be1. Reusing
the even terminal guard from the earlier -208 loops fails output replay.
This odd guard supplies terminal output integrality.

Use the whole original word through the R return with padding q=0,
followed by this pair and that terminal input1. The least extra initial U count is p=335;
p334 fails payment, while p335 has P_n(t)>=1 at every displayed prefix.
Taking the ordinary binary cylinder of the entire guarded input word and
the original n=6mod103 guard gives a fixed positive n and the same original
m=-17+9(T^36(n)+17)/206 throughout the history. Both trajectories of the retained finite pair reach1:

| Quantity | Value |
| --- | --- |
| Input/output clocks at charge entrance | 4857 / 4821 |
| Input/output clocks at charge end | 6633 / 6597 |
| Full input D at entrance/end | 0 / 3 |
| Maximum full input D over the charge | 24 |
| Full output D at entrance/end | 69 / 7 |
| Minimum full output D over the preceding Q part | 69 |
| Steps to input/output convergence | 38871 / 38301 |

The complete original dividend is checked, not only its residues. We have
0<m<n and K_m<(n+1)/10 through the displayed end; monotonicity pays every
earlier companion prefix. The source is convergent, so it does not have the
all-time P>=1 property of the hypothetical completion minimizer.

There are arbitrarily large controlled input completions as well. Let V be
the whole guarded input word, with length6634, weight4195, and carry C_V.
The small cofactor a=134 satisfies

    a = (3^4195*6+C_V)2^-6634 mod103,
    a = C_V 2^-6634 mod9.

Choose arbitrarily large M such that

    a*2^(6634+M)=C_V mod3^4195,   M=0mod51.

These classes are compatible: 2 generates the units modulo3^O with order
2*3^(O-1); the first exponent class is0mod6 by the mod9 equality, and its
modulus has gcd3 with51. Also ord_103(2)=51. Thus

    n=(134*2^(6634+M)-C_V)/3^4195

is a positive integer, has the full literal input word and original103
guard, and ends at134*2^M. The finite trajectory of134 has D=4, so M>=2
gives terminal full D0. Backward envelopes give entranceD0, endD3 and
maximumD24 on the charge. The extra input1 supplies terminal output
integrality and hence the entire output parity cylinder. No assertion of
output convergence for every M is needed or made.

The unchanged signed-cousin affine residual is (913+2M)/103>0, where M
here denotes the whole multiplier. For 5x+1 the integer residual numerator
is2mod5: the last input1 contributes2^1775, the last output1 contributes
2^1437, and the endpoint contributes913*2^1776. Thus the same words do not
give this affine identity for either cousin. These controls are identities,
not claims about those maps' global dynamics.


## Scope of the failed charge

This refutes a charge allowing every actual burst h satisfying 3h-2(57+11q)>=60. It does not refute the narrower selected length h=ceil((2(57+11q)+60)/3), which gives586 for q72. That selection cannot cover an actual589-one burst by declaring its next bit zero three steps early. The finite ordinary witness has a later shallow exit and is not a counterexample under an output-H1-forever or divergent minimum-source premise.
