---
name: theory/g2_divergence/L4557_separated_pole_gap_transport/_proof
title: "Proof of L4557"
desc: "Exact argument and scope of L4557."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-12-04T00:34:49Z
---

# Proof of L4557

***

Let x_t and y_t be literal positive integer shortcut Collatz orbits.
Write z_x=x+1 and z_y=y+1. Suppose

~~~text
y_t=a_t x_t+b_t,  a_t>0,  delta_t=b_t+1-a_t,
~~~


and the successive affine maps are identities on their actual branch
pairs, not fits to individual endpoints. Equivalently, if epsilon and
tau are the input and output bits at time t,

~~~text
a_(t+1)=3^(tau-epsilon) a_t,
delta_(t+1)=[3^tau delta_t+(1-tau)
             -a_(t+1)(1-epsilon)]/2.                 (1)
~~~


Assume fixed real numbers M>=e>0 satisfy, at every time in question,

~~~text
delta_t in [-M,-e] union {0} union [e,M].              (2)
~~~


There is no upper or positive lower bound on a_t, and no finite-state
assumption. Choose positive integers h,r,k with

~~~text
(5/4)^h e>M,  (3/2)^r e>M,  3^k e>6M,
~~~


and put A=h+k+(k+1)r and B=A+r+2. Then

~~~text
d_y(t)<=d_x(t+B)+2B,
D_y(t)<=D_x(t+B)+6B.                                  (3)
~~~


Here d=v_2(x+1) is the length of the literal odd run, and
D_t=max_(s>=0)(3d_(t+s)-2s). A time is present-dominated (pd) when
D_t=3d_t; H2 means cofinal pd times with one finite depth bound.
Thus x H2 implies y H2.

Proof. During an output all-one run, (1) specializes to

~~~text
input 1: (a,delta) -> (a,3delta/2),
input 0: (a,delta) -> (3a,3(delta-a)/2).               (4)
~~~


The slope is nondecreasing throughout that run. A negative gap stays
negative and its magnitude grows by at least 3/2 per step, so fewer
than r such consecutive steps can stay in (2). A zero gap stays zero
on an input one, and becomes strictly negative on an input zero.
Consequently there is at most one interval of zero-gap common ones.

Consider the preceding positive-gap phase. As long as a<e/6, either
input step increases delta by at least a factor 5/4, since delta>=e.
There are at most h such steps. Once a>=e/6, any input zero which
keeps the next gap positive requires a<delta<=M. Each such zero
triples a, so there can be at most k of them. The at most k+1 common-one
intervals between these zeros each have fewer than r steps. Thus there
are at most A positive-to-positive steps, and at most one extra step
leaving that phase. Leaving the zero phase costs at most one step;
the final negative phase costs at most r. At most B positions of the
whole output run lie outside its unique zero-gap common-one interval.

If its length ell exceeds 2B, that common interval contains t+B and
lasts until at least t+ell-B. Therefore d_x(t+B)>=ell-2B.
For ell<=2B the same inequality is immediate. Taking the supremum over
future times proves (3). The argument is also valid for a finite
truncated output run wholly inside a window satisfying (1)-(2).

Only the gap, rather than the slope or offset separately, has been
confined. Positive pole gaps therefore do have an H2 consumer beyond
the finite-affine-state theorem. This is a one-way transport theorem;
the inverse gaps -delta_t/a_t need not satisfy (2).

There is an ordinary paid calibration with an arbitrarily long
zero-gap interval and both signs. For L>=3 take
n=3*2^(L-1)-2 and m=2^L-1=(2n+1)/3, so 0<m<n. Starting with
a=2/3,delta=2/3, the first L input bits are 0, then L-2 ones,
then 0; the output has L ones. The gap is initially 2/3, then zero
along the common ones, then -3 at the last endpoint. Slopes are
2/3,2,6. Thus M/e=9/2 is fixed while odd-run length grows, as the
proof permits. These are varying finite sources, not an infinite
divergent realization.

## Divergence and the use of one ordinary integer

Let P_x(t)=3^O_x(t)/2^t, and similarly P_y. Exact identities give
a_t=c P_y(t)/P_x(t), with one fixed c>0. Assume finite input real
completion, so K_x(t)=(x_t+1)/P_x(t) is bounded. Bounded completion is an explicit hypothesis of this claim. Its application through L683 is recorded separately in the research sketch; it is not asserted for formal H2 tapes.

If, at cofinally many t, delta_t<=2-eta for one eta>0, then y diverges.
Indeed, a positive integer orbit that does not tend to infinity has a
repeated bounded state, hence is eventually periodic. A positive
ternary cycle has multiplier less than one because its affine carry
is positive. Thus P_y(t) tends to zero exponentially, whereas

~~~text
y_t+1=c P_y(t) K_x(t)+delta_t
~~~


and y_t+1>=2 contradict the cofinal upper bound on delta. This permits
positive gaps and requires neither b<=0 nor a minimum slope. In
particular cofinally nonpositive gaps suffice. Together with (2)-(3),
this gives a complete conditional divergent-H2 transport consumer.

The original integer m=y_0 must still be paid once, with 0<m<n. These
premises do not choose it. Quantified over every hypothetical divergent
H2 source and sufficient for descent, that supplier is L528-equivalent
by the least-source contradiction and vacuity, not a weaker K.

## Local windows and genuine one-point resets

Resets may change the representation of the same actual y at a cut.
They do not satisfy (1), so the preceding global theorem cannot be
applied across them. There is a precise window version that allows
resets between windows and infinitely many coefficient states.

For a positive integer y choose H with

~~~text
(y+1)^3 27^H <= 32^H.                                (5)
~~~


The growth bound z_(t+s)<=(3/2)^s z_t makes every depth-envelope score
after H nonpositive. Thus (5) is an exact finite horizon for D_y(t).
Suppose x is pd at t, d_x(t)<=V, and (1)-(2), with the same M,e, hold
on a window t..t+N, where

~~~text
N>=H+V+floor(2(H+B)/3)+2B+1,  H=H(y_t).              (6)
~~~


For 0<=s<=H, the truncated-run proof gives

~~~text
min(d_y(t+s),N-s)<=d_x(t+s+B)+2B
                     <=V+floor(2(s+B)/3)+2B.
~~~


The last quantity is strictly less than N-s by (6). The output run
therefore ends inside the window, and D_y(t)<=3V+8B by (5).
This extends the forward transfer of
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553]],
whose affine rules come from a finite list and so satisfy (2): slopes and
offsets may be unbounded even within a window, provided (2) holds.

In fact the absolute gap scale may vary between windows. It suffices
to have M_j/e_j<=R for one fixed R; all constants in the run proof
depend only on this ratio. This escape matters: a large necessary M
at one anchor does not by itself refute the window construction.

For cofinally many such windows, divergence follows if their starting
gaps satisfy delta_t<=2-eta and their normalized coefficients

~~~text
C_t=a_t P_x(t)/P_y(t)>0,  log^+ C_t=o(t).             (7)
~~~


The preceding cycle argument applies at these cuts using C_t in place
of c. The output is one original m throughout, including between
windows. Conditions (2), (6), and (7) are quantitative obligations,
not consequences of resetting the certificate at an integer point.

Different windows may start at different paired clocks t_j,r_j,
provided both sequences are cofinal. Apply the local proof to
x_(t_j+s),y_(r_j+s), advancing both clocks one step inside that window.
Then replace (7) by C_j=a_j P_x(t_j)/P_y(r_j)>0 and
log^+ C_j=o(r_j). The H2 conclusion is D_y(r_j)<=3V+8B; the same
cycle argument proves divergence. No bound on r_j-t_j, or comparison
of the clocks between windows, is needed. This does not permit a
coefficient reset inside a window.

The H2 conclusion uses L4506, which equates H2 with finite liminf of the depth envelope. The initial inequality and the local estimate use no finite-completion hypothesis. The divergence corollary uses that additional hypothesis explicitly.


## Scope and controls

The odd fixed point -1 makes a common ternary odd step multiply the pole gap by 3/2 and preserve zero. With the same shifted coordinate, the signed and quinary odd branches add -1. The actual pair x=3,y=1,a=1/2 starts with zero gap but acquires gap -1/2 under either cousin. The proof therefore supplies no signed or quinary orbit exclusion. Resets within the window do not satisfy the proof's identity; L4559 gives a formal control against replacing that identity by a small normalized drift.
