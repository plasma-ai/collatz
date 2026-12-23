---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments
desc: "First-descent and discrepancy-clock repairs, a conditional surplus budget, and exact failures at the surviving-record payment."
tags: []
sources: []
created: 2026-10-24T22:50:00Z
updated: 2026-12-22T21:08:49Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments

***

The target is convergence of every positive integer under shortcut 3x+1.
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|whole
fixed-annulus argument]] reduces it to a signed reset payment. This note
retains attempted suppliers, their exact failures, and the remaining
input. All proofs and checks here have author standing only. None is a
proof or refutation of convergence.

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Let A_t(x) count odd
entries before time t. For an original pair n,n+1 write

~~~text
X_t=T^t(n), Y_t=T^t(n+1), d_t=A_t(n)-A_t(n+1),
a(x)=v_2(x+1), r_t=a(X_t)-a(Y_t),
Qhat_t=d_t^2+d_t*r_t+r_t^2/2>=d_t^2/2,
R(x)=3^a(x)*(x+1)/2^a(x), P_t=log(R(X_t)*R(Y_t)).
~~~

The [[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus|compensated
energy calculus]] proves

~~~text
Delta Qhat=d(z+w)+r*w+(z^2+w^2)/2,                       (1)
z=(X mod 2)-(Y mod 2),
w=b_reset(X)-b_reset(Y),
b_reset(x)=0 on odds and a(x/2) on evens.
~~~

## Fixed gates and the scope of envelope arguments

The original larger-endpoint window is
W_t=max_(0<=j<=2 bit_length(max(X_t,Y_t)))
[Qhat_(t+j)+beta P_(t+j)^2-j].
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|L1408's uniform upper bound is false]].
Two individual positive starts give the following finite comparisons.

| Original n | t | (X,Y,d) | W_t for beta=0 | W_(t+1) for beta=0 | Increment |
| --- | --- | --- | --- | --- | --- |
| 156977263 | 506 | (233,2,55) | 3351 | 7301/2 | 599/2 |
| 844995354 | 178 | (2,604081637,-32) | 2723/2 | 2137 | 1551/2 |

The first increment is at least 599/2 for every beta>=0; the second
is asserted only for beta=0. Neither excludes all finite constants C.

At the fixed gate (233,2,D), the beta=0 old window has value
D^2+6D-4 for D>=5. A new point at lag 17 from the old state has
coefficient 11D, versus the old maximum coefficient 6D, and gives

~~~text
Delta W^(beta)>=5D+49/2
  +beta*((log 10935)^2-(log 2673)^2).                    (2)
~~~

The [[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_refutation|refutation of L1408]]
uses the other terminal phase (233,1,D). For n=2^K*w-1 the time-K
configuration is (3^K*w-1,w,K). First visits and coalescence give
choices with arbitrarily large D at (233,1,D), where the bound in
(2) holds with 51/2 in place of 49/2. The upper start 2^K*w descends
at step one for K>=1. The positive example n=1279 reaches (233,2,7)
at time 31. The known 22-step adjacent return adds equal odd counts
to both coordinates, so it cannot increase their difference.

There is a valid general envelope necessity. If V>=c*d^2-C_0 and
Delta V<=C_1 along every admissible trajectory, then every future lag j
with discrepancy increment u_j requires

~~~text
V(X,Y,D)>=c*(D+u_j)^2-C_1*j-C_0.                       (3)
~~~

At a fixed convergent gate, a finite horizon that misses the largest
linear-in-D coefficient forever would violate this requirement if
unbounded positive D were reachable there. This conditional argument
does not exclude horizons growing with D, signed averages, or every
formula using a finite configuration. Nor does it prove that a supplier
must locate the last future maximum or bound its time by log size.

The multiplicative identity is also insufficient by itself. If
Pi_x(t)=product_(j<t, T^j(x) odd)(1+1/(3T^j(x))), then

~~~text
3^d_t=(X_t/Y_t)*(1+1/n)*Pi_(n+1)(t)/Pi_n(t).           (4)
~~~

Removing the explicit terminal factors (4/3) from these products leaves
an uncontrolled preterminal ratio. No bound on that ratio, or equivalence
between unbounded gate discrepancy and terminal residence alone, is held.

## A finite surplus bridge with an unproved input

For a single original x let

~~~text
c_t(x)=A_t(x)-t/2, ell(x)=log(x)/(2log 2),
U_i(x)=sup_(t>=0)(A_t(x)-A_t(i)), i=1,2,  U(x)=U_2(x).
~~~

Since A_t(2)=floor(t/2), c_t<=U(x). Exact recurrences are

~~~text
U_1(x)=max(0,(x mod 2)-1+U_2(Tx)),
U_2(x)=max(0,(x mod 2)+U_1(Tx)),
(U_1(1),U_2(1))=(0,1), (U_1(2),U_2(2))=(0,0).         (5)
~~~

These hold for extended nonnegative values and do not assert finiteness.
For positive integers the odd step multiplies by at most two. Therefore

~~~text
1<=T^t(x)<=x*4^c_t(x),       c_t(x)>=-ell(x).            (6)
~~~

There are exactly a(T^t(x)) consecutive odd steps from the current
endpoint. Hence e_t=c_t+a(T^t(x))/2=c_(t+a(T^t(x))) and, if U(x)<infinity,

~~~text
-ell(x)<=e_t<=U(x),
0<=a(T^t(x))/2<=U(x)+ell(x),
R(T^t(x))=T^(t+a(T^t(x)))(x)+1<=1+x*4^U(x).            (7)
~~~

For one original pair put K_n=max(U(n),U(n+1))+ell(n+1).
Both |d+r/2| and |r|/2 are at most K_n: the first is the difference
of the two e_t, and the second the difference of two nonnegative
half-valuations lying in [0,K_n]. Consequently

~~~text
Qhat_t<=2K_n^2,
Qhat_t+beta P_t^2<=J_n,
J_n=2K_n^2+beta*[log(1+n*4^U(n))
                       +log(1+(n+1)*4^U(n+1))]^2.      (8)
~~~

Any finite future maximum of this nonnegative score minus j lies in
[0,J_n], including after the first-descent censorship below. Its positive
new-record cost is therefore at most J_n. This needs no bound on when a
future maximum occurs. The open quantitative input

~~~text
(LOG-U) There exist finite kappa,C_0>=0 such that
        U(x)<=kappa*log x+C_0 for every positive integer x
~~~

would give, for beta=0,
B_t<=2[(kappa+1/(2log 2))*log(n+1)+C_0]^2. No proof of LOG-U is
obtained. The zero-intercept coefficient kappa=7/2 is false:
U_1(63728127)=U_2(63728127)=65, whereas
(7/2)log(63728127)<(7/2)*26*(7/10)<65.

Even mere finiteness of U for every positive integer is equivalent to
convergence. Finiteness bounds the height by (6), hence the deterministic
integer orbit eventually cycles. A cycle other than 1,2 would stay at
least 3, and the odd-factor bound 3+1/x<=10/3 would force its odd
frequency to be at least log(2)/log(10/3)>1/2, contradicting finite U.
Conversely convergence makes U finite. Thus (8) is a conditional bridge,
not an independent estimate. For 3x-1 the control cycle has infinite
centered surplus; for 5x+1 the odd multiplier exceeds two, invalidating
(6). Neither control is incorrectly disposed of by this bridge.

## Retaining a least bad integer while stopping earlier debt

For each original upper start m=n+1>=2 define

~~~text
tau_m=inf{t>=1:T^t(m)<m},
S_t^m=Qhat_t if t<tau_m, and 0 otherwise,
h_t^sharp=2 bit_length(max(X_t,Y_t))+2|d_t|,
W_t^sharp=max_(0<=j<=h_t^sharp)[S_(t+j)^m-j].           (9)
~~~

Once stopped W^sharp is zero. Every finite window is computable without
assuming convergence, by testing the original threshold at its finite
future times. A least bad m is never stopped and its good neighbor
forces |d_t|>=alpha t-O_m(1), alpha=log(2)/log(10/3)-1/2>0.
Since W^sharp>=d_t^2/2 while active, the open supplier

~~~text
(Usharp) There exists finite C>=0 such that for all m>=2
         and all t<tau_m, Delta W_t^sharp<=C
~~~

would prove convergence. Allowing C_m depending on the original m is
equivalent to convergence. No converse from convergence to uniform
Usharp is held.

This repair escapes the conditional fixed-gate premise in two ways.
A surviving fixed upper endpoint g forces m<=g, leaving finitely many
original starts. If g is known to converge and is nonterminal, each
such start visits it at most once; thus its reachable discrepancies
are bounded. A terminal upper endpoint forces m<=2. Independently,
the |d| term eventually covers every future maximum at a fixed
convergent gate as |d| increases. A clock independent of D does not
model this repair.

For example the old gate witnesses n=156977262 and 156977263 stop at
times 51 and 1. The surviving upper-233 gate has eight occurrences for
2<=m<=233, with maximum |d|=6. Its terminal-lower occurrences are
(m,t,X,d)=(27,16,1,-6),(31,13,1,-5),(47,12,1,-5),(71,11,1,-5).
These finite facts do not establish Usharp. Indeed a larger finite test
gives n=364357862,t=6,

~~~text
(X,Y,d)=(153713474,1383421265,-2), h=66, W^sharp=258,
(X',Y',d')=(76856737,2075131898,-3), h'=68, W'^sharp=873.
~~~

The first descent is at time 164. Thus every C<615 is false, but the
existential uniform bound is open.

Put F_s=S_s^m-s, M_t=max_(t<=s<=t+h_t^sharp)F_s. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments|exact
boundary identity]] gives B_t=[M_(t+1)-M_t]_+=[Delta W_t^sharp-1]_+.
At most five new times appear. Their number does not bound their heights
relative to the old maximum. This surviving-record payment is the
remaining link in (9).

## An active reset still defeats the local score

For n=2^K-6,m=2^K-5,K>=6 the upper endpoint stays above its original
threshold through time 4. At times 3 and 4,

~~~text
(X_3,Y_3,d_3)=(3*2^(K-3)-2,9*2^(K-3)-5,-1),
(X_4,Y_4,d_4)=(3*2^(K-4)-1,27*2^(K-4)-7,-2),
r_3=-2, Qhat_3=5, r_4=K-5,
Qhat_4-Qhat_3=(K^2-14K+43)/2.                           (10)
~~~

Also R(X_3)=3*2^(K-3)-1<3^(K-3)=R(X_4), while
R(Y_3)=R(Y_4)=81*2^(K-5)-9. Thus the local Qhat+beta P^2 has
unbounded upper drift for every fixed beta>=0 even before first descent.
This does not refute Usharp: a window may already hold the cost.
Its complete stopped-window tests at K=6,8,16,32,64,128,256,512 give
B=0 in all eight cases. No all-K conclusion is inferred.

The prescribed common-odd family n=2^(j+1)-2 instead has initial
Qhat=(j+1)^2/2, then Qhat=1 throughout its common-odd segment, while
remaining active. The original calibration E_2(2)=5/2 is unchanged.

## Signed averaging and a failed injectivity premise

Keep the original annular weights and put

~~~text
I_t(n)=1_(t<tau_(n+1)),
Z_N(t)=(1/N) sum_(N<=n<2N) I_t(n)*Qhat_t(n).
~~~

The statement that every fixed dyadic N>=2 admits finite C_N with
Z_N(H)<=C_N(1+H) for all H is convergence-equivalent: a least bad edge
is never removed and grows quadratically, while convergence eventually
removes every edge of a fixed finite annulus. The stronger proposed input

~~~text
(ZA) For every dyadic N>=2 and H>=0,
     Z_N(H)<=Z_N(0)+H=3-2/N+H
~~~

is open. Its unit one-step strengthening is false:

~~~text
Z_16(29)=241/32, Z_16(30)=363/32, Delta Z_16=61/16.      (11)
~~~

Only upper starts 27 and 31 remain active. Their rows (m,X,Y,d,Qhat)
are (27,2,566,-8,64),(31,1,638,-8,113/2) at time 29 and
(27,1,283,-8,145/2),(31,2,319,-7,109) at time 30. The correct identity is

~~~text
Delta Z_N=avg I_t*[d(z+w)+rw+(z^2+w^2)/2]-D_N,
D_N=avg (I_t-I_(t+1))*Qhat_(t+1)>=0.                    (12)
~~~

Removal helps, but the surviving signed term is unbounded by this identity.
Exact all-time checks for N=2,4,...,65536 pass ZA. The largest measured
initial slope (Z_N(H)-Z_N(0))/H is 185/528 at N=16,H=33. These are
finite checks. For N=2 the stopped energy is 2,1/2,1/2,1/4,0 at H=0,...,4;
it is a different observable from E.

First-descent survival does not make current upper endpoints injective.
The starts 311291 and 311295 both stay at least their initial values
through time 56, but both reach 648425 with 36 odd steps. Every prefix
affine slope is at least one. Consequently, for every integer u>=0,

~~~text
m_1=311291+2^56*u, m_2=311295+2^56*u,
T^56(m_1)=T^56(m_2)=648425+3^36*u                      (13)
~~~

are surviving starts in the same dyadic annulus. Survival of the lifts
follows by subtracting their initial values from the affine prefix
formula. They stay in one annulus because their difference is four and
the integer multiples of 2^56 are at distance at least 2^56 from the
next larger power-of-two boundary. No unbounded-multiplicity conclusion
is claimed.

A valid repair also stops m when T^t(m)=T^t(k) for any original
1<=k<m. Include the smaller competitors even if previously stopped.
This finite-at-each-time rule preserves a least bad integer and makes
surviving upper images injective. It does not restore the unit one-step
bound: neither 27 nor 31 in (11) is removed, and both means are unchanged.
No cumulative payment follows from injectivity alone.

For 3x-1 the stopped N=4 annulus keeps only upper start 5, giving
Z_4(H)/H^2 ->1/36. For 5x+1 the surviving edge 12,13 gives
liminf Z_8(H)/H^2>=1/9800. The original unfiltered controls remain
E_4(H)/H^2 ->1/9 and liminf E_8(H)/H^2>=1/9800. Any proof using
(12) therefore needs positive-3x+1 arithmetic beyond generic censoring.

## First-descent landing slack and post-mortem

The surplus bridge suggests induction at the first descent. If
M(x)=sup_t c_t(x), then for y=T^L(m)<m at its first descent,

~~~text
M(m)=max(max_(0<=j<L)c_j(m), c_L(m)+M(y)).               (14)
~~~

Trying to pay the second term by f(m)-f(y) fails for every
f(x)=p(log x)+g(v_2(x+1),v_3(x+1)), with p of degree at most two and
arbitrary finite-valued g, even with a fixed allowance per block.
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_index|L1409
constructs first descents with unbounded c_L, bounded squared-log drop
and fixed endpoint valuation pairs]]. This is a scoped obstruction to
the proposed induction, not a refutation of LOG-U or all correctors.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|full-unit
analysis]] gives the complete cofactor transport and tests run-end and
valuation-times-log corrections. Its
[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|stacked
near-return obstruction]] also excludes locally controlled subcubic-log
corrections with arbitrary valuation and fixed-modulus dependence.
The prefix term in (14), bounded for every m, is already equivalent to
convergence. A finite landing correction by itself exists classically
by recursion along strictly descending starts; it supplies no prefix
bound. A useful explicit induction must control both terms.

The whole repaired sketch has the following standing:

| Link | Standing | Exact remaining input or failure |
| --- | --- | --- |
| Least bad original pair has linear odd-count separation | Proved | Positive integrality and its good neighbor. |
| First-descent and original-order coalescence stopping preserve that pair | Proved | Finite decisions at each fixed time. |
| Finite window is coercive on a surviving edge | Proved | Immediate from its lag-zero term. |
| Uniform surviving-window drift, Usharp | Open | New-record excess relative to the old maximum. |
| Stopped local score pays its resets | False | The active positive family (10). |
| Original-weight cumulative ZA | Open | The surviving signed term in (12). |
| Unit one-step mean or injectivity from survival alone | False | (11) and (13). |
| Surplus bridge assuming finite U, or quantitative LOG-U | Proved conditionally | Finiteness is convergence-equivalent; LOG-U is unproved. |
| First-descent block payment by quadratic log and two valuations | False | L1409, including arbitrary finite-valued valuation corrections. |

Stopping and a discrepancy-dependent clock repair the fixed-gate argument's
hypotheses; they do not produce a signed payment. Local threshold payments,
cumulative averaging, coalescence counting and first-descent induction
have therefore been tested at their own scopes. The named broken link is
**signed payment for surviving future records**. One must compare a new
record with the old maximum, or pay the corresponding original-weight
cumulative signed sum. No concrete coefficient law giving either is held.

A full odd-unit-cofactor landing correction escapes L1409, but must
pay its explicit near-return blocks with fixed valuation pairs. An
original-annulus cumulative comparison escapes the one-step failure,
but must account for (11) without changing weights and must fail on both
cyclic controls. These are possible new mechanisms, each with a first
test; no working payment formula is supplied. Enlarging a finite census
would not fill either missing implication.

## Reproducible evidence

The [local evidence](evidence/_index.md) replays (10)--(13), the window
and surplus witnesses, the conditional budget on finite convergent
examples, and the all-time ZA tests for the stated finite annuli.
The L1408 and L1409 evidence separately check their exact witnesses.
Optional search sources retained with the local evidence reproduce the
finite window and surplus censuses; their outputs supply examples, never
the missing infinite bound. No result here depends on scratch storage.
