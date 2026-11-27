---
name: theory/models_computation/L9899_common_trunk_energy_transport/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9899_common_trunk_energy_transport/_proof

***

[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893 supplies the actual odd exit and complete-window conventions]].
[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies the retained terminal machine and its reset]].
Let sigma_h(z) equal +1 or -1 according as the h-th binary digit from
the most significant end is 0 or 1, and zero when that digit is absent.

## Every even exit has the same actual trunk

The case n=2 is the halt edge and is treated separately. For even n>2,
k=v2(n+2)-1>=0 and u=(n+2)/2^(k+1) are unique, and u is odd.
If k=0, n/2=u-1 is already even. If k>0, the successive odd values
are 3^j 2^(k-j)u-1 for 0<=j<k, ending at 3^k u-1. None is 1:
the only excluded initial halt case would have been n=2. Unit sources
stay units, by direct reduction modulo three.

Integer floors commute. Deleting the last k+1 binary digits of every
ternary truncation of n produces exactly

```text
floor(n/(2^(k+1)3^j))=floor((u-1)/3^j).
```

Each surviving binary word is its original prefix. Thus D_h is the
actual signed content deleted at height h, and P_h(n)=C_h+D_h.
The first k ternary truncations of e are 3^j u-1, j=k,...,1, and the
remaining truncations are those of u-1. Hence P_h(e)=C_h+I_h.
Expanding the two squares proves the stated energy identity. The u=1
case simply has an empty common trunk.

For mixed-piece payment set G_h=I_h-D_h and

```text
B_p=sum_(h>=2) h^p(2P_h(n)G_h+G_h^2)=Q_p(e)-Q_p(n).
```

Writing H'=H(e), the exact same linear form at the two endpoints obeys

```text
L_v(n)-L_v(e)
 =v0[(H-H')Q0(n)-H'B0]-v1 B1+v2(H^3-H'^3),
L_v=v0 HQ0+v1 Q1+v2 H^3.
```

Positive parts still require all joint sign cases, and q-guarded terms
require the actual source and target states. This identity has no fixed
sign. In particular, the construction does not replace C,D,I by arbitrary
independent vectors satisfying norm bounds.

## Terminal reset and nonclosure

The ternary word of e is that of u-1 followed by k digits 2, starting
with the empty word when u=1. Therefore q(e)=delta(q(u-1),2^k).
Eight digits 2 reset every one of the 20916 states to 41, and state 41
is fixed by a further 2. The exact check tests the reset at every state.
Thus all k>=8 share target state 41, without freeing I from its actual u,k.

For the nonclosure assertion, both 5684 and 6452 have

```text
(q,H,b0,b1,b10,Q0,Q1)=(41,13,2,0,1,35,232).
```

Their halves 2842 and 3226 have energy pairs (23,169) and (23,141).
The deletion fluxes are therefore (12,63) and (12,91). All four
integers are literal positive units. Thus no deterministic update of
these energies from the displayed source datum alone is possible.
A relational transition domain may still contain both targets; this
counterexample does not refute every rank depending on the source datum.

The checker verifies these small values and 683 profile identities,
including long odd runs. The floor and square-expansion arguments supply
the all-input proof. The target-append and odd-exit identities specifically
use 3x+1; they are not sign-independent proofs of strict descent.
