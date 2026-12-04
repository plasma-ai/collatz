---
name: theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys/_proof
desc: |
  Proof of L9750, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys/_proof

***

Since m_s is 1 modulo 3, x_s is integral and odd. Its expression
(2^(6s+1)-2^(2s)-1)/3 lies in [2^(6s-1),2^(6s)), so its bit length
is 6s. The first step has valuation exactly 2s and reaches m_s.

For 0<=r<=4s the following r odd steps have value

\[
n_r=3^r2^{4s+1-r}-1.
\]

For r<4s, the valuation of 3n_r+1 is exactly 1, since the exponent
4s+1-r is at least 2. These steps strictly increase and remain odd.
The cumulative valuation after them is 2s+r. It first reaches the
block clock 6s at r=4s. The block endpoint is therefore
2*3^(4s)-1. It exceeds x_s because 2*81^s-1>(2*64^s-4^s-1)/3:
after multiplication by 3, the difference is
6*81^s-2*64^s+4^s-2>0 for every s>=1.

The first step descends to m_s, and every later pre-edge value increases,
so the minimum is m_s. Finally

\[
x_s/m_s=2^{2s}/3-1/(3m_s)\longrightarrow\infty.
\]

At s=3 the original is 174741, the internal minimum is 8191 and the
endpoint is 1062881, already requiring integer floor factor 22. The
evidence checks the exact formulas and full native clock for s=1..64.
All these statements are author-recorded; no D16 conclusion follows.
