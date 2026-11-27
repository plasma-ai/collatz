---
name: theory/models_computation/L5831_inverse_selector_failures/_proof
desc: "Complete certified finite unions turn missing owner states into all-depth inverse exclusions."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5831_inverse_selector_failures/_proof

***

For a fixed N, complete the actual trajectories of m=0,...,N-1 to zero.
Record every state and its least starting owner. A trajectory may stop
when it meets the already completed union. Reject a repeated unknown state
or an exhausted finite guard cap rather than assigning a terminal label.
This builds exactly the entire smaller-orbit union, by induction on m.

An inverse word from y to m<N exists exactly when y belongs to that union:
reverse the literal edges in either direction. Thus finite absence from a
completed union excludes inverse ancestors at every depth. This is the
complete-union calibration of
[[theory/models_computation/L5822_ranked_inverse_budget/_proof|the inverse-query theorem]].

The retained exact enumeration gives no occurrence of 637 from any start
below 637. Enumerating starts through 717 assigns 717 least owner 223.
The literal words UV(717)=637 and PVVUVVVVV(717)=223 verify both branches.
Therefore no continuation from the forced UV child reaches below 637, even
though an alternative branch from 717 reaches 223.

For n=93, the completed union of starts below 93 omits 105. Its literal
forward path begins 93,140,105,158,39, and 39 is the first state in that
union. The additional complete comparisons are:

| q | r | n | Packet exit | First merge time | First merge |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 1 | 93 | 105 | 4 | 39 |
| 12 | 2 | 765 | 969 | 6 | 363 |
| 12 | 3 | 6141 | 8745 | 8 | 3279 |
| 12 | 4 | 49149 | 78729 | 10 | 29523 |
| 60 | 1 | 477 | 537 | 4 | 201 |
| 60 | 2 | 3837 | 4857 | 6 | 1821 |
| 60 | 3 | 30717 | 43737 | 8 | 16401 |
| 60 | 4 | 245757 | 393657 | 10 | 147621 |

In each row the packet exit is absent from the corresponding complete
smaller union. The code reconstructs the whole union for the stated threshold
and checks the first meeting, not just a sampled candidate owner's trajectory.
The original threshold remains n in every comparison.
