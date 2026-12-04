---
name: theory/models_computation/moving_height_blocks/L9741_native_block_image/_proof
desc: |
  A geometric carry word and prime-power exponent lifting construct every allowable block endpoint.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9741_native_block_image/_proof

***

**Verification record.** Complete author-recorded argument. L9734 supplies
only the elementary multiplicative-order calculation; no conjecture or
external theorem is a premise.

Every actual odd endpoint has 2^a z=3n+1 on its last edge, so 3 does
not divide z. Endpoint 1 is attained by source 5.

Conversely, fix odd z>1 with 3 not dividing z. Choose t with
3^t>=z+2, and set C=3^t-2^t. Since C and z are units modulo 3^t,
the order 2*3^(t-1) of 2 gives an exponent class satisfying

\[
2^A z\equiv C\pmod {3^t}.
\]

For every sufficiently large A in that class,
x=(2^A z-C)/3^t is a positive odd integer. The geometric carry C
corresponds to the word (1,...,1,A-t+1). Reducing the affine equation
modulo 3 forces the last inverse edge to be integral. Subtract its carry
term and divide by 3; repetition gives every preceding inverse edge.
Each inverse value (2^a n-1)/3 is odd and greater than 1 when its odd
endpoint n>1. Each equation fixes its valuation because its endpoint is
odd. Thus this is the actual native word.

Since z<3^t and C>0, x<2^A. Since x tends to infinity with A,
eventually x>=2^(t-1), A>=t, and x>z. Thus
t-1<=floor(log2 x)<A, exactly the block clock for that word. It follows
that B(x)=z. No intermediate 1 occurs because its later odd endpoint is
z>1. The resulting unbounded family already descends in one block for
large A.

For computation, first solve the exponent modulo 2, then lift it one
base-3 digit at a time. Each added digit is chosen from {0,1,2}; the
order calculation guarantees a unique choice. Modular powers suffice even
when A is too large to form 2^A. The analogous construction modulo
5^t is used only as a native control check.
