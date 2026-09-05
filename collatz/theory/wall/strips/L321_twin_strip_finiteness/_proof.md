---
name: theory/wall/strips/L321_twin_strip_finiteness/_proof
desc: |
  Proof of L321 (twin-strip finiteness): the Lambda ledger by
  induction; the cap by positivity against the two sign-free strip
  legs (per-increment floor and lower edge) with the certified
  constant chain 3^306 < 2^485 => 3 L3 < 485/102; the general-q form
  verbatim; the +1 vacuity with the realized Lambda > x_0 witness;
  the off-critical drift of periodic words and the twin-cycle
  compliance exhibits.
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/strips/L321_twin_strip_finiteness/_proof

[[theory/wall/strips/L321_twin_strip_finiteness/_index|..]]

***

Notation as on the claim page: T_{q,s} with odd q >= 3 and
s in {+1, -1} (q = 3 unless said otherwise), parity word w, ones
count O_k, Lq = log2 q, delta_k = O_k Lq - k, centered strip
STRIP(B) with the exact integer test 2^{k-B} <= q^{O_k} <= 2^{k+B}
at integer width B. Note the twin map keeps positive integers
positive — for odd x >= 1, (qx - 1)/2 >= (q - 1)/2 >= 1, and for
even x >= 2, x/2 >= 1 — so every orbit point satisfies x_k >= 1.

**(i) The Lambda ledger.** Claim: for every T_{q,s}-orbit from
x_0 >= 1 and every k, 2^k x_k = q^{O_k} x_0 + s c_k with
c_k = sum_{j<k, w_j=1} q^{O_k - O_j - 1} 2^j >= 0. Induction on k;
at k = 0 the identity is x_0 = x_0 with c_0 = 0. An even step maps
x_k -> x_k/2, leaving O and c fixed: both sides double their power
of 2. An odd step maps x_k -> (q x_k + s)/2, so
2^{k+1} x_{k+1} = q (2^k x_k) + s 2^k = q^{O_k + 1} x_0 +
s (q c_k + 2^k): the accumulator updates c <- q c + 2^k (every
existing term gains one factor q as its "ones strictly after" count
grows by one, and the new term 2^k joins with exponent
q^0), matching the closed form at O_{k+1} = O_k + 1. Each summand
is nonnegative, so c_k >= 0. Dividing by q^{O_k}:
x_k = (q^{O_k}/2^k)(x_0 + s Lambda_k) with
Lambda_k = c_k/q^{O_k} = sum_{j<k, w_j=1} 2^j/q^{O_j+1}, a
nonnegative rational stream fed only at odd steps — an even step
adds nothing, an odd step at time j adds 2^j/q^{O_j+1} > 0 — hence
nondecreasing in k. Since 2^j/q^{O_j} = 2^{j - O_j Lq} =
2^{-delta_j} exactly, the increment at odd time j is
(1/q) 2^{-delta_j}. QED (i).

**(ii) The cap.** Let B >= 1 be an integer, s = -1, and let the
word of x_0 >= 1 lie in STRIP(B) up to time k. Three steps.

POSITIVITY. x_k >= 1 > 0 and q^{O_k}/2^k > 0, so the ledger factor
x_0 - Lambda_k is positive: x_0 > Lambda_k.

INCREMENT FLOOR. In-strip means |delta_j| <= B at every j <= k, so
each of the O_k odd-step increments of Lambda is
(1/q) 2^{-delta_j} >= (1/q) 2^{-B}, giving
Lambda_k >= O_k 2^{-B}/q. Integer form (q = 3):
O_k 3^{O_k - 1} <= c_k 2^B.

LOWER EDGE. The strip's lower edge at time k is
delta_k >= -B, i.e. O_k Lq >= k - B, so O_k >= (k - B)/Lq.
Certified rational form at q = 3: 485 O_k >= 306 (k - B), from
L3 < 485/306.

Chaining the three (the last two never read the sign; the sign is
consumed at exactly one point, the direction of the Lambda stream
in the positivity step):

x_0 > Lambda_k >= O_k 2^{-B}/q >= (k - B)/(q Lq 2^B),

hence k < q Lq 2^B x_0 + B. At q = 3 the display constant is
certified by one integer comparison: 3^306 < 2^485 gives
L3 < 485/306, so 3 L3 < 485/102 (the exact fraction identity
3 * 485/306 = 485/102), and k < (485/102) 2^B x_0 + B. QED (ii).

**(iii) General q.** Nothing in (ii) used q = 3 beyond the display
constant: the ledger (i) is general, the increment floor reads
(1/q) 2^{-B}, the lower edge reads Lq. So for every odd q >= 3,
every T_{q,-}-word of x_0 >= 1 in STRIP(B) to time k satisfies
k < q Lq 2^B x_0 + B. Certified enclosures for the display
constants, each one integer comparison: L5 < 137/59 by
5^59 < 2^137; L9 = 2 L3 < 485/153 by the same 3^306 < 2^485
certificate (9 = 3^2 makes L9 = 2 L3, and 2 * 485/306 = 485/153).
No enclosure is asserted for any other q. QED (iii).

**(iv) The +1 vacuity.** On s = +1 the ledger reads
x_k = (q^{O_k}/2^k)(x_0 + Lambda_k), and positivity of x_k asserts
x_0 + Lambda_k > 0 — true for free, since both terms are
nonnegative and x_0 >= 1. The collision that drives (ii) cannot
occur: no bound on Lambda_k, hence none on O_k or k, follows from
positivity. This is not merely formal: the event (ii) forbids on
the twin — Lambda_k > x_0 with the word still in-strip — is
realized on the plus sign at the very first opportunity. Take
x_0 = 1, q = 3, B = 2. The T_+-orbit is 1 -> 2 -> 1 -> 2 -> ...,
word 10101..., and at k = 5: O_5 = 3, the strip test
2^3 <= 3^3 = 27 <= 2^7 holds at k = 5 (and at every j <= 5), while
c_5 = 3^2 * 2^0 + 3^1 * 2^2 + 3^0 * 2^4 = 9 + 12 + 16 = 37 >
27 = x_0 * 3^{O_5}, i.e. Lambda_5 = 37/27 > 1 = x_0. The machine
evidence confirms the split at scale: in the exhaustive twin scans
no in-strip point ever reaches Lambda_k >= x_0, while the plus
windows ride uncapped (the q = 5 window's plus survivor at 275
steps against the twin's window maximum 29). QED (iv).

**(v) Periodic words drift; twin cycles comply.** Let a word be
eventually periodic with period word of m letters and o ones
(m >= 1). Over each period delta changes by exactly o L3 - m,
which is nonzero: o L3 = m would mean 3^o = 2^m, impossible by
parity for o, m not both zero. So |delta_k| grows linearly along
the periodic tail and the word exits every strip of every fixed
width — indeed every strip of width o(k). In particular no twin
cycle contradicts the cap; the two known small twin cycles make
the schedule concrete at q = 3.

The C5 cycle 5 -> 7 -> 10 -> 5 has period word (110): m = 3,
o = 2, drift +2 L3 - 3 per period (density 2/3), positive by
3^2 = 9 > 8 = 2^3.

The 17-cycle
17 -> 25 -> 37 -> 55 -> 82 -> 41 -> 61 -> 91 -> 136 -> 68 -> 34
-> 17 has m = 11, o = 7, drift +7 L3 - 11 = +0.0947... per period
(density 7/11), positive by the razor-thin margin
3^7 = 2187 > 2048 = 2^11. That thinness is exactly why the longest
ride in the exhaustive window happens where it does: x_0 = 67
(whose twin orbit enters the 17-cycle's near-critical regime)
stays in STRIP(2) for 119 steps — an order under its cap
(485/102) * 4 * 67 + 2 < 1277 — and at k = 120 the strip
test fails on the UPPER side (3^{O_{120}} > 2^{122}) while the
orbit value is alive: the exit is the word leaving the strip,
exactly as the theorem prices it, not value death. QED (v).

**Width monotonicity.** |delta_k| <= B for all k implies
|delta_k| <= B' for all k whenever B <= B': STRIP(B) is contained
in STRIP(B'). A ride of any centered strip of real width B' > 0 is
therefore a ride of STRIP(ceil(max(B', 1))), and the integer-width
cap of (ii)-(iii) bounds it; the theorem at integer B >= 1 caps
rides of every centered strip.
