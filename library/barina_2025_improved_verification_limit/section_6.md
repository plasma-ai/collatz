---
name: barina_2025_improved_verification_limit/section_6
title: "Section 6: published coverage below 2^71"
desc: |
  The 2025 article reports convergence for every positive start below 2^71; no computation rerun.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-11-25T05:30:46Z
---

# Section 6: published coverage below 2^71

[[barina_2025_improved_verification_limit/_index|Source digest]]

***

## Reported result

For the integer map `C(n) = n/2` when n is even and `C(n) = 3n+1` when n is odd, Barina reports that every positive integer `n < 2^71` eventually reaches 1. Section 6 gives the bound, and Table 10 dates attainment to January 15, 2025. The strict endpoint follows Table 10's formulation; no endpoint convention needs to be inferred from the phrase “up to.”

The paper states the conjecture for this map in Section 1 (page 1) and, on page 2, for the shortcut map of its display (1), `T(n) = (3n+1)/2` for odd n and `T(n) = n/2` for even n, as convergence to the cycle through 1. Section 3.1 (page 3) tests the starts in ascending order and stops testing a start once an iterate drops below it.

This is exhaustive coverage of the starting interval, not a sample of large inputs. It does not say that intermediate trajectory values remain below the bound.

## Provenance and limits

**Read status: claims checked; computational verification not rerun.** The statement and dated table entry were inspected in the [publisher PDF](barina_2025_improved_verification_limit.pdf), page 12 of 14; the map displays and the stopping rule were read on pages 1–3. The paper describes distributed algorithms and work accounting; neither implementation correctness nor completion of the underlying search has been independently audited here.

The result can be cited as published computational coverage with this limitation. It is not a new proof of universal convergence, a current project-counter value, or an independently certified corpus computation. Section 6 also mentions a cycle-length consequence from another reference; that separate bound and its bridge are not imported by this page.

Four outside Lean developments on cycles take this coverage as an explicit hypothesis and neither rerun nor certify it: the unrefereed claims of [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick]], [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_10_03_azad_nimmagadda|Azad and Nimmagadda]] and [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall]] on the no-nontrivial-cycles problem, and the Palomar-registered proof of Hercher's bound that [[hercher_2023_no_mcycles_91/_index|Hercher's card]] records. Each supplies, at its own unrefereed standing, the bridge from coverage to a cycle bound that this page leaves to a separate argument.
