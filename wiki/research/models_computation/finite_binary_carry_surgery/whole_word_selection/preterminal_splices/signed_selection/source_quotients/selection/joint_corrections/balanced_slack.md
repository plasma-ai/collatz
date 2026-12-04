---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/balanced_slack
title: "Balanced height and full-divisor slack"
desc: "A sharp rational height bound leaves the compatible-path congruence open."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Balanced height and full-divisor slack

***

[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]]
proves the balanced necklace minimizes the complete maximum and maximizes
the complete minimum among positive rational fixed words of a fixed type.
At a minimum-discrepancy rotation, its exact unbalanced slack is

    rho=rho_plus+Delta(t),
    Delta(t)=sum_j 3^(k-1-j)*2^ceil(jp/k)*(2^t_j-1),
    t_j=E_j-ceil(jp/k)>=0.

The gap path must satisfy E_0=0,E_k=p and E_(j+1)-E_j>=1. Unit
integrality at this rotation requires

    Delta(t)=-rho_plus (mod D).

A strict complete cap M imposes rho_plus+Delta(t)<(2DM-D)/3 at this
pivot and still requires every other rotation's cap. The path identity
therefore exposes the missing arithmetic constraint rather than supplying
it. Counting admissible paths without the full-D condition cannot give
the missing absolute bound on the fixed-divisor children.

At (p,k)=(13,8), D=1631=7*233, rho_plus=26815 and eta=2592.
The unbalanced word 0101011011011 is one cyclic adjacent exchange from
the balanced necklace 0101101011011. Its greatest one-phase numerator
is 29407=rho_plus+eta, gcd(29407,D)=7, and complete maximum is
44926/1631=6418/233. This attains the strict geometric bound while
paying a proper old factor. The missing factor 233 remains unpaid.

Powers also prevent treating raw gcd as a primitive integrality measure.
The balanced word 01011 has S=58,D=5, but its square has S=3422,
D=295 and gcd=59. A repeated word has S_(v^r)=H_r S_v and
D_(v^r)=H_r D_v; its conductor is D_v/gcd(D_v,S_v), unchanged by
repetition. The primitive balanced coprimality result L375 must be used
after this cancellation, not asserted as gcd=1 for powers.

A proposed Farey-parent parser for every source fails before arithmetic:
when a coprime type uses its two Farey parents once each, the two possible
concatenations are rotations of the balanced word. An arbitrary actual
source need not have that form. Replacing it by the balanced word discards
the full source quotient. No extra height gap or full-D congruence bound
follows from that parsing assumption.

The exact four-type distance graphs and sharp witness test the suggested
stability repair. They refute a proper-divisor geometric amplifier, not
the unknown estimate on full-D zero paths. A usable stronger estimate
would have to preserve that congruence and cancelled conductors explicitly;
no such estimate is proved here.
