---
name: theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange/_proof
desc: "The affine commutator and coprimality retain the full source and endpoint prices of an adjacent gap exchange."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange/_proof

## Complete carries

Put $d=P-Q$ and $\Delta=c_1-c_0$. A return word $0^{k-1}1$ has map

$$
x'=(P/Q)^k x+A_k/Q^k,\qquad
A_k=c_0\frac{P^k-Q^k}{d}+\Delta Q^{k-1}.              \tag{1}
$$

The algebraic shift $y=x+c_0/d$ turns this map into
$F_k(y)=(P/Q)^k y+\Delta/Q$. Its two return compositions satisfy

$$
F_{K+1}(F_K(y))-F_K(F_{K+1}(y))
=\frac{\Delta d P^K}{Q^{K+2}}.                       \tag{2}
$$

The common prefix contributes the same input to both compositions; a common
suffix of length $v$ multiplies their difference by $(P/Q)^v$.
Multiplying (2) by $Q^H$, with $H=u+2K+1+v$, gives

$$
C-C'=\Delta dP^{K+v}Q^{u+K-1}.                       \tag{3}
$$

The shift is used only in this algebraic derivation. All subsequent sources
and endpoints are in the original $x$ coordinate.

## Ordinary source lift and terminal price

Let $D=m'-m$, $A=\Delta dQ^{u+K-1}$ and $B=P^{u+K+1}$.
Subtracting the two complete affine equations gives

$$
Q^H(x'_H-x_H)=P^{H-u-K-1}(BD-A).                     \tag{4}
$$

Since $P$ and $Q$ are coprime, $Q^H$ divides $BD-A$. Writing its quotient
as $t$ yields both asserted identities, with no removed source content.
For the stated families $B$ does not divide $A$: in the first family
$3\nmid\Delta d$; in the second $v_3(\Delta d)=2<5(u+K+1)$;
in the third $3\nmid\Delta d$; and in the control $5\nmid\Delta d$.
Thus $t\ne0$ for every positive $K$ and nonnegative $u,v$ in these
families. In general families this nonvanishing needs its own hypothesis.

Replacing the actual integer displacement $D$ by the small real shift
$A/B$ would remove the nonzero term $tQ^H/B$. This replacement is false
for the ordinary realizers in the proposition.

## Boundary without an exit

Take $(P,Q,c_0,c_1)=(9,8,5,7)$, $K=2$ and $u=v=0$. The two words are
$01001$ and $00101$. Their ordinary trajectories are

```text
01001: 21739, 24457, 27515, 30955, 34825, 39179.
00101: 11131, 12523, 14089, 15851, 17833, 20063.
```

Every step satisfies $8x'=9x+5+2e$. Here $D=-10608$, $A=16$, $B=729$,
and

$$
729(-10608)-16=-236\,8^5,\qquad
20063-39179=-236\,9^2=-19116.                         \tag{5}
$$

At native time $n$ the centre is $\theta_n=x_n(8/9)^n$.
For the smaller source its terminal value is

$$
\theta_5=\frac{657424384}{59049}<11138.                \tag{6}
$$

These centres are nondecreasing, including at the intervening shortcut
steps, since every additive carry is positive. Thus source $11131$ stays
inside the fixed cut $z=11138$ throughout the fifteen shortcut steps.
Source $21739>z$ is outside its original support. This is a boundary of
the proposed exchange relation, even though the included source has no
exit in this interval. An exit of that source cannot pay this boundary.

The canonical first odd output of the included source is $16697$. The
original-to-canonical multiplier is $3/2$, so the corresponding cut is
$16707$ and the remaining horizon is fourteen shortcut steps. Precisely,
$\lambda_{15}(11131)=(3/2)\lambda_{14}(16697)$ and the original
quarter weight is $(3/2)^{1/4}$ times the canonical weight. Retaining
this conversion does not remove the boundary. For the full source mass,
the local example does not rule out payments involving other sources,
other times, or additional arithmetic cancellation.

## Scope

All identities concern two fixed ordinary finite realizers and the full
original cut. They assert no infinite native history. Summing exchanges
may cancel internal antisymmetric edges, but it still leaves the boundary
edges and their integer lifts in (4). A bound for their complete weighted
sum is unknown here. No full supplier or proof of L529 follows.

The same algebra holds for the $5/4$ control; its fair quarter reference
fails to decay. The $3x-1$ cycle is not excluded by a finite exchange law.
This is an author-recorded proof, not independent verification.
