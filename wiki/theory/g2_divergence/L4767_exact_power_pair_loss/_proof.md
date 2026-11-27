---
name: theory/g2_divergence/L4767_exact_power_pair_loss/_proof
title: "Proof and witnesses for exact-power pair loss"
desc: "Literal future cylinders, dyadic lifting and an exact three-term identity show the loss 3p at one fixed source."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:15:26Z
---

# Proof and witnesses for exact-power pair loss

***

**Verification standing.** Author-recorded elementary proof, tier 0.
Fix Z_a=7(3^k-1)/22, k=3a+2, a>=6, a=1 modulo 5. Suppose the actual
future is 3^n 2^p with terminal depth three, n,p>=1. At the cut y after
3^n the full numerator is

    Lambda=7*3^(k+3n)+9*3^(3n)+72*2^(4n),
    Lambda=22*2^(4n)*(y+4).                                 (5)

The terminal depth after 2^p gives v_2(y+4)=3p+2. The switch after
3^n gives v_2(7*3^k+9)=4n+3. Consequently

    v_2(Lambda)=4n+3p+3,
    v_2(term1+term2)=4n+3,
    v_2(term1+term3)=v_2(term2+term3)=0.                      (6)

Every term and every nonempty subsum is positive. Even the best pair
loses 3p bits. No vanishing-subsum exception accounts for it.

Such literal powers exist for every n,p. Let r modulo 2^(T+4) be the
initial residue for that word with terminal depth three. The target

    3^k = 1+22r/7 modulo 2^(T+5)

is 1 modulo eight. Powers of three are exactly the units 1 or 3 modulo
eight at these moduli, with exponent period 2^(T+3). Combine its unique
exponent class with k=5 modulo 15 by CRT. Then a=(k-2)/3 has the
required class, and positive lifts make a arbitrarily large. Each
certificate fixes that one a at all its cuts. This is not an infinite
future from one a. [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]] supplies the canonical past and first-boundary
scope for every admissible a in D.

Expanded exact examples are:

| n | p | a | k | full valuation | best pair | guard (s,d,kappa,delta,e) |
|---|---|---|---|---|---|---|
| 1 | 1 | 4966 | 14900 | 10 | 7 | (0,2,0,0,3) |
| 1 | 2 | 1126 | 3380 | 13 | 7 | (0,2,0,0,3) |
| 2 | 1 | 8646 | 25940 | 14 | 11 | (0,2,0,0,3) |
| 2 | 2 | 233926 | 701780 | 17 | 11 | (0,2,0,0,3) |

Modular certificates at (n,p)=(1,8),(1,16),(1,32) give losses 24,48,96.
They check every source-cylinder bit through T+4 and the original power
through T+5; the exact parameters are reconstructed by the retained evidence entry point.

The near-power family u=4(3^M-1) also has

    Lambda0=11*3^(M+3n)-9*3^(3n)+9*2^(4n),
    4Lambda0=11*2^(4n)*(y+4),

with valuations 4n+3p for the full sum and (4n,0,0) for its pairs.
For n=1, M=3*2^(3p+2)-1 gives Lambda0=99*(3^(M+1)-1), and LTE
proves the valuation. All subsums are nonzero. The examples M=95,767,
1179,2715,1499,131547 were expanded; long p examples were checked
modulo their whole cylinder. This is an additional counterfamily, not a
replacement of the literal-power one by weakened hypotheses.

## Chronological pair test Write N_w=11*2^T(z+4). The last depth-three
run, beginning at s, contributes the pair

    36*2^s*(16^n-27^n)*3^(subsequent odd count)

of valuation s+2, while the whole bank has valuation T+v_2(z+4). The
complete 720095-node census below 2^64 contains 135152 accepted cuts
with such a run. The largest observed loss is 66 at source
5450174385414185704, word 3^15 2, T=63: full valuation 68 versus
pair valuation 2. That whole fixed-source word was replayed. All 30
retained larger roots were also replayed.

At a=40806,1778076, accepted words remain 3232 and 2232232, times
14 and 23, with maximum chronological-pair losses 7 and 10. The two
nonpowers give losses 54 and 59 over every one of their 1362 and 46590
accepted blocks; they are not used to refute the marked-power premise.
The seven periodic fixtures retain their fixed n,C and literal guards.
Period23 at (58,68),(59,76), and both period233 fixtures exit immediately.
The three period223 fixtures have pair losses 8,5,4. Their distinct period
slopes (t,o) remain (7,5),(10,7),(11,8).

**Post-mortem.** The discarded bank's low digits cancel with the kept pair
and create the new run's precision. It is not a small perturbation.
Grouping it exactly restores its accumulated coefficient height. This
refutes that shortcut, not CUSP, power separation generally, or HG.
Bounding each run and then using only s<=T/3 is circular; s<=T/4 is false when depth-two runs occur.

For 3x-1 the cycle at z=4 makes the signed source form zero. For 5x+1 the coefficients are different; its literal control and negative ternary-consumer gain are checked in the shared evidence. Neither control is excluded by this pair-loss statement.
