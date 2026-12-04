---
name: theory/models_computation/moving_height_blocks/L9766_early_merger_limits/_proof
desc: |
  Exhaustive smaller-source orbit exclusion and complete finite inverse queries at actual boundaries.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9766_early_merger_limits/_proof

***

## Unlimited incoming depth at one letter

The native odd path from 423 is

\[
423,635,953,715,1073,805,151.
\]

Its first five valuations are M1=(1,1,2,1,2). The final displayed
edge has valuation 4. Thus the first five consume seven bits, below
the source height eight, and the final edge makes the actual first
boundary 151<423.

The evidence independently follows each of the 211 smaller positive
odd sources 1,3,...,421 until 1. Each terminates without visiting
805; the check totals 4122 odd edges. Once 1 is reached no later
805 can occur. This exhausts every smaller odd source, at every
possible incoming depth. A finite loop or an exhausted step cap fails
the check rather than counting as convergence. No unproved global
convergence theorem is used.

## Fixed reserve at early actual boundaries

Forward replay gives B(603)=1291 at T=7. The complete inverse
search finds no source below 603 within eleven edges. The original
seven-edge path attains 603, so m_11(1291)=603.

Likewise 2215 has boundaries 10651 and 115181 at T=9 and T=20.
Complete inverse searches to depths thirteen and twenty-four find no
smaller source. Its third actual boundary is 961<2215. The search
uses the exact all-one-tail bound
(2/3)^R(m+1)-1 and enumerates every remaining native valuation,
as detailed in the [[theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_proof|finite-query proof]].
Every claimed exclusion is a complete finite computation over that
proved exhaustive domain.

These sources refute the proposed early-endpoint statements only.
They do not refute a later-boundary selector or sixteen-boundary descent.
