---
name: research/models_computation/unit_return_trace/height_depth/repeated_words
title: "Repeated words, proper descents, and ordinary height"
desc: "Heavy integer descents, a full-word height dichotomy, and an equal-slope counterexample above the finite cut."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Repeated words, proper descents, and ordinary height

***

Use T(n)=oddpart(3n+1) on positive odd integers and set

    s=log_2(3), R=6/3^s, u=3076/3075, rho=R*u^(-s).
    w_k(n)=6^k/3^A=R^k*(3^k/2^A)^s,
    h_k(y)=sum_{T^k(n)=y}w_k(n).

Here A is the sum of the exact dyadic valuations along the complete word.
GAP 1* denotes the light-subsequence claim L8138, and G-L the prescribed
finite-source ladder claim L8144. All closed results have author standing.

## the bridge-weight repair and its height cost

The upper-return term of the source-height composition law motivates the
following repairs. The light-subsequence and ladder-decay assertions remain open.

### 9.1 Proper descents need not lose normalized weight — false

A plausible strengthening of the failed source containment was that a complete
excursion, ending at its first value below its start, must have weight less
than rho to the power of its length. This is false for literal positive integer
paths, not just for an abstract packing model.

For an integer r put

    A_j=floor(j log_2 3)  (0<=j<r),
    A_r=ceil(r log_2 3),   a_j=A_(j+1)-A_j.

All a_j are positive. The word acts as

    n -> (3^r n+C)/2^A,   A=A_r,
    C=sum_{i=0}^{r-1} 3^(r-1-i) 2^A_i,
    x=C/(2^A-3^r)>0.

Every proper prefix has slope 3^j/2^A_j>1 and positive intercept. Consequently,
from every admitted integer n>x, each proper intermediate value exceeds n,
whereas the last value x+(3^r/2^A)(n-x) is below n. This is a genuine first
descent. Repeating the same word makes successive proper descents as long as
the full repeated itinerary is admitted.

The rational fixed point has odd numerator and denominator. For J repetitions,
the residue n=x modulo 2^(AJ+1), with an ordinary representative chosen above
x, realizes every specified valuation exactly. This follows by reversing the
odd endpoints; the program also checks every valuation directly. The
normalized density weight is

    w_(rJ)/rho^(rJ) = (u^(rJ) 3^(rJ)/2^(AJ))^s.              (P1)

The strict comparison in (P1) is exactly the integer comparison

    9228^(rJ) > 3075^(rJ) 2^(AJ).

The tested profiles and ordinary starting heights are:

| r,A | repeated laps J | depth | starting integer bit length |
| --- | --- | --- | --- |
| 306,485 | 1 | 306 | 484 |
| 306,485 | 2 | 612 | 971 |
| 306,485 | 4 | 1224 | 1935 |
| 4096,6493 | 1 | 4096 | 6494 |

Every row is a positive integer path with strictly greater than unit normalized
weight. Every lap is a proper first descent. The complete words, integer
sources and endpoints, maxima, rational fixed points, and exact comparisons
are retained in the executable evidence. These fixed points are nonintegral.

This is an unbounded mechanism: since A-r log_2 3<1, every r with
r log_2 u>1 gives a heavy word by this construction. Choosing an admitted
integer above x is always possible. A uniform weight penalty on proper
excursions is therefore false. It is not a counterexample to G-L: the starting
integers are far above its much slower source-height ladder.

### 9.2 Full repeated words force ordinary height — proved

The relevant repair is to keep the height price of a repeated word. Here is a
uniform statement, not just a bound with an uncontrolled fixed denominator.

Let a_1,...,a_r>=1, A=sum a_i, 2^A>3^r. Suppose a positive odd integer n
realizes J>=2 consecutive copies of this exact valuation word. Then either

    T^r(n)=n,

or

    n > 2^(A(J-1)+1).                                      (P2)

Thus an original integer input below this bound cannot shadow the word for J
laps without actually being its integral fixed point. A fixed point may have
period dividing r; the statement does not assume primitiveness.

Proof. Write the single-word map as (3^r n+C)/2^A and D=2^A-3^r>0. Since the
remaining r-i exponents after a prefix are at least one,

    C <= 2^(A-r)(3^r-2^r) < 2^(2A-r).                       (P3)

Let n_j=T^(jr)(n), and let d_j=n_j-n_(j+1). The same affine map at every lap
gives

    2^A d_(j+1)=3^r d_j.

All n_j are odd ordinary integers. Since 3^r is coprime to 2^A and the last
drop d_(J-1) is even,

    2^(A(J-1)+1) divides d_0.                               (P4)

If d_0=0, the word returns. If d_0<0, then

    C=D n-2^A d_0 >= D n+2^(AJ+1),

contradicting (P3), because J>=2. Thus d_0>0 and (P4), together with
n_1>0, gives (P2). This proof spends ordinary integrality and positivity at
the original input, not a density or an arbitrary 2-adic representative.

The equivalent precision proof is useful for a fixed pole x=p/d in lowest
terms. Literal realization gives n=x modulo M=2^(AJ+1). Since p<=C<M and
d<=D<2^A, either dn-p=0 or dn-p>=M. In the second case,

    n >= (M+p)/d > 2^(A(J-1)+1).

In particular a nonintegral pole cannot be the exceptional case. This also
records the stronger fixed-pole cost dn-p>=M used in the excursion tests.

The exact test enumerates all contracting words with r<=7 and letters
1,2,3,4, using J=2,3 and the two least nonnegative-residue representatives
(both are positive odd). There were 42,786 word/repetition tests. Every test
checked all valuations, the affine endpoint, each lap-drop equation, its
divisibility, and the dichotomy. The only integral fixed points in this finite
word set were the terminal all-two words. The general proof, not this finite
enumeration, establishes (P2).

For a ladder source n<=B_j, a repeated prefix with
A(J-1)+1>=log_2(B_j) is therefore either an actual cycle or impossible.
The same statement applies to an internal repeated block if its own initial
ordinary height is bounded; a source cutoff does not bound that later height.
In particular, (P2) must not be applied after an upper excursion merely by
reusing the source bound B_j.

The cycle exception is exactly the exception the main target must exclude.
There is also no proved reason that a long significant return must contain
such a repeated prefix. This result removes rational periodic shadows from
one part of a height-limited boundary calculation; it does not prove G-L.

### 9.3 Equal block slopes cannot replace equal words — false

The strongest cheap extension would use equal r and A in consecutive blocks
without retaining their intercepts. It already fails above the finite cut.
The literal path

    2767,4151,6227,9341,3503,5255,7883,11825,8869,1663,2495,
    3743,5615,8423,12635,18953,14215,21323,31985,23989,2249

has two ten-step blocks, each with total exponent 16. Their words are

    (1,1,1,3,1,1,1,2,4,1),
    (1,1,1,1,1,2,1,1,2,5),

and their intercepts are 123737 and 63209. Every displayed value is above
1025. The source 2767 is below the would-be bound 2^17=131072 and neither
block is a return. The exact drop relation is instead

    65536*(2495-2249)
      =59049*(2767-2495)+(123737-63209).                       (P5)

The intercept difference destroys (P4). The exact test finds such coarsened
counterexamples for every tested block length 2 through 16; ten lengths had
examples wholly above 1025. The smaller witness
35->53->5->1->1 has two-step words (1,5),(4,2), both of total exponent six.

For a sequence of equal-slope blocks with intercepts C_j, the exact missing
input is control of the inhomogeneous terms in

    2^A d_(j+1)=3^r d_j+C_j-C_(j+1).                         (P6)

Positivity of each intercept, a bound on the total exponent, and a bound on
the source height do not make these terms vanish. The witness (P5) prevents
advertising this extension as a proved word-sensitive estimate. Its blocks
are not asserted to be heavy at the critical rate; the counterexample rules
out the proposed equal-slope rigidity, not every estimate restricted to
critical-weight blocks.



[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The evidence retains exact witnesses and separates diagnostics from certificates]].
