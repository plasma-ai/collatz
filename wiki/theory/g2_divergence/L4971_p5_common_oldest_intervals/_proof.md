---
name: theory/g2_divergence/L4971_p5_common_oldest_intervals/_proof
title: "Common oldest intervals and an interior P5 consumer - proof"
desc: |
  Fixed depth counts share an exact oldest interval; interior hits retain eventual occupancy from one positive P5 source.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-10-27T22:10:00Z
---

# Common oldest intervals and an interior P5 consumer - proof

***

This proves [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 at its stated scope]].

Use ordinary anchors z=x+1 and inverse branches

```text
g_2(z)=(8z-4)/9,          g_3(z)=(16z-8)/27.
```

For a complete inverse word w with n_2 twos and n_3 threes put

```text
J=3n_2+4n_3,    K=2n_2+3n_3,
g_w(p)=(2^J p-C_w)/3^K = A p-B_w,
A=2^J/3^K,     B_w=C_w/3^K.
```

The word is written in backward order: the first letter is applied to p first. All full P_b words still stop on their first crossing of K_b.

## Word-order extrema

Let a_2=8/9, a_3=16/27, h_2=4 and h_3=8/11. Then
g_d(z)=a_d z-h_d(1-a_d). At fixed counts,

```text
B_min = h_3(1-a_3^n_3)+a_3^n_3 h_2(1-a_2^n_2),
B_max = h_2(1-a_2^n_2)+a_2^n_2 h_3(1-a_3^n_3),
```

attained by w=2^n_2 3^n_3 and w=3^n_3 2^n_2, respectively. In particular

```text
0 <= B_max-B_min
   = (36/11)(1-(8/9)^n_2)(1-(16/27)^n_3) < 36/11.
```

Proof: swapping adjacent 3,2 into 2,3 decreases the positive inverse deposit by
(h_2-h_3)(1-a_2)(1-a_3), multiplied by the positive contraction of the suffix. Sorting proves the two extrema; composing the constant-letter blocks gives the formulas. If either count is zero the width is zero.

Write C_min=3^K B_min and C_max=3^K B_max. These are integers given by the same exact carry recursion as C_w. No carry has been discarded.

## A common interval, with a small absolute boundary

For an original current interval [X,2X), define the integer core

```text
I^*_(b,J,K)
  = [ceil((2^J X-C_min)/3^K),
     ceil((2^J 2X-C_max)/3^K)-1].
```

Every ordinary oldest endpoint y in this core, following any legal word of those counts and returning to the required current residue, gives p in the original band. Conversely every legal band history has y in the larger real interval

```text
[A X-B_max, A 2X-B_min).
```

The endpoints omitted from the common core lie in

```text
[A X-B_max, A X-B_min)
    union [A 2X-B_max, A 2X-B_min).
```

Each interval contains at most four integers. At fixed (n_2,n_3), one oldest positive integer determines its actual forward word of n_2+n_3 blocks uniquely. Thus **at most eight ordinary past integers per count type** are omitted, even after summing every ordering and every current state. This is a global count per full type, not eight per word or per prefix. Canonical terminal ownership removes only duplicates.

The boundary cannot simply be deleted while claiming equality of all past sets. For the legal backward word 232,

```text
604 -> 680 -> 1148 -> 1292,
```

the current interval [1292,1300) has common oldest core [605,607]. The actual oldest endpoint 604 is outside it. This is an exact counterexample to unconditional deletion of the boundary.

## Interior hits have no boundary loss

Let X=2^b and b>=12. Define

```text
F_b^* = F_b intersect [17X/16,31X/16],
```

and let P_b^* contain exactly the canonically owned complete P_b histories whose oldest endpoint belongs to I^*_(b,J,K), with their actual full type (J,K). Then P_b^* is a set of ordinary integers, P_b^* subset P_b, and

```text
F_b^* intersect P_b^* = F_b^* intersect P_b.       (IC)
```

Indeed K_b<=K<=K_b+2 and 3^K<=54X. Also K_b>=9 for b>=12 and J>=4K/3, so J>=12. For an interior p,

```text
2^J(p-X) >= 2^J X/16 >=256X,
2^J(2X-p) >=256X.
```

On the other hand

```text
0<=C_w-C_min<=C_max-C_min<4*3^K<=216X,
```

and the same bound holds for C_max-C_w. Therefore

```text
2^J(p-X)>=C_w-C_min,
2^J(2X-p)>C_max-C_w,
```

which are exactly the lower and upper core inequalities for
y=(2^J p-C_w)/3^K. This proves (IC), including its strict upper endpoint.

## One infinite positive P5 source reaches the interior in every large band

Take the first anchor z>=X. Its predecessor is an ordinary integer at most
X-1. Therefore z<=(27/16)(X-1)+1/2<(27/16)X, so

```text
X <= z < (27/16)X.
```

If z>=17X/16 it is already in the interior. Otherwise take its next anchor:

```text
z_next >= (9/8)X+1/2 >17X/16,
z_next < (27/16)(17/16)X+1/2 <31X/16
```

for X>=8. Both anchors are genuine members of the same positive P5 orbit.
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 supplies the eventual complete actual past window]];
the future is infinite. Applying (IC), an infinite P5 source therefore gives

```text
N_b^* = |F_b^* intersect P_b^*| >=1
```

for every sufficiently large b.

This is the new consumer. It requires ordinary positivity, ternary growth and no-skipping. It does not assert N_b^*=N_b, nor that a theorem about the new finite count proves the old all-integer band-count statement.

## Exact complete-tail formula after straightening

For a prefix pi=(J_pi,K_pi,C_pi) and a complete tail
tau=(j,k,C_tau), the full history has

```text
J=J_pi+j,       K=K_pi+k,
C=2^j C_pi+3^K_pi C_tau.
```

For original current residue r in {4,8,12}, the oldest integer is counted by

```text
y in I^*_(b,J,K),       y>=4,
y = (2^J r-C) 3^(-K) mod 2^(J+4).               (YS)
```

Retain the first-crossing total odd target, the prescribed prefix and next depth, and the terminal-twin exclusion: if the final backward letter is two, exclude y divisible by three. At most one y can satisfy a given word/current-row cylinder, because the interval length is at most 2^J X/3^K while the modulus is 2^(J+4), a ratio greater than 32.

The congruence modulo 2^J implies the complete reversed forward word: reducing first modulo 2^(d_last+1) forces the first actual depth, applying that block and dividing gives the induction for the remaining letters. The four extra bits give the original current residue. Positivity propagates forward. Thus (YS) counts literal integers, and canonical ownership deduplicates them.

The common interval depends on b and the full type J,K, not on the order of either prefix or tail. The phase still depends on the entire C. This is an exact replacement input, not an interval reset: the original band is certified by the common-interval calculation and the zeros that the consumer needs are preserved by the interior-hit identity.

## Conditional selected-count consumer and controls

Both starred sets are subsets of their original complete sets. Their initial
mass is therefore bounded by the original full-word estimate. The proof of
L4967 uses only this mass bound, distinct bands, preservation of zero edges,
and eventual occupancy. Apply that proof with the starred occupancy established
above: its pair and triple inequalities hold with exactly the same cuts and
decay constants. This establishes the conditional consumer, not its arithmetic
antecedent or a bound on the original all-integer N_b.

For 3x-1 reverse the sign of the deposits and interchange the two extremal
shifts when forming the core. The positive fixed anchor z=4 and its all-two
history remain in the core of [4,5). The unbounded-growth occupancy argument
does not apply to this bounded cycle. For 5x+1 the algebra has
a_2=8/25, a_3=16/125, h_2=4/17 and h_3=8/109. Keep the ordinary anchor
lattice z=1 modulo3. The legal blocks 28->88 and280->2188 survive, but skip
dyadic bands; ternary interior occupancy is not a quinary premise.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
