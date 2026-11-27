---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/positive_cones
title: Positive cone selection and full integer lift prices
desc: |
  Fixed-axis cone selection, complete finite cap paths, a failed moving-tail cone allowance, and the open cofinal integer-fiber estimate.
tags: []
sources: []
created: 2026-10-30T04:44:00Z
updated: 2026-10-30T08:42:18Z
---

# Positive cone selection and full integer lift prices

***

The target is L527 for one unchanged positive ordinary source C=x0+1.
The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|whole integral-block sketch]] retains the source identity, ordinary integer consumer, polynomial real mass, complete integral updates, positive seed and pd-endpoint deposit budget. The missing step is the full selected price at cofinal affordable endpoints. No result here proves that bound.

Write rho=2/3, d=m-1, N=2m-2 and A=P0+P1 X+P2 X^2. Native caps are
(m-1,m-2,m-2), contact is A(z,F)=O(z^N), and every coefficient is integral.
The original price is ||A||_w=sum |P_j[a]|rho^a. The point polynomial
q(X)=A(rho,X) is a different object from this coefficient array.

## Tail coordinates and their excessive sign restriction

Put P=F_<m-1, M=P(rho), B0=A(z,P) and B1=A_X(z,P). Exactly,

    A=B0+B1(X-P)+P2(X-P)^2.

Since F-P=O(z^(m-1)), native contact is equivalent to
B0+B1(F-P)=0 mod z^N together with all native caps. This is linear in the
tail. It keeps every old coefficient and does not discard F^2 convolutions.

A sufficient sign test is

    t_M(q)=(q(M),-q'(M),P2(rho))>=0,    t_M(q)!=0.

It gives q(-C)>0 whenever C>-M, and
q(-C)<=pi_M max(1,C+M)^2, where pi_M=sum t_M. This evaluated price obeys
pi_M<=(1+M)^2||A||_w for M>=0. There is no reverse implication: adding an
integral contact form whose entire point polynomial is zero leaves pi_M
unchanged and can make the original coefficient norm arbitrarily large.
Choosing a short point image still leaves an integer lift problem.

The sign test also changes when the prefix mass increases by h>=0:

    (t0,t1,t2) -> (t0-h t1+h^2 t2, t1-2h t2, t2).

In particular the old square (X-M)^2, with coordinates (0,0,1), leaves the
tail cone for every h>0. It remains positive at every negative X. Thus this
condition can lose a useful selected form without any loss of actual source
nonvanishing.

### Exact finite failure of the tail-cone allowance

Use the literal formal-H1 word P10 of
[[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|the endpoint alignment control]]. At m14, N26, formal pd odd endpoint U27, its first coefficients are c8=1, c9=2, ..., c15=128 and all other coefficients below 26 are zero. Thus

    M=199936/531441,    D=8,
    H=(1+M)^2(4/3)^8=35056013549830144/1853020188851841.

The full saturated contact lattice has rank fourteen. Exact integer linear
constraints imposing every cap and contact row, ||A||_w<=H, t_M>=0 and
t_M!=0 are infeasible according to Z3. The retained model and a reconstruction
from the complete lattice are in the
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|shared executable evidence]]. This is author computational evidence; no independently checked proof object or independent tier is asserted. An exhausted solver limit fails the replay.

The stricter finite allowance therefore fails for this cone. It does not
refute a cofinal H1 bound with an eventual threshold or source-dependent
constant. A search at norm cap 32 did not settle feasibility; no conclusion
at that cap is used. A retained feasible form at cap 64 has exact price
log2||A||_w approximately 5.983471484.

Three retained full integer lifts illustrate the distinct prices:

| m | log2 evaluated tail price | log2 full coefficient price |
| --- | ---: | ---: |
| 14 | -8.584697020 | 7.668644380 |
| 26 | -2.914794171 | -0.985499874 |
| 36 | 0.719852329 | 4.231490680 |

All arrays, signs, caps, contact and original source values are checked
exactly. These are constructed upper prices, never minimum lower bounds.
The small evaluated m14 price does not provide an affordable integer lift.

## A fixed positive cone

[[theory/g1_tower/L12579_positive_cone_normal_updates/_index|The fixed-axis cone recurrence]] uses q(X)=a0+a1 X+a2 X^2 with

    Q_+={q: a0>=0, a1<=0, a2>=0, (a0,a1,a2)!=0}.

It contains the tail cone when M>=0 and gives q(-C)>0 for every C>0, with
q(-C)<=max(1,C^2)||A||_w. It contains each positive half-prefix square and
is unchanged by positive scaling, including multiplication of A by z at rho.
It is a sufficient selector rather than a pointwise equivalent formulation of
ordinary selectedness. The ordinary C4099,m4 example in L12579 has cheap
selected forms and an empty cone.

Positive quadratic selection also appears in
[[theory/g1_tower/L12564_positive_quadratic_identity/_index|the complete positive-block identity]]. The role here is to impose it on the entire integral cap module and retain its full lift price, without a prescribed product representation or a fixed point-image ray.

At m14 the native monomial z^12 X^2 has contact at least 28 and price
rho^12=4096/531441. It belongs to Q_+ and lies outside the tail cone because
M>0. This repairs the finite failure using the same source prefix and caps.

### Complete finite cap paths

The formal P10 word supplies three finite cuts. One 295-bit ordinary integer
realizer C is unchanged across all paths, and its complete actual coefficient
prefix is checked against the word. The cuts are pd endpoints of the infinite
formal word; no claim makes them true pd times of that integer's infinite
continuation. That ordinary integer is not asserted H1.

At each stage the entire saturated cap lattice is used, with no prescribed
head, point image or source value. All 42 retained forms have point polynomial
in Q_+, so they are positive at every C>0. Their full original prices are:

| m | cap stages | largest stage log2 price | native terminal log2 price | log2 endpoint allowance |
| --- | ---: | ---: | ---: | ---: |
| 5 | 4 | -1.754887502 | -1.754887502 | 0 |
| 14 | 13 | 0.452193162 | -7.019550009 | 4.241711442 |
| 26 | 25 | -0.985499874 | -1.180493636 | 9.129948813 |

The allowance is (1+M)^2(4/3)^D. The native C28,m56 control also has a
retained Q_+ form of log2 full price 44.676978744, above its original source
floor. The coefficients, full source integers and exact rational norms, not
these rounded logs, are the checked inputs. No price is asserted minimal.

The cone minima obey exactly

    mu_(m+1)^Q=min(rho mu_m^{Q,+},nu_(m+1)^Q),

with empty minima infinity. Extra contact and nonzero heads are taken in the
complete integer lattices. This follows from L12579 and does not assume
presence at every order. An average extra-contact cost below one bit is
sufficient when all terms used are finite; it is not necessary for a supplier
that uses newly available heads. No infinity is canceled in a telescope.

## The complete image fiber and the remaining estimate

For any cap stage put d=max(caps). The entire integral contact lattice has
point image E under

    A -> 3^d(P0(rho),-P1(rho),P2(rho)).

Let Z be the kernel of this whole polynomial image, not the kernel of a
single fixed-C evaluation. Unimodular HNF supplies E, integral lifts L(v)
and a complete basis of Z. The exact integer-fiber price is

    kappa(v)=min_(B in Z) ||L(v)+B||_w.

It is independent of the arbitrary chosen lift. Bounded integer coefficient
boxes are finite, so a nonempty fiber attains its minimum. The cone minimum
is exactly min kappa(v) over nonzero v in E intersect R_+^3. This integer
cost is not a real relaxed quotient norm or the evaluated l1 price.

The open sufficient estimate is, at cofinally many affordable pd endpoints,

    min_(0!=v in E_m intersect R_+^3) kappa_m(v)
       <= K_C m^k (1+M_m)^2 (4/3)^D_m.                 (Q)

Here U is the odd ordinal after a pd run, N=2 floor(U/2), m=N/2+1,
M_m=F_<m-1(rho), and D_m counts complete nonzero deposits below N. The
source-dependent constants are fixed along one unchanged actual H1 orbit.
Empty cone classes remain infinity. Allowing v to change across the whole
block is essential; a prescribed image can have an unnecessarily costly lift.

If (Q) holds, the proved D_m<=3N/7+O(1) and polynomial mass give full
log price at most 6 gamma m/7+O_C(log m), contradicting the ordinary
fixed-source floor gamma(m-1)-2log2 C. The whole conditional supplier is
target-equivalent by this consumer and converse vacuity. There is no
strictly weaker keystone claim. The unrestricted selected alternative in
[[theory/g1_tower/L12578_pd_endpoint_selected_block_supplier/_index|the open block supplier]] remains available if the cone is too restrictive.

## Failed shortcuts and surviving scope

The unrestricted local obstruction
[[theory/g1_tower/L12574_unbounded_selected_cap_exchange/_index|also prevents a uniform per-exchange cone factor]]: its old form -L and native z(X-a)^2 lie in Q_+, while the lower bound applies to every nonzero new form. The ratio remains at least 12b^2/(35+20b), unbounded. This does not refute the whole block estimate with its complete mass allowance.

Image rank three establishes qualitative cone presence at that order, not a
price for its integral lifts. All seven retained C28 cap stages have rank-three
image, while none of their original displayed selected witnesses belongs to
the stricter tail cone up to sign. An image-HNF lift followed by full
image-zero kernel reduction is a valid construction, but its upper price
alone supplies no asymptotic estimate for kappa.

The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/lattice_geometry|actual-rank geometry and nesting controls]] show why a volume bound, an unspecified short dual, or unrelated small finite realizers does not supply (Q). The nonliteral fixed-C control L12577 retains bounded real mass, nonrationality and long zero gaps. A proof of (Q) must use more: the literal cumulative law 1+sum_(k<=j)c_k=2^E_j and the actual-H1 conditions. No such quantitative use is supplied here.

The concrete remaining operation is to bound the complete positive-image
integer fibers jointly over a whole cap block, allowing new images and heads,
and to obtain a finite cone value at cofinal affordable endpoints. The finite
paths above support that operation but leave its cofinal price open.

## Controls and standing

C28 retains its captured input pool and full-module escape. The m3 head group
still has index three. Native and quinary positive cycle roots have zero
terminal source image and no Q_+ representative. The signed root C=-9 does
not satisfy the C>0 positivity hypothesis. At C63 the derivative value -64
still pays its complete six-bit source factor; changing sign or point
coordinates creates no additional contact. Delta(M)=9(M-7)/4096 and the
negative quinary closing margin remain unchanged.

The deductions are author-recorded; the finite infeasibility uses the named
solver. No independent review, cofinal H1 supplier, or solution of L527 is
claimed. The shared evidence checks the full finite inputs from ordinary
repository paths, including under `python -O`.


The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|full joint-fiber continuation]] supplies exact paid rounding in complete point and source kernels. In particular the C4099 empty-cone control has full selected minimum20/9 and primitive-value minimum50/9; it must not be replaced by a primitive-value calibration. Its cofinal literal-H1 price estimate remains open.
