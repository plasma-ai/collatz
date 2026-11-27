---
name: research/g0_cycles/normalized_quotient_coupling/bounds
desc: "Exact height bounds, thin finite remainders, zero/base guards and the limits of local valuation arguments."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# research/g0_cycles/normalized_quotient_coupling/bounds

***

## Height and window counting

Use the source notation of the [[_index|coupling sketch]]. Equal backward
words of length B and forward words of exponent sum S imply
3^B 2^S | X_i-X_j. Composing the backward blocks makes the difference
divisible by 3^B; composing the forward blocks makes it divisible by
2^S, since three is odd. This is a congruence for integral sources of
either offset sign, not a positivity argument. For multiplier five replace
3^B by 5^B.

For a primitive ordinary cycle, if p_e(L) counts cyclic factors of length L,

    K <= p_e(L) (floor((x_max-x_min)/3^L)+1).               (1)

Within each backward-window class the phases are distinct integers of one
residue modulo 3^L. In particular 3^L>x_max forces K<=p_e(L).
Native sources obey the same inequality in integer units; dividing sizes
by c changes the available lattice spacing to 1/c.

Full positive closure gives, with Lambda=A ln2-K ln3 and maximum cyclic
interval gain H,

    X_j/c = sum_(ell=1)^K exp(h_(j,ell))/[3(1-exp(-Lambda))],
    x_max < (2^15/3) K^15 exp(H)                         (2)

at ordinary forcing, conditional on Lambda>(2K)^(-14). The proof of
[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|the
ordinary relation theorem]] derives both formulas. The logarithm hypothesis
is consumed from the explicit all-height bound in
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition]], whose proof is not reverified here. No asymptotic threshold
or unconditional period floor is imported.

If H<=C_0+C_1 log K and p_e(L)<=C_2(L+1)^r with fixed constants, choose
L just above log_3 x_max in (1). Then K is at most a fixed polynomial in
log K and is eventually excluded. The constants are not uniform over
arbitrary word descriptions.

Two thin subclasses have complete finite remainders:

* For a circular mechanical word
  e_i=floor((i+1)A/K)-floor(iA/K), one has p_e(L)<=L+1 and H<ln2.
  Its factors are determined by an intercept with at most L+1 breakpoints;
  each interval total is floor or ceil of its length times A/K, so its
  gain is less than ln2. Equations (1),(2), with
  L=floor(log_3 x_max)+1, imply K<15 log_2 K+13. This fails for
  K>=256 and the difference increases thereafter. The evidence checks
  all 13419 positive cells 2<=K<256, K<A<2K using
  the displayed formula; none has D|rho. Rotations preserve admission and
  repeated words reduce to their primitive root. The all-two boundary is
  the trivial cycle. This is thin-subclass coverage, not a new arbitrary
  binary exclusion.
* For e=1^n2^m with n,m>=1, H=n ln(3/2) and p_e(L)<=2L+2.
  Positive D implies m>n, and (3/2)^5<3^2 yields H/ln3<K/5.
  Equations (1),(2) give K<2K/5+30 log_2 K+24, false for K>=512.
  In the 54038 positive cells K<512, exact evaluation gives no D|rho.
  Here rho=3^K+2^A-2^(n+1)3^m, and because 2,3 are units modulo D,
  D|rho is equivalent to D|(3^n-2^n). These cells complete only this
  two-run family, not arbitrary two-block grammars.

The first thin subclass is stated by the explicit mechanical formula;
no classification of more general low-complexity words is needed. The
finite checks and analytic cutoffs have different roles and neither is
a proof of the general target.

## Zero and base guards

At ordinary forcing the quotient list cannot be constant U: a recurrence
would give U(2^(2s_next-1)-3^s)=1 while U>=5. The same recurrence shows
gcd_j u_j=1. Thus an unequal pair exists without pairwise injectivity.

If q^2>5q+10b, where b=sum tau_j=A-K, some nonzero difference has
strip_6(u_i-u_j)>1. Otherwise distinct quotient values cannot agree
modulo five, so there are at most five values. Equal values at equal
depth would repeat a phase; a value of multiplicity r therefore costs
at least r(r-1)/2 in sum tau_j. Cauchy gives

    2b >= sum r(r-1) >= q^2/5-q,

a contradiction. The ordinary product bound q>K/4, b<3K/4 makes the
hypothesis hold for K>=141. This does not supply useful size or return
for the nonbase pair.

Local exceptions are real. On the ordinary prefix from 27, cuts 31 and
91 have preceding two-run depths one and two and both give u=5. The
same prefix has quotient values 5,23,35,53 with 5+53=23+35. The path
15,23,35,53 has paid quotients 11,17, whose stripped difference is one;
the next exponent at 53 is five. These prefixes do not close as binary
cycles. Pairwise injectivity at closed-source scope is unproved and is
unnecessary for the all-zero guard.

Closed native recurrence also does not imply modular dispersion. Take the
one/two blocks with lengths s given by eleven ones followed by six fives.
This gives K=41,A=65,c=420491770248316829 and every u/c=4 mod5.
Algebraically s=1 mod4 makes the recurrence 2u_next=3u+c mod5;
an odd number of such rows forces u=-c mod5. The evidence replays this
entire primitive native source. It is not ordinary admission.

## Local valuations do not exhaust global forcing

Write z_i=(X_i-c)/2=3^tau_i u_i and X_i^- for its previous one-cut state.
At equal depths, strip_6(u_i-u_j)=strip_6(X_i-X_j).
At distinct depths, put k=|tau_i-tau_j|. For a nonzero quotient difference
let alpha=v2(z_i-z_j) and alpha_0=v2(3^k-1), with infinity allowed for
a zero comparison. Then, unless alpha=alpha_0,

    v2(u_i-u_j)=min(alpha,alpha_0).

At equality the valuation is larger (possibly infinite before excluding
zero). This follows by expanding
3^(-tau_i)(z_i-z_j)+z_j(3^(-tau_i)-3^(-tau_j)) in the 2-adics.
Here alpha_0=1 for odd k and 2+v2(k) for even k.

Likewise put beta=1+v3(X_i^--X_j^-) and beta_0=1+v3(k). Expanding
4^(-tau_i-1)3(X_i^--X_j^-)+(3X_j^--c)(4^(-tau_i-1)-4^(-tau_j-1))
shows v3(u_i-u_j)=min(beta,beta_0) when they differ; at equality
extra cancellation depends on the leading ternary digits. This assumes
c is coprime to three, as for a native or ordinary source.

Outside both valuation coincidences the paid factor is at most
2^alpha_0 3^beta_0<=12k^2. These are identities. They do not prove that
a global ordinary source cannot force additional cancellation or that
window congruences exhaust the coupled family's content. That stronger
method-wide claim is unproved here and is not used.

## A transversality interface remains missing

Finite searches retaining forward dyadic depth ceil(log_2 X) and backward
ternary length ceil(log_3 X) count truncated survivors. Their changing
depth can make the count nonmonotone; they are not counts of an increasing
infinite intersection. They can upper-bound an infinite survivor set only
with the corresponding inclusions established. No fitted exponent is a
uniform theorem.

[[../library/glasscock_moreira_richter_2024_additive_geometric_transversality_fractal_sets/_index|The
integer transversality source]] requires leading- and trailing-digit
removal invariance in Definition 1.5 and Theorem B. A 2-adic parity
conjugacy does not supply that invariance for these sets of positive
integers. Both the hypothesis transfer and a useful uniform bound remain
open. Enlarging the finite count does not repair that missing interface.
