---
name: theory/g0_cycles/L11666_conditional_two_swap_exclusion/_proof
desc: "Exact argument and limitations of L11666."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11666_conditional_two_swap_exclusion/_proof

***

## Defect ring and full ordinary divisibility

For a word w let S_j be its j-th prefix sum and
C(w)=sum_j 3^(K-1-j)2^S_j. Choose integers u,v with uA+vK=1 and put
omega=3^u 2^v modulo D. Both 2 and 3 are units modulo D, and
omega^K=2, omega^A=3, using 3^K=2^A modulo D.

Let O=Z[tau], tau^K=2, gcd(K,A)=1 and pi=tau^A-3. The field has
degree K by Eisenstein. The resultant gives |N(pi)|=|2^A-3^K|=|D|.
The homomorphism O -> Z/D sending tau to omega is onto and kills pi.
Both quotient groups have order |D|, so O/(pi) is Z/D. In particular 2 is
already a unit in this quotient; localizing at 2 creates no new kernel on O.
For M_r=S_j-floor(jA/K), r=jA mod K,

    C(w) = unit * sum_r 2^(M_r) omega^(-r) mod D.
    P_w = sum_r 2^(M_r) tau^(K-1-r),   R_w=(tau-1)P_w.

Here tau-1 is a unit because its norm has magnitude 1, and R_B=1
because every balanced M_r is zero and tau^K-1=1. The displayed
congruence follows by writing K*S_j-j*A=K*M_r-r and using the two
identities for omega. After clearing negative powers of 2,
ordinary admission forces divisibility by pi inside O, hence divisibility of
the nonzero integer norm by D. In particular, whenever R_w itself is integral,

    ordinary w implies D divides N(R_w), so |N(R_w)| >= D.

The norm is nonzero: P_w is strictly positive at the positive real tau,
and tau-1 is nonzero. For the words below every M_r is 0 or 1, so R_w
is integral without clearing denominators.
The replay evaluates exact resultants; floating products are not premises.


## A uniform auxiliary trinomial estimate



For every K>=2 and 0<=s<=K-2,

    |N(1-tau^s+tau^(s+1))| <= (3 exp(-1/5000))^K < 3^K.

The constant is uniform in s and K; the proof uses finite Fourier orthogonality.

Proof. The case s=0 gives tau, of norm magnitude 2. The remaining K=3 case
has norm 9. For K>=4 write r=2^(1/K), a=r^s and z_j=exp(2 pi i j/K).
Set X_j=|1-a z_j^s+ar z_j^(s+1)|^2. Orthogonality gives mean
mu=1+a^2+a^2 r^2<9, and X_j<25. The Fourier coefficient of X at frequency 1
has magnitude at least 1/2:

- for 2<=s<=K-3 it is -a^2 r;
- for s=1 it is -r-r^3;
- for s=K-2 it is ar(1-a), whose magnitude exceeds 1/2, since
  a>=sqrt(2)>7/5 and ar>=sqrt(2)>7/5.

The frequency -1 coefficient is its conjugate and distinct. Hence
mean (X_j-mu)^2>=1/2 by Parseval. Strong concavity on (0,25] gives

    log X <= log mu + (X-mu)/mu - (X-mu)^2/(2*25^2).

Averaging yields mean log X <= log 9-1/2500. Since the norm is the product
of the square roots of the X_j, the claim follows. A zero X would only make
the upper bound immediate; in fact the norm is nonzero by irreducibility.
The small cases satisfy the same displayed constant directly.

## One or two actual swaps

Assume log2(3)<A/K<2 and gcd(K,A)=1. Start at the canonical lower balanced
word B and perform n=1 or n=2 disjoint adjacent changes 12 -> 21. These
positions never wrap across the end of B, whose last and first letters are
2 and 1. At a changed prefix j, its residue r_j=jA mod K satisfies
r_j>=A-K. Write s=K-1-r_j. Then

    s+1 <= 2K-A,    2^((s+1)/K) <= 2^(2-A/K) < 4/3.

Each swap adds one to M at that residue, so

    R = 1 + sum_swaps (tau^(s+1)-tau^s).

Orthogonality and cancellation of coincident opposite coefficients give

    |N(R)|^2 <= (1+32n/9)^K.

For n=1 this is already well below 3^(2K). For n=2, the following sharper
bound is useful in the stated range K>=1636:

    |N(R)|^4 <= (5329/5005) (5005/81)^K.                (1)

Here is a proof, for K>=1636, which is the range used in the corollary.
If the two s-values are consecutive, two opposite coefficients cancel.
If the smaller s is zero, the constant term cancels. In these cases at most
three coefficients of magnitude one remain, all with r^(2 degree)<16/9;
the second-moment estimate is much stronger than (1).
Otherwise the coefficients are 1,-1,+1,-1,+1 at positions 0,s,s+1,t,t+1.
All positions are below K/2. The mean squared modulus is at most 73/9.
Its frequency-one Fourier coefficient gamma is negative, with

    |gamma| >= r^(2s+1)+r^(2t+1) >= 2.

Possible extra adjacent products are also negative. Form the circulant
matrix with coefficients c_j r^j. Its eigenvalues are R(r z_j), so the
determinant of its positive Gram matrix G is |N(R)|^2. G has diagonal mu
and adjacent entry gamma. The determinant is at most the product of the
principal 2-by-2 block determinants and a final diagonal entry when K is
odd. This follows from the Schur complement: removing the off-block
projections can only increase each positive Gram block. Thus

    |N(R)|^2 <= (mu^2-|gamma|^2)^floor(K/2) mu^(K mod 2).

Since mu^2-|gamma|^2 <= (73/9)^2-4=5005/81, squaring gives (1), with
the factor 5329/5005 covering odd K. This also proves the claim in the
coefficient-cancellation cases by their stronger second-moment bound.


## Conditional ordinary exclusion

Assume K>=1636 and Lambda=A log 2-K log 3>1/(512 K^14).
Then D=3^K(exp(Lambda)-1)>3^K/(512 K^14). This is greater than the
fourth root of the right side of (1): at K=1636 the exact comparison is

    6561^1636 * 5005 > 5005^1636 * 5329 * 512^4 * 1636^56.

It persists because 6561*1636^56 > 5005*1637^56 and
(K/(K+1))^56 increases. The replay checks both displayed integer
comparisons. Ordinary admission would now give 0<|N(R)|<D with D
dividing N(R), a contradiction.

The stronger logarithmic assumption
Lambda>exp[-13.3(0.46057+log K)] used in
[[theory/g0_cycles/L2823_ordinary_transfer_isolation/_index|local transfer isolation]]
implies this explicit polynomial lower bound, since exp(13.3*0.46057)<512
and 13.3<14. That logarithmic assumption is not proved here. The result
is a conditional exclusion of the specified one- or two-swap family,
not general ordinary coverage or a theorem for arbitrary sparse defects.
