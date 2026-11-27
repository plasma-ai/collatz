---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/prefix_centers
desc: Exact moving prefix forms have zero evaluations, linear target height, or insufficient positive proximity surplus.
tags: []
sources: []
created: 2026-10-28T08:12:46Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/prefix_centers

These are author-recorded arguments and finite controls, with no independent
review or tier promotion. The [entry point](evidence/_index.md) recomputes every
stated finite domain using exact integer and rational arithmetic. It does not
prove an infinite path exclusion or an unspecified theorem constant.

Use the path, drift identities and W14 proved in [the drift account](drift.md).

## The point, forms and exact heights

On an L3797 path define the fixed-dimensional integral point

```text
P_j=(Y_j,Z_j)=(2^{N_j}m_j,3^{S_j}),
gcd(Y_j,Z_j)=1,
h(P_j)=log Y_j=N_j+log m_j,
N_j<=h(P_j)<=aN_j+B.
```

For rational prefix center U_e use the infinity forms

```text
L_e(Y,Z)=Y-U_e Z,    Z,
```

and at 2 and 3 use coordinate forms Y,Z. If U_e=p_e/q_e is
reduced, the primitive coefficient vector is (q_e,-p_e).
Since m_e is prime to three and U_e>=1,

```text
h(L_e)=log max(p_e,q_e)=N_e+log m_e.              (11)
```

For e=0 this is log M. Projective rescaling removes none of this
height. After normalizing the infinity form by max(1,U_e), the
product of its six point evaluations divided by form norms is

```text
Pi_{j,e}=(3^{S_j}/2^{N_j})*|U_j-U_e|/max(1,U_e). (12)
```

Point normalization further divides by Y_j^2. A fixed positive
proximity surplus in this displayed system therefore needs

```text
Pi_{j,e}<=Y_j^{-epsilon}
```

for some fixed epsilon>0. The cases are:

For e=j: L_e(P_j)=0 exactly; nonzero evaluation fails.

For e>j: (11) gives

```text
   h(L_e)/h(P_j)>=N_j/(aN_j+B),
```

so h(L_e)=o(h(P_j)) fails. This covers every finite future-tail
truncation e=j+r. Small real size of U_e-M is not small
projective rational height.

For e<j and h(L_e)=o(h(P_j)): then N_e=o(N_j). The established
fixed-window consequence N_{e+1}<=14N_e, with bounded e handled
by a fixed constant, gives S_{e+1}=o(N_j) using (1).
Positivity gives

```text
   U_j-U_e>=t_e>=2^{N_e}/3^{S_{e+1}}.
```

Also aS_j-N_j>=-log M-E_j and
log max(1,U_e)<=log M+E_j. Hence (12) implies

```text
   log Pi_{j,e}>=-2log M-2E_j+N_e-aS_{e+1}
                >=-o(N_j).
```

Since h(P_j)>=N_j, no fixed epsilon>0 yields the required
surplus along such a sequence. Small past targets lack useful
fixed surplus. Past targets of larger height already fail
the small-target condition.

This proves the trichotomy for arbitrary adaptive prefix indices,
including nonconsecutive indices. It is a theorem about this actual
point and these actual centers. Coherent nondegeneracy for a
different construction is not inferred.

For a hypothetical fixed real Lambda, (12) becomes phi_j up to
a fixed norm factor. That removes the moving rational height but
leaves TWO missing inputs: algebraicity of Lambda and a cofinal
power bound phi_j<=Y_j^{-epsilon}. Neither is established.
No Ru--Vojta conclusion is used; field and coherence hypotheses
have not been declared automatic.

Scope of the obstruction: moving a center forward buys real accuracy at linear
rational height; moving it backward makes the height cheap and
loses proximity. This decides the proposed finite-prefix repair.
It does not cover several signed aggregates, another point, or an
explicitly paid linear-height inequality. Their outside-part upper
bound remains open.
