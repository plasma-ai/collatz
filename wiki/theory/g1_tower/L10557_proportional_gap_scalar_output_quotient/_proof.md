---
name: theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_proof
desc: "The actual scalar output quotient retains the original norm and a two-vector integer consumer."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T02:00:00Z
---

# theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_proof

[[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_index|Claim and standing]]

***

## Conventions and consumed premises

Let $a\in\{3,5\}$, $\eta\in\{-1,1\}$, $F=\mathbb Q(t)$,
$t^{20}=2$, $O=\mathbb Z[t]$, $q=t^{26}/a$, $\beta=a/2$,
$z_0=t^{295}/a^{11}$, $z_1=t^{275}/a^{10}$ and
$\Theta(z)=\sum_{n\ge0}q^{n(n-1)/2}z^n$.
The projection $\pi$ has weights $1,1,2,2,2,2$ on exponents
$E=\{0,3,8,11,15,16\}$ and zero elsewhere. The space $K_5$
consists of $A$ satisfying $\pi(At^e)=\pi(A)\pi(t^e)$ for $e\in E$.
Write $X=\eta a^{-10}(\Theta(z_0)-\beta^{10}\Theta(z_1)+\beta^{10})$.
The dyadic value $\rho=\pi(X)$ and ordinary value $\rho_\infty$
are always kept in their respective completions.

Use $h\ge6$, $m=\lfloor18h/5\rfloor$, $D=\lfloor h/6\rfloor$,
$-D\le\delta\le D+1$, and the safe integral sources of
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]].
Their original weighted real-input metric and integral source module are
those of [[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695]].
The proof consumes [[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699's Gram determinant]],
[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546's exact layers]],
[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547's paid factorial divisors]],
and [[theory/g1_tower/L10551_proportional_gap_quotient_output_bounds/_index|L10551's output and real-remainder bounds]].
The fixed-base gcd theorem in
[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680]]
retains its rational finite-place Subspace-Theorem premise.


All results here have author standing. The target remains the single
proportional-gap tape. The Subspace-Theorem-based fixed-base gcd premises of
L10542/L10546 are retained wherever their asymptotic statements are used.

Use the SAFE generators of L3695 throughout the general statements. This
makes every quotient below a quotient of the same integral lattice with the
same input weights. A primitive-pair computation is identified with it only
after checking the safe-to-primitive scales. They are all one in the finite
tests at a3,h6,h12 and a5,h6. There is no general identification by fiat.

Write alpha=log2(a), x=(187/25)alpha, tau=8597/900,
epsilon=(alpha-13/10)tau, v=(13/10)tau=111761/9000,
b=v-x, and kappa=32/25. Xmin=x h^2+O(h), and the common projected
dyadic precision K_h=v h^2+O(h). One safe choice is
K_h=ceil((min_delta V_delta-16)/20), with V_delta in t-adic units.

## 1. Three exact quotients

Q is the original rank55 quotient. Set

    S={ (A,B0,B1) in Q: A=0, B0=beta^10 B1 },
    L=Q/S = {(A,C) from the actual source: A in K5},
    H={(pi(A),pi(C)):(A,C) in L}.

Ranks are 20,35,2 respectively. Every norm is the induced least real-input
norm. Integrality is supplied by SOME integral input representing the same
output. Consequently

    ||(c1,c0)||_infinity <=20 sqrt(n) 2^Xmin ||(c1,c0)||_H,
    c1 rho-c0 in 2^K_h Z_2.

The first assertion uses a minimum REAL representative only to bound the
unchanged output. The second uses an INTEGER representative only to infer
integrality and precision. No real input is evaluated dyadically.

Thus two independent vectors of H of norm at most L_h exclude any fixed M
once 20 sqrt(n)(M+1)2^Xmin L_h<2^K_h. It suffices that

    log2 lambda2(H_h) <= (b-delta)h^2

for some delta>0 and cofinally in h. More generally it suffices that
K_h-Xmin-log2 lambda2(H_h)-log2(20 sqrt(n)) tends to infinity cofinally.
The argument also excludes any fixed rational p/q, after replacing the
integer value by c1 p-c0 q. It is stronger than the positive-integer target;
no strict-keystone conclusion follows.

Projection gives lambda2(H)<=lambda35(L)<=lambda55(Q). The first
inequality follows by projecting a spanning set and retaining two independent
images. The second follows in the same manner. No converse is asserted.

The exact dual is

    H^* = { (u,w) in R^2: u c1+w c0 in Z for all (c1,c0) in H }.

Its pullback is L^* intersect span(pi o A,pi o C), with the RESTRICTED dual
norm, not the orthogonal projection of L^* to that span. Planar Gauss
reduction gives lambda2(H) lambda1(H^*)<=2/sqrt(3)<2: for a reduced
basis the second length is at most 2/sqrt(3) times its perpendicular height,
and the shortest dual length is the reciprocal height. Hence it is enough
to prove lambda1(H^*)>2*2^(-(b-delta)h^2).

This removes every spurious non-pencil covector from the required theorem.
It does not establish a lower bound for the remaining pencil.

## 2. The A-null output factor has retained factorial content

Let T=Q intersect {A=0}, and J=L intersect {A=0}=T/S. These have ranks40
and20. The induced metric on J is exactly the quotient metric of T/S:
every real lift of (0,C) already has A=0. Likewise P=L/J=Q/T is precisely
the original A quotient, flat at -(31/5)alpha h^2+o(h^2).

Both S and J are O-stable. Multiplication by t^j, 0<=j<20, has operator
norm at most2 in the input norm, and therefore on each quotient. For a
nonzero vector of either rank20 O-module, its twenty t-powers are rationally
independent. Each is flat within factor2. This does not make L O-stable.

L10547 gives d_h b_s in 2^n_h Pi_s O for all (0,b0,b1) in T, with
log2 d_h=o(h^2), n_h=v h^2+O(h), r=h-floor(h/6),

    Pi0=product_(j=1..r)(a^j-t^(26j)),
    Pi1=product_(j=1..r-1)(a^j-t^(26j)).

Pi1 divides Pi0. Since 2^10 a^10 C=eta(2^10 b0-a^10 b1),

    2^10 a^10 d_h C in 2^n_h Pi1 O.                 (DIV-C)

For C nonzero the integer norm of the quotient proves

    (1/20) log2 |Norm C|
      >= [v+alpha(1-1/6)^2/2]h^2-o(h^2).

The ordinary tail estimate gives, for EVERY real representative of (0,C),

    max_sigma |sigma C| <=2^[(x-epsilon)h^2+O(h+log h)] ||representative||.

Taking its infimum proves

    log2 lambda1(J) >= L0 h^2-o(h^2),
    L0=(871/360)alpha.                              (J-LOW)

This is stronger than the bare dyadic lower bound b h^2, and
stronger than the estimate b+epsilon=(373/180)alpha: the pure-source
factorial survives projection. The same L0 lower bound holds on S by
L10547's bound on every nonzero vector of T, in the ORIGINAL Q norm.

Now use exact covolume multiplicativity and L10546:

    log2 covol(T)=(332/3)alpha h^2+o(h^2),
    covol(T)=covol(S)covol(J).

The two rank20 lower bounds imply

    20 L0 h^2-o(h^2) <= log2 covol(J)
                         <=20 U0 h^2+o(h^2),
    U0=(1121/360)alpha.                             (J-VOLUME)

The same interval holds for S. Minkowski I, together with the O action,
also gives lambda20(J)<=2^(U0 h^2+o(h^2)). Finally

    -(803/18)alpha h^2-o(h^2) <= log2 covol(L)
                               <=-(553/18)alpha h^2+o(h^2). (COV35-BOUNDS)

At a3 the mean is between -2.02019824 and -1.39124486 per h^2. These
are cofinal bounds, not fitted coefficients. An exact mean remains open,
but a sufficient upper mean no longer depends on that open calculation.

## 3. The real metric of the scalar quotient

The following uses two-sided Gram estimates, not an identification of real
and dyadic banks. Let rho_infinity be the ordinary reset-series sum.

The real shear on the full physical source space is

    (A,B0,B1) -> (A,B0-Theta0 A,B1-Theta1 A).

Divide A columns by 2^Xmin and the two remainder blocks by
2^(Xmin-epsilon h^2). The remainder bound in L10543/L10551 bounds the
resulting operator above by 2^O(h+log h). The weighted leftmost determinant
in L3699, formula GRAM, bounds its 60-dimensional volume below by
2^-O(h+log h). Rank60 is FIXED. Thus every singular value is bounded below
by 2^-O(h+log h), by dividing the product by the upper bounds for the other
59. This is the missing two-sided argument; a one-sided remainder bound
alone would not suffice.

Projection to (A,C-X_infinity A) is a fixed surjective real linear map on
these normalized blocks. Restrict A to K5 and then project by pi. Since
pi(A X_infinity)=rho_infinity pi(A), the scalar quotient metric is uniformly
comparable, within factors 2^O(h+log h), to

    sqrt( 2^(-2Xmin) c1^2
          +2^(-2Xmin+2epsilon h^2)(c0-rho_infinity c1)^2 ). (METRIC2)

For the inverse bound choose A=c1 (the rational scalar1 lies in K5),
then C=X_infinity A+(c0-rho_infinity c1). This is a REAL norm witness,
not an integer or dyadic one. The forward bound is the corresponding
operator bound. In particular the area scale of this metric is
2^(-2Xmin+epsilon h^2+O(h+log h)).

Write the actual integral output HNF as

    H=Z(g_h,b_h)+Z(0,s_h), g_h,s_h>0.

L10551 gives log2 g_h=kappa alpha h^2+o(h^2). Common precision gives
2^K_h|s_h, hence log2 s_h>=v h^2+O(h).

For an upper bound on s_h take a nonzero vector of J of norm
<=2^(U0 h^2+o(h^2)), supplied by J-VOLUME. Some t-power of its nonzero C
has nonzero pi-image: otherwise the nondegenerate pairing pi(xy) would
annihilate C. Its pi-image is a vertical member of H and is bounded by
2^[(x-epsilon+U0)h^2+o(h^2)]. Therefore

    log2 s_h <=(x-epsilon+U0)h^2+o(h^2).             (S-UPPER)

Do not identify the vertical preimage with J: pi(A)=0 allows A nonzero.
Only the inclusion of the above A=0 vectors is used for S-UPPER.

Combining the exact index g_h s_h with METRIC2 yields

    -(743/180)alpha h^2-o(h^2) <= log2 covol(H)
                               <=-(1111/360)alpha h^2+o(h^2). (COV2)

At a3 the mean is between -3.27118649 and -2.44568519 per h^2. Thus the
following cofinal shape assertion is sufficient for the fixed-tape win:

    log2 lambda2(H) - (1/2)log2 covol(H) <=3 h^2+o(h^2). (SHAPE2)

Indeed b+(1111/720)log2(3)=3.008054575...>3. The inequality 3^41<2^65
gives b+(1111/720)log2(3)-3>4177/738000>0. The remaining supplier permits
substantial skew; it does not require asymptotic flatness.

SHAPE2 is open. L10558 gives a sharper volume interval, and L10560 states the sufficient excess bound 37/10 using that interval. The rigorous volume interval does not imply it. In
particular the realizer, if it existed, would supply the exact integral
pencil vector (M,-1)/2^K_h of norm at most a constant depending on M times
2^(-b h^2+O(h+log h)). Thus the desired dual exclusion still sees the
actual arithmetic obstruction.

## 4. The 5x+1 control is cofinally unfavorable for this criterion

For a5, b=-4.95013326 whereas the lower mean in COV2 is
-(743/360)log2(5)=-4.79220160. In any planar lattice lambda2 is at least
sqrt(covol): two independent vectors of norm<=lambda2 span a sublattice
of area at most lambda2^2 and index at least1. Consequently

    b+(743/360)log2(5)=-0.157931665...<0

proves that lambda2(H)<=2^((b-delta)h^2) cannot hold cofinally for a5.
An entirely rational strict bound follows from 5^10>2^23, giving this
difference less than -47/1200. This is a failure theorem for the stated
two-independent-output radius criterion with the safe windows and metric.
It is not an assertion about actual 5x+1 orbits or about every auxiliary
construction. Primitive-output gcd improvements beyond the raw uniform
criterion are not excluded by this argument.

Changing eta reverses C and is an isometry of every stated output lattice.
The increasing-depth tape excludes the bounded control cycles from its
domain. The control bank chart 2^d M=eta modulo3 at a5 is unchanged.

## 5. The actual one-dimensional arithmetic gap

For the exact HNF H=Z(g,b0)+Z(0,s), put

    theta_h=(b0-rho_infinity g)/s.

Every dual covector has the unique form

    (u/g-j b0/(g s), j/s),  (u,j) in Z^2.

METRIC2 gives its norm, up to factors 2^O(h+log h), as

    sqrt( (2^Xmin/g)^2 (u-j theta_h)^2
          +(2^(Xmin-epsilon h^2)/s)^2 j^2 ).        (PHASE)

The j=0 vectors are long by the proved first-source content bound. A short
nonzero dual requires j nonzero and, with nu=111761/9000,

    |j| <= s 2^[(-nu+epsilon+delta)h^2+O(h+log h)],
    |u-j theta_h| <= g 2^[(-nu+delta)h^2+O(h+log h)]. (RECTANGLE)

The remaining scalar supplier is to exclude these pairs at some fixed
delta>0 along an unbounded sequence of h, with the constants from the norm
comparison retained. This is a continued-fraction question about the ACTUAL
HNF residue and a rigorously enclosed ordinary theta sum. It no longer asks
about all twenty field characters. The exact finite Gauss reductions and
inverse-Gram bounds in evidence/util/scalar_profiles.py are first tests of this question, not
evidence of a uniform theorem. Rational interval checks in the scalar profile evidence independently
bound the same ordinary functional without identifying the two completions.

The attempted deduction from COV2 and METRIC2 alone is false. Fix any
positive integer M, choose g=a^K0 and K=nu h^2+O(h), and take

    H_model=Z(g,Mg)+Z(0,2^K)

with precisely the real norm in METRIC2 and the same fixed negative ordinary
center rho_infinity. It has the required A-content exponent, vertical
precision, area at the LOWER endpoint of COV2, and both real metric scales.
The integral dual vector (M,-1)/2^K has norm
2^(-b h^2+O(h)), so lambda2(H_model)>=2^(b h^2-O(h)).
Thus the area/metric argument permits an integer root and does not imply
SHAPE2 or the required radius bound. This is an abstract countermodel to that
inference, NOT a realization of the prescribed tape.

Post-mortem: removing the irrelevant source directions is useful because it
turns all-character gluing into one explicit scalar phase. It does not remove
the arithmetic content of the problem. A successful next argument must use
the actual h-dependent residues theta_h, or the A-dependent mixed graph that
determines them. Larger generic lattice-volume estimates cannot repair this
countermodel. The projected joint polynomial construction is a separate live
way to construct such actual source directions, with its finite index and
coefficient costs kept separate below.
