---
name: theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_proof
desc: "Proof of L9003."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_proof

***

A primitive word starts with an odd step, since an even first prefix
has coefficient 1/2. For a word of length greater than one, comparing
its endpoint with its first prefix gives lambda_W<3/2. The one-letter
word 1 has coefficient 3/2. Writing T_W(n)=(P n+B)/Q gives
P>Q and B>0. Hence z>n for positive n. Every path consists of
strictly increasing positive integers, so its length is at most z-1.
Taking the last edge proves the recurrence, with the empty path
accounting for vertices without a predecessor.

Follow the actual original through a live time u. Start t_0=0 and
let t_(j+1) be the minimizer of lambda_v over t_j<v<=u. Continue
until reaching u. Coefficients at different times cannot tie, since
3^a=2^b with integer a,b forces a=b=0. Each selected coefficient
is greater than the previous one: at the first selection every
nonempty live prefix is greater than one, and at later selections
the previous point was the strict minimum of its remaining suffix.
Every proper nonempty prefix within a selected interval has larger
coefficient than that interval's endpoint. These are therefore literal
primitive edges. Their N vertices increase, N<=D(x_u), and

    lambda_u=product_j(lambda_(t_(j+1))/lambda_(t_j))
              <=(3/2)^N<=(3/2)^D(x_u).

This keeps the actual selected states, all admission, and the endpoint.
The recurrence's mathematical definition does not decide every hitting
time at arbitrary height. A finite complete computation must separately
certify its stopping and arithmetic bounds.

At the native negative cycle -5,-7,-10, the word 110 has multiplier
9/8 but returns to -5; the strict positive-integer order fails. For
multiplier five the primitive cap is 5/2, not 3/2.
