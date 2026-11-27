---
name: theory/models_computation/L11240_homogeneous_source_images/evidence
title: "Exact homogeneous image evidence"
desc: "2326 guarded rank checks, eight complete native source prices and four sharp-cap failures, all recomputed with exact integers."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:31:27Z
---

# Exact homogeneous image evidence

[[theory/models_computation/L11240_homogeneous_source_images/_index|..]]

[[theory/models_computation/L11240_homogeneous_source_images/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11240_homogeneous_source_images/evidence/main.py`.
Expected runtime is under a minute, single-threaded. There is no quick mode.
Checks remain active under `python -O`.

The exact finite domain comprises all binary words of length (d+1)J+1
for (J,d)=(1,1),(1,2),(1,3),(3,1),(2,2),(3,2),(2,3),(2,4),
retaining those with invertible H_J. All 2326 guarded words have
contact rank dJ and joint source rank dJ+d+1.

`assets/native_words.json` supplies eight complete words. The checker
reconstructs an ordinary positive native source for each, checks every
endpoint, obtains integer affine contact rows, and divides the entire
original polynomial content before checking precision. These finite
sources vary; they are not a single infinite ordinary path.

The four periodic words (0^J 1) at (J,d)=(2,2),(3,2),(2,3),(3,3)
retain an invertible H_J but lose full source image at contact dJ+1.
The universal proof and the distinction from a positive ordinary
counterexample are on the claim's [proof page](../_proof.md).

`util/algebra.py` contains exact finite series, source substitution and
saturated integer-kernel operations. The quadratic claim consumes these
helpers through their repository-relative path. No scratch data,
cached success output, external paper or private path is required.
These author checks confer no independent verification tier.
