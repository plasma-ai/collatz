---
name: theory/g1_tower/L12396_balanced_affine_hankel_supplier/_proof
desc: Normalized Hankel determinants give paid full contacts for every fixed balanced deficit.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L12396_balanced_affine_hankel_supplier/_proof

***

## Source and exact H1 scope

Let alpha=log2(3/2), gamma=1-alpha, c>=0 an integer and d_* a fixed
positive integer with floor(alpha*d_*)>=c+1. Put
d_i=d_*+i-1 and e_i=floor(alpha*d_i)-c. The word is the infinite
concatenation O^d_i E^e_i, where O is an odd shortcut step and E an
even shortcut step. Put k_i=sum_(u<=i)d_u, E_i=sum_(u<=i)e_u. Its
literal source deposits are c_(k_i)=2^E_(i-1)(2^e_i-1), and its one
parity-realizing point satisfies C2=-sum_i c_(k_i)(2/3)^k_i in Z_2.
Existence and uniqueness follow directly from the inverse branches:
y maps to2y on an even step and to(2y-1)/3 on an odd step. Each
maps Z_2 onto the prescribed parity class and contracts by a factor1/2.
Finite prefixes give nested residue classes, whose unique intersection
has the displayed source sum. In particular every run has its stated
exact depth. All constants below may depend on the fixed initial d_*.

At a start the score is3d_i-2t_i. Successive start scores drop by
2(d_i+e_i)-3. All even positions are dominated by the next start
because3d_(i+1)>2e_i. Within an odd run the score drops by5 each
step. A present-dominated offset r is therefore at most
floor((2(d_i+e_i)-3)/5), and its remaining depth is at least
(3d_i-2e_i+3)/5, which tends to infinity. All later starts have smaller
scores than the next one; this compares the entire future, not a finite
prefix. The native zero length after a deposit is d_(i+1)-1.

Consecutive fractional parts f_i={alpha*d_i} satisfy
1-alpha<=f_i+f_(i+1)<=1+alpha, by splitting f_i below and above
1-alpha. This elementary bound is the only distribution fact used.
No positive integer is assumed to realize the word.

## Affine determinant construction

Let x_i be the state at the start of run i, C=x_1+1, and
z_i=(x_i+1)/2^d_i. The formal parity-realizing point has every z_i odd
in Z_2. Direct calculation of O^d E^e gives

    z_(i+1)=a_i z_i+b_i,
    a_i=3^d_i/2^(d_i+1+e_i)=2^(c-1+{alpha*d_i}),
    b_i=(1-2^(-e_i))/2^(d_i+1).                       (P4)

Writing z_j=p_j C+q_j retains the ENTIRE original prefix; p_1=2^-d_*,
q_1=0, p_(j+1)=a_j p_j, q_(j+1)=a_j q_j+b_j. All these coefficients
are dyadic rationals. No local bank is silently substituted for C.

Consecutive fractional parts have sum at most1+alpha and at leastgamma.
For c>=1, a_i>=1 and b_i<=2^(-d_*-i), so

    p_j+q_j <= K_c 2^((c-gamma/2)j).                  (P5)

For example q_j/p_j is bounded by summing b_i/p_(i+1), and (P5) for
p_j follows by pairing consecutive fractional parts. For c=0 products
of two a_i are at most3/4; solving the inhomogeneous recurrence gives
p_j+q_j<=K_0 2^(-gamma*j/2). Thus c=0 is already settled by h=1.
The remaining case is c>=1, where normalized states need not contract.

### A normalized Hankel determinant remains affine

For h=1 take M=[z_j] and D_1=0. Its valuation is0 at the formal
point, and its coefficient bound is the c=0 recurrence bound above.
Fix j and an integer h>=2. For 0<=ell<=2h-2 set

    P_ell=product_(u=0..ell-1) a_(j+u), P_0=1,
    z_(j+ell)=P_ell z_j+R_ell,
    g_ell=P_ell/a_j^ell,
    M_(r,s)=z_(j+r+s)/g_(r+s), 0<=r,s<h.             (P6)

Then M=z_j vv^T+E, where v_r=a_j^r and
E_(r,s)=R_(r+s)/g_(r+s). A rank-one update of a determinant is affine.
Consequently det M, despite its h-by-h definition, is AFFINE in z_j and
therefore in the original C. It is not a degree-h integer consumer.

Since e_(i+1)-e_i is0 or1,

    a_(i+1)/a_i=3/2^(1+e_(i+1)-e_i).

The finitely many factors g_ell, with h fixed, have uniformly bounded
real size and height as j varies. More precisely,

    v_ell:=-v2(g_ell)
       =ell(ell-1)/2 + sum_(u<ell)(e_(j+u)-e_j),
    v_(ell+2)-2v_(ell+1)+v_ell=1+e_(j+ell+1)-e_(j+ell)>=1.

Every z_(j+ell) is odd at the one formal source. The valuations of the
entries of M are therefore exactly v_(r+s), a strictly convex sequence.
Among determinant permutations the unique smallest valuation occurs at
the reverse permutation, where every r+s=h-1: strict convexity and the
fixed average h-1 prove uniqueness. Hence

    v2(det M)=h v_(h-1),                               (P7)

with NO cancellation and a nonzero determinant.

Each g_ell has odd numerator3^(ell(ell-1)/2). The maximum over
permutations of the sum of these exponents occurs at the identity
permutation and is

    D_h=sum_(r=0..h-1) binom(2r,2)
       =h(h-1)(4h-5)/6.

Thus T_j(C)=3^D_h det M=A_j C+B_j has dyadic rational coefficients.
The odd clearing is a fixed, explicitly paid factor, not an assumed
content cancellation.

### Real price and choice of order

For fixed h,c, (P4) gives |R_ell|<=K_(h,c)2^-j and hence every entry
of E is at most K'_(h,c)2^-j. The entries of vv^T are bounded because
a_j<2^c. Multilinearity of the determinant permits at most one column
from the rank-one matrix. Therefore

    |T_j(C)| <= K''_(h,c)(1+|z_j(C)|)2^(-(h-1)j).

Evaluating at C=0 and1 and using (P5) bounds both original coefficients:

    |A_j|+|B_j|
       <= K'''_(h,c)2^((c-gamma/2-(h-1))j).            (P8)

Every constant here is uniform in j. An explicit choice follows from
|R_ell|<=ell*max(1,2^c)^(ell-1)*2^(-j-d_*),
1/|g_ell|<=(4/3)^binom(ell,2), and the h! determinant expansion,
including the displayed factor3^D_h. Set h=c+1. Then (P8) becomes

    |A_j|+|B_j|<=K_c 2^(-gamma*j/2).                   (P9)

For c=0 use the already proved h=1 recurrence bound. Clear ONLY the
dyadic denominator, A_j=a_j'/2^M_j, B_j=b_j'/2^M_j. By (P7), at the
one fixed formal C2,

    t_j=v2(a_j' C2+b_j')=M_j+h v_(h-1),
    t_j-log2(|a_j'|+|b_j'|)>=gamma*j/2-O_(c,d_*)(1).  (P10)

The nonzero evaluation and its exact order precede any division by the
full image content. Primitive division can only improve this bound.
If C2=p/q were rational in Z_2, with one fixed odd q, then
q(a_j'C2+b_j') would be a nonzero integer of valuation t_j and absolute
size at most max(|p|,q)(|a_j'|+|b_j'|). This contradicts (P10).
Therefore the single parity-realizing C2 of each stated word is irrational.
The argument uses the fixed denominator, not changing finite realizers.
A fixed initial prefix is covered by the complete-prefix estimate of L12393; equivalently every
state of an ordinary rational orbit has its one fixed odd denominator.

### Complete contact lift and paid order transport

It remains to express these affine forms in the full joint metric.
Use K(n,N)={(Q,R): deg Q<=n, deg R<n, QF-R=0 mod z^N}, with
integral coefficients, I_G=3^G(Q(2/3),R(2/3)) and
J_G=(wc coeff_G,I_G). Full classes and their odd duals use the fixed
absolute valuation, as in L12393; set Theta=2^(t+1)mu. Put w=2/3.
For d_1=9 the first source coefficient is c9=2^e_1-1>0. The literal
lattice K(10,10) contains

    U=(z^10,0), V=(1,c9 z^9),
    I_10(U)=(A_u,0)=(2^10,0),
    I_10(V)=(A_v,B_v)=(3^10,3*2^9*c9).

For any integer affine pair (a,b) define

    x=B_v a-A_v b, y=A_u b, D=A_u B_v,
    W=xU+yV=(x z^10+y, y c9 z^9).

All contact rows are satisfied and I_10(W)=D(a,b) exactly. At the
declared coefficient weight2^10 the COMPLETE squared norm is

    ||J(W)||^2=2^20[x^2+y^2+(y c9)^2]+D^2(a^2+b^2).   (P11)

It is bounded by a fixed, explicitly calculable source constant times
(|a|+|b|)^2. The evaluation valuation is t_j+v2(D), with its entire
image content still available for exact primitive division. Thus (P10)
gives unbounded guaranteed JOINT margin in full literal classes.
For every odd dual vector v of that class, <v,J(W)> is a nonzero
half-integer. Hence mu>=1/(2||J(W)||): this is a bound on the ENTIRE
odd dual, with every integral extension included.

By L12393, for cofinal contact orders use z^s W in grade10+s and weight2^(10+s).
Both the image and the weighted coefficient norm scale EXACTLY by2^s,
and the valuation increases by s. The guaranteed margin is unchanged.
This is a fully paid increasing-order construction. Its excess N-n
stays0; it does not prove the separate increasing-excess estimate.
Its new gain comes from the original-prefix affine forms (P10), not
from claiming that a monomial shift creates gain. For another fixed
initial depth, the same lift uses K(d_1+1,d_1+1) and its first pulse.

## Direct truncation construction when c=0

Let alpha=log2(3/2), d_i=i+8, e_i=floor(alpha d_i),
k_i=sum_(j<=i)d_j, E_i=sum_(j<=i)e_j, and
Delta_i=alpha k_i-E_i=sum_(j<=i){alpha d_j}.
The fixed infinite formal word is the concatenation of O^d_i E^e_i.
Its literal source has deposits

    c_(k_i)=2^(E_(i-1))(2^e_i-1),
    C2=-sum_i c_(k_i)(2/3)^k_i in Z_2.

It satisfies formal H1 at the full tending-depth quantifier. At each run
start, future start scores strictly decrease by3-2(d_i+e_i). Within that
odd run the score decreases by5 per step, so the last pd offset is at most
floor((2d_i+2e_i-3)/5); its remaining depth tends to infinity.
No even time is pd because3d_(i+1)>2e_i. Later run starts have smaller
scores than the next one, so this comparison includes the entire future.
The native zero stretch after each deposit is d_(i+1)-1, not d_(i+1).

For consecutive fractional parts f_i={alpha d_i},

    1-alpha <= f_i+f_(i+1) <= 1+alpha.                  (F1)

This follows directly by splitting f_i below or above1-alpha; alpha lies
between1/2 and1. Pairing gives

    (1-alpha) floor(i/2) <= Delta_i
             <= (1+alpha) floor(i/2)+1.               (F2)

The real deposit is exactly

    c_(k_i) w^k_i=2^(-Delta_i)(1-2^(-e_i)).             (F3)

Since2^(-(1-alpha))=3/4, the total real source sum is bounded, for example
by8. This is proved for this source; no actual-H1 real summability is assumed.

### Explicit complete contacts, with their joint price

Let P_i=sum_(j<=i)c_(k_j)z^k_j. Take

    U_i=(1,P_i), n_i=k_i+1, N_i=k_(i+1), G_i=n_i,
    wc_i=2^G_i.

Every contact row up to N_i is zero. The first omitted deposit has strictly
smaller two-adic order than any later one, so the exact original formal value
valuation is

    t_i=v2(3^n_i(C2+P_i(w)))=k_(i+1)+E_i.             (F4)

The complete image height H_i=a_i+b_i satisfies
H_i=3^(k_i+1)(1+P_i(w))<=3^(k_i+3). For every R coefficient of degree
j<G_i, its image weight2^j3^(G_i-j) is at least2^G_i. The Q constant
has image weight3^G_i. Positivity therefore shows that even the COMPLETE
coefficient l1 norm weighted by wc_i=2^G_i is at most H_i. Hence

    ||J_(G_i)(U_i)|| <= sqrt(2) H_i,
    t_i-bit_length(floor(sqrt(2)||J(U_i)||))
       >= d_(i+1)-Delta_i-O(1)
       >= ((1-alpha)/2)i-O(1) -> infinity.             (F5)

This pays the growing grade and every old coefficient directly, instead of
transporting a cheap local vector without its prefix. Primitive image division
only improves this guaranteed margin; no odd divisor is discarded.
The excess N_i-n_i=d_(i+1)-1=i+8 also tends to infinity, so this construction
does more than preserve one class along a fixed-excess diagonal.

Moreover EVERY member v of the complete odd dual pairs with U_i in a nonzero
half-integer. Thus

    mu_i >= 1/(2||J(U_i)||),
    Theta_i >= 2^t_i/(sqrt(2)H_i) -> infinity.          (F6)

This is a bound on the ENTIRE odd class, including all integral extensions.
It is obtained from an explicit full primal representative, with its full coefficient cost retained. For a fixed rational C2=p/q, the integer q(a_i C2+b_i) is nonzero
and its archimedean size is at most a fixed multiple of H_i. Its valuation
cannot exceed log2 H_i by an unbounded amount, contradicting (F4)-(F5).
Therefore this particular C2 is irrational. A fixed initial bank is paid by
the complete-prefix map of L12393, so a positive integer cannot have this eventual exact word either.
This is a restricted source theorem, not a solution of L527 or a novelty
claim about the literature.

An equivalent elementary check is the normalized state recurrence. With
z_i=(x_i+1)/2^d_i at a run start,

    z_(i+1)=(3^d_i/2^(d_i+e_i+1)) z_i
              +(1-2^(-e_i))/2^d_(i+1).

Products of two consecutive multipliers are at most3/4 by(F1), so z_i->0.
A rational parity-realizing orbit has z_i a nonzero odd numerator over one
fixed odd denominator, making that impossible. This also checks the proof
without conflating growth of the unnormalized states with growth of depth.

The displayed direct-truncation argument uses d_*=9 for its harmless numerical constant8. For any other fixed admissible d_*, the fractional-pair bounds and geometric convergence give a finite constant depending on d_*; the linear margin bound and growing excess are unchanged.

**Dependency role.** [[theory/g1_tower/L12393_paid_order_transport/_index|L12393 supplies the full-prefix and grade/weight transport bounds]].

**Verification record.** Author-recorded complete proof. The exact finite checks cover c=0..4 at d_*=9 and j=10,20,40,80,160; the proof covers every fixed admissible c,d_*. No priority, independent review, or arbitrary-H1 integer result is claimed.
