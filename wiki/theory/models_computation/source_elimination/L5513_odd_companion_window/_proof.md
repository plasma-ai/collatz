---
name: theory/models_computation/source_elimination/L5513_odd_companion_window/_proof
desc: "Exact short-window rank separation, odd normalization and the long-even-run exception."
tags: []
sources: []
created: 2026-10-28T00:05:00Z
updated: 2026-10-28T00:05:00Z
---

# theory/models_computation/source_elimination/L5513_odd_companion_window/_proof

***

All claims here have author standing. Use the definitions on the owning
card and put Y=3^A. The
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|original progression theorem]]
gives integral positive n, its terminal checkpoint Y-10, and

    2^(N-3)<R<2^N,   2^(A+3)<R.

The canonical rank uses the odd part. For example rho(4)=rho(1)=2;
the raw expression (4+1)(2/3)^v3(5)=5 is not its rank.

## Odd companions

Write the source endpoint as (3^o*Y+c)/2^t, and the companion endpoint
as (3^p*m+c_m)/2^q. For a word starting with constant c_0, an odd
letter at index i replaces c_i by 3*c_i+2^i; an even letter leaves it
unchanged. Thus |c|<=11*3^t-2^t and 0<=c_m<=3^q-2^q. Equality of
endpoints implies

    2^t*3^p*(m+1)=2^q*3^o*Y+E,
    E=2^q*c+2^t*(3^p-c_m),   |E|<13*6^(t+q).

Put u=t+q and lambda=log_3(3/2). The exact integer inequalities

    3^53>2^84,   3^63<2^100,   6^100<2^259

give log_2(3)>84/53, lambda<37/100 and log_2(6)<259/100.
In particular |E|<3^A/2 for u<=N/35 on the stated progression:
log_2|E|<4+259N/3500, whereas
log_2(3^A/2)>(2N/3+2)*84/53-1. The latter exceeds the former
already at the least N and their difference increases with N.

If E is nonzero, its ternary valuation is below A. Comparing valuations
in the endpoint equation gives v3(m+1)=v3(E)-p. Since m is odd,

    rho(m)>=(m+1)*(3/2)^p*|E|^(-lambda),
    m+1>=2^(q-t-1)*Y/3^p,
    rho(m)>=Y*2^(-t-1)*(13*6^u)^(-lambda).

The last inequality uses p<=q. As log_2(13)<4 and t<=u<=N/35,

    log_2 rho(m)
      > N+(12101/18550000)*N+914/1325
      > N.

This contradicts rho(m)<R<2^N. Therefore E=0. Unique factorization
now gives

    m+1=2^(q-t)*3^(A+o-p).

Odd positive m forces g=q-t>=1; integrality forces k=A+o-p>=0.
Its first g native letters are odd, ending at 3^(k+g)-1. The remaining
t letters have p-g odd letters. For d=k+g-A=o-(p-g) we have
-t<=d<=t, rho(m)=2^(A+d), and the remaining word has precisely the
source's coefficient and constant. The simpler odd original
b_d=2*3^(A+d-1)-1 reaches the same head in one letter and the meeting
in t+1 letters. This is an affine identity, not only a numerical meeting
at one chosen exponent.

## Source checkpoints and even companions

At an odd source checkpoint x_t, apply the nonzero-error calculation
with q=p=c_m=0. Here E=c+2^t. At t=0 it is -9. At t>=1, E=0
would make x_t+1=3^(A+o)/2^t an integer, impossible. Hence
rho(x_t)>2^N>R for every odd checkpoint with t<=N/35.

For an even x_t, its rank is the rank of the next odd checkpoint,
at t+v2(x_t). If that clock is at most W=floor(N/35), it too is
controlled. Thus any possible rank decrease within the window belongs
to an even run extending beyond W. This is an explicit unexcluded case,
not a claim that such a decrease occurs. A known odd checkpoint s with
T<=s<=W excludes this exception at every earlier clock t<=T.

Finally write an arbitrary positive companion as m=2^h*m_odd.
If q>=h, its meeting normalizes to the odd companion with clock q-h.
If q<h, then x_t is still in that initial even run and has the same
canonical rank as m. These are exhaustive alternatives.

The unrestricted normal-form statement for all positive m is false.
The native clock-226 identity in
[[theory/models_computation/source_elimination/L5514_terminal_window_guards/_index|L5514]]
on j=0 has b=2*3^(A-4)-1 and T^227(b)=x_226. Its even alias
m=2b has rho(m)=2^(A-3)<R and T^228(m)=x_226, well within the
window. Yet m+1=4*3^(A-4)-1 is odd, greater than one and 2 modulo3,
so cannot be 2^g*3^k with g,k nonnegative. This example is not used
in the proof of the positive theorem.

## Exact finite compiler and scope

For source clocks at most T, enumerate d=-T,...,T and generate the
native word of 3^(A+d)-1 from its residue modulo2^(T+1). Carry its
odd count p and constant c'. A match is exactly d+p=o and c'=c.
All in-window exponents are eligible in this family, because
A-T>1 and A+T<N-3 for T<=N/35. Modular powers for successive d
come from successive multiplication by3. This uses O(T^2) arithmetic
state updates on O(T)-bit integers, plus modular initialization; it is
not a quadratic bit-complexity assertion.

The odd theorem proves the compiler's local completeness for smaller
original ranks. The even-run exception remains explicit. It gives no
bound on the first paying clock of an arbitrary fixed original.

The argument uses the positive integer source, its actual valuations,
and the plus-three increment x+1. It does not transfer verbatim to
5x+1. The original OO guard at n=3 modulo4 fails for both 3x-1 and
5x+1; the retained native positive control cycles keep their mass.
