---
name: library/lagarias_2010_overview
title: "The 3x+1 Problem: An Overview"
desc: |
  Lagarias 2010 overview, deposited in 2021; map conventions and historical orientation.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# The 3x+1 Problem: An Overview

[[library/_index|..]]

[[library/lagarias_2010_overview/lagarias_2010_overview.pdf|lagarias_2010_overview.pdf]]: ...

***

Jeffrey C. Lagarias, *The 3x+1 Problem: An Overview*, in J. C. Lagarias (ed.),
*The Ultimate Challenge: The 3x+1 Problem*, American Mathematical Society,
Providence, RI (2010), 3–29.
The inspected [primary full text](https://arxiv.org/pdf/2111.02635v1) is
[arXiv:2111.02635v1](https://arxiv.org/abs/2111.02635v1), deposited November 4,
2021; its first page explicitly identifies the 2010 publication. The deposit
is not evidence of an updated 2021 survey.
The inspected version is retained unchanged. Held as
[lagarias_2010_overview.pdf](lagarias_2010_overview.pdf): 548,762 bytes, SHA-256
`e8afbab2fe4e904391d189bbb112d904851b24ca7881e7341f3043fd82d4995b`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:2111.02635),
every other right reserved.

**Read status: claims checked only for the elementary map conventions in
Section 1 (PDF p. 1).** The introductory framing was read; other theorems and
proofs remain unread for consumption. No independent proof verification is
recorded and no separate source theorem is extracted.

The overview distinguishes the ordinary Collatz function, with odd branch
`C(n) = 3n+1`, from the shortcut function with odd branch
`T(n) = (3n+1)/2`; both use `n/2` on even inputs. In Section 1,
`T(n) = C(C(n))` on odd inputs and `T(n) = C(n)` on even inputs.
Thus reaching 1 is the same orbit question, while a numerical iteration count
requires a convention bridge. The respective trivial cycles have three and
two steps.

This card is useful as a readable historical gateway to the problem and to the
papers assembled in the volume. The introduction separates what is known from
why such a simple iteration resists proof. Its reported state of knowledge
should be read at the publication's historical cutoff. For quantitative bounds,
exactly stated density theorems, or model-specific predictions, consult original
papers rather than treating the volume's overview as an independent warrant.
