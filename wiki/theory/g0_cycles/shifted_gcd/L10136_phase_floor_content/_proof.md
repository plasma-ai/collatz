---
name: theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_proof
desc: "Content identity, equality cases, coverage criterion high-word relaxation and the near-critical inequality."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_proof

**Standing: proved at the stated scope; exclusion of high words is not
asserted.**

## Setting

Take a positive rational 3x+1 cycle with word (e_0,...,e_(m-1)),
E=sum e_j and D=2^E-3^m>0, so some letter exceeds one. Put
H=gcd(e_j-1), M=2^H-1 and t_j=(2^(e_j-1)-1)/M. By L2731 there are an
odd normalized denominator d=D/gcd(D,N) and shared positive ordinary
integers U_j with

    2^(e_j)*U_(j+1)=3*U_j+d*t_j,    x_j=2M*U_j/d-1,    G/(2q)=M/d.

Here d is the least positive integer making d*N/D integral, where
N=sum_j t_j*3^(m-1-j)*2^(e_0+...+e_(j-1)). For a phase j, a_j is the
largest a with e_j=...=e_(j+a-1)=1 and b_j the largest b with
e_(j-b)=...=e_(j-1)=1, indices modulo m. Put

    Y_j=(x_j+1)/(2^(a_j+1)*3^(b_j)).

## Content identity

If e_j=1 then t_j=0 and 2U_(j+1)=3U_j, so U_j is even and
U_(j+1)=3U_j/2. If e_j>1 then t_j is odd and d is odd; the row forces
3U_j+d*t_j to be even, so U_j is odd. Along the a_j ones beginning at j
each step removes exactly one factor two, and the next letter needs an
odd input; hence v2(U_j)=a_j. Each of the b_j ones ending at j
multiplies by three, so 3^(b_j) divides U_j. Thus
w_j=U_j/(2^(a_j)*3^(b_j)) is a positive integer and

    Y_j=2M*U_j/(d*2^(a_j+1)*3^(b_j))=(M/d)*w_j.

Since w_j>=1, G/(2q)=M/d<=Y_j for every j, with equality at j exactly
when w_j=1.

For every alphabet, gcd_j(w_j)=1: a common divisor of all w_j divides
all U_j, whose gcd is one by L2731. Thus the additive group generated
by the Y_j is (M/d)Z. The exact-gcd definition of H in L2731 is retained;
no binary-alphabet restriction is needed here. Along a letter one, x+1 is multiplied by
3/2, a drops by one and b rises by one, so Y is constant along each
coast 1^(g-1),(H+1).

## Coverage criterion

A failure of L2730 forces H>=2. It means d<M, and d is odd, so d<=M-2 and
min_j Y_j=(M/d)*min_j w_j>=M/(M-2). A word with min_j Y_j<M/(M-2) is
therefore not a failure. For H>=2 call the remaining words high. The
case H=1 has M=1 and cannot be a failure.

In the alphabet {1,H+1}, write coast i as 1^(g_i-1),(H+1),
X_i=x_i+1 at its start and rho_g=3^g/2^(H+g). The literal rows give

    X_(i+1)=rho_(g_i)*X_i+M/2^H,
    X_i=(M/2^H)*Sigma_i,   Sigma_i=sum_(n>=0) prod_(l=1..n) rho_(g_(i-l)),

the sum over the periodic past, convergent because the product of all
rho is 3^m/2^E<1. At a coast start Y_i=X_i/2^(g_i), so the word is
covered exactly when some coast has Sigma_i<2^(H+g_i)/(M-2).

## Real rows and the stated lower bounds admit every high word

Let a word be high, c=min_j Y_j and d' an odd integer with
M/c<=d'<=M-2. Put U'_j=d'*(x_j+1)/(2M). The literal row
2^(e_j)*(x_(j+1)+1)=3*(x_j+1)+2^(e_j)-2 multiplied by d'/(2M) gives
2^(e_j)*U'_(j+1)=3*U'_j+d'*t_j. Each U'_j is positive and
U'_j/(2^(a_j)*3^(b_j))=d'*Y_j/M>=1. So every adjacent row, every
positivity condition and every exact phase floor holds with an
intercept d'<M. Excluding a high word therefore requires integrality of
the cofactors, that is gcd(D,N)<=D/M. The choice d'=M-2 is always
available, so this is a nonempty relaxation for every high word. This
only limits arguments using the displayed lower bounds and real rows.
It does not rule out stronger residue-dependent floors, adaptive
precisions, or other uses of ordinary integrality. In particular it is
not a prohibition on every valuation argument.

## Near-critical inequality

In the alphabet {1,H+1}, Sigma_(i+1)-1=rho_(g_i)*Sigma_i. Taking the
product around the cycle,

    prod_i (1-1/Sigma_i)=prod_i rho_(g_i)=3^m/2^E,
    E*ln2-m*ln3=sum_i -ln(1-1/Sigma_i).

At a failure, 1/Sigma_i=(M/2^H)/X_i<=(M-2)/2^(H+g_i)<1/2. This gives
the stated inequality and, since -ln(1-y)<=2*ln2*y on [0,1/2],
E*ln2-m*ln3<2*ln2*((M-2)/2^H)*sum_i 2^(-g_i). It is a necessary
condition only.

## Controls

The bound is an inequality between intrinsic data of an existing cycle;
it excludes no cycle. The q5, q13 and q47 cycles attain equality. The
nonclosed (3,5) segment 32,48,72,108,162,243 has cofactor one at each
phase, so a cycle through it would attain equality with G/(2q)=7/5, and
the result does not exclude it. Under x->-x the ordinary values change
sign and the floors w_j>=1 are lost, so no 3x-1 statement follows;
replacing three by five changes both the valuation pattern and the
normalization.
