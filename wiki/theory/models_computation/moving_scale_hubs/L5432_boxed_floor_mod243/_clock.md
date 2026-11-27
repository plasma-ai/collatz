---
name: theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock
title: "A boxed floor with logarithmic ordinary time"
desc: "An exact rational potential retains the 21/32 floor with ordinary time coefficient 9/4."
created: 2026-10-27T20:41:45Z
updated: 2026-10-27T20:41:45Z
---

# A boxed floor with logarithmic ordinary time

The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_proof|boxed construction]] supplies the disjoint integer tree and its rational count weights. This strengthening is author-recorded, unreviewed, at tier 0.

Put theta=21/32, t(1)=1/32 and t(e)=e-log_2 3 for e>=2. All logarithms are to base two. For every fertile odd b and X>=64b,
at least

    2^-47 (X/b)^theta

distinct fertile odd predecessors n<=X reach b with every path value at most X,
in ordinary shortcut time at most

    (9/4) log_2(X/b) +77.                              (SF2)

It does NOT say that every
leaf of the original recursive construction is fast, or that half of all
its leaves are fast. It retains at least half its certified numerical floor.

### An auxiliary law on the constructed finite tree

Use the actual c_m and rational w_e of L5432. If r_e is the child's residue
modulo 81, define

    d_(m,e)=w_e min_(j=0,1,2) c_(r_e+81j),
    D_m=sum_e d_(m,e),     p_(m,e)=d_(m,e)/D_m.

The certified row gives D_m>=c_m. At an actual integer parent v choose one
of its eighteen integral fertile children with these rational probabilities,
using m=v mod243. This DEFINES an auxiliary law on the finite, disjoint tree;
it assumes no random law for forward Collatz orbits. For its actual child u,

    p_(m,e) <= 2^(-theta*t(e)) c_(u mod243)/c_m.        (11)

The time certificate consists of a positive rational potential H_m, m mod243,
and rational U_e majorizing 2^((e-(9/4)t(e))/64). For EVERY fertile residue
v modulo729 it certifies

    sum_e p_(v mod243,e) U_e H_(((2^e v-1)/3) mod243)
        <= H_(v mod243).                              (12)

Covering all 486 residues modulo729 is essential: one cannot use just one
lift to predict the actual child's class modulo243. The potential has

    min H=1, max H=2216656115/2147483648.

The smallest row slack, at residue479, is exactly

    284166996512530709625220651339752668649829 /
    284747344353279911786644407874093026073204752384 >0.

No floating optimizer enters verification. For U_e=a/b, its required integer
comparisons are a^8192>=2^119 b^8192 at e=1 and
a^256*2^(5e)>=3^9 b^256 for e>=2. The independent-of-solver checker also
rechecks every underlying lower weight and row, all probabilities and (11).

Let C_j=sum t(e) be consumed budget and D_j=sum e actual time along this
auxiliary path. By (12),

    2^((D_j-(9/4)C_j)/64) H_(v_j mod243)

is a nonnegative supermartingale until the leaf. The tree has a finite
deterministic depth bound because each decrement is at least1/32, so no
infinite optional-stopping or tail assertion is used. At a leaf, C<=y.
The exact comparison (2 max H/min H)^64<=2^67 gives

    Pr[D>(9/4)y+67] <=1/2.

By telescoping (11), each leaf has probability at most
(c_max/c_root) 2^(-theta*(y-54)). Thus the fast leaves number at least

    (c_root/(2c_max)) 2^(theta*(y-54)).                 (13)

For arbitrary b, take the same nonperiodic fertile child u with e0<=6 as
L5432. It satisfies b/3<=u<64b/3. Set y=log(X/u), append the e0-step edge,
and use 3^9<2^16 to get

    time <= (9/4)log(X/b)+67+6+(9/4)log3
          < (9/4)log(X/b)+77.

Equation (13) and the boxed count constant give 2^-47(X/b)^theta. Disjointness,
ordinary integrality and the whole physical box are exactly those of L5432.

The checker also constructs a deliberate slow leaf: start the inverse construction at

    u=2*3^320-1, y=64,
    v_i=2^(i+1)*3^(320-i)-1, 0<=i<=320.

All320 successive e=1 edges are eligible. The budget reaches54 exactly,
so this is a leaf with actual time320>211=(9/4)*64+67. The script resolves
u to1 in2813 actual shortcut steps, proving that this particular root is
nonperiodic. Its auxiliary leaf probability is less than1/2, as required.
Consequently the all-leaves version is FALSE, while the subset statement
survives its pivotal test. The 509-bit starting integer is represented by
the exact formula; no exhaustive enormous tree was enumerated.


## Evidence

The rational asset is `assets/clocked_floor_9_4.json` in the [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]. Its driver checks every row and the slow leaf without an optimization solver. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --clocked-only
~~~

The [[research/models_computation/moving_scale_hubs/clocked_hubs|clocked population consumer]] states the remaining upper-bound gap.
