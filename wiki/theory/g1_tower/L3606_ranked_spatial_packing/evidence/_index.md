---
name: theory/g1_tower/L3606_ranked_spatial_packing/evidence
desc: Exhaustive two-rank optima, interval trimming, paid finite resets, and matched endpoints on a certified deep pd chain.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3606_ranked_spatial_packing/evidence

[[theory/g1_tower/L3606_ranked_spatial_packing/_index|..]]

[[theory/g1_tower/L3606_ranked_spatial_packing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3606_ranked_spatial_packing/evidence/main.py
```

The optimizer uses weights (1,1/2,0,...) and permits all subintervals,
including trimming overlapping maximal runs at a common cut. Small
instances are compared with exhaustive enumeration. The checker also
tests every retained transported interval and complete finite reset.

At phase a, the optimizer keeps f(x), the largest prior one-interval
excess that can end at or before x. It is nondecreasing and one-Lipschitz.
For a current run [l,K), giving it the larger weight maximizes
K-x-s+f(x)/2 at x=l. Giving the earlier interval the larger weight
maximizes f(x)+(K-x-s)/2 over every integer cut l<=x<=K-s. These
are the two possible rank assignments. Updating f uses each run's
truncated prefix and its constant completed length. All queries use
earlier or equal phases, and the one endpoint price is charged at a.
Splitting one same-phase maximal run cannot improve the two-rank value.

The larger fixture is reconstructed by the tracked
[[research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py|record
control]], which verifies its full parity prefix and global pd certificate.
All twenty packing endpoints equal the actual number of odd steps remaining
to the selected last exit. They are exact finite domains, not claimed
cutoffs for P at price one hundredth.

A second CRT construction has three globally pd anchors of depths
32,128,128 and least pd depth 13 through its middle exit. Its exact
matched packing values test whether consumed phases and the small
ordinary carry are charged. This integer is reconstructed and followed
to its 1,2 tail inside the checker.

Expected runtime is under a minute and memory below one GiB. No private
witness or untracked module is required. All obligations remain active
under Python optimization.
