---
name: theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure/_proof
desc: "Perron pairing on the joint graph makes the diagonal carries exact and removes internal binary coupling."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure/_proof


Author theorem. Let S=F+T, V=A+B+C, and suppose the six nonnegative
matrix carry slacks sum to D=VS-SV>=0. Set W=S+V. In a common
topological order of the strongly connected components of W, all five
letters are block upper triangular. On each diagonal block J:

1. Every carry is exact, and S_J V_J=V_J S_J.
2. S_J is permutation-similar to a block diagonal matrix of irreducible
   blocks, including possible zero singleton blocks. In particular, no
   binary coupling between distinct S-classes lies inside J.

Proof. Common triangularity makes each diagonal product the product of
diagonal blocks. W_J is irreducible unless it is a zero singleton; that
case is immediate. Choose positive left and right Perron vectors l,v of
W_J, eigenvalue omega. Since D_J=W_J S_J-S_J W_J>=0,

    l D_J v = 0.

Thus D_J=0, and each individual carry slack in J vanishes. S_J commutes
with W_J. Simplicity of the Perron eigenvalue of W_J gives

    S_J v=alpha v, l S_J=alpha l,

where equality of the two alpha values follows by pairing. If alpha=0,
then S_J=0 by v>0. Otherwise diag(v)^(-1) S_J diag(v)/alpha is a
stochastic matrix with strictly positive stationary distribution
proportional to l diag(v). Such a finite chain has no transient states:
in the directed acyclic graph of its recurrent classes, stationary flow
across any cut vanishes. Every class is closed, and all cross-class
entries are zero. Undoing the gauge proves claim 2. QED.

This identifies a joint block decomposition available to every proposed
matrix certificate. It is not an exclusion of off-diagonal carry slack.
The full letters have positive row sums, but their diagonal blocks can
have zero rows. Thus the no-zero-row entropy/reset hypothesis cannot be
silently passed to a source component. This is the precise missing input
when trying to recycle the irreducible supplier argument block by block.

## Equal-rate slack is possible

Take F=T=((1,1/4),(0,1)), A=B=C=diag(2,1), a=(1,1), r=(0,1).
All six carries have the same positive (1,2) slack 1/4. All boundary
comparisons hold; e=o=0. Both S-classes have spectral radius 2.
Thus strictly different binary rates are not necessary for carry slack.
For comparison, the identity l(VS-SV)v=(mu-lambda)lVv holds when
lS=lambda*l and Sv=mu*v are eigenvectors of the whole S. Isolated
class Perron vectors need not extend to such eigenvectors in a coupled
matrix. The common block theorem also holds in this example: its joint
components are separate singletons.
