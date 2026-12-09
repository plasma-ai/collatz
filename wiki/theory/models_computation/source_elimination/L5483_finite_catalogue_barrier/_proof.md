---
name: theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_proof
desc: "A cycle potential gives a common inverse cut; two finite positive anchor analyses exclude asymptotic contractions."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_proof

***

This proves [[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483]]
at author standing. Forward letters are E(x)=x/2 and O(x)=(3x+1)/2;
inverse letters are E(x)=2x and O(x)=(2x-1)/3. An inverse word is
legal at a in Z_3 if every intermediate value is in Z_3. At a dyadic
rational v, the odd inverse condition is v=2 mod3.

## A cut valid for every inverse branch

Put U(R)=R/2 for even R and (3R-1)/2 for odd R. With lambda=9^(1/3),
define V(5)=5, V(7)=15/lambda, V(10)=5 lambda, and V(R)=R otherwise
on the positive integers R>=5. The finite correction in
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_proof|L5253's proof]]
gives

    V(R)>=R,   3^(R mod2)V(R)<=lambda V(U(R))

whenever R,U(R)>=5. The cycle 5,7,10 gives equality. Off that cycle,
even steps use 2<lambda and odd R>=9 use
6R/(3R-1)<=27/13<lambda; increasing a destination potential helps.
The integers 1,2,3,4 have U-orbits in that same set, so an ancestor of
the cycle never drops below five.

Let w be the length-t prefix of (OOE)^infinity, t=3j+e with
e in {0,1,2}. Write q for its odd count. Then

    T_w(x)=c_t(x+5)-R_e,   c_t=3^q/2^t,
    R_0=5, R_1=7, R_2=10,
    c_t=(lambda/2)^t V(R_e)/5.

Track inverse nodes as mu(x+5)-R. As long as fewer than q odd
inverses have been used, the coefficient contains a factor of three;
for an integral ternary anchor the next odd inverse is legal exactly
when -R has a legal integer inverse. Thus R follows integer U-predecessors
of R_e, through and including the q-th odd inverse. After r letters,
k of them odd, the potential gives

    3^k V(R)<=lambda^r V(R_e),
    mu=c_t*2^r/3^k >= (lambda/2)^(t-r)V(R)/5.       (1)

The q-th odd inverse cannot occur at r<t: it would give
mu=2^(r-t)<1, contradicting (1). This bootstraps the argument through
the cut r=t; it does not assume an odd-count bound on the full word.
For every r<=t, mu>=1 and 5mu>=R, hence

    F_r(x)=delta_r*x+beta_r,   delta_r>=1, beta_r>=0.

At the cut these specialize to

    delta=3^i (i>=0),   beta=5delta-R>=0, R>=5.     (2)

In particular no pre-cut word decreases any positive real x. For any
positive integer Y having literal prefix (OOE)^j, the same calculation
also excludes smaller inverse ancestors through its equal-length cut,
independently of v3(Y).

## Ternary anchor zero

At x=0 every cut value is the nonnegative integer beta. All subsequent
legal inverse values are therefore nonnegative integers. Along these
steps beta/delta is unchanged by E and decreases by 1/(2delta) at O,
where delta denotes the coefficient before that letter. Its cut value
is less than five.

If a later coefficient were below one, the integral beta would be one
of 0,1,2,3,4. A zero endpoint has forward orbit {0}; consequently it
can only reach a zero cut, whose legal inverse continuations are all
even and cannot reduce its coefficient. For a positive endpoint, its
forward orbit lies in

    S={1,2,3,4,5,8}.

For every cut with beta in S, equation (2) implies delta>=beta.
Indeed delta=1 forces beta=0; delta>=9 suffices immediately. If delta=3,
only beta=3,4,5,8 need exclusion. The first two require R=12,11,
whose U-orbits reach the 1-cycle. The latter two require R=10,7.
Writing the cycle positions of 5,7,10 as 0,1,2, the condition
U^t(R)=R_e with t=e mod3 forces R to have position zero. Thus
R=10,7 are impossible. Values beta=1,2 already satisfy beta<=delta.

Along any positive inverse path the ratio delta/beta is nondecreasing.
The hypothetical later endpoint would therefore have delta>=beta>=1,
a contradiction. All subsequent coefficients are at least one, and all
intercepts stay nonnegative. This proves the assertion at (-5,0).

## Ternary anchor three

It suffices to consider t=3j: extend any shorter phase to the next full
OOE block, then prepend the reverse of that extension to u. Undoing
these forward affine letters is legal over Z_3 and leaves F unchanged.
At the cut, evaluated at x=3,

    z=3delta+beta=8delta-R >=3delta,
    delta=3^i, beta>=0.

Every later value is a positive integer. The ratio of this value to its
coefficient is initially less than eight and is unchanged by inverse E
and strictly reduced by inverse O. Thus a later coefficient below one
would require an integer endpoint 1<=m<8.

The complete forward orbits of 1 through 7 reach {1,2}, have maximum
26 and form the set

    {1,2,3,4,5,6,7,8,10,11,13,17,20,26}.

If delta>=9 then z>=27, impossible. If delta=1 then beta=0 and z=3;
only m=3,6 from this range reach 3. Their multipliers to 3 are 1 and
1/2, so reversing them cannot reduce the coefficient below one.

If delta=3, then 9<=z<=19, and the possible z from the displayed set
are 10,11,13,17. The associated R=24-z are 14,13,11,7.

- R=14 reaches 5 after three U steps with one odd step. The only
  candidate positive endpoint is m=7, which reaches z=10 in six
  steps with four odds. The resulting coefficient is 3*2^6/3^4=64/27.
- R=13 reaches 5 after six U steps with three odds. Again m=7 is the
  only candidate; it reaches z=11 in one odd step. The coefficient is 2.
- R=11 has a U-orbit reaching the 1-cycle and cannot reach 5.
- R=7 reaches 5 only at times two modulo three, contrary to t=0 mod3.

None contracts. A unit coefficient with negative intercept cannot first
appear after the cut: 3^i*2^r/3^k=1 forces r=0 and i=k=0, which is
already covered by (2). This proves the assertion at (-5,3). Coefficients
above one can have negative intercept here; their finite real exceptions
must not be confused with asymptotic contraction.

## The finite-catalogue consequence and the integer boundary

The binary domain of a word of length t is a residue class modulo 2^t.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
Each inverse integrality guard is a congruence modulo a finite power of
three. A fixed pair therefore has a clopen legality domain in Z_2 x Z_3.
For F(x)=delta*x+beta with delta>0, the inequality 0<F(n)<n can hold
for arbitrarily large n only if delta<1, or delta=1 and beta<0.

Given finitely many pairs, discard the bounded real exceptions of all
other pairs. Neither (-5,0) nor (-5,3) belongs to any remaining legality
domain. A product neighborhood of either point misses their finite union.
The Chinese remainder theorem supplies arbitrarily large positive integers
in that neighborhood, outside the catalogue. At (-5,3), shrink its ternary
neighborhood to 3 mod9, so all these integers have v3(n)=1. This proves
both asserted finite-catalogue failures.

Finally let d=v3(n), and suppose a certificate for the same positive
integer n has t<=v2(n+5) and k<=q+d. Its forward word is a prefix
of the binary word of -5. Before every inverse odd step the coefficient
of n has ternary valuation at least one, so the legality test agrees
with the test at x=0. Induction through the whole inverse word makes
the pair legal at (-5,0), where F(n)>=n has already been proved.
This contradiction gives the stated necessary digit or reserve crossing.

No assertion concerns an actual positive integer equal to either product
point. The obstruction can be escaped by changing the forward meeting
or by using more of the one original integer's ternary information.
The parameterized families of
[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/_index|L5480]]
and [[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_index|L5481]]
do precisely the former. The argument is an obstruction using a negative
control cycle, not a convergence proof, and preserves the positive native
control cycles.
