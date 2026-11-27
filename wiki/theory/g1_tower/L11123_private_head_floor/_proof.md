---
name: theory/g1_tower/L11123_private_head_floor/_proof
desc: Separating integer characters and a second-moment event prove the floor; affine parity cylinders and CRT prove the finite realization statement.
tags: []
sources: []
created: 2026-10-29T03:30:52Z
updated: 2026-10-29T03:30:52Z
---

# theory/g1_tower/L11123_private_head_floor/_proof

## Private rotations and the complete floor

The odd and even branches send v to av/2 and (v+c)/2 respectively.
With w=s chi(a/2), a block of length b_j beginning at h_j contributes
s^(h_j) chi(v_(h_j)) D_(b_j)(w), where D_b=1+w+...+w^(b-1).
The blocks partition every represented row, including any truncated last
block.

For a head vector outside the rational span of all the others, rational
linear algebra supplies a separating functional that vanishes on all
other head vectors but not on this one. Clearing its denominators gives
an integer functional. Rotate the corresponding prime circles. The
rotation fixes w, because only primes not dividing 2a occur, and multiplies
exactly the selected head's block by a nontrivial integer power of the
rotation parameter. Independent rotations for the K_N separating
functionals therefore give independent uniform circle factors for these
blocks. Haar invariance permits averaging over these rotations before the
original variables, even if the chosen circle subgroups overlap.

Conditioning on all original variables gives

    Z=A+sum_(j=1)^K zeta_j B_j,  S=sum_j |B_j|^2,
    E_zeta |Z|^2=|A|^2+S=:m,
    E_zeta |Z|^4=|A|^4+4|A|^2 S+2S^2-sum_j |B_j|^4
                 <=2m^2.

If m>0, Cauchy--Schwarz on the event |Z|^2>=m/2 gives its probability
at least 1/8: the contribution to the mean from its complement is at
most m/2, while its own contribution is at most
sqrt(E|Z|^4 times its probability). Hence

    E_zeta log(1+lambda |Z|^2)>=log(1+lambda S/2)/8.          (1)

The zero case is immediate. The unit factors in B_j do not change its
modulus, so S=sum_j |D_(b_j)(w)|^2. For w=exp(2pi i phi),

    |D_b(w)|^2=sin^2(pi b phi)/sin^2(pi phi)
                >=sin^2(pi b phi).

For K>0 the average Y=K^(-1)sum_j sin^2(pi b_j phi) lies in [0,1]
and has mean 1/2. Thus Prob(Y>=1/4)>=1/3, since otherwise its mean
would be smaller than 1/4+(3/4)(1/3). On that event S>=K/4.
The character w is Haar-uniform because its time exponent is one.
Integrating (1) proves

    integral log(1+lambda |Z_N|^2)>=log(1+lambda K_N/8)/24.

K_N=0 is immediate. Solving this inequality gives the stated consequence.
The argument needs privacy against every other head at the cut. Large
rational rank alone is insufficient: the vectors e_1,2e_1,...,e_r,2e_r
have rank r and no private vector at all.

## Moving integer realizers of a finite native window

Fix n, a parity window of length N', and N<=N'. Write o_t for the
number of odd steps before t. Every positive integer

    n_m=n+2^(N')m,  m>=0,

has the same first N' parities and satisfies

    x_t(n_m)=x_t(n)+3^(o_t)2^(N'-t)m  (0<=t<=N').           (2)

Induction proves both assertions: for t<N' the added slope is even,
and the prescribed shortcut branch transforms it as stated.

At the heads of the cut N, the native marks are integer linear forms
alpha_j m+beta_j with alpha_j=3^(o_(h_j))2^(N'-h_j)>0 and
beta_j=x_(h_j)(n)+1. No two forms are proportional. To see this,
evaluate their formal affine continuations at the root of the earlier
head form. Odd steps multiply a mark by 3/2. The first intervening even
step sends the zero mark to 1/2; every subsequent positive affine branch
keeps it positive. There is such an even step between distinct heads.
Thus the later form does not vanish at the earlier one's root.

Choose distinct primes p_j>=5 avoiding the slopes and all nonzero
pairwise determinants alpha_i beta_j-alpha_j beta_i. There are only
finitely many forbidden primes. Impose

    m=-beta_j/alpha_j mod p_j

for each j. The Chinese remainder theorem supplies arbitrarily large
positive solutions. At such a solution p_j divides the jth head mark
and no other head mark. These private coordinates separate every head,
so K_N equals the number of heads.

For example, keeping twenty parities of n=97 and considering cut 14
gives n_m=677531091041, m=646144, heads 0,2,4,8,9, and private
primes 13,17,19,29,31. For n=871 and cut 12, keeping twenty parities
gives n_m=45089639, m=43, heads 0,4,11, and primes 5,7,11.
The evidence verifies (2), the parities, and every private divisibility.

## The corresponding finite additive graph limit

There is a separate finite-window consequence for the original additive
graph F_N(s,u)=sum_(t<N)s^t u^(x_t). In (2) put
k_t=3^(o_t)2^(N'-t). For fixed N,N', the maps u -> (u,u^m)
approach product Haar measure as m tends to infinity: every nonconstant
Fourier character u^r(u^m)^l has zero integral for all sufficiently large
m, and uniform trigonometric approximation handles continuous functions.
Therefore the logarithmic masses converge to that of

    G(s,u,zeta)=sum_(t<N)s^t u^(x_t(n)) zeta^(k_t).

The time and zeta variables already force

    integral |G|^2=N,  integral |G|^4=2N^2-N.                (3)

Indeed, for two distinct indices i,j, the 2-adic valuation of
k_i+k_j is N'-max(i,j). Equality of two off-diagonal sums, together
with equal time sums, fixes the unordered pair. A diagonal pair (t,t)
has valuation N'-t+1; an equal off-diagonal sum would have maximum
t-1 and time sum at most 2t-3, contradicting the time sum 2t. Two
diagonal pairs coincide only when their time indices coincide. This
proves (3) without any restriction on the odd-count sequence.

The same second-moment argument as in (1) gives

    integral log(1+|G|^2)>=log(1+N/2)/8.

This is a fixed-window limit with changing n_m. It is not a bound along
one original infinite orbit.

## Scope against H1 and the controls

Present domination means the future maximum of 3v2(x_t+1)-2t is
attained now, with ties allowed. A finite parity cylinder does not
preserve this property. Sources 1 and 9 agree modulo 4 and begin with
the same odd, even steps and depth one. Time zero is present-dominated
for source 1. For source 9 its state at time two is 7, whose score is
5, larger than the initial score 3. The even shorter cylinder of odd
integers also fails to fix the initial depth: sources 1 and 3 have
depths one and two.

Consequently neither construction above preserves all-level H1, and a
permitted constant C(n_m) can change with the realizer. The lower bound
does not obstruct the intended contradiction between an H1 upper bound
and a divergent-orbit consumer. It also does not exclude the signed or
quinary control cycles: their head directions repeat, and their periodic
multipliers remain admissible. No generic phase lemma here is a
ternary-specific upper supplier.
