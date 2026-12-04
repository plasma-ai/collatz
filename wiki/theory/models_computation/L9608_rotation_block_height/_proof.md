---
name: theory/models_computation/L9608_rotation_block_height/_proof
title: "Proof of L9608"
desc: "A common complete-block slope forces monotone entries under a source height cap, incompatible with strict closed descent."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Proof of L9608

***

For block i let x_i be its source fixed phase and z_i its new entry.
Every prefix is affine with positive slope because b>0. In particular,
comparison at the prefix corresponding to source maximum M shows that
an output cap M requires z_i<=x_i. Every complete rotation has the same
slope rho, so its map is

    z_(i+1)=rho*z_i+(1-rho)*x_i.

If rho<1 this gives z_(i+1)>=z_i, with strict inequality whenever z_i<x_i.
If rho>1 all inequalities reverse. Closure forces equality at every step
in either case. Since rho!=1, z_i=x_i, and all entries coincide. Each
block now traverses its original phases, so its maximum is M.

No ordinary-integrality premise enters. Rational phases and both expanding
and contracting branches obey the same argument. Retaining only a proper
source arc breaks the complete-block hypothesis, so that construction is
not excluded.
