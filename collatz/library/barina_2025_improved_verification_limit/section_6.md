---
name: library/barina_2025_improved_verification_limit/section_6
title: "Section 6: published coverage below 2^71"
desc: |
  The 2025 article reports convergence for every positive start below 2^71; no computation rerun.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Section 6: published coverage below 2^71

[[library/barina_2025_improved_verification_limit/_index|Source digest]]

***

## Reported result

For the integer map `C(n) = n/2` when n is even and `C(n) = 3n+1` when n is odd, Barina reports that every positive integer `n < 2^71` eventually reaches 1. Section 6 gives the bound, and Table 10 dates attainment to January 15, 2025. The strict endpoint follows Table 10's formulation; no endpoint convention needs to be inferred from the phrase “up to.”

This is exhaustive coverage of the starting interval, not a sample of large inputs. It does not say that intermediate trajectory values remain below the bound.

## Provenance and limits

**Read status: claims checked; computational verification not rerun.** The statement and dated table entry were inspected in the [publisher PDF](barina_2025_improved_verification_limit.pdf), page 12 of 14. The paper describes distributed algorithms and work accounting; neither implementation correctness nor completion of the underlying search has been independently audited here.

The result can be cited as published computational coverage with this limitation. It is not a new proof of universal convergence, a current project-counter value, or an independently certified corpus computation. Section 6 also mentions a cycle-length consequence from another reference; that separate bound and its bridge are not imported by this page.
