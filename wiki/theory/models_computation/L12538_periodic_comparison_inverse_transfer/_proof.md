---
name: theory/models_computation/L12538_periodic_comparison_inverse_transfer/_proof
desc: "Exact inverse comparison transfer decides reduced words and compiles every hit with finite literal costs."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/models_computation/L12538_periodic_comparison_inverse_transfer/_proof

***

## Original source and comparison convention

Let w=(e_i) be a complete positive-conductor 3x+1 word, K its length,
A its total exponent and D=2^A-3^K. Retain all its odd coordinates
x_i=rho_i/D with 2^e_i rho_(i+1)=3rho_i+D. Both D and every rho_i
are odd and D is coprime to six. Every prescribed parity step is exact.
The complete binary word is W=10^(e_0-1)...10^(e_(K-1)-1).

For a binary Terras word u of length n and k>=0 ones, define

    D_u=2^n-3^k,
    r_u=sum_(j=0..k-1) 3^(k-1-j) 2^t_j,
    p_u=r_u/D_u,

where t_j are the positions of the ones. Its affine branch is
f_u(x)=(3^k x+r_u)/2^n. Fix one actual source coordinate x=rho/D and put

    N=D_u rho-D r_u, c=v2(N), R=N/(D 2^c),       (P1)

when N is nonzero. Rational denominators here are odd. Two inputs agreeing
modulo 2^c follow the same parity branch for c steps: on a common branch
their difference is divided by two and multiplied by an odd number. They
first disagree at step c. Thus c is exactly the agreement of the source's
periodic parity stream with u repeated. R has odd numerator over the original
D. It fires exactly when 0<|N|<D 2^c.

For k=0 the sum is empty, r_u=0, D_u=2^n-1 and the comparison point
is zero. Such a comparison is an auxiliary coefficient generator, not a
positive source. Include it so source-prefix removal retains all tails.

## Exact reduced catalogue

Let W be the complete source parity word at the chosen rotation, of length
A and K ones. If u=Wv, actual closure f_W(x)=x gives

    N_(Wv)=2^A N_v.                              (I1)

Therefore c and n both decrease by A when a complete matching source prefix
is deleted, while the normalized residual R is unchanged. Every certificate
can be reduced until either c<A or n<A. In the second case, if c>=A then
u must be the actual first n bits of W, so there is at most one such candidate
for each n and each source rotation. No infinite-agreement estimate is needed.

For the main case fix n>=1, 0<=k<=n and 0<=c<A. Let

    a=(2^n-3^k)rho * 2^(-c) mod D, 0<=a<D.

There is at most one odd q with -D<q<D and q=a modulo D. If a=0 there is
none. Otherwise it is explicitly

    q=a if a is odd; q=a-D if a is even.

Thus the strict nonzero band fixes the candidate path constant uniquely:

    r=((2^n-3^k)rho-2^c q)/D.                    (I2)

This keeps the original D. It does not assume q exists: on an ordinary source
every a is zero, so the entire candidate table is empty. Ignoring that case
would simply assume the missing result.

The existence of a length-n, weight-k word with constant r is decidable by a
unique low-bit recursion. Start (n_0,k_0,r_0)=(n,k,r). At each step set
b=r_t modulo 2 and use

    b=0: (n,k,r) -> (n-1,k,r/2),
    b=1: (n,k,r) -> (n-1,k-1,(r-3^(k-1))/2).     (I3)

Reject a negative r or k, an odd step with k=0, or k>n. Accept precisely at
(0,0,0). The output bits form u.

Proof: if the first bit is zero, every one position is shifted by one, so
r=2 r_tail. If the first bit is one, its contribution is 3^(k-1), and all
other positions shift by one, so r=3^(k-1)+2 r_tail. Since this contribution
is odd, the parity of r uniquely determines which case applies. Induction
proves both necessity and sufficiency. This also proves uniqueness and
provides the actual comparison word, not just its congruence class.

For a cap B, there are O(K A B^2) main candidates across all actual odd
rotations, each requiring at most B recursion steps. The arithmetic-operation
bound is O(K A B^3), plus the short-prefix checks. Integer bit complexity
depends on B and the source numerators. This is polynomial in the length cap
and the explicit source size; it is not a universal cap for finding a witness.
The original exponential binary-word enumeration is unnecessary for this
specific strict band.

The exact extreme path constants are

    3^k-2^k <= r <= 2^(n-k)(3^k-2^k).           (P2)

For k=0 both extremes are zero. For k>0, move each one position as
early or as late as possible in the defining positive sum to obtain
the two extrema.

**The global-range forcing attempt fails.** On w=(1,1,1,2,3), D=13,
choose x=227/13 and (n,k,c)=(10,6,0). Then q=-11 and r=5152.
It passes (P2): 665<=5152<=10640, and

    (2^10-3^6)*227-13*5152=-11.

But (I3) begins

    (10,6,5152) -> (9,6,2576) -> (8,6,1288)
      -> (7,6,644) -> (6,6,322) -> (5,6,161).

Five initial zero bits leave only five positions for six ones. Thus real
range and correct residue do not imply a valid comparison. The repair is the
full coupled decoder. The separate finite examples in L12539 show successful
comparisons. No estimate
forcing one of its paths to finish on every positive source is proved.

**A longer matching prefix does not repair this by itself.** Equation (I1)
preserves R exactly. Appending a complete source word instead gives
N_(uW)=3^K N_u, hence multiplies |R| by 3^K. Both identities follow from
f_W(y)=x+(3^K/2^A)(y-x). These operations do not improve a failing strict
bound. Different length and weight classes remain outside this obstruction.

A reduced all-zero word has residual (2^n-1)x. It cannot be small
when x>=1; below one it must be kept. Prefix extension of reduced
comparisons reconstructs the full family, with these tails included.

## Last-one decoder

If the last one is at t, k-1<=t<n, then r=3r_head+2^t, where the
head has length t and weight k-1. Conversely any such admissible head
produces the desired word, with zeros after t. The k=0 case accepts
exactly r=0. This is an exact second decoder. At most one complete
branch succeeds by the first-bit uniqueness. In particular r is never
zero modulo three when k>0.

## Literal compiler

For completeness, the general binary literal compiler is as follows. For
R=(a x_s+b)/2^c with a=D_u,b=-r_u, follow actual odd rows until

    2^E x_t=3^h x_s+S, E>=c.

Choose a centered integer u congruent to a*(3^h)^(-1) modulo 2^c and set

    v=(a-u3^h)/2^c, C=(b-uS)/2^c.

The first quotient is integral by construction. The actual path gives
3^h rho_s+SD=0 modulo 2^c. Subtracting u times this congruence
from a rho_s+bD=0 modulo 2^c yields (b-uS)D=0 modulo 2^c.
Since D is odd, C is an integer too. Take an actual unit row
U=2^e_j E_(j+1)-3E_j, whose image is one and whose mass is at
most 3+2^e_j. Then

    R=u2^(E-c)x_t+v x_s+C U.

Its mass is at most |u|2^(E-c)+|v|+Ucost|C|, support at most four, and
height at most mass. The even complement adds at most Ucost and its two
unit coordinates are already in this support bound. Use Ucost=5 only if an
exponent-one edge exists; otherwise use 3+2^e_j. For c=0 use u=0,v=a,C=b.

To justify the unit-price specialization, if every exponent were at least
two and every coordinate exceeded one, each step would strictly decrease:
(3x+1)/2^e <= (3x+1)/4 < x. Complete closure excludes that possibility.
Thus a nonterminal ordinary source has an exponent-one edge and price five.

Every rho_i is odd. The compiled numerator is odd after removing its exact
binary valuation, so its coefficient sum is odd. Its unit complement has
even coefficient sum and image in (0,2). This contradicts the coordinates
being ordinary odd integers; it does not contradict a rational source.
For any integer source coordinate and native odd comparison denominator,
a nonzero binary-normalized image is an odd integer. All four complete
native controls and terminal repetitions therefore have empty strict bands
at every comparison length. For a rational source D dividing D_u gives
the same obstruction, without excluding other comparison classes.

No universal successful length cap or source-dependent nonzero-fibre
estimate is proved. The literal construction is pointwise and supplies no
new full-interval endpoint estimate.
