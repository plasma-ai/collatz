---
name: theory/models_computation/L5826_two_center_capture_obstruction/_proof
desc: "Necessary endpoint shapes and terminal-count identities reduce the all-depth reset obstruction to complete finite orbit checks."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5826_two_center_capture_obstruction/_proof

***

For an integer t whose actual orbit has been completed to zero, define
$I(t)=B(t)-2A(t)$, with the forward counts taken to its first zero. The zero
loop has charge zero. A common-future certificate with forward counts (a,b)
and inverse counts (a',b') therefore satisfies

$$I(n)-I(m)=(b-2a)-(b'-2a').$$

This is the additive identity used by
[[theory/models_computation/L5821_center_reset_obstruction/_proof|the full-reset obstruction]].
Write $n+3=2^v3^\beta u$ with u odd and prime to 3.
A full -1 reset has endpoint and necessary charge relation

$$m=2^E u-1,\qquad I(n)-I(m)=v-E+2\beta.$$

For a maximal -3-cycle reset the residual ternary valuation is epsilon=0 or 1,
so the exact transfer of
[[theory/models_computation/L5825_cycle_shadow_capture/_proof|the cycle-head production]]
gives

$$m=2^E3^\epsilon u-3,\qquad
I(n)-I(m)=v-E+2(\beta-\epsilon).$$

These formulas hold at every actual forward prefix and every legal head
length. They follow by comparing powers of 2 and 3 in the transferred
discrepancy, keeping the total forward and inverse counts. In particular E
is nonnegative, because m plus its center is an integer and u is odd.

For n=393213, the completed orbit gives I(n)=-15 and
(v,beta,u)=(17,1,1). The possible smaller endpoints are exactly contained in

```text
-1 reset: m=2^E-1,       0<=E<=18;
-3 cycle: m=2^E-3,       2<=E<=18;
          m=3*2^E-3,     0<=E<=16.
```

The first two cases require I(m)-E=-34. Completing all their finite actual
orbits yields respectively the sets

```text
{0,-1,-5,-7,-15,-17,-22,-24,-32},
{-1,-3,-5,-7,-8,-16,-17,-22,-24}.
```

The last case requires I(m)-E=-32, whereas its set is

```text
{0,-1,-3,-5,-6,-11,-15,-20,-25}.
```

The retained entry point reconstructs every row by following its actual
integer trajectory to zero; a cycle or an exhausted guard cap is an error.
Thus the finite computation proves the claimed all-depth exclusion through
the displayed necessary identities. It uses no assumed convergence of an
unknown trajectory. The same complete candidate test at n=13, I(n)=-12,
excludes both reset types there.

For the actual smaller-endpoint repair, the ten-step packet gives
S^10(393213)=708585. Two forward steps op give 265719 and U gives
354292, strictly below the original. Its shadow head is -2, so this is an
ordinary integer acceptance before a prescribed periodic tail. The theorem
therefore rejects universal coverage by these reset types, not Collatz or
unrestricted original-preserving capture.
