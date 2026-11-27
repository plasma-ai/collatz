---
name: theory/g0_cycles/L2985_positive_terminal_tail_defect/_proof
desc: "An actual expanding-block path in a positive invariant interval gives a paid nonzero closed-source defect."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2985_positive_terminal_tail_defect/_proof

***

Consider all eight-row parity blocks with six odd rows. Each has map

    U_B(x)=(729x+B)/256.

The 28 actual block numerators have minimum 665, maximum 2660, and
maximum successive gap 486. Put

    I=[665/473,2660/473],  beta=256/729.

The inverse maps on the normalized forcing coordinate are

    R_B(C)=(729C-B)/256.

The intervals B/729+beta*I cover I: their endpoints match those of I,
and their gaps overlap because

    486 < (256/473)*(2660-665).

Thus every C in I has at least one choice of an **actual** eight-row
block for which R_B(C) remains in I. A finite chosen path has

    C_0 = H_N + beta^N*C_tail,
    H_N = S_N/729^N,
    C_tail=C_N in I,

where S_N is the full ordered finite block numerator. It is independently
reconstructed by concatenation, not replaced by an uncharged free digit.

Fix ordinary maps P(x)=a*x+b and Q(y)=g*y+d along finite
positive ordinary contexts, an integer n, and endpoints P(n)=u,Q(v)=n.
The constants a,g are positive; all rows and their denominators are retained.
After N blocks append E zero rows and put

    rho=729^N/2^(8N+E), lambda=a*g*rho,
    C_0=v/rho-u.

If C_0 is in I, 0<lambda<1, and the actual selected block path stays in I
through its terminal coordinate, then the complete fixed source satisfies

    n-m = g*2^(-E)*C_tail/(1-lambda),
    0 < n-m <= g*2^(-E)*(2660/473)/(1-lambda).       (T)

This identity keeps both cyclic seams. If its displayed upper bound is
less than one, F=m-n is a strictly nonzero degree-one affine certificate.
Its coefficient n is paid. The nonzero assertion is supplied by the
positive terminal coordinate, not by assuming q>1 or by testing D|S.
Actual ordinary integrality of m and of the shadow n then gives the
contradiction. The local two-prime divisibility, where present, is an
additional gain and is not required to hide a missing real charge.

The equality follows by subtracting the complete source fixed-point equation
from n=a*g*rho*n+g*rho*b+d+g*rho*C_0. The finite numerator identity
replaces C_0 by S_N/729^N+(256/729)^N*C_tail. Thus the remaining term is
exactly g*2^(-E)*C_tail, with both closing contexts included.

The [[research/g0_cycles/cyclic_lag_minors/contextual_heights/shadow_bridges|retained closed example and terminal-zero limitations]] give a complete
7294-row witness. Its separate literal replay checks every row and its
clearing. The construction is author-recorded. It is conditional on the
stated positive terminal coordinate, not a theorem selecting that coordinate
on an arbitrary ordinary source.
