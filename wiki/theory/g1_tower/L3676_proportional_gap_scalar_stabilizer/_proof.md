---
name: theory/g1_tower/L3676_proportional_gap_scalar_stabilizer/_proof
desc: Only rational scalar multipliers preserve the five-condition field descent space. Proof
  and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3676_proportional_gap_scalar_stabilizer/_proof

***

The bilinear form $(x,y)\mapsto\pi(xy)$ is nondegenerate on the
field $F$: for $x\ne0$, take $y=x^{-1}$ and use $\pi(1)=1$.
The annihilator of $V$ is

$$W=\operatorname{span}_{\mathbb Q}
\{t^3-1,t^8-2,t^{11}-2,t^{15}-2,t^{16}-2\}.$$

Commutativity and nondegeneracy give $uV\subset V$ if and only if
$uW\subset W$. For $f\in F$ define the residual modulo $W$ by

$$R(f)=f-\sum_{e\in E\setminus\{0\}}[t^e]f\,(t^e-\pi(t^e)).$$

Form the $100$-by-$20$ rational matrix with column $j$ equal to the
five concatenated power-basis coordinate vectors of
$R(t^j(t^e-\pi(t^e)))$. Its zero column $j=0$ shows rational
scalars are in the kernel. On columns $1,\ldots,19$ and zero-based
rows

$$0,1,2,4,5,6,7,9,10,12,13,14,17,18,19,20,22,24,26$$

the determinant is $112$. This explicit minor, reconstructed by
the evidence from $t^{20}=2$, proves rank nineteen. The kernel is
therefore precisely $\mathbb Q\cdot1$, proving the assertion.
A rational algebraic integer that is a unit has value $\pm1$.
This prevents balancing the entire descent space by nonrational
scalar field units; it says nothing about coupled operations on
the three source coordinates or about individual special vectors.
