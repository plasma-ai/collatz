---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport
desc: "Exact unit transport, finite-residue landing obstructions, and the remaining arithmetic estimate for original-weight survivors."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-12-22T21:08:49Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport

***

The target is convergence of every positive integer under the shortcut
3x+1 map. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|first-descent
and original-weight sketch]] supplies the least-bad adjacent pair and the
open cumulative payment. This page tests the full unit cofactor and
separates valid reductions from stronger, unpaid estimates. All arguments
have author standing. The comparison with L1408 uses its first-visit
and coalescence argument.

Write c_t(x)=A_t(x)-t/2, a(x)=v_2(x+1), b(x)=v_3(x+1), and
u(x)=(x+1)/(2^a*3^b). For an original pair n,n+1 retain
d_t=A_t(n)-A_t(n+1), r_t=a(T^t n)-a(T^t(n+1)) and
Qhat_t=d_t^2+d_t*r_t+r_t^2/2. First descent always means
tau_m=inf{t>=1:T^t(m)<m}, relative to that original m.

## Full unit transport and all lift parameters

At an odd step the exact state change is

~~~text
(a,b,u) -> (a-1,b+1,u).
~~~

At an even step a=0. Set h=v_2(3^b*u+1) and e=v_3(3^b*u+1).
Then

~~~text
(0,b,u) -> (h-1,e,(3^b*u+1)/(2^h*3^e)).                 (1)
~~~

In particular e=0 when b>0. An odd run of length a, followed by
one even step, uses (1) with b replaced by a+b. These are literal
positive-integer identities, not statistical valuation laws.

For the word in
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|L1409's
near-return construction]], put D=2^L, P=3^A, and B=B_L. Let r in
[0,D) be its parity residue and y_0=(P*r+B)/D. All positive lifts are
m=r+D*k, with landing y=y_0+P*k. First descent is exactly L when
m>B/(D-P). The chosen endpoint conditions are precisely

~~~text
k = y_0 (mod 2),
k != -(r+1)*D^(-1) (mod 3),
k >= max(0, ceil((floor(B/(D-P))+1-r)/D)).               (2)
~~~

There are two allowable classes modulo six; choosing the least
admissible k costs at most five increments from the displayed threshold.
Every later k in either class is allowed. At these endpoints the
valuation pairs are (2,0) and (0,0), and

~~~text
u(y) = (4*P*u(m)+B+D-P)/D.                              (3)
~~~

Thus u(y)/u(m) tends to 4P/D as k increases. Along the one-sided
approximants P/D tends to one. The unit ratio alone does not measure
the unbounded centered count A-L/2.

For a concatenation of k copies, let
B_k=B*(D^k-P^k)/(D-P). If both endpoints have valuation pair (2,0),
the transport instead is

~~~text
u(y_k) = (P/D)^k*u(m)+(B_k+D^k-P^k)/(4*D^k).             (4)
~~~

[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|L1410
constructs such consecutive first descents with matching low bits]]. It
also arranges equality modulo any fixed integer M: match a ternary fixed
point of the block map and repeat its permutation on the factor of M
coprime to six. This is stronger than retaining only the two valuations.
It still concerns finite positive lifts and gives no infinite integer
realizer.

## Concrete corrections and their repair

Put R(x)=3^a(x)*(x+1)/2^a(x). Natural candidates are
lambda*(log R(x))^2 and mu*a(x)*log(x+1). They anticipate the next
odd run and can pay particular single near-return examples. Both fail
as uniform landing payments.

For an exact elementary family choose j>=3 and q=1 for odd j, q=5
for even j. Put y=q*2^j-1 and m=(4y-1)/3. Then m is an integer,
m=1 modulo four, its first descent is m -> (3m+1)/2 -> y<m, and
c_2(m)=0. But a(m)=1 and a(y)=j. Hence

~~~text
log R(m)=j log 2+O(1),      log R(y)=j log 3+O(1),
a(m)log(m+1)-a(y)log(y+1)=-j^2 log 2+O(j).             (5)
~~~

Every positive coefficient therefore gives an unbounded negative
payment at a zero-tax landing. Negative coefficients fail on L1409's
positive-tax near-returns, where the corresponding drops are positive;
zero coefficients fail there as well. The active upper starts 2^K-5
from the pair 2^K-6,2^K-5 are another necessary test: at K=32 their
first descent has positive tax and R increases at the landing.

Repairing (5) with arbitrary valuation coefficients or any fixed
residue label does not suffice in the class proved by L1410. At equal
valuation and residue labels, an upper difference modulus
D_0+D_1*(1+s)^p*(s-s'), p<2, with s=log x or log(x+1), supplies o(L)
along its chains; the required tax is of order L. This includes the
quadratic full-unit logarithms and locally controlled powers below
three. It does not cover every function with a subcubic growth bound:
rapid oscillation can violate the modulus. Cubic and larger powers,
residue information whose depth grows, and explicit full-unit formulas
with useful quantitative bounds remain unresolved. No success of cubic
powers is inferred from a
finite example or from the one-sided bound on the logarithmic drop.

The concrete zero-allowance candidate f(x)=8*(log x)^3 is false by
[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_index|L1411's
exact symbolic first descent]], of length greater than 10^100. An
exploratory census through 10^8 finds no violation; its largest
observed necessary coefficient is between 7 and 8 at m=47, whose
first descent has length 54, odd count 34 and landing 46. The
[optional search source](evidence/full_unit/assets/cubic_search.c)
uses exact bounded integer trajectories, explicit overflow and time
guards, and long-double logarithms. Its coefficient comparisons are
exploratory rather than certified inequalities. The finite success
does not certify the rule. A
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile|multiplier-gap
profile]] repairs the entire canonical near-return chain family and
this particular cubic counterexample. Its general landing and prefix
estimates remain open.

## Which part of first-descent induction carries convergence

The statement that some finite-valued f(m) bounds c_j(m) for every
m>=2 and every j<tau_m is equivalent to convergence. Convergence gives
finite tau_m and hence a finite maximum. Conversely, if tau_m is
infinite, all iterates stay at least m>=3. The odd multiplier is at most
5/3, so, with alpha=log(2)/log(10/3)-1/2>0,

~~~text
c_j(m) >= alpha*j-log(m/3)/log(10/3).                   (6)
~~~

This contradicts the prefix bound. All first descents are consequently
finite, and strong induction proves convergence.

The exact induction identity

~~~text
M(m)=max(max_(j<tau_m)c_j(m), c_tau_m(m)+M(T^tau_m m))    (7)
~~~

therefore has two obligations, not just landing payment. Indeed,
existence of an unrestricted finite landing correction alone is
unconditional: set f(1)=0 and, by recursion on m, set f(m)=0 when
tau_m is infinite, and otherwise
f(m)=max(0,c_tau_m(m)+f(T^tau_m m)). Every recursion descends in m,
so f is finite and pays all finite landings with allowance zero. This
is a classical existence construction, not a computable formula or a
prefix bound. It works on cyclic controls too.

These facts do not prohibit a full-unit construction that proves both
obligations together. They do prohibit inferring convergence merely from
having paid the finite landings.

The stronger LOG-U proposal U(x)<=kappa log x+C_0, with
U(x)=sup_t(A_t(x)-floor(t/2)), is equivalent to a logarithmic bound on
total stopping time sigma(x). One direction uses
U(x)<=sigma(x)/2+1. For the other, finiteness of U first excludes an
orbit staying at least three by (6). If s is first entry into {1,2},
apply (6) at s-1 to obtain, for x>=3,

~~~text
sigma(x) <= 2+(U(x)+log(x/3)/log(10/3))/alpha.           (8)
~~~

The case x=2 is immediate. These are conditional equivalences; no
uniform logarithmic stopping bound is established.

## Original-weight payment at the surviving jump

For dyadic N keep exactly
Z_N(t)=N^(-1) sum_(N<=n<2N) 1_(t<tau_(n+1))*Qhat_t(n).
Original-order coalescence may be added as a separate censor. With
G_t the signed energy increment over the active original starts, D_t
the first-descent removal and C_t the extra coalescence removal,

~~~text
Z_N(H)=Z_N(0)+sum_(t<H)(G_t-D_t-C_t).                   (9)
~~~

Every term keeps weight 1/N; removed starts are not renormalized. At
N=16, Z(29)=241/32 and Z(30)=363/32. Earlier descent-removal credit
is 81/32, while the jump is 122/32. Thus paying this jump only from
earlier removal fails by 41/32. This refutes the zero-extra-credit
version of that rule, not every rule allowing a fixed constant.
Coalescence removes neither survivor. The same two upper starts, 27
and 31, later supply removal credits 225/32 and 185/32 respectively:
D_58=225/32 removes 27 at time 59, while D_55=185/32 removes 31
at time 56.
These facts concern these convergent starts. Assuming that every later
debt is eventually removed would assume the conclusion needed.

Adding the elapsed allowance gives the exact account
Z_N(0)+H-Z_N(H). Its nonnegativity is precisely ZA, rather than a new
proof of ZA. The cumulative signed identity permits cancellation, but
does not establish the account's nonnegativity. Both ZA and the
surviving-window payment remain open.

## Post-horizon counting: the needed error is quantitative

At length s>=ceil(log_2(2N+1)), distinct starts in (N,2N] have distinct
parity residues modulo 2^s. Further counting must control which small
ordinary integers occur among the surviving residues; free continuation
of each residue cannot replace its determined continuation.

The exact tail formula makes this input explicit. For a word w of
length s, odd count A and intercept B, put alpha_w=-B*3^(-A) in the
2-adic integers, r_w=alpha_w modulo 2^s, and
alpha_w=r_w+2^s*tail_w. Then

~~~text
T^s(r_w)=-3^A*tail_w.                                  (10)
~~~

For a different lift r_w+j*2^s the endpoint has the additional term
3^A*j. Equation (10) is an exact affine identity, not an estimate of
the tail digits or an assertion that r_w represents a chosen annulus.

A finite polynomial time range can be paid without a tail estimate.
For N=2^n>=32 put t_0=ceil(log_2(2N+1))=n+2. A start m in (N,2N]
surviving through t_0 has at least 5t_0/8 odd steps: every odd input
is at least m>N, and
(3+1/32)^5<2^8, so
2^t_0<(3+1/N)^A forces A>5t_0/8. There are at most
2^(t_0*h(5/8)) such words, where
h(p)=-p log_2 p-(1-p)log_2(1-p). This binomial-tail bound follows by
weighting each word by z^A with z=(5/8)/(3/8): for A>=5t_0/8,
z^A>=z^(5t_0/8), while the sum over all words is (1+z)^t_0.
The exact integer inequality 2^408<3^75*5^125 proves h(5/8)<24/25.
Distinct original starts have distinct length-t_0 residues, so for
every H>=t_0 the survivor count is less than 4*N^(24/25).

Positivity gives T^H(x)<=2^H*x. Hence |d_H|<=H and
|r_H|<=H+t_0, so Qhat_H<=10H^2 when H>=t_0. Consequently

~~~text
Z_N(H) <= 40*H^2*N^(-1/25) <= H
if t_0 <= H <= N^(1/25)/40.                            (12)
~~~

The interval is useful only when nonempty. This is a bound on the
actual integer survivors with original weights, including optional
additional coalescence censorship. It gives no estimate for all later
H of one fixed N. In particular its time ceiling cannot be increased
by replacing that original annulus with a new one.

An order-one error at an expected count near one does not, by itself,
rule out extinction through a stronger estimate at later horizons.
For example, suppose nonnegative integer survivor counts obey

~~~text
S_(j+1) <= p*S_j+C*sqrt(p*S_j),     p+C*sqrt(p)<1.        (11)
~~~

For S_j>=1 the right side is at most
(p+C*sqrt(p))*S_j<S_j. Hence the counts reach zero. This is a valid
conditional route using integrality even for the last survivor. In
contrast, an error C*sqrt(S_j) or a fixed additive constant need not
become less than one and can allow a nonempty stationary remainder.
The error dependence must be stated, not replaced by the phrase
square-root cancellation.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport|conditioned-tail
tests]] refute one specified model coefficient: at N=2^27 the actual
survivor counts at times 231 and 259 are 115 and 57. If P(t) is the
fair-bit expanding-prefix probability and mu=115*P(259)/P(231), then
57>mu+3*sqrt(mu), certified by exact rational squaring. A larger
uniform coefficient or a different height-conditioned model is not
excluded by this example.

No bound of form (11) is proved for the actual tail data (10).
High endpoint excess also prevents using a continuation probability
independent of the survivor's current height without another argument.
The remaining arithmetic input is an estimate uniform in the actual
surviving set and late horizon, with an error small enough to exclude
its last positive-integer members. Counting identities alone do not
provide it; neither is it excluded by a general error-floor argument.

## Orientation is essential in a tail-count estimate

One explicit way to formulate the missing count uses the residue set
R_(t,N)^+ of words satisfying (3+1/N)^A_j>2^j at every nonempty
prefix j<=t. If an ordinary m in (N,2N] has not descended through t,
every odd input is at least m>N. Multiplication of its actual step
ratios proves this prefix condition. Hence, for Q=2^t>2N, the number
of actual survivors is at most

~~~text
|R_(t,N)^+ intersect I_N|,           I_N={N+1,...,2N}.   (13)
~~~

These are residues of whole words, not independently chosen suffixes.
For the same admissible words under 3x-1 the affine intercept changes
from B to -B. Therefore

~~~text
R_(t,N)^- = -R_(t,N)^+  (mod Q).                       (14)
~~~

In particular their Fourier magnitudes, and all translation-invariant
norms made only from those magnitudes, are identical. This gives an
exact test of a proposed phase-discarding bound, not a prohibition on
every arithmetic count estimate.

At N=4 the word of the 3x-1 cycle 5,7,10 repeats 110 and satisfies
the prefix condition for every t. Thus 5 belongs to R_(t,4)^- and
Q-5 to R_(t,4)^+. The word density p_t=|R_(t,4)^+|/Q tends to zero:
13^7<2^26 implies every admissible word has A_t>7t/12, and weighting
all binary words by (7/5)^A bounds their density by
((6/5)/(7/5)^(7/12))^t. The base is below one because
6^12<7^7*5^5. Consequently no bound
|R intersect I_4|<=4p_t+C*sqrt(4p_t) with fixed C can be deduced
using only data invariant under (14): the reflected set always has a
member. This does not refute that bound for the actual plus sign when
its orientation is retained. It also does not exclude a bound restricted
to other annuli or one using additional arithmetic or separately justified
exceptional terms.

Let the unnormalized Fourier transform be
hat(f)(h)=sum_x f(x)*exp(-2*pi*i*h*x/Q), and write f=1_(R^+),
g=1_(I_N). The exact oriented difference of the two interval counts is

~~~text
|R^+ intersect I_N|-|R^- intersect I_N|
 = (2/Q) sum_h Im(hat(f)(h))*Im(hat(g)(h)).             (15)
~~~

The signs in this correlation distinguish the maps; taking absolute
values loses them. Retaining only a fixed set of low frequencies is
also insufficient for the example. Since
|Im(hat(g)(h))|<=4*pi*|h|*N^2/Q, the contribution to (15) from
the frequency pairs 1<=|h|<=K<Q/2 is at most

~~~text
8*pi*N^2*|R^+|*K*(K+1)/Q^2.                           (16)
~~~

For fixed N,K this tends to zero, using |R^+|<=Q. Yet for N=4
the difference in (15) is exactly -1 for every t>=16. The finite
prefix check at t=16 proves this: R^+ has no member in {5,6,7,8},
while R^- has exactly 5, and the excluded prefixes stay excluded.
The cycle retains 5 forever. At t=16, |R^+|=3815, and (16) for
K=8 is less than 53955/2097152<1/32, using pi<22/7.
The latter elementary bound follows, for example, by polynomial division
in the positive integral
integral_0^1 x^4*(1-x)^4/(1+x^2) dx=22/7-pi.
Thus frequencies growing with the horizon are essential even to
retain this control's oriented difference. The evidence verifies the
sets, their reflection, autocorrelations and the rational bound.

This is the exact failure of two attempted tail estimates: magnitudes
alone cannot distinguish the sign control, and finitely many low
frequencies cannot recover the surviving oriented mass. A bound at
the full modulus with the actual sign and small positive interval
remains open. For 5x+1 the analogous multiplier threshold is below
one half, since 5+1/N>4; the rare-word decay used here is unavailable.
Neither control is silently granted a vanishing survivor bound.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport|growing-depth
repair]] retains the signed binary projection exactly. Its increments
have both signs, so monotone-depth payment fails. The complete affine
intercept gives an exact survival ceiling for every word, detecting
the descents of 27 and 31 earlier than the multiplier-only majorant.
A quantitative estimate for these cutoff-marked original residues
remains open; the exact transport does not supply it.

## Pointwise bounded-range and window tests

A simple positive-integer check gives a narrow pointwise alternative:
for every m>=2, some 1<=t<=5 has T^t(m)<m or T^t(m)>5m/2. For m>=5,
remaining in the interval forces the first four parity bits to be
1,1,0,1; the successive affine values are

~~~text
(3m+1)/2, (9m+5)/4, (9m+5)/8, (27m+23)/16.
~~~

An even next step is (27m+23)/32<m, and an odd next step is
(81m+85)/32>5m/2. The cases m=2,3,4 are direct. The forced bits follow
because an even state below 2m descends, whereas an odd state above
(5m-1)/3 exits above the interval.

The upward-exit alternative cannot be discarded. At range factor three
there are arbitrarily long positive finite examples: take
A_j=ceil(j log(2)/log(3)) for all 1<=j<=H. Every prefix slope is in
(1,3), and B_j<=j*3^A_j/3<j*2^j. Choose its parity residue r modulo
2^H and m=H*2^H+r. Then every 1<=j<=H has
m<T^j(m)<3m, since 3*2^j-3^A_j is a positive integer and m>B_j.
This does not produce one integer surviving for every H. It does show
that a uniform bounded-range exit time at factor three is false.
To turn the five-step alternative into descent one would need a new
bound on cumulative upward escapes, while retaining the original
threshold. None is obtained.

The same quantifier distinction applies to finite windows. A known
prefix of length ell within the initial horizon exposes events in that
prefix only. It does not cover every later event of the integer it
specifies. In fact the known n=156977263 witness has initial larger
window horizon 56, yet its upper drift at time 506 is 599/2. Its full
input-length parity prefix uniquely specifies n. The
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|refutation of L1408]]
constructs converging adjacent pairs reaching (233,1,D) with D
arbitrarily large. The term at lag 17 then forces unbounded jumps
for every nonnegative height coefficient.

## Controls and the exact remaining link

For 3x-1, the stopped annulus N=4 retains the cycle start 5 and has
Z_4(H)/H^2 tending to 1/36. For 5x+1 the two cycles reached from 12
and 13 retain liminf Z_8(H)/H^2>=1/9800. The corresponding computations
are in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|stopped-payment
record]]. The five-step 3x+1 exit calculation uses its literal affine
coefficients and positive intercept; it does not transfer to the 3x-1
cycle 5,7,10, which stays in its range. The 5x+1 cycle through 13 does
escape above 5*13/2, showing why upward escape alone is insufficient.

The landing exclusions and identities prove no convergence statement
for either control. Any proposed tail estimate or cumulative payment
must distinguish these actual integer cycles. The least-bad argument
still keeps one ordinary positive integer, its good neighbor and one
original annulus at every horizon. The missing bound is the surviving
energy or signed record payment for that same fixed annulus. Its
per-annulus O_N(1+H) version is convergence-equivalent. The uniform
ZA, Usharp and LOG-U proposals remain open. The upper start in the
L1408 family descends at step one, before the jump.

The [unit and bounded-range evidence](evidence/full_unit/_index.md)
checks the exact transports, elementary correction failures, active
family, signed accounting, finite cage witnesses and oriented tail
sets. L1410 and L1411 have their own evidence; the arithmetic profile
has separate exact finite checks. These checks do not certify the
missing uniform survivor estimate.
