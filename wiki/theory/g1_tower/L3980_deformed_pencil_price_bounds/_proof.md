---
name: theory/g1_tower/L3980_deformed_pencil_price_bounds/_proof
desc: Exact prime faces, an elementary positive-pencil guard and coefficient-height lower bounds with all odd content paid.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3980_deformed_pencil_price_bounds/_proof

***

[[theory/g1_tower/L3980_deformed_pencil_price_bounds/_index|Claim and scope]].
Write epsilon_n for the parity of the binary digit sum of n and set

    r=2/3, q=2^10/3^8, C=16r^7,
    c0=-51/5, c1=(56/5)(32/27)^5,
    z0=2^38/3^27, z1=(32/27)z0,
    E_n=sum_(j<=n)epsilon_j,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    h_j=sum_(n<j)f_n, alpha_k=35+C h_(2k), A_k(X)=27X+alpha_k.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|The complete source identity]]
is xi=-(35+C sum f_n)/27, with the sum taken in Q_2. It corresponds
to the literal word 1110 followed by all blocks
`1^(7+5i+epsilon_i)0(11010)^(5+i)`. No earlier head is discarded.

## Original bank and two prime faces

The identities E_(2k)=k+epsilon_k and E_(2k-1)=k give the full
letter count t_k=20k^2+57k+4 and post-prefix odd count
b(k)=16k^2+37k at the end of 2k blocks. If C_t is the literal
shortcut affine deposit, then

    A_k(X)=(3^(b(k)+3)X+C_t+2^t_k)/3^b(k).

The next odd run has depth 10k+7+epsilon_k, so

    nu(k):=v2(A_k(xi))=20k^2+67k+11+epsilon_k.

Every alpha_k lies in Z[1/3], is odd at two, and has
v3(alpha_k)=-b(k). Each anchor ends with the two letters 10, so
C_t+2^t=3C_(t-2)+5*2^(t-2) is a three-adic unit. Equivalently the
last head summand below attains this denominator.

Take lambda=2^p 3^ell and define D as on the card. Put

    m=a+N-1, k_i=a+2i, S=sum_i binom(k_i,2),
    Delta=S-N binom(m,2)=N(N^2-1)/6.

Let k_2,k_3 denote the minimum valuations of all rational coefficients
of D at two and three. If p<0 the diagonal term uniquely minimizes
the two-valuation of the constant coefficient, and if p>0 the reverse
term does so. Thus

    k_2=pS                    (p<0),
    k_2=pN binom(m,2)          (p>0).

The same lower bound applies to every coefficient because each entry
has odd slope and intercept. At three an X entry has valuation 3
instead of -b(k), so the constant-entry choice is least. Its quadratic
cost has second difference ell-32, giving

    k_3=ell S-sum_i b(k_i)                    (ell<32),
    k_3=N[ell binom(m,2)-b(m)]                (ell>32).

These minima are unique. For strictly convex f and i<i',j<j', the
difference

    f(i+j)+f(i'+j')-f(i+j')-f(i'+j)

is a sum of positive second differences. Uncrossing assignments proves
that the reverse permutation uniquely minimizes a convex cost and the
diagonal uniquely minimizes a concave cost. This supplies the stated
faces without assuming a determinant cancellation rule at a tie.

Consequently full primitive division has the form

    P=2^(-k_2)3^(-k_3)D/C_6,

up to sign, where C_6 is a positive integer coprime to six. The
coefficients have no denominators at other primes. No bound on C_6 is
assumed. The leading coefficient of D is 27^N det G, where
G_ij=lambda^binom(a+i+j,2). For ell>0 its three-valuation is
3N+ell N binom(m,2), and for ell<0 it is 3N+ell S, by the same
strict-face argument. Division by C_6 cannot change either three-valuation.

## Uniform root guard

All f_n are positive as real numbers, since z1>z0 and c1>|c0|.
For k>=1, alpha_k lies between alpha_1>=35 and a real limit less
than alpha_1+1. A sufficient rational tail bound is

    C c1 q z1^2/(1-q^2 z1)<1.

Indeed for n>=2 one may discard r^E_n<=1 and the negative c0 term;
successive terms q^binom(n,2) z1^n have ratio at most q^2 z1.
For lambda>=1/q define B_ij=G_ij alpha_(a+i+j). After symmetric
diagonal normalization, its off-diagonal entry at distance d is bounded
by (36/35)lambda^(-d^2/2). The corresponding G bound omits 36/35.
Since q<4/25, the absolute off-diagonal row sum is less than

    (36/35)*2*[2/5+(2/5)^4/(1-(2/5)^5)] < 9/10.

Here d^2 starts at 1 and 4, with successive gaps at least 5 after d=2.
The symmetric normalized matrices are positive definite: apply
2|x_i x_j|<=x_i^2+x_j^2 to their quadratic forms. Thus G and B are
positive definite. Conjugating B by G^(-1/2) shows that det(27XG+B)
has degree N and all roots strictly negative. Its coefficients are
positive after fixing the overall sign; its primitive norm is P(1).

At lambda=q^-4, multiply each entry by r^(-gamma epsilon_k).
The extra factor in a symmetrically normalized entry is at most
(3/2)^|gamma|. For |gamma|<=4 the row sum is bounded by

    (36/35)(3/2)^4 * 2q^2/(1-q^2) < 9/10.

Both pencil matrices remain positive definite, proving the phase guard.
For sign-minus transport the intercept matrix is -B; its roots become
positive. This is the sign condition lost in that control.

## Subcritical and reversed powers

Let lambda=q^-u, u a nonzero half-integer with u<4, so p=-10u
and ell=8u are integers. For 0<u<4 the source-entry cost is
nu(k)-10u binom(k,2). Its second difference is at least
40-10u-2>=3. The source minimum is uniquely reverse, hence nonzero.
After full primitive division its exact valuation and leading
coefficient's three-valuation are

    H=N nu(m)+10u Delta,
    J=3N+sum_i b(k_i)-8u Delta
      =N[16m^2+37m+3]+(32-8u)Delta.

Therefore ||P||_1>=3^J independently of C_6. The upper bound
H-J log2(3) increases with u, so among these half-integers its maximum
occurs at u=7/2. Use epsilon_m<=1 and 3^12>2^19 to obtain

    H-log2||P||_1
      < N[-(16/3)m^2+(101/12)m+29/4]+(86/3)Delta.

The quadratic decreases for m>=1. Since m>=N, substitution gives

    H-log2||P||_1 < N(-20N^2+303N+89)/36 < 0, N>=16.

For u<0, both the source and coefficient-two minima are reverse, so
H=N nu(m). The leading coefficient's three-valuation is instead
J=3N+sum_i b(k_i). This gives a strictly smaller upper bound than the
one just proved at u=7/2. The same uniform inequality follows. It
does not cover u=0, whose slope matrix has rank one.

The proof allows any a>=1, including a growing with N. It neither
assumes negligible odd content nor extrapolates shortest-vector samples.

## Exact order-two critical and compensated faces

Every three consecutive Thue-Morse bits contain an adjacent binary pair
(epsilon_(2j),epsilon_(2j+1)) with opposite entries. Therefore

    kappa=epsilon_a-2epsilon_(a+1)+epsilon_(a+2) in {-2,-1,1,2}.

At lambda=q^-4 the two source-permutation valuations differ by kappa,
so their least is unique. Removing k_2=-40[binom(a,2)+binom(a+2,2)]
gives

    H=40a^2+214a+236+min(epsilon_a+epsilon_(a+2),2epsilon_(a+1)).

The three-face is tied and needs a separate computation. In the last
head term C f_(2k-1), the c1 mode has three-valuation -b(k); the c0
mode has valuation -b(k)+6k+13. The previous full head term has
valuation at least -b(k)+16k+14. These follow directly by substituting
E_(2k-1)=k and E_(2k-2)=k-1+epsilon_(k-1). All still earlier terms
have higher valuation. After multiplication by q^(-4 binom(k,2)),
the last c1 mode is exactly geometric in k, with valuation -53k,
so its order-two determinant vanishes. The first surviving product is
the c0 correction in the first diagonal entry, 6a+13 places later.
The middle and last corrections, earlier heads and X entries are all
later: an X replacement costs b(k)+3>6k+13 for k>=1.
Thus the constant coefficient attains the unique overall minimum

    k_3=-106a-106+6a+13=-100a-93.

The leading determinant has three-valuation 6+64 binom(a+1,2),
so the primitive leading coefficient has

    J=32a^2+132a+99.

Since the source's bit contribution is at most one and log2(3)>19/12,

    H-log2||P||_1 < (-128a^2+60a+963)/12 < 0, a>=3.

Now take lambda_a=q^-4 r^-kappa. The first c0 source mode becomes
geometric on these three indices, so its determinant cancels. In
A_k(xi)=-C sum_(n>=2k)f_n, the first c1 mode is 10k+28 two-adic
places later than the first c0 mode. The next ordinary summand is
20k+39-epsilon_k places later. Thus the unique first survivor is the
c1 correction in the first diagonal entry. After removing the exact
two-content, its valuation is

    H=nu(a)+nu(a+2)+10a+28
      =40a^2+224a+264+epsilon_a+epsilon_(a+2).

Here ell=32+kappa is not 32. The strict three-faces already proved give

    J=32a^2+138a+112-min(kappa,0).

Using the bit sum at most two, J>=32a^2+138a+112 and the same
rational logarithm bound yields

    H-log2||P||_1 < (-64a^2+33a+532)/6 < 0, a>=4.

On the three indices, epsilon_k equals kappa binom(k,2) plus a
linear function of k. Its constant and linear parts in the entry
factor r^-epsilon_k can be removed as row and column factors.
Consequently the critical gamma=1 matrix and this adaptive matrix
give rationally proportional polynomials, and their fully primitive
polynomials are identical up to sign. This proves its shifted ceiling.

## Scope and controls

The positive finite exceptions do not contradict these thresholds.
At a=1,N=2,p=-39,ell=31, H=529 and 2^500<||P||_1<2^501.
At a=2 its adaptive counterpart has C_6=55, H=874 and
2^868<||P||_1<2^869. Thus C_6=1 is false as a universal assertion.
Neither bound above uses it.

For u>=9/2 the source face is instead uniquely diagonal, giving
H=sum_i nu(k_i) and J=N[16m^2+37m+3]. This weaker height bound
can allow positive gain. The argument therefore makes no cofinal
exclusion at these powers or at critical growing order. Arbitrary
primitive image directions and the all-H1 supplier are outside its scope.

Every form retains the original X after 1110. Only if xi=M is one
positive integer may the integer ceiling be applied to all these forms
at that same M. The signed control reflects the intercept matrix, and
the multiplier-five substitution changes the original slope to 3*5^3
and the odd prime height rate to log2(5). The actual cycles through five
for 3x-1 and through one for 5x+1 have bounded depth and do not satisfy
this formal tending-depth grammar. The seed-seven zero
9(s-7)/4096 is preserved; no new nonvanishing claim includes it.
