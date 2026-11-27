---
name: theory/models_computation/source_elimination/L5491_stalled_burst_companion/_proof
desc: "The exact forty-letter prefix, an adjacent-height fold, original-rank eligibility and the absence of earlier rank descent."
tags: []
sources: []
created: 2026-10-27T04:20:00Z
updated: 2026-10-27T04:20:00Z
---

# theory/models_computation/source_elimination/L5491_stalled_burst_companion/_proof

***

Write T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x.
The letters E and O assert these actual parities. For positive x,
let rho(x) be the rank of its odd part: if the odd part plus one is
2^J 3^s w with gcd(w,6)=1, its rank is 2^(J+s) w.

Use the variables and hypotheses of the [statement](_index.md).
The defining equation for v gives K=23 mod32 and v3(v)=1.
Also n is divisible by three, so rho(n)=n+1=2^36 K-4.
All values below are positive integers on their stated guards.

## The literal prefix and eligible companion

The first thirty-six source letters are (OOE)^12. Their endpoint is
3^24 K-5. The guard K=23 mod32 then gives the four letters EOEO,
with values

    (3^24 K-5)/2,
    (3^25 K-13)/4,
    (3^25 K-13)/8,
    z=(3^26 K-31)/16=2^k v-1.

These are respectively odd, even, odd and odd. Thus z occurs at
the actual original clock40. Set

    p=(z-1)/2=2^(k-1) v-1.

Since v3(v)=1,

    rho(p)=2^k v/3=(3^25 K-5)/16.

The inequality rho(p)<rho(n) is equivalent to
(2^40-3^25) K>59. It holds for every positive K, since
2^40-3^25>59. This checks the original threshold; it does not
replace it by the rank of z.

## The adjacent-height merger

The actual odd runs from z and p have lengths k and k-1. Their
endpoints are respectively 3q-1 and q-1. Since q=7 mod8,

    3q-1 --E,E--> (3q-1)/4,
      q-1 --E,O--> (3q-1)/4.

The endpoint is positive odd. Including the original forty-letter
prefix gives clocks k+42 and k+1 and the two words in the statement.
The merger identity already holds when q=3 mod4; the stronger
q=7 mod8 guard makes the rank comparison at this endpoint exact.

This is the same elementary fold as the
[adjacent-height identity](../../../../research/models_computation/recursive_source_guards/_guard_closure.md).
The new implication is its original-rank eligibility on this source
guard, not a new identity for adjacent heights.

## No earlier forward rank payment

For 0<=s<=11 put

    R_s=2^(36-3s) 3^(2s) K-4.

At clocks 3s and 3s+1 the source rank is R_s. At clock3s+2 for
0<=s<=10 it is R_(s+1). These assertions follow by removing the
single even factor at the internal E and the single ternary factor
at the preceding odd value plus one. For the final packet and its
four-letter continuation the remaining exact ranks are

    clocks35,36,37:  3^23 K-1,
    clocks38,39,40:  (3^25 K-5)/8.

Here K=23 mod32 gives the required valuations, and the displayed
nonconstant numerators have the indicated exact ternary valuations.
The first ranks are at least R_0 because 9/8>1. The remaining
ranks exceed R_0 because 3^23>2^36 and 3^25>2^39.

During the odd run from z, the rank stays (3^25 K-5)/8 until the
first even value. At that value, 3q-1, and its two even successors,
the rank is

    rho((3q-1)/4)=(q+1)/2.

Indeed q=7 mod8 gives v2(3q-1)=2, and 3 divides q, so the odd
endpoint plus one has exactly one factor of three. Substitution of
K=(2^(k+4) v+15)/3^26 gives

    2*3^26 * ((q+1)/2-rho(n))
      = (3^(k+25)-2^(k+41)) v +9*3^26-30*2^36 > 0.

Both terms are positive for k>=6; the first follows from
3^31>2^47 and increases by a factor 3/2 in the coefficient ratio.
This accounts for every original source clock through the merger.

## Nonempty guards and controls

For any k>=6 let d be the odd residue 7*3^(1-k) modulo8. Choose

    K=(15+2^(k+4) d)*(3^26)^(-1) mod2^(k+7),
    K=2 mod3.

The moduli are coprime. Every sufficiently large positive member
has the required positive v and q=7 mod8, giving infinitely many
originals for each k. One may additionally impose K=9 mod11;
this retains the prime-eleven interface from which the switch arose,
but is not needed for the theorem.

For example k=6, K=209207 gives

    n=14376595569508347,       p=16618003885850783,
    rho(n)=14376595569508348, rho(p)=11078669257233856.

The merger is 94644725256134543 at clocks48/7, with no earlier
source rank decrease. The companion is larger as an integer.

The argument uses the literal plus-three +1 branch. All originals
are 3 mod4, so their OO entry fails under either native 3x-1 or
5x+1: each first image is even. No control source passes this
guard, and no control-cycle mass is absorbed. The proof concerns one
positive original and an actual finite merger; it makes no inference
from a compatible infinite adic branch or from cylinder weights.
