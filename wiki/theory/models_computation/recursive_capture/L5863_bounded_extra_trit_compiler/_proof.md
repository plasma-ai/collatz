---
name: theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/_proof
desc: "Exact author argument and scope for L5863."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/_proof

***

Suppose a tail uses at most s>=1 extra divisions and is the first capture.
For all nonnegative integer inverse states, w_next>=w on P and U and
w_next=(2/3)w on V. Combining this with (P3) and m+1<=n gives

    2^(a+s) < 3^s.                                     (P4)

So a has a finite bound independent of packet length, and (P1) bounds y
by (7*2^a-1)/3. For a fixed actual t, membership of a candidate y is decidable
by following its native trajectory until it reaches 2, repeats a state,
or has more than 2t counted o/u steps. Strings of native p steps strictly
decrease a positive y, so this bounded-count test terminates. For a uniform
all-t catalogue, an unresolved native trajectory must remain unresolved.
The finite catalogues reported here completed every relevant trajectory;
their other cycles were observed explicitly, never assigned by default.

For n>=s3^s every first numerical capture has strict total slope

    lambda=2^(a+e_tail)/3^f_tail <1.                    (P5)

Indeed all earlier actual tail states are >=n. P and U multiply x by at
least their slopes, while V multiplies by (2/3)(1-1/(2x)). Hence the endpoint
is at least lambda*n*(1-1/(2n))^s. If lambda>1, its integer numerator gives
lambda>=1+3^(-s), and Bernoulli's inequality gives an endpoint strictly
above n when n>=s3^s. Equality lambda=1 requires a=e_tail=f_tail=0 and
returns n. Thus it cannot be the first capture.

For each retained transfer, (P5) bounds every tail's binary cost; every
P depth is therefore covered by a finite exact query. Tail guards depend
only on n mod 3^s, since B_y is an integer affine map. The state compression
keeps the least e at fixed (divisions,residue); a larger e cannot improve
the strict slope or change the remaining guards. `tail_search` exhausts
this finite query or reports its cap explicitly. It does not silently
discard an offset-relevant numerical query below the stated size bound.

For completeness in the other direction, a strict-slope guarded tail has
m+1=gamma(B_y(n)+1)-D=lambda(n+3)-gamma*y-D with D>=0 and y>=2.
Thus m<lambda*n+3lambda-1<n-n/3^s+2. For s>=2 and n>=s3^s this is
strictly below n. When s=1, (P4) forces a=0 and (P1) forces y=2;
then m+1<=lambda(n+1)<n+1. Thus a strict-slope output really captures
throughout the stated size domain, even after the residue compression.

This is a complete inner query for fixed extra depth s and actual packet
length t, including all inverse words before and after the balanced cut.
It does not bound the extra depth needed for a successful capture.
