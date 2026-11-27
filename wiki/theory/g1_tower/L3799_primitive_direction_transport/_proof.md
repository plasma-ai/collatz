---
name: theory/g1_tower/L3799_primitive_direction_transport/_proof
desc: Exact primitive transport and integer toll removals retain the accumulated binary denominator price.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:10:47Z
---

# theory/g1_tower/L3799_primitive_direction_transport/_proof

***

## Conventions

Write the complete normalized path as

```text
2^K_i m_(i+1) = 3^D_i m_i + C_i,
N_j = sum_(i<j) K_i,  S_j = sum_(i<j) D_i,
U_j = 2^N_j m_j / 3^S_j = M + sum_(i<j) t_i,
t_i = 2^N_i C_i / 3^S_(i+1).
```

All banks and tolls are positive integers prime to six. The source M is
one fixed ordinary integer on an infinite path. The pointwise floor is
`log2 C_i <= .951 K_i`, and the real envelope has one fixed constant c.
All identities below are finite. Any use of an infinite path keeps this one-source quantifier.

For reduced rational q0,qj with A=M+q0>0 and B=m_j+qj>0, put

```text
b=den(q0), d=den(qj), L=lcm(b,d),
alpha=b*A, beta=d*B, U=L*A, V=L*B,
R=2^N V-3^S U != 0, g=gcd(3^S U,R),
P=3^S U/g, Q=R/g,
H(u/v)=max(|u|,v),
W=(M+1)H(q0)H(qj)out(Q), J=log2 W,
delta'=|B-3^S A/2^N|.
```

Here N=N_j, S=S_j, a=log2(3), and E_j=log2(U_j/M).
Every gcd is the full integer gcd; `out` removes only 2 and 3.
The desired, but unproved, cofinal supplier is

```text
W <= 2^((1-delta)N_j) for some fixed delta>0.          (C)
```

Every mention of a cheap cofinal center below refers to (C); it is not
an existence conclusion of these formulas.

## Exact transport

The natural coherent transport is explicit. Across a complete edge,
write q=u/d in lowest terms, beta=m d+u>0, and set

```text
q' = (3^D q-C)/2^K,
u_raw = 3^D u-Cd,   d_raw=2^K d,
m'+q' = (3^D/2^K)(m+q).                              (P1)
```

For positive integer banks and a toll prime to six, the entire primitive
gcd in this map is

```text
gcd(u_raw,d_raw)
  = 2^min(K,v2(beta)) * 3^min(D,v3(d)).                (P2)
```

No outside prime occurs. For a prime p other than 2,3 that divides d,
the numerator is congruent to 3^D u, which is nonzero modulo p. For p=2,
use `u_raw=3^D beta-2^K m'd` and gcd(beta,d)=1. If d is even beta is
odd; otherwise the denominator has binary valuation K, giving the
displayed minimum, including equal valuations. For p=3 use
`u_raw=3^D u-Cd` and 3 not dividing C: unequal valuations have their
minimum, and when v3(d)=D the denominator bounds the common valuation
by D. This proves the complete gcd formula.

In particular, outside parts of both the denominator d and the shifted
bank numerator beta are separately conserved by exact transport. The
smooth valuations of the shifted bank satisfy

```text
v2(m'+q')=v2(m+q)-K,
v3(m'+q')=v3(m+q)+D.                                 (P3)
```

There is a genuine binary credit at the birth of a direction: a shifted
bank divisible by a high power of two can remain integral for several
edges. It cannot be discarded in a lower bound. For example m=13,q=3
has shifted bank 16 and four bits of such credit. The finite tests retain
this case, along with the 255 control q=1/2, whose denominator grows
immediately.

After all intermediate banks in a block i,...,j-1 are eliminated, put
L=N_j-N_i, T=S_j-S_i and

```text
2^L m_j = 3^T m_i+B_(i,j).
```

The complete toll B_(i,j) is positive and prime to six. This follows
inductively from `B_next=3^D B+2^L C`: parity is retained from the first
term, and the residue modulo three comes from the last toll. Formula
(P2), applied to this **complete** block, therefore gives exactly

```text
q_j=(3^T q_i-B_(i,j))/2^L,
d_j=2^L d_i /
    [2^min(L,v2(beta_i)) 3^min(T,v3(d_i))],
v2(d_j)=max(0,L-v2(m_i+q_i)).                          (P4)
```

The matrix on homogeneous endpoint coordinates is

```text
[[3^T, -B_(i,j)], [0, 2^L]],
```

whose projective integer content is one and whose coefficient height is
at least max(L,aT). Primitive division of an individual vector has
already been paid in (P2); it is not a common projective scalar that
reduces this matrix height. This is the full-prefix moving map requested
by the repair, including joining-bank elimination and exact common
content, rather than a raw grouping estimate.

Fix A=M+q0. Exact transport preserves

```text
rho = 2^N_j (m_j+q_j)/(3^S_j A) = (P+Q)/P.           (P5)
```

Consequently the primitive pair (P,Q), including its sign and full
outside residual, is unchanged. Starting exact transport at the source
with shifted bank equal to A gives rho=1 and Q=0 at every endpoint.
That construction is degenerate and cannot be fed to L3784. Starting
with a nonzero residual at an earlier endpoint repairs degeneracy, but
then (P4) charges the accumulated binary denominator.

There is also a useful bound independent of how source centers are
chosen. At any endpoint with a specified positive rho !=1, let
t=v2(rho). Clearing the common denominators in (P5) gives

```text
v2(U)=N+v2(V)-t >= N-t,
U <= (M+1)H(q0)H(qj).
```

Thus, including the trivial fractional lower bound when N<t,

```text
W >= 2^(N-t) out(Q).                                 (P6)
```

Here P,Q are the relatively prime denominator and numerator of rho-1
as in the definitions above. If t<0 the same displayed bound still holds. A fixed
finite set of projective directions cannot satisfy (C) cofinally. More
generally, any cheap direction must obey

```text
v2(rho) >= delta N+log2 out(Q).                       (P7)
```

If rho itself is used as a moving coefficient, (P7) forces a linear
coefficient height. This does not forbid a representation that puts rho
into the moving **point** instead, or one that pays that linear height
with another proved estimate. It is not a theorem against all moving
forms.

A sharper monotonicity statement holds for a direction born with q_i=0.
Since m_i is prime to six, (P4) gives d_j=2^L and

```text
H(q_j)=max(B_(i,j),2^L),
W_j=W_i H(q_j) >= 2^L W_i,
J_j-N_j >= J_i-N_i.                                 (P8)
```

Transporting a zero endpoint center therefore cannot improve the
absolute deficit J-N. It can extend a finite pre-existing discount,
but that discount becomes a vanishing fraction of the total clock.
Allowing nonzero birth centers or changing directions is outside (P8).

Standing: (P1)--(P8) are proved at author level. They do not use Evertse
or a moving-target theorem. They cover every complete normalized word
and the generalized paths at their stated hypotheses. All C_i have been
retained in B_(i,j); no source or joining bank is free.

### First test of coherent and adaptively born directions

`endpoint_transport.py` checked (P2)--(P4) on 8,543 finite rational
vectors, including binary credit, ternary denominator clearance and
outside denominator content. It checked 7,549 integer refreshes for
the correction valuation stated below. For the path tests, each
direction is born at one of several earlier cuts using the exact
directional lattice from [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|the endpoint-lattice calculation]], then transported across every
intervening complete edge. Prefix source centers and their full heights
are retained. The script checks the complete pair (P,Q) before and
after transport, not just an estimated residual.

The 11,590 nonzero path evaluations had these minimum tested J/N:

| Family | Endpoints | Minimum tested transported prices |
| --- | --- | --- |
| fixed source one | 8,16,32,64 | 1.047635, 1.416848, 1.487070, 1.472346 |
| regular actual | 8,16,32 | 2.006922, 2.241115, 2.381406 |
| shallow-burst actual | 8,16,32 | 2.034774, 2.162975, 2.232770 |
| actual seed seven | 2,4,6,8 | .583103, .683280, .619493, .691971 |

Some transported choices improve the earlier finite searches, notably
the source-one endpoint 16. No displayed family supplies (C) at the
tested large endpoints. These are first tests and do not refute an
H1-conditional cofinal supplier. Actual finite realizers still vary
with the word; their complete original source height remains paid.

## Repair: allow direction changes and price the corrections

The exact-transport obstruction leaves an immediate repair: change
direction when the binary denominator becomes expensive. Let q'_j be
the transported endpoint value and replace it by q_j. If

```text
s=v2(den(q'_j)) > v2(den(q_j)),
epsilon_j=q_j-q'_j,
```

then the ultrametric equality gives

```text
v2(epsilon_j)=-s,   H(epsilon_j)>=2^s.                (P9)
```

Rounding to an integer is one instance. A correction can have a very
small real absolute value and still have exactly this denominator
price. On the other hand, the supplier price W charges its two final
centers, **not** a sum of all intermediate correction heights. It
would be invalid to add the prices in (P9) to W without a proved
telescoping or moving-form inequality. No such extra charge is assumed.

For an arbitrary rational center sequence the entire reset data is

```text
E_i=C_i+2^K_i q_(i+1)-3^D_i q_i,
2^K_i (m_(i+1)+q_(i+1))
    =3^D_i (m_i+q_i)+E_i,
2^N_j (m_j+q_j)
    =3^S_j (M+q_0)
       +sum_(i<j) 2^N_i 3^(S_j-S_(i+1)) E_i.          (P10)
```

These identities construct the corrected fixed-dimensional moving
point and its nonzero residual exactly. The E_i are signed rationals;
their denominators and cancellations must be included before primitive
division. E_i=0 on a block is exact transport and pays (P4). Resetting
q_i=0 at every bank retains the original C_i and the entire growing
support. Intermediate choices do not, by their existence alone, give a
bound for the outside part of the sum in (P10).

Two ways to attempt a moving-target use have precise
boundaries. A full block transport has coefficient height at least its
binary clock, by (P4), so it is not a small moving coefficient on a
block carrying a fixed fraction of total height. If blocks have clocks
o(N), individual transport coefficients may be small when their ternary
clocks are also o(N). The given toll saving on any one such block is
only a local saving; no fixed positive multiple of total N has been
obtained from it. Summing those local savings requires exactly the
growing-support estimate or a new bound on the corrected residual in
(P10). Calling the local errors small in an absolute sense does not
verify the normalized precision hypothesis of a moving-target theorem.

Standing: the correction identity and valuation price are proved. The
assertion that their sum can be charged to W is not used; the correction counterexample below refutes its unrestricted form. A cofinal sequence of adaptively refreshed endpoint directions
remains open. The preceding arithmetic excludes only fixed coherent
directions and the stated zero-center transport, not this repair.



## Test the correction charge itself, then repair its positivity

It is tempting to make adaptive refreshing close the argument by
charging every intermediate correction height to the final W. That
unrestricted assertion is **false**, even on an integral floor cycle.
Take two edges (D,K,C)=(5,8,13) at bank one and centers

```text
q_0=0, q_1=1/2, q_2=0.
```

The corrections after exact transport and their corrected tolls are

```text
epsilon_1=141/256, epsilon_2=-217/512,
E_0=141, E_1=-217/2,
3^5 E_0+2^8 E_1=6487.
```

The full original-source final price is W=2*6487=12974, whereas
`H(epsilon_1)H(epsilon_2)=2^17`. The correction product has not survived
elimination as a lower charge on the final residual. This is exactly
the signed cancellation introduced by centering, not a failed
primitive gcd computation.

Positivity of the corrected tolls alone does not repair the assertion.
Replace q_1 by 2^(-R), R>8. Both corrected tolls

```text
E_0=13+2^(8-R),   E_1=13-243*2^(-R)
```

are positive. The final residual and W are still 6487 and 12974, while
the two correction heights are 2^R and 2^(R+8). Their product is
unbounded with all original endpoints, clocks and tolls fixed. Thus
there is no uniform positive-coefficient lower bound for their summed
heights in terms of final J. Any valid additive accounting must impose
and prove an additional restriction on the correction sequence.

A natural actual-word restriction is to remove **integer** portions of
the given positive tolls: set E_i=C_i-alpha_i with
`alpha_i in {0,...,C_i}`, and start with q_0=0. This repair has an exact
first-change law. If a is the first index with alpha_a>0, then

```text
-2^N_j q_j = sum_(i<j) 2^N_i 3^(S_j-S_(i+1)) alpha_i,
v2(-2^N_j q_j)=N_a+v2(alpha_a),
den(q_j)=2^(N_j-N_a-v2(alpha_a)).                     (P17)
```

Indeed `alpha_a<=C_a<2^K_a`, so the first nonzero term has binary
valuation strictly below N_(a+1), while every later term is divisible
by 2^N_(a+1). There can be no cancellation at that first valuation.
All shifted banks stay positive because all E_i are nonnegative.

For any one fixed sequence of these integer removals, (P17) excludes a
cofinal linear saving: the first changed index is fixed, and final
endpoint height alone is 2^(N-O(1)). This remains true with infinitely
many later changes. A construction that chooses a different removal
history afresh for each terminal j lies outside that conclusion. For
such a construction, a cheap price requires its first changed clock
to move macroscopically into the prefix:

```text
N_a+v2(alpha_a) >= delta N_j+log2(M+1).
```

It therefore cannot silently reuse the same early reduction across
cofinal endpoints. The unmodified initial support and its outside
residual still need to be paid.

`endpoint_positive_refresh.py` checks the signed example, four members
of the positive-rational family, and **all** positive-integer removals
for one, two and four repeats of the (5,8,13) cycle. The respective
13,195,38,415 nondegenerate cases satisfy (P17). The best corrected
tolls are (13), (13,0), and (13,0,0,0), with

```text
J=N-8+log2(26).
```

These are the zero-endpoint transports already priced by (P8): the
finite discount is preserved, not amplified linearly. This finite
optimization does not establish that the same choices are optimal for
longer cycles or for a growing path.

Standing: unrestricted additive correction charging is false with an
exact fixed-endpoint counterexample; its positive-rational variant is
also false. The integer-removal first-change law is proved. Recomputed
histories and other rational corrections remain outside that law and
open at the full price (C). This repair has been attempted, not merely
listed as a possible way past the signed obstruction.

**Verification scope.** Author-recorded argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|shared finite evidence]] replays the exact controls; no independent tier is inferred.
