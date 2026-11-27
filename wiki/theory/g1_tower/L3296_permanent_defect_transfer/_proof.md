---
name: theory/g1_tower/L3296_permanent_defect_transfer/_proof
desc: |
  A phase-block split and one functional equation give the exact bank
  change; an explicit denominator pays the full prefix and tail.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:30:00Z
---

# theory/g1_tower/L3296_permanent_defect_transfer/_proof

[[theory/g1_tower/L3296_permanent_defect_transfer/_index|..]]

***

The elementary identities are

    phi(J+j)=phi(J)+mj+phi(j),       J=hm,
    H(z)=R(z)+(z/q)^h H(z/q).

Put A=q^(-phi(J))w^J. Splitting at J expresses the undefected
and defected sums respectively as

    H(w)=T_J+A H(z),
    H_J(w)=T_J+A H(z/q).

The second formula follows from the additional q^(-j) in the tail.
Solving the functional equation for H(z/q), with C=(q/z)^h, gives
H_J(w)=C H(w)+(1-C)T_J-CA R(z). Multiplication by -eta/c proves
rho_J=C rho+b, including J=0.

Write e=phi(J)+J-m. Since w=2/q and z=2q^(-m-1),

    C=c^(J+2h)/2^(J+3h),
    D=2^(J+3h)c^e,
    DC=c^(e+J+2h).

Thus DC is an odd integer. To check Db, it suffices to check
D T_J/c, DC T_J/c and DC A R(z)/c. For J>0 a prefix term divided
by c has c-denominator exponent phi(j)+j+1. Its largest value for
j<J is phi(J)+J-m=e, since phi(J)-phi(J-1)=m. This handles the
first two expressions; their remaining factors are integers.

For 0<=s<h, the c-denominator exponent of the s-th term of
DC A R(z)/c after canceling DC is

    1+m-J-2h+(m+2)s <= -1.

The numerator's power of two is nonnegative, since A contributes
2J+phi(J) and R(z)'s s-th term contributes (m+3)s. Therefore this
term is integral as well. The same expression proves the assertion
for J=0 directly, when the prefix is empty. We have proved Db in Z.

For a base form a+vX, define its raw defect form C a-bv+vM. At
M=rho_J its value is C(a+v rho). After multiplication by D, its
value order is unchanged because DC is odd. The raw pair determinant
is C times the old determinant; the integer pair determinant is
D^2 C times it, hence stays nonzero.

For the real-height bound all coefficients of H at positive w are
positive, and the series converges. Both H(w) and H_J(w) lie between
zero and H(w). From b=-eta(H_J(w)-C H(w))/c,

    abs(b) <= H(w)(1+C)/c.

The norm of each integer defect form is at most
D(C+abs(b)+1) times the original coefficient norm. For fixed h,c,
log2(C+abs(b)+1)=O_(h,c)(J+1). Finally

    e=J^2/(2h)+(3/2-1/h)J,
    log2 D=(log2 c)J^2/(2h)+O_(h,c)(J+1).

This proves the uniform stated charge. Dividing subsequent scalar
content may improve this sufficient bound, but is not needed for it.
Neither this calculation nor the exact bank identity supplies a base
short pair, a dyadic matching window, or an integer realization.
