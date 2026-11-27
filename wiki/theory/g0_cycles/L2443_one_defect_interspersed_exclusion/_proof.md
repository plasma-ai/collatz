---
name: theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_proof
desc: "Coupled terminal moduli, two certified logarithm approximants, and a complete inverse-row census."
tags: []
sources: []
created: 2026-10-27T14:52:14Z
updated: 2026-10-27T14:52:14Z
---

# theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_proof

***

Write R=sum r_j, S=sum s_j, K=2R+3S, A=3R+5S, and
Lambda=A log2-K log3>0. Put a=9/8, b=27/32, and
delta=1-a^R b^S=1-exp(-Lambda). The ordinary minimum census in
the evidence checks every odd start from 3 through 65535 by strict
forward descent. Thus the minimum m of the hypothetical cycle is at
least 65537. The word contains a one, so it is nontrivial.

Use two coordinates on the same source:

    u=x+5,                 v=5x-23=5u-48.

The literal block maps are

| block | u-coordinate | v-coordinate |
| --- | --- | --- |
| P | a u | a v+6 |
| P' | a u+1/4 | a v+29/4 |
| Q | b u+3/2 | b v |

A valley means a boundary immediately after a maximal Q run and before
the next P/P' run. Let u_* and v_*=5u_*-48 be the smallest valley
coordinates. All coordinates used below are positive.

## The coupled height bound

At the endpoint of Q^s, integrality of its two original endpoints gives
27^s dividing v. In particular v>=27^s. Across a complete preceding
run P^r Q^s, with or without its single replacement,

    v_new > a^r b^s v_old > b^s v_old.

Consequently, writing c=log32/log27 and moving backwards from a valley,

    log v_old < log v_new+s log(32/27) <= c log v_new.

Begin at v_* and apply this through the t original runs. Summing their
individual bounds s<=log v/log27 gives

    S <= (log v_*/log27) E_t,
    E_t=sum_(j=0)^(t-1) c^j.                         (1)

This couples all endpoint heights; it does not assume that they are
uniformly comparable to the minimum. Since 32^19<27^20,
c<20/19, and the exact rational sum through 64 terms is less than 512.
Also a^3 b^2>1, whereas a^R b^S<1. Thus R<3S/2 and K<6S.
Using 27>2^(9/2), (1) implies

    log_2 v_* > 9S/1024 > 3K/2048.                 (2)

P endpoints increase, Q endpoints decrease, and the intermediate states
inside P and Q exceed their starting boundary. The only possible dip is
the first state of P', (3x+1)/4>3x/4. Hence m>3(u_*-5)/4, and
v_*<(20/3)m. The
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|all-cycle
minimum bound]] gives, also when the displayed word is not primitive,

    v_* < 2^18435 K^(17/3).                         (3)

For K>=2^25, (2) contradicts (3). At K=2^25 the lower logarithmic
bound is 49152, whereas the upper is 18435+(17/3)25. The difference
is increasing thereafter, using log2>2/3. Therefore K<2^25.

## A forcing bound at one actual valley

Choose a cyclic cut at a valley where a prefix product of the complete
run slopes is minimal, including both the empty and full prefixes.
Every suffix product in that cut is at most one. A Q run contributes
(48/5)(1-b^s) in the u coordinate, multiplied by a later suffix of
slope at most one. Its contribution is less than 48/5. The unique
P' contribution is 1/4 times its suffix slope. That suffix is no
larger than the suffix beginning at its P-run start, since deleting
the earlier P factors divides by a power of a>1. It too is at most one.
The closed boundary equation at this actual cut therefore gives

    delta u_cut < (48/5)t+1/4,
    v_* < C/delta,             C=48t+5/4<=12293/4.  (4)

No ordering of the source's run heights has been assumed.

For any integers p,q>0 with d=q log3-p log2>0, positivity of Lambda
implies Aq-Kp>=1 and therefore

    Lambda >= (log2-Kd)/q.                         (5)

The evidence certifies the following two applications by rational series
intervals for log2 and log3:

| p | q | certified property |
| --- | --- | --- |
| 85137581 | 53715833 | 0<d<log2/2^26 |
| 50508 | 31867 | (log2-32768d)/q>1/80000, and d>0 |

The first row, K<2^25 and log2>2/3 give Lambda>1/(3q).
Since delta>Lambda/(1+Lambda), (4) gives

    v_* < (12293/4)(3q+1) < 2^39.

By (2), K>=32768 would force log_2 v_*>48. Thus K<32768.
The second row of (5) now yields Lambda>1/80000 and

    v_* < (12293/4)80001=983452293/4,
    65542 <= u_*=(v_*+48)/5 < 2^26.                (6)

This is a bound on one source valley. Other valleys and all interior
states can exceed 2^26; the finite check below follows them without a
height cutoff.

## Complete inverse rows, with no run-length cutoff

Every ordinary Q endpoint u is even and u=15 mod27. Write v=5u-48.
The Q row gives v=b^s v_peak, where u_peak is the end of the preceding
P/P' run. If its last block is P, then v_3(v_peak)=1, because
v_peak=(9v_before+48)/8. If the last block is P', then
v_3(v_peak)=0, because v_peak=(9v_before+58)/8. Thus, putting h=v_3(v),

    h=3s+1  or  h=3s.

An h equal to two modulo three is impossible, and otherwise s=floor(h/3)
is forced and must be positive. Recover exactly

    u_peak=(32^s(v/27^s)+48)/5.                    (7)

Let z=v_3(u_peak). The previous valley has v_3(u_old)=1.

- If z is odd, the run has no P'. Its length is forced to be
  r=(z-1)/2>=1, and u_old=8^r(u_peak/9^r).
- If z is even, write j=z/2. There are exactly j P blocks after P'.
  Remove them: u_after=8^j(u_peak/9^j). Then
  u_before=(8u_after-2)/9 must be a positive integer. Its 3-adic
  valuation must be odd, say 2i+1. There are exactly i P blocks
  before P', and u_old=8^i(u_before/9^i). The run is
  P^i P' P^j, with r=i+j+1.

Finally u_old must again be even, exceed five, and be 15 mod27. A failed
condition rejects that branch. A missing division is never rounded into
a possible source. These are the only possible previous runs with at
most one P'; the valuations determine the entire row. Every genuine
source row passes them. The evidence also replays all accepted rows as
literal ordinary odd steps, rather than relying only on the block maps.

## Complete finite boundary check

By (6), u_* belongs to the complete interval

    {u: 65542<=u<67108864, u=42 mod54}.

Its first element is 65544 and it contains 1241543 integers. For each,
apply the inverse row just derived. Reject if the row is impossible,
the previous valley is smaller than the starting valley, or a second
P' is encountered. A return to the start before rejection would be
retained as a possible cycle. No upper height bound is applied during
this walk. A step guard fails the checker if any start remains unresolved.

The exact complete result is:

| reason the walk ends | starts |
| --- | --- |
| an inverse row is impossible | 1239493 |
| a valley falls below the starting one | 2020 |
| a second P' is encountered | 30 |
| unresolved or closed | 0 |

Every walk ends within three accepted rows. The largest encountered
previous valley is 97482624, which exceeds the starting interval and
is deliberately retained. This excludes the possible minimum valley
of every source in the statement and completes the proof.

## Controls and limitations

The sign and multiplier enter the centers -5 and 23/5, the constants
48 and 58, the ordinary minimum census, and the consumed L2921 bound.
The positive 3x-1 cycles through 5 and 17 and the positive 5x+1 cycles
through 13 and 17 remain exact cycles in the evidence. Their rows are
not subjected to the 3x+1 parser.

Rational closure does not supply integral divisibility or the ordinary
3-adic valuation alternatives. Conversely, arbitrary finite ordinary
paths over these blocks do exist: their dyadic valuation cylinder and
the initial valley congruence combine by the Chinese remainder theorem.
The evidence constructs and reverses long examples, including a single
P', with original and inserted vertices intact. Thus the finite census
does not assert a uniform bound on inverse-path length, and does not
contradict arbitrary unclosed continuations. No nesting or normalized
path-order assertion is used. Unbounded t has the exact rows and (1),
but lacks the finite minimum-valley bound (6).
