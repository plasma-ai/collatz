---
name: theory/models_computation/L5217_terminal_bridge_extraction/_proof
title: "Proof of terminal-bridge extraction"
desc: "Composition isolates a unit transfer coefficient and the actual first bridge peak."
tags: []
sources: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:00:49Z
---

# Proof of terminal-bridge extraction

***
Use the [statement's notation](_index.md) and define
C_q=(Q^q-A^q)/D. The terminal word H=10 has normalized map
H(z)=(3z+1)/4. Its r-fold numerator is 4^r-3^r. Therefore

    D_w = 4^r Q^q - 3^r A^q,
    N_w = 3^r C_q N + Q^q (4^r-3^r).

Modulo D, Q=A and C_q=q A^(q-1). The assumed bridge congruence gives

    D divides D_w,
    N_w = 3^r q A^(q-1) N modulo D.

D is odd and prime to 3, and q is prime to D. Integer source closure
thus gives D dividing s N. The integer fixed equation determines the
first parity modulo 2; rotating the equation after the first literal
step gives the next parity, and induction supplies every integer phase.
All phases are positive. No scaling of the injection occurs.

For height, divide all labels by s. The core map u^q has slope lambda^q
and center x; the following bridge has slope mu and center 1. If z is
the cyclic entry to the core, then

    z = mu*(lambda^q*z+(1-lambda^q)*x)+(1-mu).

Solving this equation and evaluating the core endpoint gives the stated
bridge entry y. The first literal odd step of the bridge is an actual
source phase with normalized value (3y+1)/2. By hypothesis it exceeds x,
which is the entire base maximum. Hence the source maximum strictly
exceeds s*x, the complete maximum of the integer u cycle.

As q tends to infinity, lambda^q tends to zero and y tends to x. The
limiting peak (3x+1)/2 exceeds x. Thus the height inequality eventually
holds. There are arbitrarily large positive q coprime to D. Also 4/3 is
a unit modulo D, so some positive r satisfies (4/3)^r=1 modulo D. For
D=1 every positive r meets that condition.

The source type is (q l+2r,q h+r), and its determinant against (l,h)
is (q l+2r)h-l(q h+r)=r(2h-l)>0. Its excess equals q(2h-l), as does
the output presentation u^q. The base excess is positive, so the unit
output is nonterminal. This is a nonempty structural class, not a coverage
argument for arbitrary source words.
