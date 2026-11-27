---
name: theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof
desc: "Sparse support rates and positive expanding matched segments forbid B/D rule removal."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof

This author-recorded argument reconstructs the relevant mechanism suggested
by [[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida r5,
Section 6 and Appendix B]]. That unrefereed source is a lead, not an
assumed theorem. The argument covers nonnegative arctic entries and the
specified prefix model, not arbitrary termination processors.

## A. Exact statement and reduction to values

Let A_N={-infinity,0,1,...}, with max and addition. Let T7 have these rules:

    A: f0->0f, f1->0t, f2->1f, t0->1t, t1->2f, t2->2t;
    B: L0->Lt, L1->Lff, L2->Lft;
    D: fR->R, fftR->0tfR, fttR->1ftR, tftR->2ffR.

The numeral value is read from L=1, f(x)=2x, t(x)=2x+1,
d(x)=3x+d, and R preserves that numeral value. Prefix labels are incoming
values modulo 16. L resets the residue to 1; in the finite semantic model
R resets it to 0, so that dynamic rewrites preserve the state seen by any
right context. There are 96 labelled A rules, three B rules, 64 D rules,
and 97 letters including L. For canonical numerals, R's incoming label
is the residue of the entire positive integer.

Consider a top-affine interpretation of dimension d on

    N x A_N^(d-1),

homogenized to (d+1)-square matrices, with last row
(-infinity,...,-infinity,0). Each letter satisfies M_00>=0 or v_0>=0.
Weak order is entrywise >= on all first d rows, including the absolute
column. Strict order compares every entry of row 0 by x>y or
x=y=-infinity, with the other rows weak. These are the precise side conditions used in this statement. Arbitrary -infinity entries are allowed; there is no
primitivity, synchronization, or all-finite hypothesis.

**A1. Value reduction.** A weak interpretation of the current rules has a
finite nonnegative scalar value V(n) on every canonical positive numeral.
It is computed by a finite max-plus weighted automaton reading the digits
below the leading 1. If all rules of a canonical step are present, then
V(Tn)<=V(n). Each strict B use lowers V by at least 1. For a reversed
interpretation, each strict reversed D use lowers its corresponding V by
at least 1.

Proof. Evaluate a string at x*=(0,-infinity,...,-infinity), with
homogeneous coordinate 0. The per-letter disjunction ensures closure of
the domain, hence finiteness of the first coordinate of every finite word.
Matrix products preserve weak order. For a strict root rule, choose a
column attaining the finite value on its right side. The same column on
the left has at least one greater integer weight, so the value drops by
at least 1. B occurs only at the outermost L in a canonical string.
Reversing strings makes D outermost instead. Strictness in arbitrary
left contexts is not assumed.

For the automaton, use states (q,i), q mod 16 and 0<=i<=d. A digit b has
the block M_(b,q) from q to 2q+b; all other blocks are -infinity. The
initial row is row 0 of M_L in residue state 1, and the final column at
state q is M_(R,q)x*. Thus the dimension is 16(d+1), not 16d. For a
reversed interpretation transpose the homogeneous products: the boundary
row and column switch roles, but the resulting matrices are still arbitrary
nonnegative max-plus matrices. Finite canonical values follow from the
original domain closure. This proves A1.

We shall prove:

**A2. Exact arctic barrier.** On the prefix-mod-16 T7 system no sequence
of stages of the above type, weak on every remaining rule and removing
only B rules or D rules (using the reversed top form for D), removes all B
or all D. Dimensions and nonnegative integer coefficients may vary without
bound between stages. In particular a dimension-2 interpretation making all B rules strict has no mathematical interpretation of this form.

The argument below proves that no such stage can strictly remove a B rule
or any of the seven D copies in Section B, as long as those copies, all B,
and all A are still present. This is the invariant needed for induction.
It does not assert that no D copy is removable: the two exit copies with
f-label 7 and 15 have an explicit scalar removal interpretation.

## B. A positive-integer family and exact use counts

For a parity word sigma of length m with a ones, let gamma(empty)=0 and

    gamma(sigma 0)=gamma(sigma),
    gamma(sigma 1)=3 gamma(sigma)+2^m.

Induction gives a unique r in [0,2^m) with

    r=-gamma*3^(-a) mod 2^m,
    c=(3^a r+gamma)/2^m in [0,3^a),
    T^m(r+2^m t)=c+3^a t.

For each prefix of length i, the current value is at least 2^(m-i)t.
All these are assertions about positive integers when t>=1.

Use the blocks

    U=10110110,       (m,a,gamma,r,c)=(8,5,421,249,238),
    W=10110110110,    (m,a,gamma,r,c)=(11,7,5069,2041,2182).

Fix a block prefix beta0 and append k independent blocks, with probabilities
3/10 and 7/10. Put s=|sigma(beta0)|. Choose a top window tau of K bits,
a number n'>=K+s, and free bits v in [0,2^(n'-K-s)). Set

    t=tau*2^(n'-K)+2^s v+rho,
    rho=(r_beta0-c)*3^(-a) mod 2^s,
    x0=r+2^m t,       x1=c+3^a t.

Both endpoints have the same lowest s bits, r_beta0. No concatenation of
U and W contains 111, including joins. If s>=7, the parity windows that
straddle the endpoint are fixed by these common low bits, so every source
on the finite segment is guarded and its length-7 parity window lies in a
U/W concatenation. Choose n' large enough that t>=2^m; all numerals are
then far beyond the exceptional small boundary cases of T7.

The length-7 windows and their starting residues modulo 128 are:

| window | 0101101 | 0110101 | 0110110 | 1010110 | 1011010 | 1011011 | 1101011 | 1101101 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| residue | 114 | 86 | 118 | 33 | 57 | 121 | 107 | 123 |

An even source n uses f_q R with q=n/2 mod 16; an odd source uses its
triple suffix with incoming q=floor(n/8) mod 16. The seven copies are

    fR: q=9,11;
    fftR: q=4,7,15;
    fttR: q=13,15.

No tftR copy occurs. Each listed window occurs inside some fixed finite
block word. Disjoint groups of sufficiently many random blocks give
independent chances, bounded below, of that word. The variance of their
count is O(k); Chebyshev gives at least c_D k occurrences of each listed
copy with probability tending to 1. The constants do not depend on t.
The fixed prefix and the O(1) end windows do not affect this lower bound.

Each B rule also has at least c_B k uses with probability tending to 1,
uniformly for t>=2^m. Here is a direct proof requiring no Benford limit.
At a block boundary after a_i odd steps and m_i total steps, the integer
n_i satisfies

    3^a_i 2^(m-m_i)t <= n_i < 3^a_i 2^(m-m_i)(t+1).

The logarithmic mantissa thus differs from
{a_i log_2 3+log_2 t} by O(1/t), uniformly over all boundaries. For an
odd source with binary length L+1, the B digit is

    floor(Tn/2^(L-1))-3 = floor(3n/2^L+2^(-L))-3.

Consequently the three B rules correspond, away from the endpoints, to
mantissa bands (1,4/3), (4/3,5/3), (5/3,2). Select a closed arc of positive
length strictly inside each logarithmic band. Since 7 log_2 3 is irrational,
a fixed sufficiently long finite orbit of this rotation meets each arc
from every starting phase. This follows by density of an irrational rotation
and a finite subcover of the circle. A run of that many W blocks therefore
uses all three B rules, for all starting phases, once t is large enough.
Disjoint all-W runs occur with a fixed positive probability; the same
variance bound yields a positive linear count uniformly over t>=2^m.

The expanded odd rules of T7 pre-execute two carry steps of the usual
single-digit canonical derivation. They have the same remaining carry
digit and therefore the same one B use. This proves the B-count identity
needed here.

Finally, with probability tending to 1 at least half the random blocks
are W. If x<=y are the counts of U,W, then

    3^(5x+7y)/2^(8x+11y)
      =(3^12/2^19)^x (3^7/2^11)^(y-x) >= 2^(y/64),

using (3^12/2^19)^64>2 and (3^7/2^11)^64>2. Absorbing the fixed prefix
and rounding, for large k we have

    l(x1)>=l(x0)+k/256.

All block identities and all seven labels were checked by exact integer
arithmetic in `wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`. Positivity, guardedness and the
linear-use arguments above are uniform statements, not inferred from a
finite sample.

## C. Sparse support structure and minimum rates

Let V(n)=u N_bin'(n) c be any finite nonnegative max-plus value. Let D be
its dimension and M its largest finite digit weight. Supports of products
form a finite monoid of Boolean relations. Choose an idempotent E in its
minimal ideal and a nonempty word e with support E. Such an E exists by
stabilizing ideals and taking an idempotent power in a finite semigroup;
if a representative word is empty, sandwich any digit by E and take a
power in EME. The zero relation cannot be E here: it would make V vanish
to -infinity on a canonical digit word, contrary to finiteness.

Every edge a E b factors through a reflexive point c. Indeed repeatedly
factor E=E^2; a repeated point in the finite sequence is reflexive by
transitivity. On reflexive points E is a preorder. Write its equivalence
classes as Q_i, with rows beta_i, ordered so that

    i<=j iff Q_i E Q_j,       beta_j subset beta_i iff i<=j.

Every row E_a is the union of the beta_i that it hits; these indices form
an upper set.

For every monoid element X, R=EXE belongs to the group EME. To see this,
minimality gives E=ARB. Sandwich A,B by E. In the finite monoid EME a
one-sided inverse is two-sided, so B'A' is an inverse of R. If R' is its
inverse and q is reflexive, choose k with R_qk=R'_kq=1. Then k is
reflexive and R_q=E_k, by multiplying each inclusion through R'R=E.
Thus R permutes the rows beta_i, preserving their order. The permutation
keeps each class in the same SCC of the original support graph: a finite
power of R returns it to itself and supplies the reverse path.

At successive occurrences of e the occupied row classes are therefore
transported by permutations. They neither merge nor disappear. A path
that stays in one support SCC across an occurrence of e factors through
an occupied reflexive class in that SCC. If its later endpoint b survives,
the transported row beta_j still contains b. These facts are the reason
one can handle killed individual paths without assuming positive matrices.

We also need a rate statement for any strongly connected C that no digit
word kills. For a word w let f_max(w) be the maximum finite entry of its
product restricted to C, and let f_min(w) be its minimum finite entry,
capped by M|w|. No-killing makes f_min<=f_max. Put

    Lambda_C=inf_{L>=1} E[f_max(w): |w|=L]/L.

**C1. Minimum-rate lemma.** For every epsilon>0, all but a fraction
epsilon of sufficiently long uniform words w make EVERY finite entry
at least (Lambda_C-epsilon)|w|. The same lower bound holds for every
finite entry of the maximum of any specified set of rows.

Here is a derivation of the sparse part. Products give
f_max(xy)<=f_max(x)+f_max(y) and
f_min(xy)>=f_min(x)+f_min(y). The spread is nonnegative and subadditive.
Let s=inf E(spread_L)/L. Suppose s>0. Splitting a random word into fixed
length independent blocks and applying Chebyshev shows that its spread
is at most (s+eta)L except on an arbitrarily small fraction. Since its
mean is >=sL and it is bounded by ML, this also shows that its spread
is at least (s-eta)L except on an arbitrarily small fraction. Explicitly,
split into low (<s-eta), ordinary and high (>s+eta') words; comparison
with the mean bounds the low fraction by (eta'+M*high_fraction)/(eta+eta').

For the restricted strongly connected C, the reflexive classes of a minimal
idempotent form an antichain. If i<j, a return path j->i gives a group
element with both a loop at j and an edge j->i; a power equal to E would
force j<=i, a contradiction. The induced permutation group Pi is transitive:
a path between any two reflexive classes induces a permutation sending
one to the other. Choose fixed junction words realizing each permutation.

For a class i define lambda_i(x) as the maximum weight of a path reading
x e from any state of beta_i. Put e*=M|e|. The following comparisons follow
by splitting paths at the last e:

    lambda_i(x)+lambda_pi_x(i)(y)-e*
       <=lambda_i(x e y)<=lambda_i(x)+lambda_pi_x(i)(y).

In detail, any maximizing path through x e ends in beta_pi_x(i). Its
pre-final-e state has E-row exactly that beta row, by the antichain
property, so it can be rerouted to every desired endpoint at a loss of
at most e*. This proves the lower comparison; splitting a path proves
the upper one. Every finite entry of e x e lies between the smallest
and largest lambda_i(x), up to e*. Prefixes and suffixes of length h
can raise spread by at most 2Mh. Also 0<=lambda_i(x)<=M(|x|+|e|).

Join n+1 independent length-L words with the fixed junction words, choosing
each induced permutation uniformly from Pi. For a length-L word that
contains e within h digits of both ends, remove those boundary pieces
and call the remainder its core. Failure of this property has probability
at most 2(1-2^(-|e|))^floor(h/|e|). Let Z be the vector of ideal lineage
weights obtained by summing the core vectors with the randomly composed
permutations. Actual lineage weights differ from Z, in each coordinate,
by at most

    n J,       J=M(2h+J0+3|e|),

where J0 is the largest fixed junction length.

For a vector z let Var(z)=sum_i(z_i-mean(z))^2. Transitivity gives

    E_g Var(a+b composed with g)=Var(a)+Var(b).

The cross term is zero because every coordinate of b is visited equally
often by a uniform group element. Conditional averaging at each junction
therefore gives

    E Var(Z) <= (n+1) r M^2 (L+|e|)^2,

where r is the number of classes. On the other hand, for a joined word
with spread >=(s/2)(n+1)L and good end pieces, the largest and smallest
actual lineages differ by at least (s/2)(n+1)L-2Mh-2e*. The inequalities
(z_i-z_j)^2<=2 Var(z) and
Var(z)<=2 Var(Z)+2r(nJ)^2 then give a lower bound of order
s^2(n+1)^2 L^2 for Var(Z).

There is no hidden distribution assumption on the joined word. For each
fixed choice of junctions the concatenation map from its length-L pieces
is injective into words of length between (n+1)L and (n+1)L+nJ0. Thus an
exceptional proportion delta under uniform words pulls back to at most
delta*2^(nJ0). First choose n larger than 1024 r M^2/s^2, then
delta<2^(-nJ0)/4, then h=floor(eta L) with
eta<=s/(64(M+1)(r+1)), and finally L sufficiently large. The spread
concentration proved above and the exponential end-piece bound leave
at least half the joined words good. The lower variance bound exceeds
the upper one. This contradiction proves s=0.

Consequently for every epsilon some fixed block length H has
E f_min(word_H)>=(Lambda_C-epsilon/3)H. Superadditivity and Chebyshev
applied to independent length-H pieces give
f_min(word_L)>=(Lambda_C-epsilon)L on all but epsilon of long words.
Taking maxima of rows cannot lower any finite entry below f_min. This
proves C1 without a row-allowable or primitive hypothesis.

## D. Why the Terras digits have uniform short windows

This is the arithmetic input; it is not an assumption that Collatz digits
are random. It concerns the deliberately randomized finite U/W family.

Composition of affine parity maps gives exactly

    gamma_UW-gamma_WU=2^9*3^5,
    r_(phi U W chi)-r_(phi W U chi)
       =-2^(|phi|+9)*3^(-a_phi-7) mod 2^m.

Choose I disjoint adjacent pairs in a late part of a random block word,
and swap their orders by independent fair coins. This operation preserves
the law of the original word, since UW and WU have equal probabilities.
After passing to its top V bits, the swaps translate the residue by

    sum_j e_j o_j omega_j 2^(V-v_j) w mod 2^V,

where v_1>...>v_I, o_j is 0 for an equal pair and +/-1 otherwise,
omega_j is odd and fixed by the late blocks, and w=9^(-Y_e). Here Y_e
is the number of W blocks in a disjoint early part. Taking a fixed tail
of sufficiently many late blocks ensures v_I>=ell+g+3 for any desired
top window length ell and any chosen g.

For completeness the smoothing estimate is as follows. On Z/2^V let
J_lambda be a consecutive interval of length lambda and put

    Q_lambda(mu)=sum_x (mu(x+J_lambda)-lambda/2^V)^2.

It is translation invariant and between 0 and lambda. Expanding the square
expresses it as E k_lambda(Z'-Z)-lambda^2/2^V, where k_lambda is the
overlap size of two translated intervals and Z,Z' are independent with
law mu. If a subgroup's step divides lambda, the mean of k_lambda over
any coset is lambda^2/2^V: each interval contains exactly the same number
of points of that coset.

Take h=2^(V-ell), h'=2^(V-ell-g), lambda=h+h'. For the above coin sum,
average w uniformly on any odd coset modulo 8. If all mixed coin choices
agree in Z and Z', their difference is zero, with probability 2^(-N_mix).
Otherwise the first differing mixed coin determines its exact 2-adic
valuation: all later summands have strictly larger valuation. As w varies,
the difference is uniform on a coset whose subgroup step divides h'.
The overlap mean is therefore exactly lambda^2/2^V in this case. Hence

    E_w Q_lambda(mu_w)=2^(-N_mix)(lambda-lambda^2/2^V).

This identity allows the translation of mu_w to depend arbitrarily on w;
translation invariance removes it. That dependence cannot be silently
discarded in a direct mixing assertion about the residue itself.

The order of 9 modulo 2^V is 2^(V-3), since
v_2(9^(2^j)-1)=j+3 by squaring. If N=2^(V-3), the number of W blocks
in N independent trials assigns at least (3/10)^N to every residue mod N.
Convolution therefore contracts distance to uniform by at most
1-N(3/10)^N per N trials. Thus w is arbitrarily close to uniform on
1+8(Z/2^V), independently of the late blocks, when the early part is
long. Also E 2^(-N_mix)=(79/100)^I, because a pair is mixed with
probability 21/50.

To pass from Q to the top ell bits, let C_u be the successive h-point
cells. For every nu>0 one has

    sum_u |mu(C_u)-2^(-ell)|
      <=2^(1-g)+Q_lambda(mu)/(nu(h'+1))+2^ell nu.

For a proof, average the interval probabilities over its h'+1 shifts
that all cover C_u, bound |z| by z^2/(2nu)+nu/2, then sum over their
disjoint sets of shifts. Positive deviations sum to half the total
absolute deviation. Choose g, then nu, then I, then V and the early-part
length. The preceding identity and mixing estimate make this bound
arbitrarily small. All constants are uniform in an arbitrary fixed block
prefix and in an arbitrary fixed final block word of a given bounded
length. No randomness of an actual integer trajectory is asserted.

Short-window frequencies now follow. Divide a macroscopic interval of
block indices into chunks of a fixed large K blocks. Its digits are the
top digits of the Terras residue of the prefix ending with that chunk,
by r_(sigma tau)=r_sigma mod 2^|sigma|. Except for finitely many early
chunks, the previous paragraph makes those digits close to uniform,
conditional on the chunk. Under uniform digits a length-J window count
has variance O(J times chunk length), because nonoverlapping windows
are independent. Thus most chunks have nearly uniform window frequencies
in expectation. Markov bounds the proportion of bad chunks; independence
between chunks is not needed. Chunk boundaries lose O(J/K) of positions,
and early chunks lose o(1) as k grows. This proves that every prescribed
finite partition into macroscopic block intervals has asymptotically
uniform fixed-length window frequencies with probability tending to 1.

In particular some sufficiently long fixed block prefix has any requested
finite binary word occurring in its Terras residue. Its block length may
also be required to exceed any fixed constant.

## E. Upper and lower value bounds without synchronized readers

Fix the idempotent word e from Section C. At its occurrence, let I be the
upper set of occupied classes. An occupied class j contributes rate
Lambda_C(j) to any row beta_p with j<=p. For a fixed suffix z, define

    alpha_z(I)=max { Lambda_C(j): j in I and beta_j has a path
                                        reading z to supp(c) }.

Empty maxima are zero. The support transport in Section C supplies two
bounds.

**Upper bound.** Suppose the digits before a fixed occurrence of e are
partitioned into boundedly many intervals, each of length <=epsilon N,
apart from exceptional intervals of total length <=epsilon N. Suppose
each ordinary interval has nearly uniform windows of a sufficiently large
fixed length J. A maximizing path for the final scalar can change support
SCC at most D-1 times. Discard intervals containing those changes and the
exceptional intervals, at a cost O(DM epsilon N). Every remaining interval
is in one SCC and contains e. Factor its e through an occupied reflexive
class and transport that class to the fixed final occurrence. Since the
path then exits by z, its SCC rate is <=alpha_z(I).

For each SCC C choose a block length H with
E f_max(word_H)/H<=Lambda_C+epsilon. Splitting an interval in each of
the H offsets, applying subadditivity, and averaging offsets bounds its
path weight by the sum of length-H window weights divided by H, with
O(MH) end error. Nearly uniform J-windows give the required nearly
uniform H-windows. The interval weight is at most
(Lambda_C+O(epsilon))*length+O(MH). There are boundedly many intervals.
The fixed initial and exit weights contribute only a constant. Thus

    V(n)<=(alpha_z(I)+C_A epsilon)l(n)+C_epsilon,

where C_A depends only on the automaton. This also covers SCCs killed by
some words: only the path that actually survives is bounded above, and
the max-product inequality remains valid with killed products assigned
maximum 0. One must not invoke a minimum-rate theorem on such a killed
component for the lower bound.

**Lower bound.** Suppose a digit word has two long pieces B1,B2, each with
law close to uniform, separated by bounded-length words, and ends in a
fixed word y z where y ends in e. No independence of the pieces is needed.
In a small initial fraction of each piece require an occurrence of e;
require the remaining piece to satisfy C1 for every strongly connected
component and every possible nonkilled starting subset. There are only
finitely many such pairs, so the union of the bad events has arbitrarily
small probability, plus the two total-variation errors.

At the first occurrence, all coordinates in each occupied beta_i have
nonnegative finite values. For a word X between consecutive occurrences,
E X E permutes that class within its SCC. A path realizing this permutation
shows that the process starting in beta_i intersect C(i) is not killed
by ANY word: substitute that word for X. The same holds for a subset
reached after a fixed initial part. C1 on the good long piece therefore
adds at least (Lambda_C(i)-epsilon) times its length to every coordinate
of the transported beta row. Indeed the terminal e can reach every member
of that row from the relevant pre-e state, at nonnegative weight. Repeat
through B2 and transport to the final e. Ignored initial fractions and
bounded gaps contribute O(epsilon N)+O(1), since all weights are
nonnegative. Therefore, with the stated high probability,

    V(n)>=(alpha_z(I)-epsilon)l(n)-C_0.

This is a deterministic propagation argument on the good digit pieces.
It remains valid when B1,B2 are highly dependent.

## F. Matching the configurations and forcing small values

The deterministic support automaton has states the subsets of indices,
start supp(u), and transitions S -> S*N_b. Three elementary finite facts
will be used:

1. An absorbing word takes every state into some terminal SCC. Drive one
   state into a terminal SCC, append a word doing the same for the next
   image state, and continue over the finitely many states. Already
   terminal states remain terminal.
2. An aligning word a exists so that, for every cyclic class C_i of every
   terminal SCC and every word v, C_i*(v a)=C_(i+|v|)*a. To prove it,
   choose a word minimizing the sum of image sizes of all these cyclic
   classes. Every inclusion C_i*v*a subset C_(i+|v|)*a must have equality
   in size, since otherwise prepending v decreases that minimal sum.
3. For a recurrent state q of period p, every compatible target q' is
   reached by at least c*2^F words of every sufficiently large compatible
   length F, with c>0 uniform over those targets. One direct proof: in
   each cyclic class some fixed power of the p-step transition matrix is
   strictly positive (paths in a finite strongly connected aperiodic
   graph have every sufficiently large length, by the gcd of cycle
   lengths). Its least entry supplies a lower bound for every later
   p-step power by row-stochasticity. The finitely many length residues
   and target states give a common c.

By Section D choose a fixed block prefix beta0 whose s low binary digits
are S1 a e z; take s>=7. For a recurrent reachable support state X,
let alpha(X) be the rate of its configuration after reading S1 a e, seen
through z. Let alpha be the minimum over ALL such states, choose a
minimizer X0, and choose a fixed top window tau leading the initial
support to X0. The minimization is not limited to one cyclic class.

All these data, the period p of X0, a uniform start-count constant c,
and the linear rule-use constants are fixed before epsilon is chosen.
For fixed sigma and free-bit length F, choose F+m=0 mod p. By alignment
and the start count, at least c*2^F choices of the free bits v lead, after
the intervening m digits and S1 a, to the same support as X0*S1*a.
Thus x0 has the minimum-rate configuration with probability at least c,
independently of the arbitrary intervening Terras digits.

Take n'=2m+s+Delta+j with 0<=j<p chosen for that congruence and Delta
a sufficiently large fixed constant. Then F=n'-K-s. The starting digits
are the fixed top window, F uniform free bits, s fixed rho bits, the
Terras digits, and the common suffix S1 a e z. Section D and the uniform
window count make the upper-bound hypotheses hold with arbitrarily high
probability, except for bounded exceptional pieces. In particular

    V(x0)<=(alpha+C_A epsilon)l(x0)+C_epsilon

on all but a small fraction of the c*2^F starting choices.

The ending digits have two long nearly uniform pieces. Here are the
finite counting details needed to avoid a false independence assertion.
Put Q=3^a and write x1=h*2^n'+varpi, 0<=varpi<2^n'. Since Q is odd,
the digits of varpi in positions [s,n'-K) are a bijective affine image
of v mod 2^F and hence exactly uniform. Choose

    b=floor(log_2 Q)-K-Delta.

The low b digits of h are within total variation

    (3/2)2^(-Delta)+2^(s+1)Q*2^(-n')

of uniform. To verify the bound, as v runs over its consecutive interval,
h=floor(A+(Q/2^(F+K))v) for a fixed A. Each integer h in its interior
range has a number of preimages differing from 2^(F+K)/Q by at most 1.
Summing that rounding error over the O(Q/2^K) possible h costs at most
2^(s+1)Q*2^(-n'); grouping these h by residues mod 2^b leaves at most
two incomplete residue cycles, costing at most (3/2)2^(-Delta).
Since Q<=4^m and n'>=2m+s+Delta, the displayed bound is at most
(7/2)2^(-Delta). Everything outside these two long pieces and the fixed
suffix has bounded length depending on K,Delta,s.

Apply the lower bound of Section E to these two pieces. Also require the
absorbing word to occur in the exactly uniform middle piece; its failure
probability tends to zero. The support immediately before the common
suffix in x1 is then recurrent and reachable, so its rate is >=alpha.
Choose all bad probabilities, including (7/2)2^(-Delta), with sum <c.
The good ending events, the starting minimum configuration, and the
starting upper bound have a common free-bit choice. The independent block
events of Section B (expansion and each rule-use lower bound) and Section D
(Terras windows) have a common sigma for all sufficiently large k.

For these points we obtain simultaneously

    V(x0)<=(alpha+C_A epsilon)l(x0)+C_epsilon,
    V(x1)>=(alpha-epsilon)l(x1)-C_0,
    l(x1)-l(x0)>=k/256,
    l(x0),l(x1)<=50k+C_epsilon,
    each of the three B and seven listed D copies has >=c_U k uses.

The constants alpha,C_A,c_U,Delta and the prefix do not depend on epsilon
or k. The upper bound 50 follows from m<=11(k+|beta0|), n'=2m+O(1),
l(x0)=m+n'-1 and l(x1)<2m+n'; rounding and fixed-prefix terms are
absorbed in the constant.

Suppose now that V is weak along all these finite guarded segments.
Then V(x1)<=V(x0). If alpha>0 the previous inequalities give

    alpha*k/256 <= 50(1+C_A)epsilon*k+C'_epsilon.

Choose epsilon>0 small compared with alpha BEFORE taking k large. This
is impossible. Thus alpha=0. In particular, for every eta>0 and arbitrarily
large k some such point has

    V(x0)<=eta*l(x0)+C_eta,

with the same positive c_U for the rule uses. This is the value-level
smallness conclusion derived here. Its only dynamical assumption was weak
descent along this family, not descent on all positive integers.

## G. Strict removal, induction, and limitations

If a stage strictly orients one B or one of the seven D copies while
the family is present, A1 summed along its finite canonical derivation gives

    V(x0)>=V(x1)+c_U k>=c_U k.

Section F with eta<c_U/100 and l(x0)<=50k+O(1) contradicts this for large k.
All rules of every family derivation lie in A, B, and those seven D copies.
Hence a stage may delete other D copies but cannot delete any family rule
among its B/D targets. Induct over an arbitrary finite sequence of such
stages. All three B and all seven specified D copies remain. Neither
removal mode can finish. This proves A2.

This includes more than the all-finite and primitive subclasses: arbitrary
sparse and nonsynchronizing finite max-plus automata were included. It
uses finite values on every canonical word and unit drops on the actual
finite numeral derivations. It proves no Collatz convergence statement.

Further scope must be stated carefully:

- Any fixed finite-state prefix labelling can be absorbed for a SINGLE
  all-B-strict or all-D-strict stage. The staged proof above uses positive
  linear frequency of each individual family label, and is established
  here for the exact mod-16 labelling. It must not be called a theorem
  for arbitrary finite label oracles or arbitrary staged processors.
- For prefix labels modulo 2^p the same frequency argument can be repeated:
  a label depends on a fixed finite parity window, all windows occurring
  in the U/W language have positive frequency, and matching a sufficiently
  long endpoint prefix handles the final windows. This explains the
  extension to these particular finite-power-of-two labellings, not to
  every possible label semantics.
- The proof covers B/D removal with A retained. Deleting carry rules or
  using dependency pairs with a different usable-rule or input-language
  restriction requires its own simulation and frequency argument.
- Any local-termination restriction that still contains the complete
  matched family and supplies a finite value on canonical words inherits
  the value contradiction. A restriction justified only for putative
  infinite paths may exclude long finite members of this family; no
  blanket barrier to such restrictions was proved.
- A stage in the natural semiring is not covered by C1--F. The natural
  staged gap in [[theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_index|the reduced-map counterexample]] is separate and remains open.
- Signed arctic coefficients, arbitrary lexicographic comparisons and
  nonlinear interpretations have not been proved impossible here.

Standing: proved here at the stated nonnegative arctic scope,
author-recorded, with no independent verification tier asserted.
