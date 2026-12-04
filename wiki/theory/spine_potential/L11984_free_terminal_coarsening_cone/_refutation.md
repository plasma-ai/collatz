---
name: theory/spine_potential/L11984_free_terminal_coarsening_cone/_refutation
desc: "Author argument for L11984 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11984_free_terminal_coarsening_cone/_refutation

***

[[theory/spine_potential/L11984_free_terminal_coarsening_cone/_index|L11984]] states the precise claim.


Let p_x=H_h(x), w_x=f_h(x), z_x=T^h(x) for the union of the actual
comparison pools. For a nonnegative shared terminal vector u, define

```text
Phi_h(u)=sum_M q_M 3^M [sum_(A_M)(p_x+w_x u_(z_x))]
                             /[sum_(O_M)(p_x+w_x u_(z_x))].
```

At N=615 there are eight active runs and 7651 distinct pool originals.
All of these actual positive integers are in the cycle {1,2} by h=256.
This finite assertion is checked by exact integer iteration. Write
A_M^z=3^M sum_(x in A_M,z_x=z)w_x and
D_M^z=sum_(x in O_M,z_x=z)w_x. All D_M^2 are positive. Taking
u_1=0 and u_2 to infinity gives

```text
lim Phi_256(0,u_2)=sum_M q_M A_M^2/D_M^2
                  in (1.524592027,1.524592028)>27/20.
```

Integer fourth-root bounds certify this strict interval. By continuity
some finite nonnegative vector already violates the proposed bound.
For h<256, pull that vector back to each actual state z at h by
u_z=H_(256-h)(z)+f_(256-h)(z)v_(T^(256-h)(z)). All coordinates are
nonnegative and shared at identical integer states. The finite prefix
identity gives exactly the same bad value of Phi. For h>256, the cycle
only swaps the two phase supports and multiplies the weights within
each phase by one common positive factor. Choosing the corresponding
phase and taking its terminal coordinate to infinity preserves the same
ratio limit; finite prefixes disappear in this limit. Thus every cut fails.

Even the exact phase ratio alone is insufficient at h=256. Let
c=ab, g1=(1+b)/(1-c), g2=(1+a)/(1-c). The ray u=t(g1,g2) has limit
in (1.382194749,1.382194750), still above 27/20. Its amplitude must be
paid, not just its ratio.

A separate finite witness shows why a five-mean condition does not
repair a free cone. At N=615,M=1,h=12, the pool has 231 originals,
77 selected. There are 48 merger classes containing 49 originals which
are entirely selected; each such class has equal w_x among its members.
Put u_z=1+10^6/w_x on these classes and u_z=1 elsewhere. Then all
reconstructed values equal H_13(x)+10^6 on those 49 originals and
H_13(x) otherwise. Exact enclosures give maximum/mean <4.715<5,
yet the first weighted ratio alone is >1.6617>27/20. All terminal
variables are shared and nonnegative. This example is an assigned
comparison tail, not an actual Collatz future.

The exact evidence reconstructs these vectors and limits. Neither
witness refutes coarsening for the actual future or a bounded, fully
priced terminal comparison.
