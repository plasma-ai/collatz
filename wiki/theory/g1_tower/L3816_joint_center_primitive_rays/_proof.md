---
name: theory/g1_tower/L3816_joint_center_primitive_rays/_proof
desc: An arbitrary rational source center and one primitive direction determine both centers, their joint gcd and an exact fully paid success criterion.
tags: []
sources: []
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:40:50Z
---

# theory/g1_tower/L3816_joint_center_primitive_rays/_proof

***

## Conventions

For a rational in lowest terms u/v, v>0, let H(u/v)=max(abs(u),v). The outside part removes factors two and three. All denominator clearings below use their joint least common multiple and all gcds are full integer gcds. An equation for arbitrary positive banks is not asserted to have an actual integer word realization.

## Unshifted primitive direction

Choose positive coprime integers r,b with r odd and 3 not dividing b, and
put

    Q=2^N b-3^S r !=0,    Delta=r m-b M.

For any reduced rational p/q with q>0 and p+M q>0, define BOTH centers
by

    q_0=p/q,
    q_j=(b p-Delta q)/(r q).                           (J1)

Then m+q_j=(b/r)(M+q_0)>0. Every rational pair with this positive centered
ratio is obtained in this way; the source center is not restricted to an
earlier prefix. Write

    d=gcd(q,b), e=gcd(r,p+M q), H_0=max(|p|,q),
    gamma=max(1,|q_j|).

The exact denominator and height formulas are

    gcd(r q,b p-Delta q)=d e,
    H(q_j)=r q gamma/(d e),
    L=lcm(den(q_0),den(q_j))=r q/e.                   (J2)

To prove the gcd formula, divide the numerator and q by d. The remaining
numerator is coprime to q/d, since gcd(p,q)=1 and gcd(b/d,q/d)=1. Its gcd
with r is e, because b/d is a unit modulo r. Also d and r are coprime,
which gives the displayed lcm. All reductions are joint reductions of
the two centers; neither denominator is independently assigned a discount.

After clearing L, the two centered banks are

    A=L(M+q_0)=r G, B=L(m+q_j)=b G,
    G=(p+M q)/e.

Since gcd(3^S r,2^N b)=1, the FULL common divisor of 3^S A and 2^N B
is exactly G, and the primitive signed equation is

    P+Q=2^N b,    P=3^S r>0.                         (J3)

In particular Q is odd and prime to three. The entire source/center price is

    W=(M+1)H_0 H(q_j)|Q|.

If b/r is a proper continued-fraction convergent of 3^S/2^N, set
Lambda=2^N/(r|Q|). The usual determinant identity for consecutive
convergents gives a_next<=Lambda<a_next+2. Substitution into (J2) gives
the EXACT price, not only a necessary bound:

    W/2^N=(M+1)H_0 q gamma/(d e Lambda).              (J4)

Thus this explicitly constructed pair attains W<=2^((1-delta)N) if and
only if

    d e Lambda >= (M+1)H_0 q gamma 2^(delta N).        (J5)

The two divisor discounts, the outer approximation and the endpoint
alignment have to occur for the same p,q,r,b. Notice d<=q and
e<=p+M q<=(M+1)H_0. A large source-root divisor is already paid by
the source-center numerator; it is not free content.

This is a sufficient construction with an exact success test. It does not
assert that a successful tuple exists on an H1 path. A claim that a large
Lambda alone supplies the pair would omit the other factors in (J5).


## Shifted valuation axes

The construction is not confined to an unshifted comparison. Choose
0<=s<N, 0<=t<S, and a proper convergent b/r of
3^(S-t)/2^(N-s), again with r odd and 3 not dividing b. Set

    c=gcd(2^s r,3^t b),
    r_0=2^s r/c, b_0=3^t b/c, H_s=2^s3^t/c,
    Q=2^(N-s)b-3^(S-t)r.

Use (J1)-(J2) with r_0,b_0 in place of r,b. The full common divisor is
now H_s(p+M q)/e. The primitive point is exactly

    [3^(S-t)r : Q],

and with Lambda_cf=2^(N-s)/(r|Q|), the exact price becomes

    W/2^N=(M+1)H_0 q gamma/(d e c Lambda_cf).          (J6)

The smooth overlap c is retained jointly with the actual reduced ray and
both center heights. This is not a choice of independent binary and ternary
discounts.

## Actual-word coupling and the scale construction

The algebra above holds for positive integers M,m and positive N,S; it does not require these data to form an orbit. If they belong to the same complete prefix, B_0j=2^N*m-3^S*M, then direct expansion gives

    2^N Delta=r B_0j-M Q.

This ties the inner approximation to the same word as the outer direction. It supplies no estimate in (J5).

An alternative exact parametrization chooses a reduced positive scale lambda=u/v and sets q0=r*lambda-M, qj=b*lambda-m. Reduction of q0 gives denominator v/gcd(r,v) and source-root divisor e=r/gcd(r,v), because gcd(u,v)=1. Thus the source-root divisor can be prescribed at its maximal value by taking v coprime to r, while both rational heights and gamma remain charged in (J4). This is a construction, not an existence theorem for cheap centers.

For every proper convergent used above, the exact continued-fraction identity is Lambda=alpha_next+q_prev/q_current, where alpha_next is the remaining complete quotient. Hence a_next<=Lambda<a_next+2, including a final integral tail. No generic upper or lower growth assumption about a_next is made.
