---
name: theory/models_computation/pair_trace/L9196_renewal_account_obstructions/_proof
desc: "Complete argument and scope for L9196."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9196_renewal_account_obstructions/_proof

***

For the positive odd map S(x)=(3x+1)/2^a, a=v_2(3x+1), write
x_i=S^i(y), A_i=sum_(j<i)a_j, c_i=3^i/2^A_i, L_i=x_i/c_i,
w_i=L_i^(-2), and tau for the first hit of 1. The inverse operator is
(P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3) when its predecessor is a
positive odd integer, and zero otherwise; P=sum_(a>=1)P_a.
All sums over sources or endpoints below are over positive odd integers.
Every inverse term retains its whole affine carry and terminal oddness.
The identity L_(i+1)=L_i(1+1/(3x_i)) gives L_i>=y and the limit
L(y)=lim_i L_i(y) in [y,infinity].

Write A=P_1, B=sum_(a>=2)P_a, R_A=sum_(j>=0)A^j, and K=R_A 1.
The longest inverse A run from x has length h=v_3(x+1), so

    K(x)=sum_(j=0)^h (9/4)^j.                                 (P2)

Its j-th predecessor is 2^j(x+1)/3^j-1; full positive odd integrality
holds exactly through h. This is a whole-history arithmetic account,
not a fixed residue profile or a logarithmic horizon cutoff. For
H_0=sum_(x odd)x^(-2), its original cost obeys

    sum_x K(x)/x^2
      =sum_(j>=0)(9/4)^j sum_(l>=1)(2*3^j*l-1)^(-2)
      <=H_0 sum_(j>=0)4^(-j)=4H_0/3.                          (P3)

But (I-P)K=1-BK. At x=13 the a=2 predecessor is 17, and

    K(17)=133/16,       (P_2 K)(13)=1197/256>1.               (P4)

Paying the complete current run leaves a new liability larger than the
birth reward. The failed input is BK<=1, not integrability of K.

## Carry changes and mix all horizons

The first repair pays all histories with at most m valuations a>=2:

    Q=R_A B,       V_m=sum_(j=0)^m Q^j K,
    (I-P)V_m=1-BQ^mK.                                       (P5)

Every V_m has finite original cost, with no time cutoff within an A
run. A forward maximal A run from z has h=v_2(z+1)-1 steps, followed
by a B step. If ell=log_2(z+1), its total length h+1 is at most ell.
The next starting log-size is at most alpha*ell, alpha=log_2 3: the
A run increases the logarithm by h*log_2(3/2), and a B step does not
increase the physical point. No positive integer has an infinite A run.
The time n_(m+1)(y) through the (m+1)-st B event therefore satisfies

    n_(m+1)(y)<=log_2(y+1) sum_(j=0)^m alpha^j.

By summing the actual source paths and using L_n(y)>=y,

    sum_x V_m(x)/x^2
      =sum_y sum_(n<n_(m+1)(y)) L_n(y)^(-2)
      <=[sum_(j=0)^m alpha^j] sum_y log_2(y+1)/y^2<infinity.  (P6)

Nevertheless every finite m fails surplus. Put r=m+1, x_r=2*9^r-5
and y_r=2^(3r+1)-5. The actual forward word (1,2)^r takes y_r to
x_r with squared clock (81/64)^r>1. It contributes to BQ^mK.

The next repair mixes *all* horizons. For beta_m>=0 with
b_0=sum beta_m in (0,infinity), put

    V_beta=sum_(m>=0)beta_m V_m,
    (I-P)V_beta=b_0-sum_(m>=0)beta_m BQ^mK.                  (P7)

The sufficient cost condition sum beta_m alpha^m<infinity allows,
for example, beta_m=(1-q)q^m with q=1/4 or 1/2. If an arbitrary
mixture is not finite or integrable, it already fails the finite-cost strict-surplus criterion; for an
eligible mixture the identity follows from nonnegative summation.
Indeed sum_x(PV)(x)/x^2=sum_y V(y)/(y+1/3)^2<=sum_y V(y)/y^2,
so PV is integrable whenever V is.

Every nonzero fixed positive mixture fails. At the *same endpoint* x_r,
each source

    y_(r,j)=2^(3j+1)*9^(r-j)-5<x_r,       1<=j<=r,

follows (1,2)^j into x_r. The debt in (P7) is therefore at least

    sum_(m=0)^(r-1) beta_m (81/64)^(m+1).                   (P8)

These partial sums increase to a value at least (81/64)b_0>b_0,
so some finite endpoint has negative surplus. At r=2, x_r=157, the
lower debts for q=1/4 and 1/2 are 81891/65536 and 16929/16384.
These are distinct actual sources, not repeated counting of one path.

The same proof works with any strictly positive nonincreasing reward
rho, replacing K by R_A rho: each ancestor is smaller than x_r, hence
rho(y_(r,j))>=rho(x_r). Decreasing the birth reward faster does not
repair this class. Source-dependent coefficients and other history
allocations are outside this failure theorem.

## Two growing blocks and a completed descending block

A stronger repair retains all changes between the forward prefix-code
words Aword=(1) and Uword=(2,1). Their maps are (3y+1)/2 and
(9y+7)/8, both strictly growing on positive integers. With C=P_1 P_2,
the sum Gamma of all inverse words in {A,C}, applied to 1, satisfies

    Gamma(x)=1+(9/4)1_(x=2 mod 3)Gamma((2x-1)/3)
               +(81/64)1_(x=2 mod 9)Gamma((8x-7)/9).         (P9)

Every indicated predecessor is a smaller positive odd integer, so Gamma
is pointwise finite by induction with no cutoff. Equivalently, a source
has a unique forward prefix parsing and reaches an endpoint at most once
through these growing blocks. Positive carry gives Gamma(x)<=x^2 H_0.
This pointwise bound does not prove integrability of Gamma/x^2; that
separate estimate remains open here.

Every odd trajectory parses uniquely into Aword, Uword, and descending
blocks D: (a) for a>=3 or (2,b) for b>=2. Such D blocks decrease x>1;
at 1 the block (2,2) fixes 1. Their inverse operator is

    D=sum_(a>=3)P_a+sum_(b>=2)P_b P_2,
    P_ind=A+C+D=P+(P-I)P_2.

The adjoint of P_ind also fixes lambda, by its harmonic equation or by
the exact block parsing. Since (I-A-C)Gamma=1,

    (I-P_ind)Gamma=1-D Gamma.                               (P10)

This surplus is false. The source 27 follows (1,2,1,1,1,1,2,2) to 91.
Its endpoint before the first D=(2,2) is 161. The exact recursion gives

    Gamma(161)=1510357/16384,
    (P_2 P_2 Gamma)(91)=122338917/4194304>1.

The single source-27 contribution already has squared clock
43046721/4194304>10. No estimate of the rest of the bank is needed.

The liability of the first complete D is unbounded. For h=8m+3 take
y=(2^(h+2)-5)/3. The exact forward word (2,1^(h-1),2,3) has just
one D=(2,3), at its end, with

    x=(3^(h+1)-1)/16,         c=3^(h+2)/2^(h+6).             (P11)

Here c tends to infinity, and x>y for h>=11. The final guard is exact:
v_2(3^(h+1)-1)=4 when h=3 mod 8, so the last valuation is 3.
A nonincreasing reward still leaves this single-source failure.

Waiting for a fixed number of D events cannot force contraction either.
The word W=(1,1,1,3) has map (81y+65)/64, clock 81/64>1, and one
completed D. Every r-fold repetition has a positive odd realization:

    p=81^r, q=64^r, b=65(p-q)/17,
    y=(q-b)*p^(-1) mod 2q, with 0<y<2q.                     (P12)

This is the complete finite-word oddness guard. Each W boundary is
strictly higher than the preceding one. A fixed positive source cannot
repeat W forever: integrality requires 64^r | 17y+65. Thus the family
refutes a uniform finite-event closure, not a fixed-source conclusion.
