---
name: theory/g0_cycles/L2697_integer_u_contracting_returns/_refutation
desc: "Two first-return counterexamples reconstructed inside positive primitive full-U rational sources."
tags: []
sources: []
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:40:49Z
---

# theory/g0_cycles/L2697_integer_u_contracting_returns/_refutation

***

## Compatible returns and full source reconstruction

Use the paired prefix, middle and suffix from
[[theory/g0_cycles/L2693_two_loop_ordinary_closure/_index|L2693’s exact signed path]].
The prefix ends at (-3,-35), the middle at (3,-5), and the suffix at
(-3,-1). The initial state is (3,1). Insert either of the following paired
first returns between the middle and suffix:

```text
B:
 e=(1,3,2,1,2,1,3,1,2,1,1,2,1,1)
 v=(1,1,1,1,1,1,1,1,2,2,1,1,3,5)
V:
 e=(1,3,2,1,2,1,2,1,2,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,2,1,1,1,4,8,2,1)
 v=(1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,1,2,1,1,4,2,1,1,1,1,1,1,1,5,2,2,7)
```

For each edge compute

```text
h_next=h+v-e,
alpha=e-max(-h_next,0)+max(-h,0),
2^alpha U_next=3U+2^max(-h,0)-2^max(h,0).
```

Every alpha is positive; U is a negative integer throughout each loop,
its parity is odd exactly when h is nonzero, and |h|<=3. Each returns
for the first time to (3,-5). These are actual compatible U paths,
not arbitrary independent exponent words. The evidence checks every edge
and the absence of an earlier return.

For B, L=14, s=22 and rho(v)=5106041. Its slope is
3^14/2^22>1, contradicting contraction, and 5s=110<126=9L.
For V, L=32, s=51 and rho(v)=1969163099405953. It contracts with
fixed point 1969163099405953/398779624833407<5, but 5s=255<288=9L.
Thus the mean condition is not a consequence even of contraction.

Concatenate the complete first physical half and then the complete second
physical half. The positive rational unit fixed point of this word has
these exact data:

| Return | (t,a) | Reduced denominator f | Minimum physical phase |
| --- | --- | ---: | --- |
| B | (37,62) | 4161402112536390541 | 1025239914927860963/f |
| V | (55,91) | 2301430867561640370727077941 | 361153370714228112455753659/f |

In both cases D>0, a<2t, all phases are positive, H is nonconstant
with maximum three, and there are 2t distinct physical phases. The words
are therefore primitive. The unique antiperiodic difference solution is
the displayed integral U path. Direct reconstruction gives f|D,
gcd(f,M)=1 and den(S_i)=f at every phase: full U holds and ordinary
unit S fails. These finite facts are checked from the words, with no
stored fixed-point data needed.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence entry point]] retains both paired
words in `assets/return_envelopes.json`; `util/short_return_checks.py`
reconstructs the closed source and checks every clause of this refutation.

## Consequence and repair

Neither example is an ordinary unit source, and neither is a counterexample
to the globally least ordinary-source implication. The result only blocks
the claim that full U and height three force the contracting tail envelope.
[[theory/g0_cycles/L2695_two_pole_reset_exclusion/_index|L2695 retains the expanding B center and its ordered resets]],
and [[theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion/_index|L2696 recomputes the next omitted center]]. Their source
coverage remains open. The primitive 3x-1 and 5x+1 control cycles still
lack the even-even antecedent; absence of that antecedent is not a theorem
separating signs or multipliers.
