---
name: theory/g0_cycles/L8700_unmatched_content_supplier/_refutation
desc: "All proper segments of the unit rational 17-cycle fail the proposed strict comparison."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8700_unmatched_content_supplier/_refutation

The positive integer $3x+5$ cycle through 187 has odd exponent word

$$
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
$$

Divide every value by five. This gives one connected literal unit
rational cycle with minimum $187/5>5$ and 17 distinct odd rational
values. There are $17\cdot16=272$ proper oriented physical segments.
Exact evaluation gives for all of them

$$
\frac{|y-x|}{\gcd(C_P,2^s-3^r)}\geq\frac65.
$$

Equality occurs at zero-based start index zero and length five, where
the content is 211. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|replay]]
reconstructs the entire native cycle, divides it by five, and checks
every segment.

The cycle has odd least period 17 and cannot have the even-period
opposite-anchor matching required by the actual $R_B$ construction.
It therefore refutes only the statement without that premise.
Its native integer forcing-five form also survives all segment
divisibility checks with the full forcing retained.
