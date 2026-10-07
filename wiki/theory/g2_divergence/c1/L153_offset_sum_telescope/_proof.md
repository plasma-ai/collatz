---
name: theory/g2_divergence/c1/L153_offset_sum_telescope/_proof
title: Proof of L153 (offset sum telescope)
desc: |
  Proof of L153 (offset sum telescope): backward chains and their
  determined exponents (chains = reversed orbits of the forward odd
  map), the one-line telescoping product, the 2-3 lattice dichotomy
  (closed or 3-power tail) via exponentiation plus oddness and
  fertility, the explicit -1 relations and both-sign tails in full
  integer arithmetic, and the closed-nonroot <-> nontrivial-cycle
  equivalence on the +1 side; remarks on value transport, sign
  asymmetry, and the exact-cover reading.
tags: []
sources: []
created: 2026-07-23T21:29:56Z
updated: 2026-10-07T20:38:14Z
---

# Proof of L153 (offset sum telescope)

***

The statement is in [_index.md](_index.md). Everything used is
defined and proved here.

## 1. Setting

Fix a sign eps in {+1, -1}. A **backward chain** of the 3n + eps
system is a sequence u_1, ..., u_{L+1} (L >= 1) of odd positive
integers with

    u_{i+1} = (2^(m_i) u_i - eps) / 3

for integers m_i >= 1, integrality required. The **height** is
A = sum_{i=1..L} m_i. The **offset** of a branch (u, m) is
theta_eps(u, m) = log2(1 - eps 2^(-m)/u), and the **offset sum** of a
chain is sum_{i=1..L} theta_eps(u_i, m_i). A real number is **on the
2-3 lattice** iff it lies in the additive group Z + Z log2 3.

Three structural remarks, each used below.

**(S1) The exponent is determined.** The chain relation rearranges to
2^(m_i) u_i = 3 u_{i+1} + eps. Since u_i is odd, m_i is the 2-adic
valuation of the right side and u_i its odd part:
m_i = v2(3 u_{i+1} + eps) and u_i = (3 u_{i+1} + eps)/2^(m_i). (The
right side is even -- 3 u_{i+1} is odd, plus or minus 1 is even -- so
m_i >= 1 always holds.) Consequently, read backwards a chain is
exactly an orbit of the **forward odd map**

    f_eps(w) = (3w + eps) / 2^(v2(3w + eps))

on odd positive integers: u_i = f_eps(u_{i+1}) for every i. A chain
is **closed** iff u_{L+1} = u_1; closed chains are exactly the cycles
of f_eps.

**(S2) No backward step leaves a multiple of 3.** If 3 | u, then for
every m >= 1 we have 2^m u == 0 (mod 3), while integrality of
(2^m u - eps)/3 requires 2^m u == eps == +-1 (mod 3). So a member
divisible by 3 has no successor: it can only be the endpoint
u_{L+1}. Call an endpoint **sterile** if 3 | u_{L+1} and **fertile**
otherwise; a chain is extendable iff its endpoint is fertile. A
sterile endpoint has no successor by the above; a fertile endpoint u
has one, since 2^m == 2, 1 (mod 3) for m = 1, 2, so 2^m u == eps
(mod 3) holds with m = 2 for u == 1 and m = 1 for u == 2 (mod 3) when
eps = +1, and with m = 1 for u == 1 and m = 2 for u == 2 when
eps = -1; the successor (2^m u - eps)/3 is then an integer, positive
since 2^m u - eps >= 1, and odd since 2^m u - eps is odd. In
particular 3 does not divide u_i for any i <= L.

**(S3) Roots.** Both signs have the closed relation at 1:
f_{+1}(1) = 4/4 = 1 (backward: 1 -> 1 with m = 2, since
(2^2 * 1 - 1)/3 = 1), and f_{-1}(1) = 2/2 = 1 (backward: 1 -> 1 with
m = 1, since (2 * 1 + 1)/3 = 1). Since 1 is a fixed point of f_eps,
a closed chain containing the value 1 is constant: call these the
**root** relations, and a closed chain **non-root** iff u_1 != 1
(equivalently no member is 1).

## 2. Telescoping (a)

**Claim (a).** Along any backward chain,

    prod_{i=1..L} (1 - eps 2^(-m_i)/u_i) = 3^L u_{L+1} / (2^A u_1).

*Proof.* For each i, the chain relation 3 u_{i+1} = 2^(m_i) u_i - eps
gives

    1 - eps 2^(-m_i)/u_i = (2^(m_i) u_i - eps) / (2^(m_i) u_i) = 3 u_{i+1} / (2^(m_i) u_i).

Multiplying over i = 1..L, each u_{i+1} in a numerator cancels the
u_{i+1} in the next factor's denominator, leaving
3^L u_{L+1} / (2^A u_1). QED.

Taking log2 of both sides:

    sum_{i=1..L} theta_eps(u_i, m_i) = L log2 3 - A + log2(u_{L+1}/u_1).

The offset sum is the value transport: the deviations of the affine
cuts from their pure-lattice positions record exactly the ratio of
endpoint values measured against the 2-3 lattice.

## 3. The lattice dichotomy (b)

**Claim (b).** The offset sum is on the 2-3 lattice iff
u_{L+1} = 3^a u_1 for an integer a >= 0 (necessarily
a = v3(u_{L+1})). In particular: if the endpoint is fertile,
on-lattice iff closed; and the non-closed on-lattice chains are
exactly those ending at u_{L+1} = 3^a u_1 with a >= 1 (a sterile
endpoint -- a **3-power tail**).

*Proof.* By (a) the offset sum is L log2 3 - A + log2(u_{L+1}/u_1),
and Z + Z log2 3 is a group containing L log2 3 - A, so the sum is on
the lattice iff log2(u_{L+1}/u_1) is, i.e. iff
log2(u_{L+1}/u_1) = s + a log2 3 for integers s, a. Exponentiating,
that says exactly u_{L+1}/u_1 = 2^s 3^a. Both endpoints are odd, so
the reduced fraction u_{L+1}/u_1 has odd numerator and denominator
and its 2-adic valuation is 0; hence s = 0 and u_{L+1} = 3^a u_1. By
(S2), 3 does not divide u_1 (u_1 has a successor since L >= 1), so
a < 0 would make u_1 = 3^(-a) u_{L+1} divisible by 3 -- impossible;
thus a >= 0, and v3(u_{L+1}) = a + v3(u_1) = a. Conversely, if
u_{L+1} = 3^a u_1 then the offset sum is
(L + a) log2 3 - A, on the lattice.

For the two displayed cases: a = 0 means u_{L+1} = u_1, a closed
chain (whose endpoint equals u_1, fertile by (S2)); a >= 1 means
3 | u_{L+1}, a sterile endpoint, so the chain is non-closed (a closed
chain has fertile endpoint) and terminates there by (S2). If the
endpoint is fertile then a = v3(u_{L+1}) = 0 is the only
possibility, so on-lattice iff closed. QED.

Note the one-way implication inside (b): every closed chain is
on-lattice (ratio 1, sum = L log2 3 - A), so "closed on-lattice
relation" and "closed relation" are the same thing.

## 4. Explicit relations on the -1 side (c)

All arithmetic is exact and displayed. In the eps = -1 family the
backward step is u_{i+1} = (2^(m_i) u_i + 1)/3.

**Root.** 1 -> 1 with m = 1: (2 * 1 + 1)/3 = 1. Offset
theta_{-1}(1, 1) = log2(3/2) = log2 3 - 1. (Mirror root on the +1
side: 1 -> 1 with m = 2, offset log2(3/4) = log2 3 - 2. The
value-pin at 1 exists on both signs.)

**The {5, 7} cycle.** 5 -> 7 -> 5 with m = (2, 1):
(2^2 * 5 + 1)/3 = 7 and (2 * 7 + 1)/3 = 5. Product:

    (1 + 1/20)(1 + 1/14) = (21/20)(15/14) = 9/8,

matching (a): 3^2 * 5 / (2^3 * 5) = 9/8. Offset sum 2 log2 3 - 3.

**The 17-cycle.** Odd members 17, 91, 61, 41, 55, 37, 25 with
heights m = (4, 1, 1, 2, 1, 1, 1), closing back to 17:
(2^4 * 17 + 1)/3 = 91, (2 * 91 + 1)/3 = 61, (2 * 61 + 1)/3 = 41,
(2^2 * 41 + 1)/3 = 55, (2 * 55 + 1)/3 = 37, (2 * 37 + 1)/3 = 25,
(2 * 25 + 1)/3 = 17. Here L = 7, A = 11, and by (a) the product is
3^7 * 17 / (2^11 * 17) = 2187/2048; offset sum 7 log2 3 - 11.

**Tails exist on both signs.** Three non-closed on-lattice chains,
each an instance of (b) with a >= 1:

- +1 side, 1 -> 5 -> 3 with m = (4, 1): (2^4 * 1 - 1)/3 = 5,
  (2 * 5 - 1)/3 = 3 = 3^1 * 1. Product 3^2 * 3/(2^5 * 1) = 27/32.
- +1 side, root-free: 5 -> 53 -> 35 -> 23 -> 15 with
  m = (5, 1, 1, 1): (2^5 * 5 - 1)/3 = 53, (2 * 53 - 1)/3 = 35,
  (2 * 35 - 1)/3 = 23, (2 * 23 - 1)/3 = 15 = 3 * 5. Product
  3^4 * 15/(2^8 * 5) = 243/256.
- -1 side, 1 -> 3 with m = 3: (2^3 * 1 + 1)/3 = 3 = 3^1 * 1.
  Product 3 * 3/(2^3 * 1) = 9/8 -- the same lattice value as the
  {5, 7} cycle, so lattice values do not distinguish closed
  relations from tails.

## 5. The +1 side (d)

**Claim (d).** A non-root closed relation in the eps = +1 family is
equivalent to a nontrivial cycle of the 3n + 1 odd map f_{+1}.

*Proof.* By (S1), closed chains of the +1 system are exactly the
cycles of f_{+1}, and by (S3) the non-root ones are exactly those
avoiding the fixed point 1 -- the nontrivial cycles. QED.

No claim is made about either side of this equivalence: the
existence question is exactly the no-nontrivial-3n+1-cycles
conjecture. The evidence runs a finite search box (no non-root
closed +1 relation with least odd member <= 10^6 within 40 odd
steps) together with a control -- the same box on the -1 side
returns exactly the known cycle member sets {1}, {5, 7} and
{17, 25, 37, 41, 55, 61, 91} -- so the search demonstrably has
teeth. The literature's verified cycle-free ranges vastly exceed
this box; neither is load-bearing for the claim.

## 6. Remarks

1. **What the offsets are.** Identity (a) names the affine offsets
   as the value-transport channel of the backward tree: a cut family
   with its offsets deleted (pure lattice) forgets u_{L+1}/u_1. This
   is the mechanism behind the per-depth failure of pure-lattice
   coarsenings proved by L152: no fixed circle partition by 3-power
   cuts expresses the additive -eps of the inverse map.
2. **Sign asymmetry lives in closed-chain structure, never in
   values.** The -1 family has explicit non-root closed relations
   (section 4); a +1 counterpart is exactly a nontrivial 3n+1 cycle
   (section 5). Tails exist on both signs and carry no contrast, and
   a single lattice value (2 log2 3 - 3) arises on the -1 side both
   from a cycle and from a tail. So any bijection of the two
   one-generation cut families preserving chain structure and offset
   sums modulo the lattice would have to mint a +1 counterpart for
   each -1 closed relation -- its existence in full is
   conjecture-equivalent.
3. **Exact-cover reading.** Along chains with fertile endpoints,
   cycles are the only on-lattice relations the cut family admits;
   the non-fertile exceptions are completely classified 3-power
   tails, recognizable from the endpoint alone (u_{L+1} = 3^a u_1,
   a = v3(u_{L+1}) >= 1). Exact-cover bookkeeping built on these
   offsets therefore never closes accidentally: every on-lattice
   certificate is a cycle certificate or a labeled tail.
