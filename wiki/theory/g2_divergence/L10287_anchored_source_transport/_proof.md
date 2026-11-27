---
name: theory/g2_divergence/L10287_anchored_source_transport/_proof
title: "Proof of anchored source transport"
desc: "Exact source and reset equations, bounded complete anchor corrections, and certified failures of local phase and empty-cone payments."
tags: []
sources: []
created: 2026-10-28T09:20:54Z
updated: 2026-10-28T09:20:54Z
---

# Proof of anchored source transport

***

All torus measures are normalized. C_m averages the rotations u -> zeta u
with zeta^m=1. Its residue-group identity is

    C_m|sum_t a_t u^(y_t)|^2
       =sum_(r mod m)|sum_(y_t=r mod m) a_t u^(y_t)|^2.       (1)

In particular, consecutive dyadic levels mean C_(2^q), not iterates of C_2.
The proof is author-recorded. Certified finite signs do not give a
universal signed estimate.

## Original and anchored successor densities

For the original parity split write

    F_N=E^F_N(s,u^2)+u O^F_N(s,u^2),
    Q^F_N=s[E^F_N(s,u)+u^2 O^F_N(s,u^3)].
    F_(N+1)=Q^F_N+u^n=F_N+s^N u^(x_N).                     (2)

For a fixed m, put

    a^F_m=1+C_m(|E^F_N|^2+|O^F_N|^2),
    b^F_m=1+C_m|E^F_N|^2+C_m|O^F_N(s,u^3)|^2,
    j^F_m=2Re C_m[u^(-2)E^F_N conjugate(O^F_N(s,u^3))],
    e^F_m=1+2Re C_m[u^(-n)Q^F_N].

Applying (1) to the predecessor split, and expanding the successor square,
gives

    1+C_(2m)|F_N(s,u)|^2=a^F_m(s,u^2),
    1+C_m|Q^F_N|^2=b^F_m+j^F_m,
    1+C_m|F_(N+1)|^2=b^F_m+j^F_m+e^F_m.                   (3)

The odd branch uses precisely

    C_m|O^F_N(s,u^3)|^2
        =[C_(m/gcd(m,3))|O^F_N(s,v)|^2]_(v=u^3).

This is not a commuting or independently sampled denominator.

Now put y_t=x_t+1, P_N=uF_N and D_N=sum_(t<N)s^t. The y branches are
y -> 3y/2 for even y and y -> (y+1)/2 for odd y. Define

    H_N=P_N-D_N,
    E_N(s,v)=sum_(t<N,y_t even)s^t v^(y_t/2)-D_N(s),
    O_N(s,v)=sum_(t<N,y_t odd)s^t v^((y_t-1)/2).

Then

    H_N=E_N(s,u^2)+uO_N(s,u^2),
    Q^H_N=s[E_N(s,u^3)+uO_N(s,u)],
    eta=u^(y_0)-1,
    H_(N+1)=Q^H_N+eta=H_N+s^N(u^(y_N)-1).                 (4)

The whole negative row -D_N belongs to E_N. Subdividing it again between
the predecessor parities would invalidate (4). Both the first source and
the terminal monomial remain.

For the anchored density define

    a_m=1+C_m(|E_N|^2+|O_N|^2),
    b_m=1+C_m|E_N(s,u^3)|^2+C_m|O_N|^2,
    j_m=2Re C_m[u^(-1)E_N(s,u^3)conjugate(O_N)],
    e_m=C_m|eta|^2+2Re C_m[Q^H_N conjugate(eta)].

As in (3),

    1+C_(2m)|H_N(s,u)|^2=a_m(s,u^2),
    1+C_m|Q^H_N|^2=b_m+j_m,
    1+C_m|H_(N+1)|^2=b_m+j_m+e_m.                        (5)

Every displayed full density is at least one. The separate j_m and e_m
are signed. In particular C_m|eta|^2 is a two-monomial source norm and
is not replaced by 1 or, when m divides y_0, by 2.

Let h(z)=z-1-log z. Write L^H_(m,N)=integral log(1+C_m|H_N|^2) and

    K^H_(m,N)=integral {
       log(b_m/a_m)
       +j_m/b_m-h(1+j_m/b_m)
       +e_m/(b_m+j_m)-h(1+e_m/(b_m+j_m)) }.

Using z-h(1+z)=log(1+z) and the Haar cover u -> u^2 in (5),

    K^H_(m,N)=L^H_(m,N+1)-L^H_(2m,N).                     (6)

For I^H_(m,N)=L^H_(m,N)+L^H_(6m,N)-L^H_(2m,N)-L^H_(3m,N),

    I^H_(m,N+1)-I^H_(2m,N)
      =K^H_(m,N)+K^H_(6m,N)-K^H_(2m,N)-K^H_(3m,N).        (7)

All joining and nonlinear h terms have their own actual arguments.
The same construction with (3) gives the unanchored flux. Neither
identity supplies a sign. A window uses one rectangle resolving both
cuts, keeps its old q=0 face, and includes every newly born cell.

For odd a>=3 and c in {-1,1}, on a positive integer orbit of T_(a,c),
put y=(a-2)x+c. The branches become ay/2 and (y+c)/2. Formula (4)
replaces E(u^3) by E(u^a) and uO by u^((c+1)/2)O; the same square
expansions prove (5)-(7), with the odd root axis a in (7).

## Bounded outer change and the shallow row

Since (1-s)D_N=1-s^N and the logarithmic mean of |1-s| is zero,
concavity of log gives

    integral log(1+|D_N|^2)
       =integral log(|1-s|^2+|1-s^N|^2)<=log4.             (8)

For arbitrary complex A,B,

    1+|A+B|^2<=2(1+|A|^2)(1+|B|^2).

Apply this both to H_N=P_N-D_N and to P_N=H_N+D_N. Because |P_N|=|F_N|
on the torus, (8) gives the claimed mass difference at most log8.
This is one outer boundary cost, not a new allowance at each return.

For A_(m,N)=sum_(m divides y_t)s^t u^(y_t), formula (1) gives

    C_m|H_N|^2=C_m|P_N|^2+|D_N|^2
                       -2Re[conjugate(D_N)A_(m,N)].        (9)

At a full-pd time k of depth d, d_(k+h)<=d+floor(2h/3).
For q>d and h<ceil(3(q-d)/2) this is less than q. Therefore the
portion of A_(2^q,N) after k has no coefficient at those offsets.
The original earlier row A_(2^q,k) does not disappear.

The complete zero-row transport is also exact. Define

    Breset_(m,N)=sum_(t<N,y_t=-c mod 2m)s^t u^(y_t).

For even y_t the condition m divides ay_t/2 is equivalent to
2m/gcd(a,m) dividing y_t. For odd y_t the condition is
y_t=-c mod 2m. Hence

    A_(m,N+1)(s,u^2)
       =1_(m divides y_0)u^(2y_0)
        +s A_(2m/gcd(a,m),N)(s,u^a)
        +s u^c Breset_(m,N)(s,u).                         (10)

For a=3 and m=2^q3^r, the first incoming row is indexed by
(q+1,r-1) when r>=1, and by (q+1,0) when r=0.
The original source in (10) is fixed through all N.

## Exact phase decomposition with the true weights

At a fixed modulus suppress N and put

    U=C_m|P_N|^2, A=A_(m,N), D=D_N,
    b=1+U+|D|^2, c=conjugate(D)A,
    beta=(b+sqrt(b^2-4|c|^2))/2, r=c/beta,
    B=integral log(b-2Re c)-integral log b.

By (1), U>=|A|^2, so b>2|c|, beta>|c| and |r|<1.
The principal logarithms in the following identities are well defined:

    b-2Re c=beta|1-r|^2,
    B=-J+R,
    J=integral log(b/beta), R=2Re integral log(1-r).         (11)

Since b/2<=beta<=b, one has 0<=J<=log2.
The residue groups also give

    1+C_m|H_N|^2<=2(1+U+|D|^2),
    1+U+|D|^2<=3(1+C_m|H_N|^2)(1+|D|^2).

Indeed write U=|A|^2+S and C_m|H_N|^2=|A-D|^2+S,
then use |A|^2<=2|A-D|^2+2|D|^2. Together with (8),

    -log12<=B<=log2, 0<=J<=log2, -log12<=R<=log4.           (12)

An independent auxiliary phase would leave -J after its average.
The actual R is retained in (11); it need not be nonpositive.

Suppose U=N and A=s^t u^y with y>0. Then b and beta depend only on s,
and r is a time function times u^y of modulus less than one. Its analytic
log series has zero spatial constant coefficient, so R=0.
For a_0=N+1 and v=|D|^2,

    z=|c|^2/b^2=v/(a_0+v)^2<=1/(4a_0).

The derivative of -log((1+sqrt(1-4z))/2) is at most 2 for 0<=z<=1/8.
Since N>=1, this proves

    0<=J<=1/(2(N+1)).                                    (13)

Across cuts where that row stays isolated, its signed credit loss
telescopes and is at most its initial credit. No absolute-summability
claim is required. Isolation ends when a new zero row or residue
collision occurs; (13) gives no free new head at that event.

## The complete mixed rectangle

Write L^W_(m,N)=integral log(1+C_m|P_N|^2+|D_N|^2) and define its
mixed bank by the same four-log rectangle as for H.
For the positive ternary source all y_t>0. Choose both root axes larger
than every y_t in the prefix. On their far faces A=0, J=R=0, and
both the H and W densities equal 1+Z_N(s)+|D_N|^2, with

    Z_N(s)=sum_x|sum_(t<N,x_t=x)s^t|^2,
    Lambda_N=integral log(1+Z_N+|D_N|^2).

The original bank and its repeated-state convention are those of
[[theory/g2_divergence/L10286_mixed_root_curvature_banks/_index|L10286]].
Finite rectangular cancellation applied to (11) now gives

    T^H_N=Lambda_N-L^H_(1,N)
         =Lambda_N-L^W_(1,N)+J_(1,N)-R_(1,N).              (14)

All older rows, all new cells and both resolved boundaries are included
before this cancellation. Formula (12) bounds the signed correction at
the two outer cuts of any number of windows. It does not bound L^W.

For distinct states Lambda_N differs from log(N+1) by a number in
[0,log4]. Also, without a distinctness assumption,

    0<=L^W_(1,N)-integral log(1+|F_N|^2)<=log4.             (15)

This follows from 1+U+|D|^2<=(1+U)(1+|D|^2).
Thus the growing logarithmic payment is still required in
Lambda_N-L^W_(1,N). The bounded corrections alone cannot supply it.

For a signed positive cycle with y=0, the far faces retain that
zero-exponent row. Their J and R values must also remain in (14);
(12) still bounds them. In particular the signed fixed point x=1
has H=0 and is not excluded by a positive-y boundary substitution.

## Exact weak-scale signs

For distinct positive y_t put W=U+|D|^2 and X=-2Re(conjugate(D)A).
Let N_m count the selected times and let Radd count triples (i,t,j)
with m dividing y_t, y_j=y_i+y_t and 0<=i+t-j<N.
Spatial and time orthogonality give

    integral X=0, integral X^2=2N N_m,
    integral W X=-2 Radd,
    Delta=integral[(W+X)^2-W^2]=2N N_m-4Radd.               (16)

In the second identity, positivity of y_t kills the square of
conjugate(D)A; distinctness leaves N_m spatial diagonal terms.
The third identity is exactly the displayed triple condition, with the
remaining time exponent supplied by D.

Both W+X and W are nonnegative and bounded by 4N^2 and 2N^2,
respectively. If 4N^2 lambda<1, the quadratic log expansion has remainder
at most

    [(4N^2 lambda)^3+(2N^2 lambda)^3]/[3(1-4N^2 lambda)].   (17)

Source10,N5,m2 has y=11,6,9,5,3, N_m=1 and Radd=2, hence Delta=2.
The non-orbit states 2,4,1,6,8 have y=3,5,2,7,9, N_m=1 and Radd=3,
hence Delta=-2. At lambda=2^-24 the rational bound (17) is less than
lambda^2/2. The respective log comparisons are therefore negative
and positive. The second tape fails forcing already at 2->4.

## Certified unit-scale failures

The evidence recomputes the following strict inequalities at lambda=1:

| Original data and quantity | Certified inequality |
| --- | --- |
| Source10,N5,m2, B | B<-1/100 |
| Non-orbit states2,4,1,6,8, N5,m2, B | B<-1/50 |
| Source3,N2,m2, I^H-I^U | I^H-I^U>3/40 |
| Source27, cuts4 to6, m32, I^H_6-I^H_4 | I^H_6-I^H_4>1/200 |
| Source10,N5,m2, R | R>1/350 |

The source-3 prefix is 3,5 and its terminal cut at state8 is full pd
on its completed orbit. Thus anchoring can reduce mixed-cell credit
even on a transient original prefix.

For source27 the first six y values are 28,42,63,32,48,72.
Time4 is full pd of depth4, and time6 is also full pd. At q=5
the forced cone has length2, and the newly added times4,5 are not
selected. The older row t=3,y=32 remains. At m=32,64,96,192 these
six values have distinct residues; only m=32 has a zero-residue
positive row. Therefore U=N at all four factors and I^H_(32,N)=B_(32,N)
for N=4,6. Its credit decreases despite the empty incoming row.
This refutes a local sign, not the signed lifetime bound (13).

For the last inequality in the table, A=s u^6 is one monomial.
With z=|c|^2/b^2, the scalar formula gives log(b/beta)>=z.
For each s, integral_u U=5, so convexity of
v -> 1/(1+|D|^2+v)^2 yields

    J>=integral_s |D_5|^2/(6+|D_5|^2)^2.                  (18)

The certified B lower bound is greater than -16401/1000000.
A 1024-point one-dimensional rule gives the right side of (18)
greater than 19799/1000000. Their sum exceeds 1/350, proving R>1/350.
The two rational enclosures are deliberately looser than those
computed by the driver.

### Error bounds

For each logarithmic integral the exact Fourier polynomial G is at least
one on the real torus. Root grouping removes m from the spatial
frequencies by a Haar cover; it does not change the residue labels.
Let S_j=sum_k |G_k| k_j^2. Choose an integer D_j with
D_j^2>=4S_j and D_j>=max|k_j|. For an imaginary shift of size 1/D_j
in that coordinate, conjugate symmetry and cosh v-1<=v^2 for |v|<=1 give

    Re G>=G(real)-sum_k |G_k|(cosh(k_j/D_j)-1)>=3/4.

Also |G|<=e sum_k|G_k|. Consequently the principal logarithm is
analytic in each required strip and has modulus at most
B_0=bit_length(sum_k|G_k|)+3. Fourier expansion or a geometric sum
bounds the two-dimensional trapezoid error by

    2B_0 sum_j 1/(exp(L_j/D_j)-1).                         (19)

Only one variable is displaced at a time. Applying the one-variable
estimate successively proves the tensor bound without a joint-strip
assumption. The driver bounds exp below by a rational Taylor polynomial.

The phase helper encloses pi using
16 arctan(1/5)-4 arctan(1/239), alternating rational series, and the
elementary tangent identity selecting pi. Alternating sine and cosine
series and quadrant symmetry enclose each root component with error
at most 2^-52. The logarithm is evaluated by range reduction and a
24-term series for 2 arctanh(v), |v|<=1/3, with tail below 10^-19.
The rational enclosure of log2 is retained by the helper.

Under ordinary binary64 round-to-nearest arithmetic, at N<=8 a row
has at most16 signed unit terms. Its component error is less than
10^-12. Forming at most nine squared norms has error below 10^-9;
G>=1 bounds the log sensitivity. The series evaluation and at most
26 pairwise summation levels contribute less than 10^-10.
An allowance 10^-7 per log integral covers these errors.
Linear combinations add allowances; cached grids decide no sign.

For (18), q=|D_5|^2 satisfies |q'|<=40 and |q''|<=100 in radian
coordinates. The integrand q/(6+q)^2 has second derivative bounded by
100/36+4*1600/216<33. The normalized 1024-point trapezoid error is at
most 110/1024^2, using pi^2<10, plus 10^-7 for arithmetic.
These estimates establish every decisive numerical sign.

## Scope and remaining weighted term

The retained code checks 132 original density levels on eleven
sources and 288 anchored density/reset levels on twelve sources.
Powers of two, the odd completions, source27, signed positive cycles
and finite quinary7 are included. These finite checks test the
algebra; the preceding derivations prove its general form.

Neither the identities nor their weak or useful-scale signs distinguish
every ternary orbit from the non-orbit or quinary controls. The factor
3/4 versus 5/4 in L10286 is a spatial resolution estimate, not a
bound on the signed weights in (7).

For consecutive rows A_j with their actual nonlinear weights w_j,
discrete integration by parts is

    sum_(j<J)<w_j,A_(j+1)-A_j>
       =<w_(J-1),A_J>-<w_0,A_0>
          -sum_(j=1)^(J-1)<w_j-w_(j-1),A_j>.              (20)

The last term includes every older row. It remains even when the
incoming reset row or the pd cone is empty. The table's positive
remainder rules out dropping it by a favorable phase sign.
A joint estimate paying that variation with the joining and actual
h-curvatures of (7) remains open. No L528 conclusion follows here.
