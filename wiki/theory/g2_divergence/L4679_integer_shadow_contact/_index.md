---
name: theory/g2_divergence/L4679_integer_shadow_contact
title: Integer shadow transport and negative-center contact
desc: A two-coordinate arithmetic chart retains the original pair and charges binary contact to defect and full primitive rational height.
tags: []
sources: []
id: L4679
statement: |
  For one actual positive shortcut pair with a0=43/64, write
  a=(43/64)*3^Delta, y+1=a*(x+1)+b and q=-b/a-1.
  At Delta=-h<=0, N=-64*3^h*b=43*(q+1) is an integer and the
  input parity epsilon is 1 exactly when N is even. On every edge
  with h,h'>=0, h'=h+epsilon-eta and
  N'=U(N)-32*(1-eta)*3^h', where eta is output parity,
  U(N)=3N/2 for even N and (N+43)/2 for odd N.
  At an output-odd burst start with c=-b>0 and q>0, suppose a
  negative center -u/v in lowest terms, u,v>0 and v odd, shares
  the input's first K parities through that burst. For any B>=c,
  M=v*(N-43)+43u is a positive integer divisible by 2^K and
  2^K<=M<=(64B+43)*3^h*(u+v).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:26:31Z
---

# Integer shadow transport and negative-center contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4679_integer_shadow_contact/_proof|_proof]]: Actual integer coordinates supply parity and integrality; opposite real signs prevent a vanishing binary contact numerator.

***

The chart is restricted to $h,h'\ge0$. The ordinary affine recurrence
still applies outside it. The contact estimate charges both primitive
coordinates; it does not select a center of controlled height.
The [proof](_proof.md) is author-recorded, tier 0.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter requires actual original pairs rather than refreshed rational states]].

## How to verify

Read the proof and run the
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|exact pair and center evidence]],
which checks the chart domain, six negative centers and native controls.

## Roadmap

The stated identity and inequality are complete at author standing.
[[research/g2_original_source_carry/center_accounting|Amortizing changing centers along one originally paid source remains open]].
