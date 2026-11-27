---
name: theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_proof
title: "L12949: Summable conserved homogeneous polynomials force rationality"
desc: "Summable conserved homogeneous polynomials force rationality."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:48:28Z
---

# L12949: Summable conserved homogeneous polynomials force rationality

***

## Statement

Let a fixed infinite word of four-bit shortcut-3x+1 blocks have literal
odd counts O_n, carries b_n, and O_0=0. Thus O_(n+1)-O_n is between 0 and 4,
b_n belongs to the literal list

    0,8,4,20,2,14,10,38,1,11,7,29,5,23,19,65.

Let h_n=16^n b_n/3^O_(n+1), Gamma_n=m+sum_(i<n)h_i, and suppose h has
infinitely many nonzero terms and Gamma_n increases to a finite Gamma>0.
Put epsilon_n=Gamma-Gamma_n>0. For any fixed integer d>=1,
suppose a symmetric real tensor c indexed by d nonnegative integers has

    sum_J |c_J| < infinity,
    sum_J c_J product_(l=1)^d Gamma_(n+j_l) = 1   for every n>=0. (CP)

The polynomial is homogeneous of degree d>0; a free constant term is not
permitted. Then g_n=16^(-n)h_n has a rational generating series. Therefore (CP) cannot
hold on a hypothetical ordinary positive coefficient survivor, by L11424
and the inherited L6000 hypotheses.

For a strict-radius analytic tensor a, c_J=16^(-sum J)a_J is absolutely
summable. The conclusion therefore includes that cost class and also its
critical absolutely summable class. The proof works at every fixed degree,
not at degrees increasing with the horizon.

## 1. Linearization with nonzero mass

Write A=sum_J c_J and B_j=sum_(j_2,...,j_d)c_(j,j_2,...,j_d).
Dominated convergence in (CP) gives Gamma^d A=1, so A>0. Also

    sum_j B_j=A,    sum_j |B_j| < infinity.

Expanding Gamma_(n+j)=Gamma-epsilon_(n+j), using
0<epsilon_(n+j)<=epsilon_n, gives

    F(L)epsilon_n := sum_j B_j epsilon_(n+j) = O(epsilon_n^2). (AL)

For d=1 the left side is zero exactly. At d>=2 the higher-degree terms
are bounded by a fixed constant times epsilon_n^2; the nonzero factor
d*Gamma^(d-1) in the linear term is retained. The power series
F(z)=sum_j B_j z^j is analytic for |z|<1, continuous at 1, and F(1)=A!=0.

## 2. A fixed-window contraction

Let M=sum_j |B_j|. Choose K>=1 with sum_(j>K)|B_j|<A/8 and
delta=A/(8M). If epsilon_(n+K)>=(1-delta)epsilon_n, monotonicity gives

    |F(L)epsilon_n - A epsilon_n|
      <= (delta*M + sum_(j>K)|B_j|) epsilon_n
      < A epsilon_n/4.

This contradicts (AL) for all sufficiently large n. Consequently

    epsilon_(n+K) < (1-delta) epsilon_n

eventually. In particular q=limsup epsilon_n^(1/n)<1.
Infinitely many b_n are nonzero; at these n,

    epsilon_n >= h_n >= 16^n/81^(n+1).

Therefore 16/81<=q<1. No unproved lower growth rate for an ordinary
survivor is used here. The lower bound is a property of the literal word.

## 3. A finite recurrence with an exponentially smaller error

Choose q<t<sqrt(q), so t^2<q and epsilon_n=O(t^n). Equation (AL) has
right side O(t^(2n)). On the Banach space of sequences v with
sup_n |v_n| t^(-n)<infinity, the forward shift L has norm t.
Choose s with t<s<1 and with no zero of F on |z|=s. Factor F=P H,
where P contains the finitely many zeros in |z|<s. Both H and 1/H
are analytic on a neighborhood of |z|<=s. Their Taylor series define
inverse shift operators, both on the t-weighted and t^2-weighted spaces.
Thus

    P(L)epsilon_n = O(t^(2n)).                         (ER)

An eventual version of (AL) is enough: restrict all sequences to a tail.
The polynomial P can be taken real, since F has real coefficients and
its zeros are closed under conjugation.

Here is a direct justification of the asymptotic consequence of (ER).
If P(z)=sum_(j=0)^D p_j z^j and E(z)=sum_n epsilon_n z^n, summing (ER)
gives

    z^D P(1/z) E(z) = boundary_polynomial + z^D error_series(z).

The right side is analytic for |z|<t^(-2). Choose v with t^2<v<q,
avoiding the moduli of the roots of P. Removing the finitely many poles
of E in |z|<1/v, and choosing a slightly smaller closed circle if needed,
gives, for some v' with v<v'<q,

    epsilon_n = sum_alpha p_alpha(n) alpha^n + O((v')^n). (EP)

There are finitely many alpha, all roots of P with |alpha|>v. The largest
modulus with a nonzero polynomial p_alpha is exactly q: the radius of
convergence of E is 1/q, or equivalently a nonzero finite exponential
polynomial has that upper root rate. Terms of larger modulus are absent.

Taking 1-L in (EP) gives the same expansion for h_n. Since q<1, a
nonzero term of modulus q does not disappear under 1-L. If p is the
largest polynomial degree among the modulus-q terms, a fixed window of
length at most D+1 satisfies

    max_(0<=j<=D) h_(n+j) >= c q^n n^p                 (DW)

eventually, for some c>0. To check cancellation, divide the window by
q^n n^p. Its leading columns are the distinct vectors
(1,alpha,...,alpha^D), multiplied by nonzero coefficients of fixed
magnitude and phases (alpha/q)^n. The finite Vandermonde matrix has
positive least singular value. Lower-degree and smaller-modulus terms
tend to zero. Since h>=0, its absolute maximum equals its maximum.

## 4. Literal arithmetic makes the recurrence exact

Put s_n=16^n/3^O_n. For each fixed j,

    h_(n+j)/s_n = 16^j b_(n+j)/3^(O_(n+j+1)-O_n).      (FA)

The vector of these ratios for 0<=j<=D ranges over a finite set, because
all carries and the at-most-4(D+1) odd increments are literal block data.
It is uniformly bounded. Equation (DW) therefore implies

    s_n >= c' q^n n^p.

On the other hand, applying 1-L to (ER) yields
P(L)h_n=O(t^(2n)). Hence

    P(L)h_n/s_n -> 0.

By (FA) the expression on the left takes values in one fixed finite set.
It must be exactly zero eventually. Thus h, and consequently g=16^(-n)h,
satisfies an eventual constant-coefficient recurrence. The coefficients
of g are rational. The rank of its infinite recurrence matrix is attained
on finitely many rows and is unchanged from Q to R, so it has a nonzero
rational recurrence as well.

The literal finite alphabet is essential at this last step. Positivity
is essential for the monotone tail and the contraction step. The actual
ordinary positive source is used only when L6000 supplies finite Gamma
and L11424 turns rationality into a contradiction. This result alone
does not admit a formal word as an ordinary orbit.

## 5. Controls and scope

The [[research/spine_potential/paid_excursion/overlapping_relations/failed_repairs|literal polynomial-growth construction]] supplies the inverse-square control below; the other controls are defined here.

- All-odd formal path from m=27: Gamma_n=28-(16/81)^n. With
  d_0=-16/(65*28), d_1=81/(65*28), the square of
  d_0 Gamma_n+d_1 Gamma_(n+1) is identically 1. Its carry series is
  rational, consistent with the theorem. This real path from 27 is not
  claimed to be its actual integer parity path.
- The retained formal polynomial-growth word has h_n comparable to
  (n+5)^(-2), hence epsilon_n comparable to (n+5)^(-1). It fails the
  necessary fixed-window contraction; no (CP) exists.
- Put block 1111 at n=1,2,4,8,... and 1110 elsewhere. Then lambda_(4n)
  grows at least (27/16)^n and Gamma is finite, but the literal word is
  not eventually periodic. The finite-projective-window proof of
  L11424 makes G nonrational without an ordinary-source admission claim.
  The theorem excludes (CP) here too; it is not merely a slow-growth test.
- An infinite-alphabet control is Gamma_n=sqrt(1-c*rho^n), 0<c,rho<1.
  The homogeneous quadratic
  (Gamma_(n+1)^2-rho Gamma_n^2)/(1-rho) equals 1, but its increments
  have nonrational generating series. Its local projective ratios do
  not range over a finite set. The binomial expansion has infinitely
  many nonzero geometric modes. More explicitly,
  h_n=sum_(k>=1) a_k c^k (1-rho^k) rho^(kn), with every a_k>0.
  A putative recurrence polynomial P must vanish at rho by dividing by
  rho^n and taking limits; removing that mode and repeating forces
  P(rho^k)=0 for every k. Thus no nonzero fixed recurrence can hold.
- Negative expanding 3x+1 cycles have Gamma=0, not the positive Gamma
  assumed here. Reflection alone supplies no contradiction. The
  analogous literal-alphabet implication also holds for multiplier five
  when a finite nonzero Gamma and positivity are separately supplied;
  it provides no multiplier-five upper supplier.

## 6. Analytic families and the nonzero-limit converse

For a finite homogeneous original relation t_J, its actual source is
S=sum_J t_J product_l X_(j_l)!=0. Its normalized coefficients are
a_J=t_J 3^(sum_l O_(j_l))/S and c_J=16^(-sum_l j_l)a_J.
The source pairing is exactly sum_J c_J product_l Gamma_(j_l)=1.
Define Q_n=sum_J t_J 3^(sum_l O_(j_l)) product_l Y_(n+j_l), so Q_0=S.
If the full differences 16^d Q_(n+1)-Q_n vanish for n<h, the same
normalized Gamma pairing at every n<=h is one. The terminal state is
X_(h+max_J max_l j_l). Thus no source image or endpoint is omitted
when passing from these integer relations to the conserved tensor.

For each fixed degree d, bounded finite analytic tensors admit a
coordinatewise convergent subsequence. The strict margin 16r>1 makes
the source and each transport pairing uniformly small outside a finite
set: polynomial factors in the indices are dominated by (16r)^(-sum J).
Fatou bounds the limiting tensor norm, and these tail estimates preserve
all pairings and the source value one. A uniformly bounded finite family at a fixed r>1/16 with
original normalized source 1 produces (CP). The complete
source pairing is retained in the limit. Thus the family is impossible
on a positive coefficient survivor, conditionally on L6000 and L11424.

Conversely, for literal data with finite Gamma>0, rational G gives a
finite linear annihilator P of g with P(1/16)!=0. Indeed a rational
sequence with h_n=16^n g_n summable has no characteristic term 16^(-n).
The identity (16L-1)Y=g gives P(L)Y_n=C*16^(-n), and taking limits gives
C=Gamma P(1/16)!=0. This supplies a finite nonzero-source linear relation;
raising it to degree d supplies (CP). Therefore bounded linear and
fixed-degree homogeneous polynomial families are qualitatively equivalent on this
data class. Their finite costs can differ.

This does not refute a proposed positive-source upper supplier: combined
with the consumer, proving such a supplier would exclude the survivor.
It removes the missing consumer from the quadratic route; it does not
make the source-dependent arithmetic supplier available.

## Linear specialization

For d=1, F(L)h=0 exactly. The contraction already puts h in a shift
space with norm less than one, so factoring F directly gives an exact
polynomial recurrence. This linear specialization uses nonnegative
summable h and Gamma!=0 but does not require the finite literal ratio
argument. The latter is essential for higher degrees, as the square-root
control demonstrates. Bare critical boundedness does not supply the
conserved source value: the compactness hypothesis must retain it.
