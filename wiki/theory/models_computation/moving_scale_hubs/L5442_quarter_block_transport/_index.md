---
name: theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport
title: "Complete quarter-power transport with low endpoints paid"
desc: "A capped quarter-power potential isolates a complete high-endpoint budget; all lower endpoints and two initial blocks are controlled."
id: "L5442"
statement: "For R=2^k, k>=1, H=R^3, start unit masses at 1<=n<R, use a first block of k shortcut 3x+1 steps and then max(1,floor(log_2 v)) steps from each live endpoint v, stopping at first upper hit or first visit to the minimum of its internal cycle. Kill cycle mass and cap upper mass at H. Set Q_j=sum_v m_j(v)v^(1/4)+a_j H^(1/4), U=sum_j(Q_(j+1)-Q_j)_+, and B=2^floor(k/4). Then Q_final=R^(3/4)N(R,R^3)<=R^(5/4)+U, Q_1< R^(5/4), Q_2<=(41/16)^k=o(R^(11/8)), and no upper hit occurs in the first two blocks. The complete positive low-endpoint cost L_+ is at most 2R^(27/20), the negative cost L_- at most R^(21/16). For V_hi=sum_(j>=1)(sum_(v>B)m_j(v)d_j(v))_+, where d_j is one unit capped potential change, U<=(Q_1-Q_0)_++V_hi+L_+ and V_hi<=U+L_-. Thus cofinal U=o(R^(45/32)), equivalently the same bound for V_hi, implies boundedness; eventual U=O(R^(11/8)), equivalently the same bound for V_hi, implies M(n)=O(n^63)."
status: "proved"
tier: 0
depends_on: ["L5440"]
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Complete quarter-power transport with low endpoints paid

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_proof|_proof]]: A capped quarter-power potential isolates a complete high-endpoint budget; all lower endpoints and two initial blocks are controlled.

***

[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|The complete-climber consumer]] supplies the predecessor contradiction
and the conditional record consequence. The transport counts original positive
integer sources throughout, and has no external stopping-time cap.

The [[research/models_computation/moving_scale_hubs/cell_transport|arithmetic-cell repair]]
attacks the remaining high-endpoint budget. Neither that budget nor \(U\) is
bounded here by the required asymptotic power.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The argument is author-recorded at tier 0, without independent verification. No proof of boundedness is claimed.
