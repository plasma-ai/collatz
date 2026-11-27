---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics
desc: |
  Exact finite tests of irregular source annihilation, projected value
  classes, boundary conditions and a proposed content divisor.
tags: []
sources: []
created: 2026-10-26T22:12:49Z
updated: 2026-10-26T22:12:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/evidence/_index|evidence/]]: Rebuild finite adaptive filters, projected source lattices, translated
boundary controls and the common-content counterexample exactly.

***

These finite calculations test the ordinary-size step in extending the
calibrated mixed-grid supplier to irregular reset data. They prove neither
a cofinal supplier nor a barrier to every such supplier. The finite-window
theorem [[theory/g1_tower/L3290_finite_ramp_window_transfer/_index]] does not depend
on these calculations. Its one-defect test shows why simply copying the
periodic content divisor is insufficient; the constructions here test
different ways of combining the actual irregular forms.

All reported calculations are author-recorded. The [evidence entry point](evidence/main.py)
rebuilds the rational pencils, full coefficient contents, integer lattices
and value-class witnesses. There are no cached witness files or external
mathematical premises. The standing of L527 is unchanged.

## One bank and its complete source

Let t_j be the parity of the binary digit sum of j. Use either the regular
depths d_j=1+ceil(j/3), the perturbed depths d_j=1+ceil(j/3)+t_j, or the
cyclic control d_j=1, always with unit gaps. For q=a/2 and sign eta, put

    w_0(X)=-aX-eta,
    w_j(X)=q^d_j w_(j-1)(X)-eta 2^j,
    y_j(X)=2^(-j)w_j(X).

The compatible bank is the convergent 2-adic sum

    rho=-eta sum_(j>=0) 2^(j+p_j)/a^(1+p_j),
    p_0=0,  p_j=sum_(k=1..j)d_k.

Thus y_j=(q^d_j/2)y_(j-1)-eta. Its complete three-step source at
j=3i+c is

    b_(i,c)=eta(1+q^d_j/2+q^(d_j+d_(j-1))/4).

Every pencil uses the same X and rho. Exact congruences at finite precision
do not assert that rho is a positive integer.

## Adaptive common source filter

For n columns c=0,...,n-1, fix i=2n+3 and seek the least order R for which
a rational vector f with f_0 nonzero satisfies

    sum_(r=0..R) f_r 2^(3(i-r)+c) b_(i-r,c)=0

for every c. Exact reduced row echelon form supplies the first such basis
vector, then complete content division gives the primitive integral f.
Both smaller-order nonexistence and the returned source identities are
checked. At a=3 the regular source has order three at all four tested n.

| n | Perturbed order | Primitive norm bit length | Difference of norm and leading-coefficient bit lengths |
| --- | --- | --- | --- |
| 3 | 3 | 72 | 18 |
| 6 | 6 | 169 | 20 |
| 9 | 9 | 337 | 37 |
| 12 | 12 | 551 | 52 |

The last column measures the monic rational cost to within one bit.
Dividing by f_0 is permissible in a triangular row operation with unit
diagonal. Consequently the primitive integral heights alone are not an
unavoidable determinant cost. Neither order growth nor an all-order
height obstruction follows from these four values.

## Full-source projection and a nonzero value class

Put h=ceil(n/3). Form the source matrix on rows i=1,...,n+h and columns
c=0,...,n-1. Take the last h vectors of its rational left-kernel basis
in reduced row echelon order, as the rows of U. Project the actual affine
matrix (y_(3i+c)(X)) by U. From this h-by-n pencil, retain the minor on
columns 0,...,h-1 and every minor obtained by replacing one of those
columns by a later column. Clear each complete denominator and divide
each complete coefficient gcd. No root or repeated factor is removed.

Let Gamma be the integral coefficient lattice of these polynomials,
sigma=v2([Z^(h+1):Gamma]), and

    Gamma_sat=Gamma+2^sigma Z^(h+1).

In the tested full-rank cases this has index 2^sigma; every added vector
is an odd-denominator combination of the original coefficient vectors.
Let E be the least exact value exponent among the generating polynomials.
Evaluation modulo 2^(E+1), divided by 2^E, is a nonzero character of
Gamma_sat. Its kernel has index two. Reducing a fixed nonzero coset
representative by a verified unimodular LLL basis of that kernel gives
an exact witness. Nearest-plane rounding and content division are both
checked for membership, valuation and coefficient norm.

Here H is the bit length of the primitive coefficient 1-norm. The joint
column is a certified witness lower bound, not a shortest-vector optimum.
The jet exponents are the minimum Hasse valuations across the generators.

| n | E | sigma | Jet exponents | Best individual V-H | Joint V-H at least |
| --- | --- | --- | --- | --- | --- |
| 3 | 62 | 62 | 62,0 | -30 | 31 |
| 6 | 303 | 435 | 303,132,0 | -152 | 157 |
| 9 | 847 | 1574 | 847,499,221,0 | -444 | 453 |
| 12 | 1829 | 4204 | 1829,1260,768,347,0 | -970 | 986 |

At n=9, sigma minus the sum of jet exponents is seven. Equality with
the diagonal Taylor box is therefore false for this exact module.
Projecting only the constant one-term source gives joint margins at least
174,492,1057 at n=6,9,12. The two-term source gives 166,464 at n=6,9.
Extra source cancellation has not produced a better finite height saving
in these comparisons. There is no cofinal original-bank norm bound here.

At multiplier five, n=6 retains E=303, sigma=435 and jets (303,132,0),
although its individual margin is -359. Reversing eta also preserves
these local data. For the plus-map cyclic bank rho=1, the n=3 projected
linear polynomials all vanish at one, and the n=6 minors are identically
zero. Their signed transports retain the signed root. Positive cyclic
controls and the seed-seven root are additionally checked in L3290; no
general control exclusion follows from a positive finite joint margin.

## Boundary data cannot be discarded

Take c=(rho mod 2^(E+1))-1 and translate every polynomial by X -> X+c.
The new bank rho-c is congruent to one modulo 2^(E+1). Integer translation
is unimodular on coefficient space, so it preserves the index, exact
value class and all Hasse jet exponents. It also preserves the affine
carry recurrence. However, its initial constant is now -eta-ac rather
than -eta.

Every translated polynomial in the exact value-E class has nonzero value
at one, divisible by 2^E. Its coefficient norm is therefore at least
2^E. In the n=6 full-source test, E=303, sigma=435 and jets (303,132,0)
remain, while the returned primitive margin is -1. This is a finite
boundary diagnostic, not a counterexample to the correctly normalized
original-bank supplier. A usable source argument must retain both the
carry recurrence and its initial condition, and pay for transport from
any later reset to the one original integer.

## A separate content-divisor first test

A common-denominator phase approximant gives an exact, small counterexample
to a proposed upper divisor for the common content. For h phases, put
K=hN, L=K-1+m, J=L+N+1 and

    Pi(Y)=product_(e=h(L+1)..h(L+N+1)-1)(Y-q^e),
    b_d=[Y^d]Pi(Y) q^(h(d(d-1)-K(K-1))/2),
    B(w)=sum_(d=0..K)b_d w^d,
    g_r(w)=sum_(j>=0)q^(-rj-hj(j+1)/2)w^j.

Let A_r be the degree-L truncation of B g_r. Its next N coefficients
vanish. At z=4/a, w=z^h form the one-bank linear polynomial

    Q(X)=sum_(r=0..h-1)(z/q)^r A_r(w)+eta a B(w)X.

At (h,N,m,a,eta)=(2,9,9,3,1), clearing the least common denominator
and taking the full coefficient gcd gives H=1491, V=1305 and a 24-bit
odd common content g. The proposed assertion

    g divides product_(j=1..K)(3^j-2^j)

is false: g/gcd(g,product)=37 at K=18, and still 37 through j=27;
extending the product through j=36 covers g. The source cancellation,
actual 2-adic evaluation, denominator and complete content are rebuilt
exactly. This counterexample refutes that divisor, not every possible
content estimate or the cofinal mixed-shift route.

## Remaining link

The finite-window theorem handles sufficiently long regular cylinders
with full prefix cost. A genuinely irregular supplier still needs an
ordinary-size bound for a certified nonzero value class at the original
bank. Full rank, source cancellation, odd saturation and the jet profile
do not supply such a bound by themselves. These tests leave adaptive
combinations live, with the boundary condition and controls explicit.
