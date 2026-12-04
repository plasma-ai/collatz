---
name: theory/models_computation/source_elimination/L10010_relative_bank_coverage/_proof
desc: "A finite bank of originally affordable native donors yields recurrent one-sided and subcritical growth-rate payment consumers; the required upper bounds remain open."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10010_relative_bank_coverage/_proof

***

## Original affordability and exact transport

The head 2^B-1 has canonical rank 2^B<R. Its first B native letters
are O, ending at 3^B-1: before the last step its value is
3^i*2^(B-i)-1, an odd positive integer. By H(R) each donor eventually
lies in {1,2}. The bank is nonempty and finite, so one finite time works
for all donors simultaneously. No bound on that time is assumed.

With d=B-A the initial relative constant is 10*3^d-1 for d>=0 and
10-3^(-d) for d<0. Both u and v are odd. Native source parity p forces
donor parity q=p xor (c mod 2). The exact unnormalized update is

    u'=u*3^p,  v'=v*3^q,
    c'=(3^(p+q)*c+u*3^p*q-v*3^q*p)/2.

Cancel their common power of 3 to recover the normalized coefficients.
The current integer relation proves both integrality and normalization;
the cancellation never changes the original source, donor, or price.

## Recurrent one-sided cover

After all donors lie in {1,2}, the relation gives x_t<=F_B(t) for
every B. At any later time with min F_B<R-1, the inequality
rho(x_t)<=x_t+1<R proves payment. Such a time exists under the stated
recurrent premise, contradicting unpaid continuation. Since F_B<=3H_B,
the bounded-height sufficient condition follows. The minimizing donor
may change at every clock; affordability and finiteness of the entire
frozen bank are what justify this, rather than a new induction at each
switch.

## Growth-rate consumer

If the source never pays and R>=34, then rho(x_t)>=R and x_t>=33.
Let a=100/33. Each odd source step multiplies by at most a/2 and
each even step by 1/2, so

    1 <= x_t <= x_0*2^(-t)*a^(o_t).

The exact inequality 100^5<256*33^5 gives a<2^(8/5), whence

    o_t >= (5/8)*(t-log2 x_0).

Every donor, once in {1,2}, has alternating E and O. Hence
o_(B,t)<=t/2+C_B for some finite C_B. Consequently

    e_B(t) <= -t/8+(B-A)+C_B+(5/8)*log2 x_0.

The finite bank supplies one constant C valid for all B. For all large t,
all e_B are negative and min H_B(t)>=3^(t/8-C). This contradicts
min H_B(t)<=K*3^(gamma*t) at unbounded times when gamma<1/8.

## What this does and does not supply

This is a conditional consumer. No upper bound on the relative bank is
proved. For the L5511 progression, gamma=1/9 and K=A^32 is a concrete
open sufficient target; the stronger bounded cap passed twelve finite
fixed-original sub-bank tests. The full original-priced supplier still
needs arbitrary-original entry and universal payment. This claim does not
assume finite floor crossing or positive original carry.

The settled-source estimate is not an early-time identity. Before the
donors settle, x=3^A-10 and z=3^(A-1)-1 give 3z=x+7 with H=7,
although x>3H for A>=4. The twelve finite tests concern this earlier
regime, not the arbitrarily-late premise. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment analysis]]
retains this distinction and actual exits of cheap positive-carry donors.
No obstruction to every early joint-bank construction follows from the
settled calculation.

The identities generalize to odd multiplier a and sign epsilon by
replacing 3 by a and multiplying the additive numerator term by epsilon.
They do not prove generic payment. For 3x-1, source 5 on 5,7,10 and
donor 1 give, at clocks 3n, e=n and c=1-5*3^n. The correct donor ceiling
is 1 and (u-c)/v=5; the donor odd frequency is 1, invalidating the
half-frequency step. For 5x+1, source 13 and donor 1 give at clocks
35n e=-n and c=5^n-13. With donor ceiling 8 the bound is 13+7*5^n.
The native multiplier and frequency comparison are different. Neither
control obtains descent. Positivity, integrality, the unchanged bank,
and the specific 3x+1 terminal cycle are all used in the consumer.
