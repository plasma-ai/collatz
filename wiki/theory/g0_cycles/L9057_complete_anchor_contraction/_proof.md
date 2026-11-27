---
name: theory/g0_cycles/L9057_complete_anchor_contraction/_proof
desc: "One complete source and a fixed smooth anchor give a finite exhaustive contraction decision."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9057_complete_anchor_contraction/_proof

***

The common affine identity in a same-cell pair is equivalent to

$$bN(t)-aD=\alpha S,\qquad S=bN-aD>0.$$

The left side is integral and p is prime to 6. Hence s<=v_3(S) and
u>=-v_2(S). If a,b are odd then N(t),D are odd, making the left
side even and improving the latter bound by one. In every case
u_min<=0: in the odd/odd case S is even, and otherwise the displayed
bound is nonpositive.

Since p>=1 and alpha<1, 2^u<3^s<=3^v_3(S); this bounds u above.
Also s<=u_min-2 would force 2^u/3^s>=9*(2/3)^u_min>=9,
so s>=u_min-1 is a safe finite lower bound. For each such u,s,

$$1\le p<3^s/2^u.$$

Put M=2^u3^(-s)S, which is an integer on this rectangle.
Positive odd N(t) is exactly positivity together with

$$pM+aD\equiv b\pmod{2b}.$$

Solve this linear congruence by its gcd condition and modular inverse,
intersect with the finite p interval and positivity, and keep p prime
to 6. For each resulting N(t), follow the forced odd rational map from
N(t)/D for exactly K steps. Reject if an exact positive exponent is
unavailable, the exponent sum exceeds A, or the endpoint and total A
do not match. Accepted paths are precisely positive literal same-cell
targets. There is no unproved time-to-return cutoff: the required word
length is the original K. An implementation limit must fail with no
verdict, never certify exhaustion.

Every solution has N(t)/D=h+alpha(m-h)<m. The intercept h(1-alpha)
is smooth, so reducing the complete identity modulo D gives the exact
gcd G*gcd(p,D/G), and ordinary integrality transfers. A binary source
has b_w=A-K; every positive-exponent target has b_t<=A-K. Thus a
shorter target root lowers E, fewer blocks lower b, and an equal-b
target lowers the integer minimum. This does not give such a rank
comparison for an arbitrary nonbinary source with b_w<E.

The decision is for the specified anchor at the minimum. It does not
select an anchor, promise any target, or exhaust all affine maps.
Allowing unrestricted source-dependent anchors without a selection
argument can merely encode the unknown target itself.
