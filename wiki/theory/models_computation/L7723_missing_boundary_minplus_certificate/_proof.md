---
name: theory/models_computation/L7723_missing_boundary_minplus_certificate/_proof
title: "Whole-source certificates with missing min-plus boundary paths: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Whole-source certificates with missing min-plus boundary paths: proof

***

This is the author-recorded proof of [[theory/models_computation/L7723_missing_boundary_minplus_certificate/_index|L7723]].

This extends the finite-final-price hypothesis of L7712. It supplies
no Collatz matrices or cover.

Work over Z union {infinity}, with integer-or-infinity comparison matrices C,
nonnegative finite entries on word matrices/seeds/final rows, and no minus
infinity. An absent path is infinity. Allow arbitrary missing seed paths,
dead columns, and missing final paths. In their place require a separate
proof that each final output o_h v_h(n) is finite on every canonical input.
For the reset template this follows from its isolated fallback: its
initial cost is D, each digit costs D, and its final price is zero, giving
the finite natural path D*length(n). The zero reference has infinite final
price and is not a fallback path by itself.

For every state of the exact ternary source/quotient transducer, use a
finite union of whole-source cones u_h <= C_(q,j,h) v_h. Each actual seed
pair belongs to a cone. Each digit sends its whole source cone to a
specified target cone, as certified by

    M_e C_(q,j,h) <= C_(q',j',h) M_d.

At each unit final cone choose one uniform paying coordinate k. For every
h<k require o_h E_q C_(q,j,h) <= o_h, and require

    o_k E_q C_(q,j,k) <= o_k - 1,

where infinity-1 remains infinity. The short source two is checked
directly. E_q is identity at even inputs and the true append-two matrix
at odd inputs, with halt override at one.

Min-plus associativity and monotonicity remain valid with these missing
paths: all minima are finite sets, all summands lie in Z union {infinity},
and infinity+finite=infinity. Induction from the actual seeds proves
u_h <= C_(q,j,h) v_h for the same integer source after every digit.
Applying the final row gives weak payment before coordinate k, and

    o_k E_q u_k <= (o_k-1) v_k = o_k v_k - 1.

The equality holds because o_k v_k is finite by the explicit totality
proof. Thus the output tuple decreases lexicographically on all unit
edges. Every coordinate is a natural number. The nonunit exit clock and
entry value in L7712 extend the tuple to every positive source, so such
a certificate would imply C. This is a conditional author proof.

The common paying coordinate on an entire cone is still essential. No
new rule permits choosing incompatible source seeds, changing the original
integer, or paying different cone generators in different coordinates.

## First test with an essential missing final price

For the halving map use two states, active and zero reference:

    seed_1=(0,0), seed_2=(1,0),
    M_0=M_1=M_2=diag_minplus(2,0),
    o=(0,infinity), C_q=diag_minplus(-1,0) at every control state.

The output is 2*(ternary_length(n)-1)+leading_trit(n)-1. Its active
path makes it total. All propagation inequalities are equalities;
the six actual two-digit source/quotient seeds satisfy u<=Cv; the final
payment row is (-1,infinity)=o-1. The short edge is 1>0. This proves
halving descent for all inputs. Replacing the absent final price by zero
makes the output identically zero and fails the short edge, so the
calibration detects precisely the infinity error it is intended to catch.

The explicit checker also tests the actual Collatz boundary: append-two
adds two and defeats the required strict inequality. This construction is
therefore a halving positive control, never an all-edge Collatz candidate.

The signed and quinary controls append one and three in their native
bases; their actual cycles preclude any all-edge natural tuple, with or
without missing paths. No argument here supplies a ternary positive-offset
advantage that resolves the construction.


## Exact transducer and nonunit lift

For source \(n\ge3\) let \(q=(l,n\bmod6)\), with \(l\) its leading
trit. The actual seeds are \(3\le n<9\), paired with \(\lfloor n/2\rfloor\).
Appending \(d\) gives quotient digit
\(e=\lfloor(3(n\bmod2)+d)/2\rfloor\) and
\(q'=(l,3n+d\bmod6)\). Require one target cone for each whole source
cone and digit, simultaneously for all coordinates. Require boundary
payment only when the complete source is a ternary unit. Values at one
are overridden to zero; raw nonnegative values may only be lowered there.

For a ternary unit define \(e(n)=n,\tau(n)=0\). For \(3\mid n\), write
\(n=2^km\) with \(m\) odd and define
\(e(n)=(3m+1)/2,\tau(n)=k+1\). The exit value is a unit.
Before exit it stays fixed and \(\tau\) decreases by one at each step.
After exit the natural tuple \(F\) strictly decreases. Hence
\((F(e(n)),\tau(n))\) decreases on every positive halted edge. Its finite
lexicographic natural codomain is well founded, proving the conditional
conclusion without a changed integer or unguarded composition.
