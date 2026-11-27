---
name: theory/g0_cycles/L8698_segment_content_consumer
desc: "L8698: The content of an actual segment divides its integer endpoint displacement and consumes a strict size certificate."
id: L8698
statement: >-
  Let x,y be integer endpoints of an actual segment of positive-exponent steps z -> (m z+b)/2^f, with m odd, fixed integer b, length r>=1 and exponent sum s. Write its composed equation as 2^s y=m^r x+C_P and g_P=gcd(C_P,2^s-m^r)>0. Then g_P divides y-x. In particular 0<|y-x|<g_P is impossible. If |y-x|<g_P, then x=y; when the segment lies on a positive unit Collatz cycle, its actual values then form a positive unit recurrent orbit of least odd period at most r. This is impossible if r is smaller than the least odd period of the original cycle. The same divisibility applies to a canonical R_B segment between ordinary integer anchors.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8698_segment_content_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8698_segment_content_consumer/_proof|_proof]]: An odd segment divisor consumes ordinary endpoint integrality.

***

The [proof](_proof.md) is a consumer of an endpoint comparison, with no assertion that every cycle supplies one. No replacement matching or denominator clearing is permitted in its unit-source application.


**Standing.** Author-recorded, tier 0; no independent review is claimed.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact full-word and segment replay]]. The exact witnesses and all required inputs are retained with that replay.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|general closure supplier]] remains open.
