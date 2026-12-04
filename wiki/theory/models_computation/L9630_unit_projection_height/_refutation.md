---
name: theory/models_computation/L9630_unit_projection_height/_refutation
title: "Argument for L9630"
desc: "a smaller projected ordinary seed can exceed the source height."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9630

***

The complete shortcut orbit of 217 through its first visit to 1 is

    217,326,163,245,368,184,92,46,23,35,53,80,40,20,10,5,8,4,2,1.

Its maximum is 368. The projected odd seed is 107, whose actual prefix is

    107,161,242,121,182,91,137,206,103,155,233,350,175,263,395.

It already exceeds 368 after 14 steps. Thus even comparison over the
19-step original stopping interval fails. The unrounded half 108 also
reaches 395 after 22 steps. All values are ordinary unit-map iterates.
An argument using only unit integrality and a smaller starting value
therefore cannot force the required height cap.

The complete closed source needed by the cycle argument is absent here.
That stronger premise remains unrefuted. The unrestricted implication
that termination of y forces termination of 2y+1 would itself imply
full Collatz by strong induction, using the immediate even step and
the base orbit of 1; full Collatz implies it conversely. It is not an
available substitute for the missing source-conditioned height theorem.
