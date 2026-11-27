---
name: theory/g2_divergence/L11816_postidentification_clean_checkpoints/_proof
title: "Proof of the clean checkpoint counterexample"
desc: "Complete finite forward unions certify all inverse lengths, and periodic-tail envelopes certify every pd checkpoint over the full future."
tags: []
sources: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Proof of the clean checkpoint counterexample

***

Let T be the positive shortcut map, d(x)=v2(x+1), and
D(x)=sup_{j>=0}(3d(T^j(x))-2j). The following computation is finite and exact.

## Complete smaller-source unions

For each m<n, iterate until a state repeats, failing rather than accepting
an orbit that reaches the execution safeguard. The repeated state certifies
an eventual cycle and therefore the complete forward vertex set. Take the
union U_n of these finite sets. A state r has any positive ancestor m<n,
with no inverse-length restriction, exactly when r belongs to U_n.

Apply this independently to n=77671 and n=94959. Their complete source
orbits also reach the (1,2) cycle. The first source state in U_n is,
respectively, x_105=59173 and x_91=60218. In both cases it is also the first
state below n. Thus every earlier actual source state has no smaller
positive ancestor at any output clock. The stored expected clocks are
mathematical inputs; the union is rebuilt rather than loaded as a cache.

## Full depth envelopes

On a periodic tail of length p, the maximum defining D is attained in
one period: every further copy decreases the score by 2p. Compute that
finite maximum for each cycle phase, then propagate the exact recurrence
D(x_t)=max(3d(x_t),D(x_(t+1))-2) backwards along the transient prefix.
This verifies full present domination, not a truncated depth tag.

Both originals have bitlength 17 and 11 ternary digits. Among all clocks
17<=t<105 for 77671 there are exactly 37 with d(x_t)<=2 and D(x_t)=3d(x_t).
Their last clock is 103, with x_103=236692. Among 17<=t<91 for 94959
there are exactly 11 with d(x_t)=D(x_t)=0, the last at 90 with value 120436.
The evidence retains every expected checkpoint clock in its fixture asset
and independently recomputes every equality and count.

The proposed budget (V+1)*(1+floor(log_3 n)) equals 33 in the first case,
so 37 clean checkpoints refute that budget. The second case attains its
budget of 11 while all its displayed checkpoints remain clean; it is a
boundary control, not a second strict count inequality.

## Scope and controls

These ordinary sources converge. They refute a specified finite source-digit
charge, not arbitrary-H2 acquisition under a permanent minimum premise.
There is no monotone unused-digit quantity in the last-odd-gap congruence
identity alone. Larger proposed budgets require their own argument.
Complete orbit-union bookkeeping is generic and preserves the native
signed-three and positive-five minimum controls retained with the evidence.
