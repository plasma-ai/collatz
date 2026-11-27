---
name: theory/g0_cycles/L10817_complete_integer_carry_graph/_proof
desc: "Positive same-count native cycles have canonical integer carry representatives in a finite deterministic source-clock graph."
tags: []
sources: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T03:54:00Z
---

# theory/g0_cycles/L10817_complete_integer_carry_graph/_proof

***

For a positive word e define the cyclic operator

    (L_e U)_i=2^e_i U_(i+1)-3U_i.

Its determinant, up to sign, is D. Iterating the recurrence once expresses
each solution coordinate as a positive weighted sum of the forcing
coordinates divided by D. Consequently L_e is invertible and its inverse
is entrywise positive when D>0. In particular L_e x=c*1.

For a one-lap closed graph path put h_i=v2(U_i) and y_i=U_i/2^h_i.
Every y_i is a positive odd integer. The retained edge gives

    2^(e_i+h_(i+1)-h_i)y_(i+1)=3y_i+c.

The right side is a positive even integer, while y_(i+1) is odd.
Thus f_i=e_i+h_(i+1)-h_i is its positive 2-adic valuation. The seam
makes the height differences telescope, so sum f_i=A. These are all the
actual odd rows of the native target, including its seam.

Conversely let f have K positive letters, total A, and positive odd integer
native solution y. Let B_e(i),B_f(i) be the two prefix sums and
d_i=B_f(i)-B_e(i). Since the nonnegative excess prefixes of both words
have total b=A-K, the difference d_j-d_i lies between -b and b for any
cyclic interval from i to j. Therefore osc(d)=max d-min d<=b. Set

    h_i=d_i-min d,                 U_i=2^h_i y_i.

Then L_e U=c2^h. Applying the positive inverse to
c*1<=c2^h<=c2^b*1 proves x_i<=U_i<=2^b x_i. Oddness gives
v2(U_i)=h_i, so all vertices and edges occur in the graph. The valuation
differences determine h up to an additive constant, and min h=0 fixes
that constant uniquely. This proves the stated normalized bijection.

Forcing all intermediate phases to be integral leaves no branch choice:
the valuation and successor of an actual U are determined. At c=1 put
k_i=U_i-x_i and subtract the source row. The claimed bounds and recurrence
follow immediately. At c>1 this subtraction does not give an arbitrary
integer k in U=x+ck; imposing U=x modulo c is an additional restriction,
not part of the complete graph.

There is also a useful source-first sufficient constructor. Given an
integer a and cyclic integers k_i, impose

    a+2^e_i k_(i+1)-3k_i=2^h_i,    h_i>=0,
    f_i=e_i+h_(i+1)-h_i>=1.

Then U_i=ax_i+ck_i satisfies L_e U=c2^h, hence U>0. The prospective
target y_i=U_i/2^h_i is dyadic. Its closed f-recurrence also expresses
it as c*rho_i(f)/D, with odd D. A rational with both a power-of-two
denominator and an odd denominator is integral. The numerator and D are
odd, so each y_i is odd. This proves full native admission directly from
the coupled carries; no target-admission predicate was assumed.

At ordinary forcing, changing the anchor from a to a' changes
k_i to k_i+(a-a')x_i, an integer gauge preserving U, its forcing and its
target. Thus varying anchors is not by itself an ordinary construction.

**Verification record.** The argument is author-recorded and uses no
unproved external premise. Exact bounded dictionaries, escape examples,
signed/multiplier controls and literal target reconstructions are retained
in the linked research evidence. They do not establish existence of a
strict ordinary one-lap path.
