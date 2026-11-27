---
name: theory/g0_cycles/L2382_offset_norm_detection/_proof
desc: "Unrestricted integral offsets detect nonintegrality but do not supply a cycle contradiction. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2382_offset_norm_detection/_proof

***

If S and eta are integral in Z[sqrt(d)], a nonzero Gamma has nonzero
integer norm. Removing its powers of two and three leaves a positive
integer, proving one direction.

Conversely round each coefficient of S to a nearest integer. The residual
is a+b*sqrt(d) with |a|,|b|<=1/2 and is nonzero when S is nonintegral.
For d=2 or 3 its norm is strictly between -1 and 1. For d=6 the same is
true unless a^2-6b^2<=-1. In that case replace the real residual by one
integer farther from zero (choose either direction if a=0). Write
u=|a|. The new norm is a^2-6b^2+2u+1, in [-1/2,1]. Equality at the upper
endpoint requires u=1/2 and b^2=5/24, impossible for rational b. Thus its
absolute norm is again strictly below one. A nonzero rational pair has
nonzero norm in any of these quadratic fields. The new residual remains
nonzero because S was not integral.

All residual denominators are prime to six, hence so is the reduced norm
denominator. Therefore J_6(N(Gamma))<=|N(Gamma)|<1, as required.

More generally if Gamma is any nonzero element of Z[sqrt(d)][1/6], then
N(Gamma) lies in Z[1/6] and J_6(N(Gamma)) is a positive integer. This
localized norm consumer is the useful direction for cycle arguments;
rounding on an integral source gives zero instead of its needed witness.
