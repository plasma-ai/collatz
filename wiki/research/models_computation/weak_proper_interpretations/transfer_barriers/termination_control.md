---
name: research/models_computation/weak_proper_interpretations/transfer_barriers/termination_control
desc: "An explicit mixed-numeral transfer chain witnesses nonproperness of the specified arctic interpretation."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# research/models_computation/weak_proper_interpretations/transfer_barriers/termination_control

***

## A termination interpretation need not be proper

The claim that YAH's actual arctic termination certificate must have finite
transfer closures is false for its final interpreted value, even when the
closures use the literal mixed-word rewrites on the mixed numerals.

Use the five-dimensional interpretation in
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu--Aaronson--Heule,
arXiv v3, page 27, equation (9)]]. The displayed entries were checked against
that page image. This reads only the specified maps and auxiliary rule,
not the whole termination proof; it is not the CADE matrix table.

Let f denote binary zero and 1 denote ternary one. For every k>=2 set

    u_k = left 1 f^k right,
    v_k = left f^(k+2) right.

The auxiliary rule left 1 -> left f f gives u_k -> v_k. Evaluating the
reversed words, as in the paper, gives

    [u_k^rev]=[v_k^rev]=[u_(k+1)^rev]=(0,-infinity,...,-infinity).

For a direct check, [left]=(0,2,-infinity,-infinity,4);
[1] sends it to (1,6,6,0,5). The first f sends that to
(2,8,3,-infinity,-infinity), the second f has first coordinate zero,
and every later f does too. The right marker keeps only that coordinate.
The pure-f target also has final first coordinate zero.

Now |v_k|=k+4=|u_(k+1)|, so equality of length and final interpreted value
permits the transfer v_k~u_(k+1). Hence

    u_2 -> v_2 ~ u_3 -> v_3 ~ u_4 -> ...

is an infinite transfer chain in this terminating rewriting system.
The represented integer on u_k and v_k is 2^(k+2); the transfer to
u_(k+1) changes it. There is no infinite rewrite sequence or contradiction
to the termination theorem.

Only the displayed maps and the single auxiliary rule are consumed by this
counterexample; this is not an audit of the paper's whole termination proof.
The interpretation supplies a rank for strict dynamic rules. It is not
proper on mixed numerals. Finite-closure claims require an independently
proper value; termination alone does not supply one for this chosen state.
The example does not rule out a different proper certificate for F.

The [exact checker](evidence/_index.md) retains just the relevant mathematical
maps, represents minus infinity exactly, and checks k=2,...,100. The
all-k identity follows from the displayed recurrence. The source page
image is not a required replay input. This is an author-recorded
counterexample to the properness inference, not a verification of the
source's full termination result.
