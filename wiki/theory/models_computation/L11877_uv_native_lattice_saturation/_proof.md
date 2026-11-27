---
name: theory/models_computation/L11877_uv_native_lattice_saturation/_proof
desc: "The two avoiding native blocks have a common interior residue and reduce to a fixed-selector two-deposit recurrence. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T16:59:40Z
---

# theory/models_computation/L11877_uv_native_lattice_saturation/_proof

***

Direct block composition gives qg'=pg+A for U and qg'=pg+B for V,
with the displayed integers. Here D=2^9*3^6*5473, M=2^9*3^6,
and5473=13*421 is coprime to M.

The common initial001 forces an incoming boundary to be448 modulo512.
The common terminal011 forces an outgoing boundary to be80 modulo729.
At a continuing interior boundary both conditions apply, giving175040
modulo M by the Chinese remainder theorem.

Modulo5473, p=q and A=B=0, while q is a unit. The boundary residue modulo
5473 is therefore invariant. Together with the fixed residue modulo M,
this gives one rho modulo D for all continuing interior boundaries. The
claim does not impose the terminal suffix condition on the initial source.

Substitute g=rho+D h into the block equation. The remaining constant is
c=((p-q)rho+B)/D, integral because the actual block congruence holds
modulo D. The U deposit adds exactly one to c. Growth of the original
positive boundaries makes h eventually positive on an infinite path.
All16 four-block codes are checked on their single positive sources.
For code0101 the preserved residue is952703936, so simply dividing each
boundary by D and discarding rho is already invalid on a finite input.

This is a reduction, not a termination theorem. The fixed selector and rho
cannot be changed between blocks. Excluding every such nonperiodic integer
path remains an original-source problem.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
