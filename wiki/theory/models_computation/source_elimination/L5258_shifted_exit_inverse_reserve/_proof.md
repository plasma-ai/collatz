---
name: theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_proof
desc: "The negative control potential and an exact carry sum bound every inverse clock through a shifted ternary reserve."
tags: []
sources: []
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:01:38Z
---

# theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_proof

***

Author-recorded proof of
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|the actual-root inverse bound L5258]].
Its standing is tier 0.

## Literal and quotient conventions

Let T(x)=x/2 for even positive x and T(x)=(3x+1)/2 for odd positive x.
Write E and O for these literal steps. A complete burst starts at an odd
integer, takes its maximal nonempty odd run and then its maximal even run,
and ends at an odd integer.

For an odd positive x, write

    x+1=2^i3^s v,  i>=1, s>=0, gcd(v,6)=1,
    pi(x)=(i+s,v),  rho(j,v)=2^j v,
    Q(j,v)=pi(oddpart(3^j v-1)).

The fiber of (j,v) is

    {2^i3^(j-i)v-1 : 1<=i<=j}.

Its smallest member is 2^j v-1. Every member has the same complete-burst
endpoint, so a complete burst gives one Q step.

## The exit and the original rank

Fix ell>=3 and a positive multiple of three n satisfying

    n+5=2^(3ell+1)C,  C positive and odd,
    U=9^ell C=31 mod32.

The literal packet calculation of
[[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 supplies the OOE transformation under these binary guards]].
Only that calculation is used, not its existence theorem for pure powers
of three. For completeness, OOE sends x to (9x+5)/8 and sends x+5 to
9(x+5)/8. If x+5 is divisible by 16, these are exactly two odd steps and
one even step, with an odd endpoint. Thus after i of the first ell bursts
the actual value is

    x_i=9^i(n+5)/8^i-5.

For i<ell the remaining binary valuation of x_i+5 is at least four.
At i=ell the value is 2U-5. The guard U=31 mod32 forces its complete
burst OE, ending at

    Y=(3U-7)/2,  Y+5=3(U+1)/2.

Define from this same U

    H=v2(U+1),  w=(U+1)/2^H,
    r=floor((H-2)/3),  e=H-1-3r,
    K=2r+1,  c=(8/9)^ell,  R=n+1.

Then H>=5, r>=1, e is in {1,2,3}, and w is positive and odd. Since
3 divides U, the integer w is prime to three. The next r complete OOE
bursts from Y end at

    Z=2^e3^K w-5.                                      (1)

Their number is maximal: the binary valuation of Z+5 is e<=3, whereas a
complete OOE burst requires its starting value plus five to be divisible
by 16. In particular, when e=3 the next three letters can be OOE but their
endpoint is even, so that word is not a complete burst.

Eliminating C and U gives

    R=4c*2^(3r+e)w-2c-4,                              (2)
    Z+1=(3/4)(9/8)^(ell+r)(R+2c+4)-4.                 (3)

The guard on n+5 gives v2(n+1)=2, and 3 divides n. Hence
rho(pi(n))=R. Also Z and Z+1 are prime to three, so rho(pi(Z))=Z+1.
The complete-burst decomposition proves

    Q^(ell+r+1)pi(n)=pi(Z).                           (4)

These formulas retain the scale of the original n throughout.

## Integral negative shadows through K odd inverses

Consider any literal inverse path from Z. At an inverse clock t let k
count its odd inverses. Put X=2^e3^K w and delta_t=2^t/3^k. The inverse
value has the exact form

    m_t=delta_t X-R_t,  R_0=5.                        (5)

Inverse E sends R_t to 2R_t. Inverse O sends it to (2R_t+1)/3.
Before an odd inverse among the first K such inverses, the first term
in (5) is an integer divisible by three. Legality of the actual inverse
therefore makes (2R_t+1)/3 an integer. The even first term also makes the
actual predecessor and the shadow predecessor have the same parity.
Consequently, until and including the K-th odd inverse, R_t is a
positive integer whose forward path reaches 5 under

    U_-(z)=z/2 if z is even,  U_-(z)=(3z-1)/2 if z is odd.

The smaller positive integers have U_- orbits in {1,2,3,4}; none reaches
5. Every shadow on this path is therefore at least 5.

The finite correction proved in
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253 supplies the control-potential inequality on this whole shadow domain]].
With lambda=9^(1/3), it is

    V(5)=5,  V(7)=15/lambda,  V(10)=5lambda,
    V(z)=z otherwise for z>=5,
    V(z)>=z,
    3^(z mod2)V(z)<=lambda V(U_-(z))
        whenever z>=5 and U_-(z)>=5.

Multiplying along the t-step shadow path from R_t to 5 yields

    3^k V(R_t)<=5lambda^t.

Since V(R_t)>=5, every such inverse clock satisfies

    t>=ceil(3k/2).                                    (6)

This uses the actual 5,7,10 cycle of U_-. It assumes no convergence
theorem for that control map.

## An exact carry bound at every clock

Let t_i be the clock at which inverse odd letter i is taken. Iterating
the affine recurrence for R_t in (5) gives

    R_t=(2^t/3^k)(5+sum_(i=1..k)3^(i-1)/2^t_i).

Each t_i>=i, so the finite geometric sum gives

    R_t<=(2^t/3^k)(4+(3/2)^k).                       (7)

The bracket X-4-(3/2)^k is positive for K>=3 and 0<=k<=K: it is at
least 2*3^K-4-(3/2)^K>0. It is therefore legitimate to insert the lower
clock bound (6) after subtracting (7) in (5). The result is

    m_t>=[2^ceil(3k/2)/3^k](X-4)-2^ceil(k/2).         (8)

For even k=2j the first coefficient is (8/9)^j. For odd k=2j+1 it is
(4/3)(8/9)^j. Its minimum over 0<=k<=2r+1 is consequently (8/9)^r,
attained at k=2r. Also 2^ceil(k/2)<=2^(r+1). Thus

    m_t >= (8/9)^r(X-4)-2^(r+1)
        = 3*2^(3r+e)w-4(8/9)^r-2^(r+1).             (9)

No upper bound on t has been used.

## Comparison with the original integer

Subtracting (2) from the right side of (9) gives

    (3-4c)2^(3r+e)w+2c+4-4(8/9)^r-2^(r+1).          (10)

Here 0<c<=512/729. Expression (10) decreases as c increases, because
its derivative in c is -4*2^(3r+e)w+2<0. After setting c=512/729,
its minimum over e>=1 and w>=1 occurs at e=w=1. For r=1 the result is
656/729>0. For r>=2 the leading term

    (139/729)2^(3r+1)

already exceeds 2^(r+1): their ratio is (139/729)2^(2r)>1. The remaining
term 1024/729+4-4(8/9)^r is positive. This proves the strict inequality
in the statement for every permitted r,e,w.

The argument applies to the actual Z. If e=1, then v2(Z+1)=1 and its
pi fiber is a singleton. If e=2 or 3, additional fiber members are not
included by (5). At the next odd inverse after the allowed budget, the
first term in (5) can lose its integral ternary factor, so an integral
actual inverse can have a fractional shadow. No bound for that additional
odd inverse is asserted.

The reproducible arithmetic checks are in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py`.
They supplement the proof; their finite ranges are not its quantifiers.
