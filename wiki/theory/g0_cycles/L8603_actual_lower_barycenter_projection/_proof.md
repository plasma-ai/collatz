---
name: theory/g0_cycles/L8603_actual_lower_barycenter_projection/_proof
desc: "Density, exact slope classes and actual amplitudes force an original-pair projection."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8603_actual_lower_barycenter_projection/_proof

***

Standing: author-recorded, not independently reviewed.

## Exact identities and uniform windows

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the source and normalization conventions]]. Put d=h_b-h_a != 0, n=b-a,
F=S_b-S_a, p=F-d, X=h_c-h_b, X0=h_c-max(h_a,h_b),
g=2^gcd(X0,|d|)-1, A=l_a-l_b, W=x_b-x_a, U=u/g. Then

    g T = A (x_c-z) + W,
    z = (2^d x_b-x_a)/(2^d-1),
    z = Psi(n,F,d) x_a + 2^d C_v/(2^d-1),
    Psi(n,F,d) = (3^n 2^(d-F)-1)/(2^d-1).

Orient c<=c', write T_w(x)=P x+C_w for c->c', r=|w|,
f=sum(w), P=3^r/2^f. Complete higher-coefficient cancellation is

    z' = T_w(z) as affine functions of x0,       (BT)
    U A = P U' A'.                              (AMP)

The exact residual is Z=U W-U' W'. In particular no intercept, primitive
divisor, normalization sign, or inactive presentation is replaced by a guess.

Every nonclosing BOD interval of length n contains at most floor((n+6)/4)
letters 3: it intersects at most that many of the aligned four-letter blocks,
each of which has at most one 3. Consequently

    n <= F <= n+2 floor((n+6)/4) <= 3n/2+3,
    F = n mod 2.                               (DENS)

The positive block growth bounds every nonclosing affine offset divided by
its multiplier by an absolute constant. Since the source minimum tends to
infinity, uniformly in these intervals, eventually

    |n alpha-F-d| < 101/100,  alpha=log2 3.      (HW)

This relaxed window is sufficient; it needs no irrationality measure.
Also X0 >= k-O(log K) >= f eventually, since k>=k0 grows linearly in K.

### 2. Elementary BOD slope rigidity

Let v=v3(2^|d|-1). For p>=1 the positive 6-free rational class of Psi is

    C(n,F,d) = 3^v |3^n-2^p|/(2^|d|-1).

For p=0 strip the powers of 2 as well. (DENS)+(HW) show p<=0 is possible
only at (n,F,d)=(1,1,1),(2,2,2), both with p=0 and class 1.

For p>=1 put delta=n alpha-F-d. If d>0, then

    log2 C = F+v alpha+delta + log2((1-2^(-2d-delta))/(1-2^-d)).

If d=-m<0, replace the last two summands by

    log2((1-2^(-2m+delta))/(1-2^-m)).

In each case the error after F+v alpha lies strictly between -3/2 and 5/2.
For example the ratio inside the logarithm lies between .99 and 2:
its lower endpoint is at m=1, giving 2-2^.01>.99. Thus two equal classes
with p,p'>=1 satisfy

    |F+v alpha-F'-v' alpha| < 4.                (SIZE)

Write m=min(n,n'), N=max(n,n'). Since v=0 for odd |d| and
v=1+v3(|d|) for even |d|, and |d|<=n+3, (DENS)+(SIZE) imply

    N < 3m/2+9+log2(m+3).                       (LEN)

Here the 3-adic valuation formula is elementary: expand powers of 4 at 1,
or induct using (4^a)^3-1. No primitive-divisor theorem is used.

Suppose m>=256. Then N<1.6m and max(n+v,n'+v')<2m. The elementary bounds
19/12<alpha<8/5 (3^12>2^19 and 3^5<2^8) give

    d,d',p,p' > m/16-4 > 0.

Equality of the classes, after cross multiplication and reduction modulo
2^M with M=min(d,d',p,p'), gives

    3^(n+v) = 3^(n'+v') mod 2^M.

If Delta=(n+v)-(n'+v') is nonzero, elementary 2-adic valuation gives
2^(M-2) | Delta. Indeed v2(3^q-1)=1 for odd q and 2+v2(q) for even q.
But

    0<|Delta|<2m<2^(m/16-6)<2^(M-2),           (IMPOSSIBLE)

where the middle inequality holds at m=256 and its ratio increases thereafter.
Therefore n+v=n'+v'. Now both q=2^p/3^n and q'=2^p'/3^n' lie in (0,1/2).
The class equation becomes

    (1-q)/(2^d-1) = (1-q')/(2^d'-1).

If d and d' differ, the ratio of the denominators is greater than 2,
whereas the ratio of the positive numerators lies strictly between 1/2
and 2. Hence d=d', then v=v', n=n', p=p' and F=F'.

If m<=255, (LEN) bounds N by 399. The cases p=0 have class 1 and any
p'>=1 matching partner has n'<=2 from the preceding error bound; these
are included in the finite check as well. Thus an exact finite remainder
suffices. `wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/util/psi_bod_certificate.py` checks the larger domain n<=400,
all n<=F<=3n with F=n mod2, and the full expanded (HW), using integer
bit lengths of 3^(100n), not floating logarithms. It compares the exact
reduced rational classes. Its 162,239 triples include 42,136 satisfying
the BOD interval count and 1,439 extra triples admitted by the 1.01 window.
The ONLY distinct collisions are

    E1: (1,1,1) ~ (2,2,2),
    E3: (2,4,-1) ~ (3,3,1).

The script also checks 31,245 independently evaluated Fraction formulas. Its finite domain and this formula check are
part of the eventual proof, not an inference from a larger census.

### 3. E1 is impossible already at slope level

Psi(1,1,1)=2 and Psi(2,2,2)=8/3. In the forward orientation slope matching
forces a'-a=r+1 and S_a'-S_a=f+2. But every nonclosing exponent is odd,
so S_a'-S_a=a'-a mod2, whereas f=r mod2. Contradiction. The reverse
orientation has the same parity contradiction, even if a'-a<0.

### 4. E3 is impossible with actual amplitudes

Psi(2,4,-1)=23/16 and Psi(3,3,1)=23/4. The two-letter word of the former
is 13 or 31; the latter is 111. Both primitive divisors equal 1.

**Forward:** unprimed 13/31, primed 111. Slopes force a'=a+r and
S_a'-S_a=f+2. AMP at 3 gives t'=t+r>=r. At the actual x0, z and z'
are 3-integral (|d|=|d'|=1), and BT gives
x_c'-z'=P(x_c-z), divisible by 3^r. The triangle identity then makes

    x_(a'+3)-x_a' = (19/8)(x_a'+1)

divisible by 3^r. Thus x_a'=-1 mod3^r. For every source state at index
i>=1, x_i=2 mod3. If i-1>=1 and x_i=-1 mod9, its preceding exponent
must be 1: exponents 1 and 3 give x_i=8 and 2 mod9 respectively.
Backward induction forces the last r-1 letters before a' to be 1.
The induction stops at a+1>=1, so it never crosses the closing step.

If r>=2 and the lower word starts 13, its second letter contradicts this
suffix. If it starts 31, the source segment u from a to a' is
3 followed by r-1 ones. Then sum(u)=r+2=f+2, so w is all ones.
Let P=(3/2)^r. The affine map of u is (P/4)x+3P/4-1. The unprimed
barycenter is (23x-11)/16 and the primed one is (23x_a'+19)/4.
Their constants in BT differ by exactly 4P, contradiction. For r=1,
u's exponent must be f+2<=3, so only the same 31 case is possible.
For r=0 the cumulative-exponent condition would say 0=2.

**Reverse:** unprimed 111, primed 13/31. Slopes give a'=a+r and
S_a'-S_a=f-2, so the lower segment multiplier is 4P. Let
epsilon=X0'-X0. Its lower maximum is at a', whereas the earlier lower
maximum is at b=a+3 (h_b=h_a+1). If q=floorlog2(P), the terminal height
increment is at most q+2 and the a-to-a' increment at least q+2,
by the uniform positive offset estimate with error below .01. Thus
epsilon<=1. AMP at 2 gives s=s'+f-epsilon>=f. Since X0>=f,
the raw triangle identity yields v2(W)>=f. But W=(19/8)(x_a+1), so
x_a=-1 mod2^(f+3). Therefore its next f+2 letters are all ones.
They include the two letters starting at a'=a+r, because r<=f.
This contradicts the required 13 or 31. Again r=0 is already impossible.

These arguments cover every r. They use both
actual amplitudes; they never make a barycenter intercept a literal endpoint.

### 5. Equal triples force the prescribed word and pair projection

Only tau=tau' remains. Slopes give a'=a+r, b'=b+r, and exponent sum f
on BOTH lower segments. Put epsilon=X0'-X0. Equal multipliers and positive
offset errors below .01 give epsilon in {-2,-1,0,1,2}. The argument uses this five-value range, including both endpoints.

The 2-part of AMP gives s=s'+f-epsilon>=f-1. Since X0>=f and g is odd,
the raw triangle identity implies v2(x_b-x_a)>=f-1. Two different words
in {1,3} of the same length r and sum f cannot start from states congruent
modulo 2^(f-1): at their first different letter the starting difference has
valuation equal to the preceding exponent sum plus the smaller letter.
That number is at most f-3 (the larger letter costs two more divisions,
and the first difference cannot be the last letter). Thus the two actual
lower words agree. Call the common word v.

Applying that common affine map to the barycenter gives z'=Pz+C_v.
BT gives C_v=C_w. For fixed length and total exponent, the word is determined
by its affine constant: if c=2^f C_w, then for r>1
e_1=v2(c-3^(r-1)); divide the remainder by 2^e_1 and recurse. The final
letter is fixed by f. Thus both lower words are exactly w.

Consequently A'=2^epsilon A, W'=P W, and

    Z = (u/g)(1-2^-epsilon) (x_b-x_a).          (PROJECTION)

If epsilon=0 this is zero. Otherwise AMP gives g'/g a integer power
of 3. Therefore g and g' have the same 3-free part. On the other hand

    gcd(g,g')=2^gcd(X0,X0+epsilon,|d|)-1

divides 2^|epsilon|-1, which is 1 or 3. Their common 3-free part is 1,
so both g and g' are powers of 3. A number 2^j-1 is a power of 3 only
for j=1,2: j>=3 would give 3^t=7 mod8. Hence g,g' in {1,3}.
For |epsilon|=1 or2 the factor 1-2^-epsilon is also a 2,3-unit.
Thus N(Z)=N(x_b-x_a).

The actual normalized forms have odd numerators over D, so D Z is even.
For a distinct |Z|<2 this gives N(Z)<1. Therefore (a,b) is an original
strict pair. Every divisor was retained until this final argument proved
it a 2,3-unit. The projected pair remains in the original family.

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|The finite certificate and word-forcing checks]] give executable inputs and scope. No integer supplier is proved.
