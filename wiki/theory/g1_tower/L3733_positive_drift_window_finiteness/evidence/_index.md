---
name: theory/g1_tower/L3733_positive_drift_window_finiteness/evidence
desc: Exact finite checks of the affine elimination, fourth-moment multiplicities and a fixed staircase source continued through a late return.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3733_positive_drift_window_finiteness/evidence

[[theory/g1_tower/L3733_positive_drift_window_finiteness/_index|..]]

[[theory/g1_tower/L3733_positive_drift_window_finiteness/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3733_positive_drift_window_finiteness/evidence/main.py`.
The program uses only exact integers, the standard library and the
repository `tools` package. Its default and quick coverage agree. All
inputs are explicit in the driver, which writes nothing and takes under
ten seconds and 100 MiB. Each failed obligation exits nonzero even with
Python optimization enabled.

The finite domain comprises 27648 affine identities across maps
(a,c)=(3,1),(3,-1),(5,1), sources 1 through 32 and the displayed
window ranges. Separate window and ordered-pair counts check the fourth
moment at sources 9,27,65535. The fixed source
n=13719698702457 has bitlength 44 and initial parity word
1^1 0 1^2 0 ... 1^8 0. At cut 90 it has passed twice its bitlength
and the next full halving return, all states remain distinct, P(90)=0,
and its fourth moment is 16110. This example can be checked from its
source without retaining a search transcript or changing the realizer.

The expected full result is `ALL CHECKS PASS (7 checks)`. These finite
tests are author evidence for the algebra and witnesses. The proof of
the infinite conditional drift theorem is in the owning `_proof.md`;
the staircase example is not an infinite H1 source or a positive-drift
certificate.
