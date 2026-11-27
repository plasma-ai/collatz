---
name: theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction/_proof
desc: "Unit-offset averaging bounds the ternary phase rate, and ternary superharmonicity forces exact observable semantics."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction/_proof

Use L5368's nonnegative comparison system and positive-state
assumptions. Let I denote the phase coordinates and O the remainder.
Put

    F=((P,p0),(0,U0)), T=((Q,p1),(0,U1)),
    R=P+Q, U=U0+U1, p=p0+p1,
    S=F+T, V=A+B+C, Delta=VS-SV>=0.

The matrices P,Q are row-stochastic and R is irreducible. Let pi be
the positive stationary probability row of R/2. The row

    eta=(pi, pi*p*(2I-U)^(-1))

satisfies eta S=2eta. Its support K consists of all phase coordinates
and the remainder coordinates binary-reachable from them.

The even dynamic row restricted to I is r_I P-r_I>=0. Its entry
sum is zero, so r_I P=r_I. If r_I=0, the clock part and rho(U0)<1
would force r_O=0, a contradiction. Also

    r_O <= r_I p0 (I-U0)^(-1),                        (1)

so r is supported in K.

## 1. Exact phase carries and a ternary growth rate

For every k>=1, VS^k-S^kV is nonnegative. Its II block is

    V_II R^k-R^k V_II-(S^k)_IO V_OI.

Pair with pi and the all-ones column. The commutator has zero
pairing, so the nonnegative remaining product has zero pairing.
Reachability and positivity of pi imply V_jI=0 for every j in K\I.
Taking k=1 also shows that each of the six phase carry comparisons
is exact. Indeed its nonnegative II block is its internal phase
comparison minus a nonnegative return product; summing and pairing
annihilates all these terms separately. Thus V_II commutes with R.

Simplicity of the Perron eigenvalue of R gives a scalar nu>=0 with

    V_II*1=nu*1, pi V_II=nu*pi.                       (2)

Every phase row of each ternary matrix has positive row sum. To
prove this, note that all canonical phase coordinates are at least
m0=min_i(a_I)_i>0: stochastic phase letters and nonnegative
couplings preserve that lower bound. Normalization gives

    X_I(3n+d) <= (N_d)_II X_I(n)+(N_d)_IO Z(n),

where N_0=A,N_1=B,N_2=C. If one phase row of (N_d)_II were zero,
averaging this inequality over all n in [2^j,2^(j+1)) would compare
m0 with a quantity tending to zero, since E Z(n)=(U/2)^j a_O.
That is impossible. In particular nu>0 and r_I C_II*1>0.

The odd row restricted to the phase gives

    r_I Q >= r_I C_II.                               (3)

Any return contribution from r_O C_OI is nonnegative and can be
discarded in obtaining (3).

## 2. The unit-offset identity bounds nu

Work temporarily with only the exact phase matrices and suppress
their II subscripts. Let s=r_I, so sP=s, sQ>=sC, and sC*1>0.
For ternary length k and offset 0<=j<3^k, let N_(k,j) be the
product for the affine map n -> 3^k*n+j. The least significant
digit acts on the left. Similarly M_(L,B) is the binary product
with length L and offset B. Both binary letters are stochastic,
so M_(L,B)*1=1.

Choose B in [0,2^L) such that j+3^k B is divisible by 2^L, and put
j'=(j+3^k B)/2^L. The six exact carries, applied repeatedly, give

    N_(k,j) M_(L,B) = P^L N_(k,j').                   (4)

This is the usual mixed-base shuffle: both sides have slope 2^L*3^k
and offset j+3^k B, and the output binary offset is zero. Existence
and uniqueness of the mixed-radix digit expansion also prove (4)
by induction on the number of adjacent radix exchanges.
Here 0<=j'<3^k and j'=2^(-L)j modulo 3^k.

Multiplying (4) by s and 1 therefore shows

    s N_(k,j)*1 = s N_(k,j')*1.

The element 2 generates all units modulo 3^k. For example this
follows from v_3(4^(3^l)-1)=l+1. Consequently all unit offsets have
the same weight, namely s C^k*1, since j=3^k-1 is a unit.
There are 2*3^(k-1) such offsets. Summing them gives, by (2),

    2*3^(k-1) s C^k*1
      = s(B+C) V^(k-1)*1
      = nu^(k-1) s(B+C)*1.

The carry CP=PB and sP=s imply sC*1=sB*1. Hence

    s C^k*1 = (nu/3)^(k-1) sC*1.                    (5)

On the other hand C commutes with Q. From sC<=sQ and
nonnegativity, induction gives sC^k<=sQ^k. Since Q is stochastic,
the left side of (5) is at most s*1 for every k. Its initial
coefficient sC*1 is positive, so

    nu<=3.                                          (6)

The positivity condition in this step is essential. For example let
P exchange the first two coordinates, Q exchange the last two,
pi=(1,1,1)/3, a'=(0,0,4)^T, and
A=a'pi, B=Qa'pi, C=PQa'pi. These have all six exact carries and
nu=4. The row s=(0,0,1) satisfies sP=s and sQ>=sC, but sC=0.
This does not contradict the present theorem: Section 1 excludes
the zero ternary phase rows in a full positive-state certificate.

## 3. A ternary inequality for a binary martingale

Put w=eta V. The return-edge result and (2) give w_I=nu*pi.
The O coordinates of eta Delta=wS-2w>=0 yield

    w_O(2I-U)<=nu*pi*p,
    eta V<=nu*eta<=3eta.                             (7)

The inverse of 2I-U is nonnegative. This is a componentwise row
inequality, and in particular K is closed under every ternary letter.

Read independent fair binary digits after the leading unit. Write
the phase and remainder states as x_j,z_j. The expected sum of
norm_1(z_j) is finite. Stochasticity therefore bounds every phase
coordinate by a fixed integrable random variable, namely
norm_infinity(a_I) plus a constant times that sum. The nonnegative
martingale M_j=eta X(n_j) is bounded by an integrable random variable.
It converges almost surely and in L1 to phi, with phi>=m0>0.

Define M(n)=eta X(n). Its exact binary mean identity is
M(2n)+M(2n+1)=2M(n). The three normalization inequalities and (7)
also give

    sum_(d=0,1,2) M(3n+d) <= 3M(n), n>=1.             (8)

This inequality identifies the martingale boundary directly, without
requiring convergence of the observed row rX.

Here are the limiting details. On the dyadic cell corresponding to
n=2^j+l, the three images 3n+d have binary levels j+1 or j+2.
For each fixed d, map the input cell linearly onto the normalized
mantissa cell of 3n+d. The image cells are disjoint; the map has
slope 1/2 or 1/4, so its pushforward density is at most four.
Outside a single cell at the normalization cut it approaches
uniformly the mantissa map R given by multiplication by three
followed by a power-of-two normalization. In coordinates x in [0,1),

    R(x)=(1+3x)/2 if x<1/3, and R(x)=(3x-1)/4 otherwise.

Approximate phi in L1 by continuous functions, use the density
bound to control the approximation errors, and use uniform
continuity away from the shrinking cut cell. Pulling back the
level-(j+1) and level-(j+2) L1 errors in this way shows that each
image term in (8) converges in L1 to phi composed with R.
Thus (8) implies phi>=phi composed with R almost everywhere.

The measure dx/((1+x) log 2) is invariant under R and has a bounded
positive density. In the coordinate log2(1+x), R is rotation by
the irrational number log2(3/2). Integrating the inequality makes
it an equality, and ergodicity gives phi=c almost everywhere.
Uniform integrability of the martingale now implies, on every
finite prefix cylinder,

    eta X(n)=c for all n>=1, eta a=c.                 (9)

## 4. Exactness and removal of the remainder

The summed boundary comparisons and (9) give

    eta Va >= eta(T+F^2+TF)a=3c.

Equations (7) and (9) give the reverse inequality. Since a>0,
this forces eta V=3eta componentwise, and also nu=3. Therefore
eta Delta=0. Nonnegativity makes all six carry rows in K exact.
The summed boundary residual has zero eta-weight, so all three
boundaries are exact on K as well.

L5368, proof Sections 4 and 5, now applies to every coordinate in K.
The exact binary and ternary semantics imply simultaneous regularity,
and the published Mahler-function theorem makes the generating
series rational. A clock coordinate in K is positive, bounded by
(9), and has dyadic mean tending to zero. The rational-sequence
argument there makes it eventually zero, a contradiction.
Thus K=I and

    p0=p1=0.

Equation (1) gives r_O=0, so the even comparison row vanishes.
The odd row is supported in I because K is ternary-closed.
If this nonnegative row were nonzero, every odd step would drop
the output by at least its entry sum times min_i(a_I)_i>0.
However stochasticity bounds every canonical phase coordinate
between min_i(a_I)_i and max_i(a_I)_i. There are arbitrarily long
native all-odd segments: starting at 2^(k+1)-1 gives the values
3^j*2^(k+1-j)-1 for 0<=j<=k. A bounded output cannot sustain
that many uniform positive drops. The odd row also vanishes.
This proves the claim.

## Scope of the mechanism

The modular identity (5) concerns finite mixed-base words. The
martingale averages actual finite canonical integer numerals.
Strictness is finally tested on explicit finite integer orbit
segments. Neither a rational fixed word nor a 2-adic itinerary
is substituted for one positive integer orbit. The conclusion
is a certificate-class obstruction, not a Collatz cycle theorem.
