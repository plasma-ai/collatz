---
name: research/g0_cycles/nonone_returns/seeded_resets/calculus
desc: "Exact phase-aware defect identities, dyadic and ternary reset gates, and an ordinary unbounded cancellation family."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# research/g0_cycles/nonone_returns/seeded_resets/calculus

***

Put

    h_B=73, h_O1=101, h_O2=143, h_T=103,
    U=17M+h_p*2^d-h_q.

For negative carry and positive debt, U is a positive even integer:
h_p*2^d-h_q>=2*73-143=3. At a crossing seed it is also positive,
using 0<L<2^d/3.

Define the edge kicks

    kappa(B,2)=210, kappa(O1,2)=126,
    kappa=0 on the other four grammar edges.

The identity 17+2^a h_p'-3h_p=kappa(p,a) gives, on every native row,

    2^b U'=3U+kappa(p,a)*2^d-kappa(q,b).            (4.1)

Both left and right defects are essential. For a transition of length t,
division sums A,B and initial debt d, iteration gives

    2^B U_t=3^t U_0+2^d D(alpha)-D(beta),           (4.2)
    D(alpha)=sum_i 3^(t-1-i)*2^(A_i)*kappa(p_i,a_i).

The right polynomial uses B_i. The coefficient alphabet is {0,126,210}.
Both polynomials are of one actual path; this is not separate-prime admission.

## Pure runs

For n complete paired R2 periods, at the same phase pair and debt,

    U_n=3^(4n) U_0/2^(6n).

Since U_n is even,

    U_0=2^(6n+r)V, U_n=3^(4n)*2^r V,
    r>=1, V positive odd.                          (4.3)

The quotient U_0/64^n is always even, so an odd-quotient normalization is false. The observed
r=1..6 at maximal arithmetic runs is not used universally at a low-debt
or artificially truncated boundary.

If both endpoints are inside the cone, a precise bound is

    2*3^(4n)<=U_n<17*4^d+h_p*2^d-h_q.              (4.4)

Also 2^(6n+1)<=U_0. These integer bounds avoid the rounded small-debt
constants, and still do not cover mixed transitions.

### Complete dyadic reset gate, proved

Let nu=v2(U), nu'=v2(U'), and d>=2.

- If the right edge is a defect, b=2, nu=1, and
  U=3*kappa_right mod 8. Indeed the left kick is divisible by eight,
  as is 2^b U'.
- With no defect on either side, nu'=nu-b.
- With a left defect but no right defect, if nu!=d+1 then
  nu'=min(nu,d+1)-b. Only the cancellation case nu=d+1 can
  raise precision.

These alternatives exhaust the rows. They do not bound the size of
a cancellation. Unbounded ordinary resets occur in [[theory/g0_cycles/L8627_frozen_prefix_cone_families/_index|the internal family]].

### Complete ternary reset gate, proved

Every forward endpoint satisfies 3|U'. In an inverse row set

    J=(kappa_right-kappa_left*2^d)/3,
    U=2^b U'/3+J.

For J=0, v3(U)=v3(U')-1. For J!=0, set tau=v3(J). If
v3(U')-1!=tau, then v3(U)=min(v3(U')-1,tau).
A ternary increase is possible only at v3(U')=tau+1.

The possible nonzero-kick valuations are exactly:

- 0 for a lone 70-kick or unequal nonzero kicks;
- 1 for a lone 42-kick;
- v3(2^d-1) for equal 70-kicks;
- 1+v3(2^d-1) for equal 42-kicks.

Thus tau<=1+v3(2^d-1). This last valuation is zero for odd d
and 1+v3(d) for even d, by the elementary lifting identity for
4^(d/2)-1. Large new precision arises only at explicit low incoming
valuations. Its size and repeated occurrence are still uncontrolled.

Finite coverage: `exact_checks.py` checks (4.1) on all 116877 edges
of the 162645-state union of 87264 seeds through initial debt 14.
`reset_gates.py` checks all 51285 negative-to-negative edges:
11583 right-defect edges, five left-cancellation gates, 21363 ternary
cancellation cases. The largest observed forward dyadic and reverse
ternary jumps are both eleven. Native debts and phases are retained.

There are four detected successive pure-run transitions with no left
defect in that finite seeded graph. One is

    (13,1095,B,B) --(1,1)--> (13,-2453,O1,O1)
      --common 1221--> (13,-16031,O1,O1)
      --(1,2)--> (12,-14071,O2,T),

then another full pure pair period. The right-only defect repays a debt
unit and resets dyadic valuation from one to nine. This does not refute
a formula with unspecified constants, but it exposes the unpaid input
in the proposed budget based only on left short blocks.

## Unbounded internal cancellation

At d=12+8r, L=(2^d-101)/17, the ordinary seed X=7,
Y=7*2^d+L realizes rows (1,1),(1,2). The two shifted carries are
U1=6*(18*2^d+7) and U2=81*2^d. Thus a right-only defect
raises v2(U) from one to d, with no universal cap. The full
continuation of this family is nevertheless confined by L8627.
The mixed defect identity must retain both kicks; counting only left
short blocks does not control renewed right precision.
