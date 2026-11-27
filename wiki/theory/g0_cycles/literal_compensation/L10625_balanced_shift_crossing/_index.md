---
name: theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing
desc: "A sign-changing aligned source difference forces a sharp integral height bound for every proper balanced shift, including odd-gcd totals."
tags: []
sources: []
id: L10625
statement: |
  Let M>=3 be odd, b be odd, and x be one positive odd integer cycle
  satisfying 2^e_i x_(i+1)=M x_i+b, with positive exact exponents e and
  ORIGINAL primitive odd period K>1. Write A=sum e. For every 1<=l<K
  with a=l A/K an integer, put d_i=sum_(j=0..l-1)e_(i+j)-a and
  m_i=2^d_i x_(i+l)-x_i, with cyclic indices. All m_i are nonzero
  and both signs occur. At every row with m_i m_(i+1)<0, d_i is
  nonzero, V_i=2^max(0,-d_i)|m_i| is a positive odd integer, and
  M V_i < abs(b)(2^abs(d_i)-1). In particular a positive primitive
  ordinary 3x+1 source has max_i abs(d_i)>=3 for every such shift.
  The height 3 sign crossing is realizable by positive ordinary
  finite source paths (25,3,3) to (19,5,2); this is not a closed cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing/_proof|_proof]]: Primitive odd phases, a product identity and a strict sign change prove the balanced-shift height bound.

***

The [proof](_proof.md) uses positivity, primitive source integrality and
the exact source rows. It covers every proper balanced shift; no
even-period restriction is made. When the original totals are coprime,
there is no such shift and the statement supplies no descent.

**Standing.** Author-recorded tier 0, without independent review.
This necessary height bound does not select a target or prove that a
height-three source has a particular return alphabet.
[[research/g0_cycles/higher_support_literal_descent/paired_return_packets/_index|The packet sketch treats the surviving height-three returns and its coverage gap]].
[[research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/_index|The evidence replays the local sharp example and every balanced shift of the retained controls]].
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/main.py`.

## Roadmap

The stated necessary bound is complete. Turning the surviving crossings
into a closed ordinary lower-rank return is open.
