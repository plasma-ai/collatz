---
name: theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_proof

***

## Statement and notation



Let A_0,A_1 be finite real min-plus matrices with arbitrary missing entries,
alpha a finite-support initial row and beta a finite-support terminal column.
Suppose

    W(n)=alpha A_b(n) beta

is finite for every positive integer n, where b(n) is the usual binary word
after deleting its actual leading 1. No such W can both tend uniformly to
infinity with |b(n)| and satisfy

    W(2m)>=W(m),      W(2m+1)>=W(3m+2)   (m>=1).

Every use of weakness below is along a finite orbit of one positive integer.
The initial integer may change between the finite witnesses. Neither an
infinite parity word nor a randomly chosen ensemble is substituted for an
integer orbit.

## 1. Positive edge normalization

Trim the automaton to states reachable from the initial support and able to
reach the terminal support. Every cycle in this graph has positive total
weight: otherwise initial path + repetitions of that cycle + final path
would give arbitrarily long accepted words with W bounded above. That
contradicts uniform properness, since min-plus takes a minimum over paths.

There are finitely many simple cycles. Their minimum mean is positive.
Choose 0<delta below that mean. Subtract delta from each edge; this graph has
no negative cycle. Shortest-path potentials from an added zero-cost source
make all reweighted edges nonnegative. Restoring delta gives every finite
digit edge a weight in [delta,M], for some finite M. Adjust alpha,beta by
the same potentials. The scalar W is unchanged. Initial and final weights
contribute only fixed constants in all subsequent bounds.

In particular the Boolean digit monoid has no zero product: such a word
would have no accepting path, contrary to finiteness on every b(n).

## 2. The support configuration

Choose an idempotent Boolean relation E in the minimal ideal of the finite
digit monoid, represented by a nonempty word e. Such a representative exists
even if the chosen idempotent initially has the empty representative: sandwich
a digit by E and take a power in the local group. For any monoid element X,
EXE is in the group EME. Indeed minimality writes E=A(EXE)B; sandwich A,B
by E and use that a one-sided inverse in a finite monoid is two-sided.

Every E edge factors through an E-reflexive point. Factor E=E^k with k
larger than the number of states, find a repeated point, and use transitivity.
Partition the reflexive points into equivalence classes Q_i; write beta_i
for the common E row of Q_i. The order is

    i<=j iff Q_i E Q_j,       iff beta_j is a subset of beta_i.

Every E row is a union of these principal rows. Its occupied classes form
an upper set. Multiplication by EXE permutes the principal rows, preserving
their order: it is an invertible map of the finite union semilattice, whose
nonempty join-irreducible elements are precisely those principal rows.

This permutation keeps Q_i in the same strongly connected component (SCC)
of the full digit graph. Iterating the permutation supplies both a path from
Q_i to its image and a path back. Thus between occurrences of e the occupied
class set is transported bijectively. Individual state paths can die without
invalidating this statement about their principal rows.

If a path stays in an SCC C across an occurrence of e, its factorization
through a reflexive point gives an occupied class in C. Such a C is
nonkilling: for every word x, the group element E supp(x) E sends this class
to a class in C, so there is a path reading e x e with endpoints in C.
A path with both endpoints in one SCC cannot leave that SCC. Hence some
path reading x stays in C.

If this class has a continuation to an accepted endpoint, its transported
row at the final e contains an endpoint with that continuation. This is
the endpoint fact used below, not a substitution of the globally cheapest
component for the components that are actually reachable.

## 3. A common rate for all finite entries of a nonkilling SCC

Fix a strongly connected nonkilling C. For its internal product define

    a(x)=minimum finite entry,   b(x)=maximum finite entry,
    S(x)=b(x)-a(x).

All products are nonempty and all entries lie in [delta|x|,M|x|]. Splitting
a finite path proves

    a(xy)>=a(x)+a(y),   b(xy)<=b(x)+b(y),   S(xy)<=S(x)+S(y).

We first prove E S(U_N)/N -> 0 for uniform binary U_N. Write
s=inf_N E S(U_N)/N. Splitting into independent blocks of one fixed length,
then applying Chebyshev, proves that S(U_N)/N<=s+eta with probability
tending to 1. The mean is at least s and the variable is bounded by M.
If p is the probability of values below s-epsilon and q the probability
of values above s+eta, then

    p <= (eta+M q)/(epsilon+eta).

First make q small, then eta small. Consequently S(U_N)/N converges in
probability to s. We show that s>0 is impossible.

Use a minimal idempotent of the restricted support monoid of C. Its
reflexive classes are an antichain. If i<j, a return path from Q_j to Q_i
would induce a group row permutation with a loop at j and an edge j->i;
taking a power equal to E contradicts i<j. The permutation group on these
classes is transitive, since a path between any two classes induces a
permutation carrying the first to the second. Choose a fixed junction word
for each permutation; let J0 be the largest of their lengths.

For each principal row beta_i let l_i(x) be the minimum weight of a path
starting anywhere in beta_i and reading x e. Put e0=M|e|. If pi_x is the
permutation induced by e x e, then

    l_i(x)+l_pi_x(i)(y)
      <= l_i(x e y)
      <= l_i(x)+l_pi_x(i)(y)+e0.                 (R)

For the upper bound, reroute the last e of a minimizing first piece to
the desired start of a minimizing second piece. Every nonempty E row
encountered there is exactly the transported principal row: the antichain
property forbids a strictly smaller nonempty union of principal rows.
The rerouting costs at most e0. Splitting a path gives the lower bound.
Every finite entry of e x e lies between min_i l_i(x) and max_i l_i(x),
with an error at most 2e0 for the two end markers. Subadditivity shows that
adding boundary pieces of total length at most 2h increases the spread
by at most 2Mh. No reverse inequality for arbitrary killing boundaries
is being asserted.

Join n+1 independent uniform length-L words using independent uniformly
chosen group junctions. With probability tending to 1 each length-L word
has e within h= floor(eta L) digits of each end: the failure probability
is at most 2(1-2^(-|e|))^floor(h/|e|). Remove those boundary pieces. Let Z
be the vector obtained by adding the core lineage vectors with the randomly
composed permutations. By (R), each actual lineage differs from Z by at
most

    n M(2h+J0+3|e|)+O(Mh+e0).

For Var(z)=sum_i(z_i-mean(z))^2, group transitivity gives

    E_g Var(a+b composed with g)=Var(a)+Var(b).

The cross term vanishes because every coordinate is visited equally often
by a uniform group element. Conditional on all core vectors, successive
junction permutations therefore give

    E Var(Z) <= (n+1) r M^2 (L+|e|)^2,            (U)

where r is the number of principal rows. On the other hand, for fixed
junction choices the concatenation map on the independent words is
injective. Its density relative to uniform words of the resulting length
is at most 2^(n J0). The convergence of S/N to s therefore still implies
that, with probability at least 1/2 for L large, the joined word has spread
at least (s/2)(n+1)L and all its end pieces are good. Choose eta small in
terms of s,M,r. The above errors then leave range(Z)>=c s(n+1)L for an
absolute c>0 on this event. Since range(Z)^2<=2 Var(Z), this contradicts
(U) after first choosing n sufficiently large, then eta, then L. The
uniform-word exception probability can be made smaller than 2^(-nJ0)/4
because n,J0 were fixed before L. Thus s=0.

Superadditivity of E a and subadditivity of E b now yield a common limit

    E a(U_N)/N -> lambda_C <- E b(U_N)/N,
    delta <= lambda_C <= M.

This rate has the deterministic form needed here. Given epsilon>0, choose
a fixed H with E a(U_H)/H and E b(U_H)/H both within epsilon of lambda_C.
Apply the split inequalities for each of the H offsets of length-H blocks
and average the offsets. For words having sufficiently nearly uniform
overlapping H-window frequencies, every finite entry lies between

    (lambda_C-epsilon)|x|-O_H(1)
    and (lambda_C+epsilon)|x|+O_H(1).            (N)

Boundary pieces cost at most O(MH). Choose H for all the finitely many
nonkilling SCCs at once (or take a finite collection of window lengths).
No bounded normalized orbit, primitive digit matrix, synchronizing support,
or integer-weight assumption was used.

## 4. The rate of an actual terminal support configuration

Use the global marker E again. If I is the occupied upper set at a final
occurrence of e, and z is a fixed suffix, define

    mu_z(I)=min {lambda_C(i): i in I,
                  beta_i has a path reading z to terminal support}.

The set is nonempty when W is finite. Each participating C(i) is nonkilling
by section 2, and mu_z(I)>=delta. Initial and terminal scalar weights only
change fixed additive constants.

Consider words ending in e z, whose bulk admits a partition into finitely
many nearly fair macrointervals, each of length at most epsilon times the
whole word, with all exceptional pieces totaling at most epsilon times
that length. Each fair macrointerval contains e once it is long enough.
Then, with constants depending only on the automaton and chosen accuracy,

    W(word)=mu_z(I) |word| + O(epsilon |word|)+O_epsilon(1).    (C)

For the upper bound, choose an eligible class attaining mu_z(I) at final e
and transport it backwards to the first marker e in the first good interval.
Its SCC is unchanged. The initial reachability path costs O(epsilon N)+O(1).
There is a path between the two markers remaining in that SCC; the group
row statement supplies it. Minimize each fair piece with its chosen endpoints
and apply the upper half of (N). Bound the exceptional pieces by M times
their lengths. At the final e reroute to the chosen exit and read z, at
fixed cost.

For the lower bound take any accepted path. It changes SCC at most d-1
times. Discard the exceptional pieces and the macrointervals containing
an SCC change, which lose O(d epsilon N) length. Each remaining interval
lies in one SCC C and contains e. Factor the path through that marker.
Its occupied class transports to an eligible class of I, so
lambda_C>=mu_z(I). Apply the lower half of (N) to the interval and use
nonnegativity on the discarded parts. This bounds every accepted path,
hence their minimum. This is why both endpoints and the terminal support
must be retained.

## 5. Support matching with a fixed binary suffix

The deterministic support automaton has states equal to nonempty reachable
subsets of the original states. Its digit transitions are total. There is
a word which drives every reachable support state into a bottom SCC: drive
one state into a bottom SCC at a time; already absorbed states stay absorbed.

Let C_i denote all the cyclic classes of those bottom SCCs. Choose a word a
minimizing sum_i |C_i a|. For every word v,

    C_i v a = C_(i+|v|) a,                      (A)

with indices read in each bottom SCC's period. Inclusion follows from
C_i v subset C_(i+|v|); equality for every class follows by summing the
cardinalities and using minimality for the word v a.

Uniform bits drive a finite irreducible bottom SCC. For every sufficiently
large compatible length, each state in the required cyclic class has
probability at least c>0, uniformly in the starting state. Elementary proof:
the p-step chain restricted to a cyclic class is irreducible and aperiodic,
so some fixed power is strictly positive; retain its smallest entry and
use multiplication by stochastic matrices. Taking a common bound over the
finite classes gives c. Equivalently this follows directly by the usual
finite path-length gcd argument.

Choose a fixed low binary word R0=S1 a e z of length s; S1,z may be empty.
For each recurrent support state X take the rate of the configuration reached
from X by S1 a e, with exit z. Let mu>0 be the minimum, attained at X0.
Choose an actual leading binary prefix tau reaching X0, and let K be its
length including its leading 1.

Suppose after tau the source reads F uniform bits, then a specified word
w of length m, then R0. If F+m is divisible by the period of X0's bottom
SCC, (A) shows that some compatible support state Y after the F bits has

    Y w S1 a = X0 S1 a.

Thus a fraction at least c of the F-bit choices have source rate mu.
The bound is uniform in w. Any target which has reached a recurrent support
state before the same suffix R0 has rate at least mu. This retains both the reachable component and its actual terminal configuration.

## 6. Actual expanding comparisons with that suffix

For a parity word sigma, of length m with a odd steps, define gamma by
gamma_empty=0; appending an even step leaves gamma unchanged; appending an
odd step gives gamma_new=3 gamma+2^m. Put Q=3^a and

    r=-gamma Q^(-1) mod 2^m,  0<=r<2^m,
    c=(Q r+gamma)/2^m,        0<=c<Q.

Then the finite shortcut orbit has exactly the prescribed parity and

    C^m(r+2^m t)=c+Q t.                         (T)

For the bound c<Q, start the actual residue at r<=2^m-1. After i steps
its value is at most 3^(a_i)2^(m-i)-1: an odd step sends B-1 to
3B/2-1, and an even step has an even input at most B-2 and sends it
to at most B/2-1. All bounds B before the last step are even integers.
At i=m this is c<=Q-1. These elementary identities are also checked
in the retained arithmetic program.

Use blocks U=10110110, W=10110110110. Their (m,a,gamma,r,c) are

    U: (8,5,421,249,238),
    W: (11,7,5069,2041,2182).

A nonempty concatenation of U,W always has r=249 mod 256. Therefore one
cannot infer the ability to prescribe arbitrary *least-significant* bits
merely from normal occurrences somewhere in a U/W residue. Instead take the
unique arbitrary parity prefix zeta of length s with residue value(R0).
It exists because the first s parity symbols biject with residues mod 2^s.
There are no guard restrictions in the present canonical consumer, so this
prefix is admissible. Append k independent blocks, choosing U with probability
3/10 and W with probability 7/10. All resulting r have suffix R0.

Choose fixed Delta, and n'=2m+s+Delta+j, where bounded j>=0 ensures
F+m is divisible by the support period, for F=n'-K-s. Set

    rho=(value(R0)-c) Q^(-1) mod 2^s,
    t=value(tau) 2^(n'-K)+2^s v+rho,   0<=v<2^F,
    x0=r+2^m t,                      x1=c+Q t.

Both x0 and x1 end in R0. The actual high prefix of x0 is tau. Its remaining
bits are the F bits of v, the s bits of rho, and the m bits of r. Between
the free bits and R0 there are exactly m intervening bits, as required in
section 5. Also t>=2^m for large k. Each intermediate value in (T) is at
least 2^(m-i)t>1, so every consumed inequality has the required m>=1.

The source has a long uniform piece v and a long nearly fair Terras piece
r (proved in section 7). Only boundedly many prefix, suffix and rho bits
are exceptional. The target has two nearly uniform pieces:

* Its F low bits above R0 are an affine permutation Qv+constant mod 2^F,
  hence exactly uniform.
* Write h=floor(x1/2^n')=floor(A+Qv/2^(F+K)). Its low
  b=floor(log_2 Q)-K-Delta bits are within O(2^(-Delta)) in total variation
  of uniform. Indeed the real interval swept by the arithmetic grid has
  length R=Q/2^K; reduction modulo 2^b has endpoint error O(2^b/R), and
  replacing the grid by a uniform interval costs O(R/2^F).
  Here 2^b/R<=2^(-Delta) and R/2^F=Q 2^(s-n')<=2^(-Delta), since Q<=4^m.

The omitted target bits total O(K+s+Delta+j), independent of k. The two
pieces need not be independent. Fairness and occurrence of the absorbing
support word follow from their marginal uniformity and a union bound.

Let x,y be the numbers of U,W blocks. With probability tending to 1,
y>=x and y>=k/2. The variable part satisfies

    Q/2^m = fixed_factor *
       (3^12/2^19)^x (3^7/2^11)^(y-x).

Both displayed bases have their 64th powers greater than 2 (exact integer
comparisons suffice). Consequently the binary lengths obey, for large k,

    L(x1)-L(x0)>=k/256,       L(x0),L(x1)<=50k+O(1).       (G)

Choose the window tolerances for (C), then Delta large enough that the
target exceptional probability is much smaller than c. For large k the
Terras word is good with probability tending to 1. Conditional on each
good block word, at least c of the v's give the minimal source support
rate, while all failures of the desired uniform-piece properties occupy
less than c/2. Thus at least one actual pair has every required property.

## 7. Terras window smoothing, including the arbitrary fixed prefix

Direct affine composition gives

    gamma_UW-gamma_WU=2^9 3^5,
    r_(phi UW chi)-r_(phi WU chi)
       =-2^(|phi|+9) 3^(-a_phi-7) mod 2^m.       (S)

This identity holds for arbitrary parity phi, not just U/W concatenations.
Choose I disjoint pairs in a fixed late section of the random block word.
Swap each pair by an independent fair coin. This preserves the original
law, because UW and WU have equal probability. In the top V residue bits
the swaps add

    sum_j e_j o_j omega_j 2^(V-v_j) w mod 2^V,

where v_j are strictly decreasing, o_j is zero for an equal pair and +/-1
otherwise, omega_j is odd and depends on the fixed late blocks, and the
common w is a fixed odd factor times 9^(-Y), with Y the number of W blocks
in a disjoint early section. Choose the fixed final tail long enough that
each v_j>=ell+g+3. All unshown dependence of the residue is a translation,
which may depend on Y and is not assumed independent.

For N=2^V and an interval J_lambda define the translation-invariant quantity

    Q_lambda(nu)=sum_x (nu(x+J_lambda)-lambda/N)^2.

Expanding the square gives E k_lambda(Z'-Z)-lambda^2/N, where k is the
overlap size of two intervals. Put h=2^(V-ell), h'=2^(V-ell-g),
lambda=h+h'. Conditional on the late pairs, if at least one mixed swap
coin differs between Z,Z', the first differing one fixes the exact
2-adic valuation of their difference. Varying w uniformly in its odd
coset modulo 8 makes this difference uniform in a coset whose subgroup
step divides h', hence divides lambda. The mean interval overlap is
then exactly lambda^2/N. If every mixed coin agrees, the difference is
zero. Therefore

    E_w Q_lambda(nu_w)
       =2^(-N_mix)(lambda-lambda^2/N).           (Q)

Arbitrary w-dependent translations do not affect this identity.
Since v_2(9^(2^j)-1)=j+3, the order of 9 modulo 2^V is 2^(V-3).
The binomial Y modulo this period tends to uniform. An explicit proof:
in M=2^(V-3) trials every residue receives mass at least (3/10)^M;
convolution contracts distance to uniform by at least that positive
common mass. The early section can be made arbitrarily long after V
is fixed. Also E 2^(-N_mix)=(79/100)^I, since a pair is mixed with
probability 21/50.

For the consecutive h-point cells C_u representing the top ell bits,

    sum_u |nu(C_u)-2^(-ell)|
      <=2^(1-g)+Q_lambda(nu)/(eta(h'+1))+2^ell eta.          (D)

To prove it, use the h'+1 intervals of length lambda covering each C_u.
Their sets of starting points are disjoint for different u. Sum positive
deviations, use |z|<=z^2/(2eta)+eta/2, and then double, since positive
deviations sum to half the total absolute deviation. The excess lambda-h
gives 2^(1-g). First choose g, eta, I, V, then the early length. Equations
(Q),(D) prove uniformity of every fixed top window, uniformly in an arbitrary
fixed parity prefix and in a bounded final block chunk.

To obtain frequencies, split a macroscopic block-index interval into
chunks of a fixed large number of blocks. Its corresponding residue digits
are the top digits of the residue of the parity prefix ending there, since
r_(sigma tau)=r_sigma mod 2^|sigma|. Conditional on each final chunk its
digits are arbitrarily close to uniform once the earlier section is long.
Uniform digits have short-window count variance O(H times chunk length).
Thus the expected proportion of bad chunks is arbitrarily small; Markov
bounds that proportion without asserting independence between chunks.
Chunk boundaries cost O(H/chunk_length) and the finitely many early chunks
cost o(1). By successively taking these errors small, each prescribed
finite partition into macroscopic block intervals has nearly fair fixed
window frequencies with probability tending to 1. The arbitrary fixed
prefix zeta affects only constants and finitely many early bits.

## 8. Contradiction and scope

Apply (C) to the actual pair in section 6. Its source support rate is mu;
its target support rate is at least mu. Therefore

    W(x0)<=(mu+O(epsilon)) L(x0)+O_epsilon(1),
    W(x1)>=(mu-O(epsilon)) L(x1)-O_epsilon(1).

Weakness along (T) requires W(x0)>=W(x1). Equations (G) imply

    mu k/256 <= O(epsilon k)+O_epsilon(1),

which fails by choosing epsilon small and then k large. This proves the
stated sparse real min-plus exclusion, at author standing; no independent verification tier is claimed.

The conclusion excludes a representation format. It does not say that the
two test selector automata were weak, that every proper function has positive
linear growth, or that a growing finite orbit segment proves divergence.
The positive linear lower rate here comes specifically from min-plus
properness forcing every accessible/coaccessible cycle positive.

The 3x-1 and 5x+1 controls are not obtained by silently reusing (S) or the
U/W constants. The argument uses the multiplier 3, the exact +1 affine
residue and the explicitly verified growth blocks. It proves no assertion
about those other maps. Bounded 3x-1 cycles remain compatible with the
original weak-proper consumer, and a 5x+1 divergence claim is absent.


## Finite evidence

The checker exhausts all 256 two-state Boolean digit pairs (147 nonkilling, 98 of these strongly connected), checks principal-row transport on 22 nonkilling three-state samples, and tests all 365 finite-on-every-word two-state support presentations. It checks 46,609 aligning-image identities. It also constructs 72 positive-integer endpoint comparisons with three prescribed low words, verifies every parity step, and checks twelve exact swap identities. These finite checks do not prove the asymptotic common-rate or smoothing lemmas.

Related support pitfalls are recorded in [[theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_index|the selector counterexamples]]. The argument here uses an arbitrary fixed parity prefix and the canonical consumer. It does not assert that this prefix respects a different guarded or modulo-three rewrite subsystem.
