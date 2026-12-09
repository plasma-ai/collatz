---
name: theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/_proof
desc: "Binary boundary limits, finite triangular path expansions and exact expanding integer segments."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/_proof

Write the binary matrices in block form

    M_b = [[1,u_b],[0,V_b]], b=0,1.

The matrices V_b are upper
triangular with common positive diagonal. A word is read from its most
significant digit, by multiplying the current column on the left.
All coordinates of the initial transient vector v are positive. The
initial first coordinate merely adds a constant and will be suppressed.
If there is no observable transient coordinate, both increment rows
vanish and the conclusion is immediate; all maxima below concern the
remaining nonempty case.

## 1. Exact expanding segments with any prescribed binary suffix

Fix s>=1 and a residue r modulo 2^s. Let eta be the first s shortcut
Collatz parities of r, allowing T(0)=0 for this coding calculation.
Parity coding is bijective modulo 2^j: at each step the next parity selects
one of the two lifts of a residue modulo 2^j. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Equivalently the residue of
a parity word y_0,...,y_(j-1) is

    -sum_(y_i=1) 2^i 3^(-number of ones through i) modulo 2^j.

For K>=1 choose R modulo 2^(K+2s) whose parity word is eta, K ones, eta.
Put m=K+s and n=Q*2^(m+s)+R, with a fixed integer Q>=2. Then n and
T^m(n) are both r modulo 2^s. If o is the number of odd steps among the
first m steps, o=K+O_s(1), and

    T^m(n)=3^o Q 2^s + T^m(R).

The affine formula for the iteration gives
0<=T^m(R)<3^o(2^s+1). Thus the numbers of binary digits below their
leading 1 satisfy

    ell(n)=K+O_(s,Q)(1),
    ell(T^m(n))=K log2(3)+O_(s,Q)(1).                    (1)

Every intermediate value is at least Q*2^s, from the contribution of the
high part alone. All comparisons therefore concern positive integers
above 1. The same construction applies to any fixed suffix word z by
taking s=|z| and its binary value r; an empty suffix can be lengthened.

## 2. Observable diagonals cannot exceed one

Let J be the transient coordinates from which some binary product has a
positive entry to the output. Positive diagonal entries imply that a row
support can only increase when multiplied by either binary matrix.
Consequently there is a single suffix z such that the row e_0^T M_z is
positive at every coordinate in J: concatenate finitely many words
exposing the separate coordinates, in the required multiplication order.

Put rho=max(1,max_(j in J) alpha_j). Products of length ell have at most
d-1 strict index changes in each path. All diagonal factors are at most
rho, and all off-diagonal factors lie in a fixed finite set. Hence

    g(w)<=C(ell+1)^(d-1) rho^ell.

If rho>1, a coordinate with diagonal rho, observed by z, gives the
lower bound g(wz)>=c rho^ell with c>0, by following its diagonal through
w and using the strictly positive initial coordinate. Use the same suffix
at both ends of Section 1's segment. Weak descent gives g(n)>=g(T^m(n)),
but (1) makes the latter lower bound exponentially larger than the former
upper bound. This is impossible. Unobservable coordinates may be deleted
from the binary representation: an edge feeding an observable coordinate
would itself make its source observable.

## 3. Contracting transient blocks have a constant boundary limit

Suppose all remaining alpha_j<1. With rho=max alpha_j<1, the same path
count gives ||V_w||<=C(ell+1)^(d-2)rho^ell. The first coordinate after
reading a word is a sum of nonnegative increments u_b V_prefix v.
It therefore converges uniformly on infinite binary strings to a bounded
continuous function G. Here continuity means the product topology on
binary strings, and uniform convergence follows from summability of the
displayed bound.

Identify an infinite string with the binary expansion of a mantissa
s in [1,2), disregarding the countable set of dyadic ambiguities. For
almost every s, choose odd n_k within distance 2 of s*2^k. The binary
prefixes of n_k approach those of s, and the prefixes of T(n_k) approach
those of the normalized mantissa of (3/2)s. Weak odd descent implies

    G(s)>=G(Rs) almost everywhere,

where, in theta=log2(s), R is rotation by beta=log2(3/2) modulo 1.
This irrational rotation preserves Lebesgue measure in theta, equivalently
ds/(s log 2) in s. Integration gives equality; invariance under an
irrational rotation makes G constant almost everywhere. For completeness,
each nonzero Fourier coefficient would have to equal itself times
exp(2 pi i j beta), which is different from 1. Continuity on binary strings
then makes G the same constant c on every string: every binary cylinder
has positive mantissa measure.

Continue a finite word w with infinitely many zero digits. Set

    h=u_0(I-V_0)^(-1)>=0.

The sum of this continuation is a convergent geometric series, so

    c-g(w)=h V_w v                                         (2)

for every finite word, including the empty word. If h=0, (2) already
says g is constant. Otherwise let J_h be the coordinates observable from
h by binary products and let rho_h=max_(j in J_h) alpha_j<1. As before,
there is a suffix z for which h V_z is positive on all J_h. Positivity
of v and a diagonal path give, uniformly over words w of length ell,

    c_0 rho_h^ell <= h V_z V_w v
                      <= C_0(ell+1)^(d-2)rho_h^ell.       (3)

Weak descent of g along Section 1's matched-suffix segment says that
c-g(n)<=c-g(T^m(n)). Equations (1)--(3) contradict this, since rho_h<1
and the endpoint has linearly more binary digits. Thus h cannot be
nonzero either. Finally g constant and v strictly positive imply
u_0 v=u_1 v=0, hence u_0=u_1=0.

## 4. Expanding segments normal in binary digits

The remaining argument needs the following consequence of
[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354]].
There are positive integer segments n -> T^m(n), staying above 1, such
that

    ell(n)=4m+O(1),
    ell(T^m(n))=(3+p log2(3))m+o(m),                     (4)

for any fixed p with 1/log2(3)<p<1, and both endpoint binary words have
uniform frequencies for every fixed finite binary block. The same holds
inside each cell of any fixed finite partition of either word into
intervals of equal relative length. These are existence statements along
a sequence; they assert no normality of an individual infinite orbit.

Here are the details needed from the mixing input. Take m independent
Bernoulli(p) parities and their inverse residue R modulo 2^m. Independently
take Q uniformly in [2^(3m),2^(3m+1)), and put n=Q*2^m+R. The top b bits
of R modulo 2^j become uniform for each fixed b as j grows, by L5354.
To obtain normal block frequencies, first choose a large fixed chunk
length B. A uniform B-bit word has all prescribed short-block frequencies
close to uniform with probability approaching one as B increases. Divide
R, or any macroscopic interval in it, into B-bit chunks. Apart from O(B)
low positions, their marginal distributions approach the uniform law.
Markov's inequality bounds the proportion of bad chunks; independence of
the chunks is unnecessary. Boundary-crossing short blocks contribute
O(b/B). Let B increase after the desired errors and finite block set are
fixed. This proves convergence in probability, also on a fixed finite
partition. The high part Q is uniform already.

Conditional on the parity word, let o be its number of odd steps. The
endpoint is

    T^m(n)=3^o Q+C,  0<=C<2*3^o.

Its low 3m bits form a uniform word because 3^o is odd. Put
H=floor(o log2(3))-Delta, with Delta tending to infinity and Delta=o(m).
The low H bits of floor(T^m(n)/2^(3m)) are asymptotically uniform jointly.
Indeed this high part runs, with nearly equal preimage counts, through an
interval of length 3^o+O(1). The total variation error from rounding the
preimage counts is O(3^o/2^(3m)), and reduction modulo 2^H has error
O(2^(-Delta)). At most Delta+O(1) other high bits are discarded. The two
long uniform pieces need not be independent to be simultaneously normal
with probability tending to one. Subintervals of these pieces give the
partition assertion. The binomial law gives o/m -> p and hence (4).
All intermediate values exceed 1 because their high contribution is at
least 2^(3m). A diagonal selection in the finite sets of blocks and
partitions supplies a deterministic sequence satisfying all the asserted
limits. In particular the endpoint is longer by a positive linear amount.

## 5. The finite path expansion in every dimension

Delete unobservable coordinates as in Section 2. All remaining diagonals
are at most 1. Call a vertex critical when its diagonal is 1; vertex 0
is critical. If no transient vertex is critical, Section 3 finishes the
proof. Otherwise we prove the following asymptotic statement directly
from finite paths.

Let h be the greatest number of critical vertices in a strictly
decreasing index chain ending at 0 whose intervening off-diagonal edges
are nonzero for at least one binary letter. Put q=h-1>=1. There is a
continuous function H on infinite binary strings, bounded below by a
positive constant, with this property: if finite words w_N of lengths
N tending to infinity have uniform fixed-block frequencies on every
fixed macroscopic partition and their fixed initial prefixes converge
to an infinite string omega, then

    g(w_N)/N^q -> H(omega).                              (5)

All words in this assertion are read in numerical digit order. A state
path in the matrix expansion moves from its initial column j toward
the final row 0, so its strict index changes occur in decreasing order.
Each path contains at most d-1 such changes. At all other positions it
has a diagonal loop, whose weight alpha_j is independent of the letter.

Fix the strict chain of one path. Separate its visits to critical
vertices from its visits to vertices with alpha_j<1. A noncritical
vertex occupied for l steps contributes alpha_j^l. Let rho<1 be the
largest noncritical diagonal when such vertices occur. Summing over
all its possible occupation times is a geometric series. If any such
occupation lasts more than B steps, the sum of the corresponding path
weights is bounded, uniformly in the word, by

    C rho^B (N+1)^(h_chain-1),                            (6)

where h_chain is the number of critical vertices in the chain. To see
this bound, bound the finitely many strict-edge weights by their maxima,
sum each noncritical occupation over its geometric series, and use the
union bound for an occupation exceeding B. After the noncritical times
are fixed, there are at most (N+1)^(h_chain-1) choices of critical
occupation times: their sum is fixed by the total length. Constants
depend on the matrices and finite chain, never on the word or N.

Now restrict all noncritical occupations to at most B. Before the first
critical vertex, the path reads a bounded initial block; its weight
depends on finitely many initial digits. If the path starts at a critical
vertex, this initial block is empty. Between successive critical vertices
there are h_chain-1 bridges, each of bounded length. For each prescribed
set of noncritical occupation times, a bridge weight is a bounded
nonnegative function of one finite consecutive binary block. The free
critical loops have weight 1, so the bridges can be placed in order,
separated by arbitrary gaps, subject only to nonoverlap and the bounded
initial block.

For bounded local functions f_1,...,f_q of these bridge blocks, their
sum over ordered nonoverlapping placements, divided by N^q, tends to

    (product_i average(f_i))/q!,                         (7)

on the word sequences in (5). This does not assume independence of
their positions. Partition the word into K equal cells and first require
the bridges to lie in distinct ordered cells, away from cell boundaries.
The sum then factors into the local-function sums in those cells.
Their normalized values converge to their uniform-block averages.
The number of ordered cell choices is binomial(K,q). Placements with
two starts in one cell have total weight at most C*N^q/K, and the
bounded boundary exclusions contribute O(N^(q-1)) for fixed B,K.
Let N tend to infinity and then K tend to infinity; the coefficient is
the limit binomial(K,q)/K^q=1/q!. The same argument bounds chains with
fewer critical vertices by O(N^(h_chain-1)).

There are only finitely many strict chains. For each B, (7) therefore
gives a leading coefficient H_B depending on a bounded initial prefix.
Equation (6), summed over the chains, bounds its omitted contribution
by C*rho^B uniformly in that prefix. More explicitly, the infinite sum
of initial-block weights and the products of bridge averages converges
uniformly by the same geometric bound; it defines H, and its truncations
are H_B. Thus H is continuous, and (6)--(7), first with fixed B and then
B tending to infinity, prove (5). If there are no noncritical vertices,
there is no tail and H is already a constant.

H is uniformly positive. A chain with the maximal h may be started
directly at its first critical vertex in time order, removing any earlier
noncritical vertices without changing h. That vertex has a strictly
positive initial coordinate. Choose zero occupation times for the
remaining noncritical vertices in this chain. Each strict edge is
positive on at least one letter, so the uniform average of each bridge
weight is positive: its distinct jump positions may choose their letters
separately. This one path contributes a positive constant to H, independent
of the initial string. All other contributions are nonnegative.

For almost every real mantissa, its binary prefixes and those of its
rotated mantissa have the block-frequency properties used in (5).
Indeed each finite block has its uniform frequency almost surely under
independent fair binary digits; subtracting prefix counts proves the
same assertion in every fixed macroscopic interval. The mantissa
rotation preserves an equivalent absolutely continuous measure. Bounded
integer rounding changes only o(N) final bits almost surely. Its effect
on fixed-block frequencies is negligible, and its initial-prefix limit
is unchanged. Applying weak odd descent to odd integers approaching
these mantissas, and noting that one odd step changes length by O(1),
gives

    H(s)>=H(Rs) almost everywhere.

The invariant-measure argument of Section 3 makes H constant, say
kappa>0, everywhere on binary strings. Formula (5) now implies
g(w_N)/N^q -> kappa for any sequence of partition-normal words, without
an assumed initial-prefix limit. Otherwise compactness of the binary
product space supplies a subsequence whose fixed prefixes converge,
contradicting (5). Apply this conclusion to the two endpoint words in
(4). Their lengths have a limiting ratio greater than 1, so

    g(T^m(n))/g(n) -> ((3+p log2(3))/4)^q > 1,

contrary to weak descent. This excludes the remaining critical cases in
every finite dimension and completes the theorem.

## 6. Explicit three-dimensional formulas

After Section 2 removes unobservable coordinates, it suffices to consider

    M_b = [[1,a_b,b_b],[0,x,c_b],[0,0,y]],

where 0<x,y<=1. A positive diagonal change of coordinates makes the two
initial transient coordinates 1; it preserves nonnegativity and the
diagonal. Write A,B,C for the uniform averages of a_b,b_b,c_b.
If x,y<1, Section 3 applies.

### The last diagonal is one and the middle diagonal is contracting

Suppose x<1 and y=1. For a word b_1,...,b_ell, direct multiplication gives

    g(w)=sum_i b_(b_i) + sum_i a_(b_i)x^(i-1)
          +sum_(j<i) a_(b_i)c_(b_j)x^(i-1-j).             (8)

On the normal words of Section 4, divide by ell. The middle term vanishes.
For each fixed lag the pair average in the last sum approaches A*C;
its tail is uniformly bounded by a constant times x^H after lag H.
Therefore

    g(w)/ell -> kappa=B+A*C/(1-x).

If kappa>0, applying this limit at both ends of (4) contradicts weak
descent. If kappa=0, nonnegativity gives b_0=b_1=0 and either both a_b
or both c_b vanish. The former makes g constant. In the latter case the
last coordinate is unobservable and Section 3 applies to the remaining
contracting coordinate.

### The middle diagonal is one and the last diagonal is contracting

Suppose x=1 and y<1. For an infinite string omega put

    C_infty(omega)=1+sum_(j>=1)c_(b_j)y^(j-1)>0.

It is continuous on binary strings. Uniformly over all prefixes and their
continuations,

    g(b_1...b_ell)=C_infty(omega) sum_(i<=ell)a_(b_i)+O(1). (9)

The bound follows by summing the geometric error between C_infty and
the current middle coordinate, and the bounded b_b contribution.
If A=0 the middle coordinate is unobservable and Section 3 applies.
Otherwise, for almost every real mantissa its binary digits and those of
its rotated mantissa have uniform digit frequencies. Equation (9) and
weak odd descent imply C_infty(s)>=C_infty(Rs) almost everywhere.
Choosing the nearby source integer odd changes at most its last digit.
Bounded rounding at the image changes only o(ell) terminal digits for
almost every mantissa, so it does not affect these frequency limits.
The rotation and continuity argument in Section 3 makes C_infty constant.
Its values on the all-zero and all-one strings give c_0=c_1=c_*.

Consequently (9) has constant coefficient 1+c_* /(1-y) for every word.
On the normal words of Section 4, g(w)/ell tends to the positive constant
(1+c_* /(1-y))*A. Equation (4) again contradicts weak descent.

### Both transient diagonals are one

Here direct multiplication gives

    g(w)=sum_i(a_(b_i)+b_(b_i))
          +sum_(j<i)a_(b_i)c_(b_j).                      (10)

If A*C>0, normal digit frequencies in every cell of a fixed partition
give g(w)/ell^2 -> A*C/2. To check the ordered-pair step, use K equal
cells: pairs in distinct cells contribute
(A*C/2)*(1-1/K)*ell^2+o(ell^2); pairs in one cell are bounded by
O(ell^2/K). First take the length limit and then K -> infinity.
The quadratic limit contradicts (4). If A*C=0, either all a_b or all
c_b are zero. The double sum vanishes identically, and the remaining
linear coefficient is A+B. A positive coefficient is again impossible
by (4); a zero coefficient makes both first rows trivial.

These formulas give direct instances of the finite-path argument: they
show its boundary coefficient, finite-lag averages and ordered-pair term
without requiring general path notation.

## 7. Scope and controls

The theorem uses nonnegative ordinary matrix products, a common strictly
positive binary diagonal, and positive initial transient coordinates.
It asserts no classification of singular carries that permit unequal
binary diagonals, signed matrices, nontriangular matrices or other
invariant cones. No uniform strict margin was assumed.

The even-only potential g(w)=1-rho^|w|, 0<rho<1, is an exact member of
the contracting family with strict shrinking even margins. It fails odd
descent, which is needed both for the boundary rotation and for the
expanding integer segments. Positive cycles for 3x-1 and 5x+1 still
invalidate every sound loop certificate: this is a rejection of a
certificate class, not an argument excluding their cycles. The values
used above are always those of finite canonical positive integer
numerals. Boundary limits are derived from those values and transferred
back to exact integer segments; a 2-adic itinerary alone is never used
as a cycle or as a descent witness.
