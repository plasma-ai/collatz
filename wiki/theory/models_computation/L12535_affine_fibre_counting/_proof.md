---
name: theory/models_computation/L12535_affine_fibre_counting/_proof
desc: "A rank-two source-affine lattice admits exact strict-band and zero-fibre counts with finite canonical literal costs."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/models_computation/L12535_affine_fibre_counting/_proof

***

## Retained source module and congruence classes

Use rational pairs (a_i,b_i) for the actual affine paths, retaining
integer coefficient lifts and original numerators N_i. Clear a common
denominator Q and take a row Hermite basis of the resulting integer
matrix. A unimodular transformation gives two nonzero rows, their
integer lifts, and a basis of the exact affine kernel from the zero
rows. Dividing the nonzero rows by Q gives a basis B_1,B_2 of the
original affine module. Integer kernel reduction may shorten a lift;
it cannot change either endpoint. No optimal lift is claimed.

Let n_j=D B_j(m), which is an integer. For the numerator-zero
congruence modulo M put

    g=gcd(n_1,M), h_0=gcd(n_2,g),
    p=M/g, q=g/h_0,
    r=-(n_2/h_0)(n_1/g)^(-1) mod p.

Use r=0 if p=1. In basis coordinates, (p,0),(r,q) are a basis
of all solutions to n_1 z_1+n_2 z_2=0 mod M. Indeed the
congruence first forces q|z_2, and after that it determines z_1
modulo p. This proves both inclusion and exhaustion.

The odd coset n_1 z_1+n_2 z_2=M mod 2M is soluble exactly when
gcd(n_1,n_2,2M) divides M. Extended Euclid supplies a particular
solution; add the homogeneous basis at 2M to obtain every solution.
Its numerator divided by M is odd, hence nonzero. Since D is odd,
any literal representative of F also has odd coefficient sum.
For smooth divisions, [[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 supplies the actual recurrence-row compiler and its finite costs]].
Its exponent-one hypothesis supplies the unit price five. For a word
without such an edge, the same construction uses
U_v=2^{e_v}E_{v+1}-3E_v and replaces each 5|C| constant cost by
(3+2^{e_v})|C|. The integrality proof for C uses only gcd(D,M)=1,
so this substitution supplies the stated finite-cost extension.
Compilation represents the affine function's value at the source;
its literal coordinate expression need not agree away from that point.

## Exact endpoint counting and extraction

The endpoint map (a,b) -> (al+b,au+b), divided by M, is invertible
because l<u. Therefore the open square (-1,1)^2 meets a translated
rank-two endpoint lattice in finitely many points. Invert its two by
two basis at the four square corners to get strict rational bounds
on both integer basis coefficients. For a fixed outer coefficient z,
the other coefficient lies in an open interval (L(z),U(z)), where
L is the maximum of two affine lines and U the minimum of two.
Each pair of lines switches at most once. Split the outer integer
range at these crossings. Each slice then contains exactly

    ceil U(z)-floor L(z)-1

integers. A row outside the projection of the open square is excluded;
inside the projection L<U, so this expression is nonnegative.
Summing on each segment uses only signed rational floor sums.

For completeness, let S(n,m,a,b)=sum_{i=0}^{n-1} floor((ai+b)/m),
with n>=0, m>0 and signed integers a,b. Remove the integer quotients
of a and b by m, adding their arithmetic-series contributions. Now
0<=a,b<m. If an+b<m, the remaining sum is zero. Otherwise put
n'=floor((an+b)/m), b'=(an+b) mod m. Counting the pairs
mj<=ai+b first by j gives

    S(n,m,a,b)
      =sum_{j=1}^{n'} [n-ceil((mj-b)/a)]
      =S(n',a,m,b').

Here a>0, and after quotient removal the denominator decreases.
This proves termination and exactness, including signed initial
arguments. Clearing rational denominators reduces every slice sum to
this formula. Binary search using positive segment counts produces
an outer coefficient with a nonempty slice, hence an explicit affine
function and its retained integer lift. No scan proportional to the
possibly enormous projected range is required.

## Exact zero subtraction and the misleading area heuristic

Apply the homogeneous construction at modulus M, with endpoint basis
V_1,V_2. Let nu_j be their original, undivided numerators. Their
gcd g_0 is positive: a nonzero evaluation map on a rank-two affine
module cannot vanish identically. Its primitive point-zero direction
in basis coordinates is (nu_2/g_0,-nu_1/g_0). Let h>0 be the
maximum absolute endpoint of the resulting divided affine function.
Exactly the integer multiples |k|h<1 are in the square. Thus

    Z=2 ceil(1/h)-1.

These include every point-zero function in C. Identically zero
coefficient lifts have already been quotiented out equally in C and Z.
The odd coset is a subset of C minus these Z functions; it need not
have half that cardinality.

More geometrically, let evaluation at m have image eta Z, eta>0,
and let the primitive affine point-zero vector be lambda(1,-m).
Choosing a second vector with value eta gives

    |det(module)|=lambda eta,
    endpoint covolume=(u-l)lambda eta,
    zero endpoint norm=lambda max(m-l,u-m).

Small area can therefore be caused entirely by a short zero direction.
For the complete native 3x-1 cycle through 17 and
J=[17-1/3,17+2/5], the actual row-charge difference module has
eta=2, lambda=1/32 and endpoint covolume 11/240<1. Its zero
norm is 1/80. Every endpoint-small image is still zero, because
source values are even integers. This refutes generic small-area
forcing without ruling out a positive-3x+1-specific estimate.

## Canonical costs on actual mismatch charges

For H_i=(2^{e_i}-2^{e_{i+1}})x_{i+2}, choose an actual index h
with H_h=0. Such an anchor is an explicit hypothesis here. Without
one, use charge differences H_i-H_h and adjust the costs accordingly.
The literal zero rows are those of
[[theory/models_computation/L12533_source_row_mismatch_transport/_index|L12533, which gives the mismatch transport and original row prices]].
For a particular coset lift c^(0), two basis lifts c^(1),c^(2), and
integer coordinate bounds |z_j|<=B_j from the inverse-square bounds,
put

    C_i=|c_i^(0)|+B_1|c_i^(1)|+B_2|c_i^(2)|.

Balancing at h yields original zero mass at most

    sum_i C_i(3+2^{e_i})+(sum_i C_i)(3+2^{e_h}).

For M=2, let U be an actual rotation unit of price
Ucost=3+2^{e_v}. The identity

    x_j/2=2^{e_j-1}x_{j+1}-x_j-U/2

compiles every charge: the factor 2^{e_i}-2^{e_{i+1}} is even,
so the total unit coefficient is integral. Subtracting the odd result
from U gives even coefficient sum and mass at most

    Ucost + sum_i C_i |2^{e_i}-2^{e_{i+1}}|
                   (2^{e_{i+2}-1}+1+Ucost/2).

Its support is at most 2n+2 for n selected charges; its height is at
most this mass. The exact implementation uses Ucost=5 only where
an exponent-one edge is present. A reduced lift can be much cheaper
than this bound on the whole canonical family.

On an ordinary source D divides every N_i and gcd(D,2M)=1. Any
homogeneous-band value is an integer and hence, inside (-1,1), zero.
An odd-coset value would be an odd integer and is impossible there.
Thus C=Z and the odd coset is empty on that branch. Proving an
appropriate strict excess from positive 3x+1 closure is precisely
the missing forcing input, not a consequence of this counting theorem.

The proof is author-recorded. Exact replay cross-checks 16929 signed
floor sums and 213 small rank-two counts against direct sums, and
checks the complete finite subjects of L12537. These are not an
independent review or a formal proof of the universal target.
