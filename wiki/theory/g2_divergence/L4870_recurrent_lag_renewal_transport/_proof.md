---
name: theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_proof
title: "Actual recurrent odd-count lags and complete renewal transport — proof"
desc: "Sharp carry diameter, exact return selection, complete envelopes and their sourcewise limits."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:15:00Z
---

# Actual recurrent odd-count lags and complete renewal transport — proof

***

Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Fix one positive odd
ordinary n>=3 and h=(n-1)/2. Set X_t=T^(t+1)(n), Y_t=T^t(h),
a_t=s_n(t+1)-s_h(t), with s_z(k) the number of odd steps before k.
Let d_z(t)=v2(T^t(z)+1) and D_z(t)=sup_(u>=0)[3d_z(t+u)-2u].
These are complete future suprema in the extended reals.

For a word w of length k with ones at positions k_1<...<k_s, define
C(w)=sum_(i=1)^s 3^(s-i)2^k_i. Its affine branch is
T_w(x)=(3^s x+C(w))/2^k. Empty sums are zero.

## Equal-weight carry diameter


For a binary word w with s ones and e zeros, length k=s+e, the exact extrema
of its carry are

    3^s-2^s <= C(w) <= 2^e(3^s-2^s).                    (18)

Moving a one to a later allowed position increases its summand
3^(s-i)2^(k_i); putting all ones first or last gives the displayed extrema.
Thus, for any two such words,

    |C(v)-C(u)| <= (2^e-1)(3^s-2^s).                  (19)

Take two actual positive integer tracks X_t,Y_t with fixed relative clock,
and their original odd-count lag a_t. Suppose a_p=a_q=A, p<q, and
X_p!=Y_p. Both actual blocks then have the same s odd
steps and e even steps. Write delta_t=Y_t-X_t. The full local identity is

    delta_q=(3^s delta_p+C(v)-C(u))/2^(s+e).           (20)

It acts on the two actual endpoints of the same original pair. It does not
replace either parity block. Since |delta_p|>=1 is an integer, (19) gives

    [(2/3)^q |delta_q|]/[(2/3)^p |delta_p|]
      <= 3^(-e) [1+(2^e-1)(1-(2/3)^s)/|delta_p|]
      < (2/3)^e,                     if e>=1.         (21)

If e=0 both blocks are all odd, and the ratio is exactly one. Thus the
discounted absolute difference

    W(t)=(2/3)^t |Y_t-X_t|

never increases along returns to one fixed odd-count lag, and decreases
strictly exactly when the intervening output block contains an even step.
Both the equality and the strict decrease are exact statements, with no
asymptotic height estimate or original-price hypothesis.

The two indispensable qualifications have actual controls:

* Strict decrease cannot be replaced by nonincrease. At n=111, output
  clocks 22,23 have (X,Y)=(577,593),(866,890), lag zero, and differences
  16,24. W is equal, and the intervening output step is odd.
* The lag cannot change between the endpoints. At n=7, output clocks
  9,10 have (X,Y,a)=(2,1,1),(1,2,0). W strictly decreases, but the
  output step is odd. Mixing lag labels would give a false certificate.

The integer lower bound |delta_p|>=1 in (21) is the arithmetic input to
the quantitative contraction. No claim of sourcewise recurrence follows
from the word extrema alone.

## Actual return selection and complete renewal

Suppose one integer A occurs as a_t cofinally, and no X_t=Y_t merger occurs.
Choose a first A-cut t_0, and define t_(i+1) to be the first later A-cut
with W(t_(i+1))<W(t_i). By (21), this is equivalently the first later
A-cut after at least one even step of the ACTUAL output since t_i.

This rule supplies cofinally many selected cuts. Every positive ordinary
orbit has infinitely many even steps: an all-odd tail would require its
positive integer starting value to equal -1 in Z_2, or, equivalently, its
finite integer v2(y+1) would have to be infinite. Cofinal A-visits then
occur after each selected cut's next output-even step. The selector is
therefore actual, source-preserving and finite at each stage; it needs
neither clearing zeros on the other track nor a paid finite anchor bank.

No output odd run spans two consecutive selected cuts. Independently of
(21), if Y were odd throughout [t_i,t_(i+1)), equality of the endpoint
odd-count lags would force X to be odd throughout as well; W would then
be constant, contrary to the selection rule.

Let ell_i=t_(i+1)-t_i and retain the COMPLETE envelope

    E_i=sup_(j>=i)[7 ell_j-2(t_j-t_i)].                 (22)

Then

    D_h(t_i) <= (48/49) E_i.                           (23)

Proof: for u>=t_i choose a with t_a<=u<t_(a+1), put
Delta=t_a-t_i and eta=u-t_a. An output odd run starting at u ends before
t_(a+2), so d_h(u)<=ell_a+ell_(a+1)-eta. If E_i is finite,

    ell_a <= (E_i+2Delta)/7,
    ell_(a+1) <= (E_i+2Delta+2ell_a)/7.

Substitution gives

    3d_h(u)-2(u-t_i)
      <= (48/49)E_i-(2/49)Delta-5eta.

Taking the full future supremum proves (23); E_i=infinity is the vacuous
case. In contrast to L4861's use, no constant B, no R depending on B and
no input floor relative to B appear. Large unpaid actual differences are
allowed. For example n=7 has selected A=1 cuts at output times 0 and 3
with |delta|=8 and 9, both greater than n.

If n diverges, cofinal visits to the fixed lag A also force h to diverge.
Here is a proof not assuming that the only positive cycle is 1,2. If h
were not divergent, ordinary determinism would make it eventually periodic.
For a positive cycle of length l and p odd steps, the affine cycle equation
has positive carry, hence 3^p<2^l. (A cycle of only even steps is impossible.)
Thus s_h(t)=(p/l)t+O(1), with p/l<log_3(2). On a divergent input, the exact
product formula gives

    log T^(t+1)(n)=s_n(t+1)log3-(t+1)log2+o(t),

because the average of its odd-step corrections log(1+1/(3x)) tends to zero.
At A-cuts, s_n(t+1)=s_h(t)+A. The right side then tends linearly to minus
infinity, contradicting divergence and positivity. Therefore h diverges.

Consequently a divergent n, cofinal visits to ONE A, and finite liminf of
the complete E_i in (22) make the original h divergent H2 by [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|the complete-envelope criterion of L4506]]. For a least bad
n this is a contradiction. This is a proved conditional consumer, not a
proof of its recurrence or renewal hypotheses and not a confirmed K claim.
Passing to one label from a finite bank does not preserve a timing bound
automatically; the selected label and its own complete envelope are required.

## A direct bounded-gap lag consumer

There is also a consumer of H2 itself that does not use discounted records.
Suppose visits r_i to ONE fixed lag A are cofinal and every gap is at most L.
Then, for every t>=r_0,

    D_h(t) <= D_n(t+1)+8L.                              (24)

For an output odd run [u,u+d), u>=t, choose the first A-cut p>=u and the
last A-cut q<=u+d. The two omitted edges have lengths at most L. If d>2L,
then q>p and the equal endpoint lags force the input to be odd on [p,q).
Thus d_n(p+1)>=q-p>=d-2L, and

    D_n(t+1) >= 3(q-p)-2(p-t)
                 >=3d-2(u-t)-8L.

If d<=2L the same resulting upper bound follows from D_n>=0. Taking the
complete future supremum proves (24). Its bounded correction permits the
same quiet subsequence of the input, shifted back by one, to certify H2 of
h. The divergence argument above applies as well.

In particular, on a least bad original no single lag value can recur with
eventually bounded gaps. This statement reads H2 at the correct full future
scope and does not join unrelated finite-liminf subsequences. A finite bank
of varying labels is not asserted to satisfy (24).

## A whole-original test of uniform timing supply

Local input depth and a paid guard do not jointly guarantee cofinal
records and a uniform bound on their complete envelope at that cut.
The [[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|L4862 positive ordinary family]]
tests this joint supply proposal with the original prefixes retained.
Its input is

    P(110)^q 0^(L-3q)(10)^infinity,
    P=11111011000,

where the whole-source congruence chooses L and pays the same h=(n-1)/2.
At output time 10 the actual pair is X=x,Y=x+1,a=0. Locally thereafter,
X has (110)^q and Y has 00 followed by at least 3q-3 ones. For 2<=j<=3q-1,

    a_(10+j)=2-floor(j/3).

For q>=4 the only lag-zero visits through this displayed block are

    local j:       0, 6, 7, 8,
    Y-X:           1, 4, 6, 9.

The visit j=6 is a strict record because 4*(2/3)^6<1. Visits j=7,8 have
the same W and are not new records. The next lag-zero record, IF one
exists, is at least 3q-7 steps after j=6. Thus, IF these records continue
cofinally, their complete E at original output time 16 is at least
7(3q-7). If no further such record exists, the cofinal-supply hypothesis
already fails. No continuation of h is being assumed.

Yet the corresponding original input clock is 17 and its COMPLETE
D_n(17)=6, while D_h(16)>=9q-21. The original n converges by its explicit
tape and satisfies the displayed forward floor. It is not asserted that
h converges. This family refutes a uniform local conclusion that both
supplies cofinal records and bounds their complete E from input D and
the guard, even when the selected difference is the paid integer four.
Since cofinal recurrence is not proved for these examples, the family
alone does not refute an envelope bound conditional on separately supplied
recurrence. It also does not refute eventual source-dependent recurrence
or finite liminf E on a least bad original.

A proof cannot estimate the new record gap from the next input
depth at one cut. It must use complete return excursions of the same ordinary
source, or handle escape of the lag. This is the same sourcewise arithmetic
requirement exposed by the earlier zero-supply control, now with original
price removed from the recurrent-lag consumer.

## Controls and scope

Ordinary integrality supplies abs(delta_p)>=1 in the contraction, and
turns a nondivergent positive orbit into an eventual positive cycle.
In that last statement, nondivergent means not tending to infinity:
a bounded subsequence in the positive integers repeats a state.
The originals and the relative clock are fixed throughout. No parity word
is replaced, and differences larger than the original are allowed.

The carry-diameter estimate also survives sign reversal and replacement
of three by five with the corresponding discount. Alone it excludes no
cycle or divergent orbit. In 3x-1 the cycle 5,7,10 does not satisfy the
divergent-input hypothesis. The quinary all-odd run is measured by
v2(3y+1), not v2(y+1), and no quinary convergence conclusion is drawn.
The finite evidence certifies its eventual pair cycles before treating a
future maximum as complete. It proves no sourcewise timing supplier.
