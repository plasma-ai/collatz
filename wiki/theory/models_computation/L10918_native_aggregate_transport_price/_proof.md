---
name: theory/models_computation/L10918_native_aggregate_transport_price/_proof
title: "Native aggregate transport price \u2014 proof"
desc: "The fully primitive three-term local product has a positive fixed-source floor and grows on sublinear interior windows of a hypothetical survivor."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# Native aggregate transport price — proof

***

Write E=p^h u-q^h v=sum_(k=0)^(h-1)d_(i+k)p^(h-1-k)q^k>0.
The first term has exact 2-valuation e=v2(d_i) in {0,3}, while later
terms have valuation at least 7. The last term has exact 3-valuation
f=v3(d_(i+h-1)) in {0,2}, while earlier terms have valuation at least 5.
Native endpoint equations give v2(u)=e and v3(v)=f. Thus

```text
g=gcd(p^h u,q^h v)=2^e3^f g_*, g_*=gcd(u_*,v_*).
A=p^h u/g, D=q^h v/g, F=E/g, A=D+F, gcd(A,D)=1.
Pi=A_*D_*F_*/A=(u_*/u)(v_*/g_*^2)E/p^h.
```

This retains the entire deposit nonunit and all primitive content.
The selected local forms at infinity are D,F; at 2 and 3 omit one
unit-valued form from A,D,F. Every selected pair has determinant of
absolute value one, and their total value product is exactly Pi.

Since v_*>=g_* and g_*<=u_*, the displayed formula gives
Pi>=E/(p^h u)>=8/(p u). For a full prefix u=s this is a constant
lower bound depending only on the unchanged ordinary source.

For an interior window that has both an incoming and an outgoing edge,
u<=72u_* and v<=72v_* by the same native valuation bounds. Also
g_* divides E, and E<=9(p^h-q^h)/115<9p^h/115. Consequently

```text
Pi >= v E/(72^2 g_*^2 p^h)
   >= v/(72^2 p^h E)
   > 115v/(9*72^2 p^(2h)).
```

All endpoints come from the original source; no independent least
representative is chosen at a new window. Since
t_j>=(s-9/115)(p/q)^j+9/115>(106/115)s(p/q)^j, a hypothetical
infinite native source has Pi_(i,h) tending to infinity whenever
h=o(i). A full-prefix Pi cannot tend to zero because it is bounded
below by 8/(243s). Neither consequence excludes such a source by itself.
The three-term product includes E_* and differs from the two-endpoint
price in L10916; its bound cannot be inserted into that consumer for free.
