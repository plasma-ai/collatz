---
name: theory/models_computation/L9250_formal_capture_depth_bound
title: "A lower bound for formal capture before descent"
desc: "Before the actual tail descends, a formal excess requires many nonodd letters; the uniformly cheap rational-entry band has exponential minimum depth."
tags: []
sources: []
id: "L9250"
statement: "Let a nonempty literal S word T start at an even nonnegative Z, with every preceding state at least n>=0. Put v0=Z+1, N=n+1, let a,b,C be its affine counts and numerator in v=x+1 coordinates, and let L_T be its number of u-or-p letters. If any forward word has the same C,b and ternary count a+e, e>=1, then L_T>=N/2*min(1,3^(e-1)/v0). For h>=2 even,u positive odd,r+1=2^h*u,H=h+2,A=(9^(r+1)-1)/2^(H+1),n=12*8^r-3,Z=3^H*A-1,e=H+D,D>=ceil(r/4), this gives L_T>(2^H/27)*(8/3^(7/4))^r. In particular that rational-entry range cannot formally capture before descent in polynomial time in r for all sufficiently large parameters."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# A lower bound for formal capture before descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9250_formal_capture_depth_bound/_proof|_proof]]: Before the actual tail descends, a formal excess requires many nonodd letters; the uniformly cheap rational-entry band has exponential minimum depth.

***

The first inequality is purely an affine-word and size constraint. The
[[theory/models_computation/L9249_rational_companion_entrance/_index|ordinary
entrance theorem]] supplies a useful application: all
\(\lceil r/4\rceil\le D\le5r\) are cheap, but a formal capture
before descent from this band must be exponentially deep. This is not an
exclusion of arbitrary-clock meeting, later capture, or other exactly priced
entrances.


**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. Finite executable checks do not certify the
infinite argument or universal convergence.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/donor_extensions/evidence/_index|donor-extension evidence]] replays the stated
finite examples and identities, using actual cofactor residues and exact
affine equalities. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

## Roadmap

The lower bound is complete at author scope. [[research/cofactor_approximation/donor_extensions/rational_entries|Exact entrance prices and actual attained excesses]] are a live alternative whose universal occurrence is unproved.
