---
name: theory/models_computation/L9571_formal_rational_descent_domains/_proof
desc: "Fixed rational completion descents have nowhere-dense formal domains among predecessorless sources, including the no-triples sublanguage."
tags: []
sources: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:18:16Z
---

# theory/models_computation/L9571_formal_rational_descent_domains/_proof

***

Put p=243, q=128, a=106, R=p-q=115, r=p/q and s=q/p.
The normalized binary grammar is q g'=p g+a+epsilon with epsilon in {0,1}
and native guards g=18,87 modulo q. Its actual shortcut anchors are
x=36g+31. Formal sources are distinguished from the ordinary integers.
For an actual chain, its real completion is C=lim r^(-i)g_i and

    g_i=C r^i-f_i,
    f_i=106/115+(1/243) sum_(t>=0) epsilon_(i+t) s^t.

Thus f_i lies in [106/115,107/115]. This identity defines the
completion used below; it does not assign a real order to formal sources.

## Formal sources and bounded carries

Let Zhat be the profinite integers. The formal source space is

    X = { z in Zhat : z_2 in K },

K the 2-adic set of g whose T-orbit, T(g) = (243g+106+eps(g))/128, keeps
g mod 128 in the two guard classes {GUARD_0, GUARD_1} (code eps(g)). X is
compact; an ordinary positive integer source of an infinite chain is a point
of X on the diagonal Z. The shift sigma(z) = (243z+106+eps_0(z))/128 is
continuous and injective on X: sigma(z) = sigma(z') gives 243(z-z') in
{-1,0,1}, impossible in Z_3 unless z = z'. Its image

    sigma X = X intersect { z : z mod 243 in P },
    P = {106/128, 107/128} mod 243,

is clopen: the sources with a predecessor. A least positive source of an
infinite chain, if any exists, lies in X \ sigma X, since a predecessor of a
positive g is a smaller positive source.

An operation of reduced ratio kappa = u/v in (0,1), delay j >= 0 with
kappa r^j < 1, applied to the chain from g_j, seeks a chain w with completion
kappa C r^j. Put e_i = v w_i - u g_{j+i}. The bounded real shadows give

    128 e' = 243 e + 106(v-u) + v eta - u eps,                     (R.1)
    e in E = Z cap [(106u-107v)/115, (107u-106v)/115].             (R.2)

(R.2) holds for every actual pair of chains: e = u f^eps - v f^eta with both
tails in [106/115, 107/115]. Write D_(kappa,j) for the set of z in X admitting
an infinite run: integers e_i in E, eta_i in {0,1}, w_i = (u g_{j+i}+e_i)/v in
Zhat. An actual positive chain g with kappa C r^j the completion of a positive
chain has its source in D_(kappa,j). Positivity and strict descent concern actual positive chains only; a
profinite point has no order. A palette argument would need every possible
least ordinary source to lie in the union of these domains.

**Determinism.** |E| <= (u+v)/115 + 1 < v, and e_i = -u g_{j+i} mod v. So e_i
is the unique element of E in a residue class fixed by z; eta_i is fixed by
(R.1). D_(kappa,j) is closed, and forward invariant: z in D implies sigma z in
D_(kappa,j) with the shifted run.

**Locality.** Write v = 2^a2 3^b3 v'', gcd(v'',6) = 1, t2 = ceil(a2/7),
t3 = ceil(b3/5). g_i mod 2^a2 depends on eps_i..eps_(i+t2-1) (future); g_i mod
3^b3 depends only on eps_(i-t3)..eps_(i-1) once i >= t3 (each step multiplies
the 3-adic dependence on the earlier value by 243); g_i mod v'' depends on z
mod v'' and on the whole past word through the affine permutations
A_e(rho) = (243 rho+106+e)/128 of Z/v''.

**Tail identity.** For every run, with F(x) = sum_t x_t r^(-t),

    u F(eps) - v F(eta) = 243 e_0 + 106*243 (v-u)/115.             (R.3)

Proof: the unique bounded solution of (R.1) is
e_i = -(1/243) sum_t (106(v-u) + v eta_(i+t) - u eps_(i+t)) r^(-t).

## Formal-domain statement

**Theorem R.** For every rational kappa in (0,1) and every delay j >= 0 with
kappa r^j < 1, D_(kappa,j) cap (X \ sigma X) has empty interior in X \ sigma X.
Hence for any countable palette the union of these domains is meagre in the
open set X \ sigma X; for a finite palette its complement is open and dense
there. No countable palette covers the open predecessorless formal space.
This does not imply disjointness from the ordinary positive integers.

## Proof

Basic open sets of X are B = {z in X : z = z* mod M}. Refine such a set
to fix a complete finite code prefix and the residue modulo v whenever
needed below. For every code continuation beyond the fixed prefix and
every choice of the residues
not fixed by M, B contains a point (CRT: the 2-adic coordinate is set by the
code, the odd coordinates are free).

*Step 0 (delays).* If D_(kappa,j) contains a nonempty open subset W of
X \ sigma X, then D_(kappa,0) contains sigma^j W, which is open in X: sigma
maps a basic set to a basic set (code shifted; 3-adic ball of radius 3^(-c)
mapped onto a ball of radius 3^(-c-5); other odd coordinates permuted). So it
suffices to show: (i) D_(kappa,0) has empty interior in X unless
kappa = r^(-m); (ii) D_(r^(-m),0) lies in sigma^m X; then (iii) handles the
delay.

*Lemma A (an odd part prime to 6 kills interior).* Suppose v'' >= 5 and
D = D_(kappa,0) contains a basic open B. Fix a future word phi of length t2
(fixes g_i mod 2^a2) and a past word tau of length t3 (fixes g_i mod 3^b3).
Over all words pi, the points of B with code (prefix)(pi)(tau)(phi)... reach,
at the time i after tau, the residue g_i mod v'' = A_tau A_pi (rho_B). The
maps A_0, A_1 generate a finite group containing A_0^(-1)A_1 = translation by
1/243, hence all translations; in a finite group the generated semigroup is
the group. So all v'' residues occur with one fixed class mod 2^a2 3^b3. Each
needs its own e in E in a fixed class mod 2^a2 3^b3; E has at most
2v''/115 + 1 < v'' such elements, since u+v < 2v. Contradiction.

*Lemma B (pure 2^a2 3^b3 denominators).* Suppose v = 2^a2 3^b3 and D contains a
basic open B with code prefix of length n. For i >= t3, e_i and then eta_i are
functions of eps_(i-t3)..eps_(i+t2): a two-sided sliding block code. e_0, hence
the right side of (R.3), depends only on the first t2 symbols and the fixed
residues. Take z in B with a long zero sea after the prefix: inside it the
output is a constant eta*. Flip one symbol eps_N = 1 deep in the sea (z' in B).
The outputs change only on [N-t2, N+t3], and (R.3) gives

    u r^(-N) = v sum_(t in [N-t2, N+t3]) (eta'_t - eta*) r^(-t).

eta* = 1 makes the right side <= 0; so eta* = 0 and kappa = sum_(s in S) r^s
for a nonempty finite set S of integers.
*Stripping lemma:* v_2(r^s) = -7s, so a finite sum sum c_s r^s with c_s in
{0,1,2} has 2-adic valuation v_2(c_top) - 7 s_top; a sum of distinct powers has
valuation in 7Z. Comparing tops and cancelling inductively, sum c_s r^s equals
a sum of distinct powers only if no c_s = 2; in particular S is unique.
If |S| >= 2, pick s1 > s2 in S, d = s1 - s2, and flip the two sea positions N
and N+d. The same identity gives sum_(S) r^s + sum_(S) r^(s-d) = sum of
distinct powers of r; the left side has coefficient 2 at r^(s2), contradicting
the stripping lemma. Hence S = {s}, kappa = r^s, and kappa < 1 gives s = -m,
m >= 1.

*Lemma C (backward shifts need a past).* For kappa = r^(-m), u = 128^m,
v = 243^m. With B_i = sum_(t<m) 243^(m-1-t) 128^t (106+eps_(i+t)), one has
128^m g_(i+m) = 243^m g_i + B_i, so h_i := w_(i+m) - g_i =
(e_(i+m) + B_i)/243^m. It lies in Zhat, hence in Z_3, so h_i is a rational
integer. It satisfies 128 h_(i+1) = 243 h_i + (eta_(i+m) - eps_i) and is
bounded, so |h_i| <= 1/115 and h_i = 0. Then z = g_0 = w_m = sigma^m(w_0) with
w_0 in X: D_(r^(-m),0) lies in sigma^m X.

*Conclusion.* By Lemmas A-B, interior of D_(kappa,0) in X forces
kappa = r^(-m). With a delay j and kappa r^j < 1, m > j. Then
sigma^j W lies in sigma^m X; injectivity of sigma gives W in
sigma^(m-j) X, inside sigma X, contradicting W in X \ sigma X. Countable
unions of closed nowhere-dense sets are meagre (Baire on the open, hence
locally compact, set X \ sigma X). QED.

## Ordinary-integer scope

- It concerns operations with one fixed rational completion ratio mapping
  the normalized binary grammar chains to the normalized binary grammar chains with bounded carries. Every actual such
  operation has carries in E, so restricting to E loses nothing for actual
  sources. Ratio-changing (non-autonomous), irrational or profile-changing
  maps (output in another grammar) are outside it.
- It does not show that an actual least source avoids every domain: a single
  integer may lie in a nowhere-dense set. An actual-source coverage proof must do more than cover a formal
  open cylinder. The theorem does not classify or prohibit arguments using
  the arithmetic of the ordinary integer diagonal.


## Overlap-free sources and the relative extension

For a formal code put F(epsilon)=sum epsilon_t s^t. Its real shadow is
f=a/R+F/p. The first-digit images overlap at F in [1,q/R], equivalently
f in [25873,25886]/27945. Outside this overlap the next digit is unique.

Let Y be the two-sided binary shift forbidding 000 and 111, with its
one-sided version for sources. Prefix-count domination gives

    epsilon_0=0: F <= (s+s^2)/(1-s^3)=11539584/12251755 < 1,
    epsilon_0=1: F >= 1/(1-s^3)=14348907/12251755 > q/R.

After an initial zero, 110110... maximizes every prefix count of ones
under the no-111 rule; summation by parts gives the first bound.
Complementation gives the second. Both strict margins in F equal
712171/12251755. Every shift of every Y-code therefore avoids the overlap.

Y contains every concatenation of 01 and 10. A selector containing all
binary words gives at least 2^(m/2) distinct factors of every even length
m. There are uncountably many real shadows: outside the overlap the
digit is unique at every iterate, so different codes give different shadows.
Every finite word has a positive source modulo q^n, with all native
seven-step parities replayed by the tests.

This refutes "overlap avoidance makes the trapped set finite or of low
complexity", not GE_bin. Flatto--Lagarias--Pollington (1995), Theorem 3.2, uses a finite invariant
real set to force periodic coding. Its one-interval Theorem 3.4 has no
such applicability to this two-interval survivor, which contains Y's
uncountable shadows. No two-interval extension of that result is a premise.

Checks reconstruct all 1216 no-triples words through length 12 and 840
cyclic no-triples words at lengths 2--12. Arbitrary-tail enclosures certify
avoidance at the first 1,2,3,4,5 positions of respectively
232,418,744,1306,2298 words of length 8,9,10,11,12. Their last seven
positions are deliberately unclassified. These are finite certificates.

## Integer affine filters on the no-triples language

Try to exploit the restricted language in the descent operation. Suppose
finitely supported integers c_i and an integer d satisfy

    eta_j=d+sum_i c_i epsilon_(j+i) in {0,1}

for every epsilon in Y. Apart from constant outputs, the only possibilities
are a coordinate, its complement, three consecutive coordinates minus
one, or two minus three consecutive coordinates.

**Proof.** Restrict to arbitrary 01/10 pairs aligned at even sites. Their
independent pair bits give sum_j |c_(2j)-c_(2j+1)|<=1. The other
alignment gives sum_j |c_(2j-1)-c_(2j)|<=1. Hence total variation of
the coefficient sequence extended by zero is at most two. A nonzero integer
sequence with this bound is one contiguous block of +1 or -1. For a
block of length k, allowed words have between floor(k/3) and
k-floor(k/3) ones; the range width k-2 floor(k/3) is one exactly at
k=1,3 and is greater otherwise. This proves the list.

For a native integer filter w=F(S)g+c with eta=F(S)epsilon+d, the
constant must obey

    c=[106(F(1)-1)-d]/115 in Z.                    (4.1)

The four cases give c=0,-213/115,213/115,-426/115. Constant outputs
give -106/115 or -107/115. Only the positive coordinate shift survives
the native lattice. Forward shifts have ratio r^h>=1; backward shifts
need predecessors. Thus no uniform contracting integer polynomial filter
on Y exists. This is all-degree, not extrapolation from a search.

An independent exhaustive check of 6560 nonzero ternary coefficient vectors
of lengths at most eight, last coefficient nonzero, finds exactly 28
affine binary filters. Only the eight coordinate shifts have integer c.
The tempting three-bit count fails precisely at the native lattice.

## Local rigidity and the relative formal theorem

Polynomial classification alone does not rule out nonlinear local output
rules. The next argument repairs that gap.

**Local weighted-sum rigidity.** Let Phi:Y->{0,1}^Z be a finite two-sided
local rule. Suppose every pair differing only finitely obeys

    sum_i (Phi(epsilon')_i-Phi(epsilon)_i) r^(-i)
       = kappa sum_i (epsilon'_i-epsilon_i) r^(-i).             (4.2)

Then Phi is one of the four affine forms above or is constant.

All concatenations of U=00101 and V=01101 lie in Y. Changing one U to
V changes one digit. Equation (4.2) therefore writes kappa=F(r) for a
finite Laurent polynomial F with coefficients in {-1,0,1}. For any legal
change in at most three adjacent sites, (4.2) says that the Laurent
polynomial with coefficients Delta Phi-F(S)Delta epsilon vanishes at
p/q. Its coefficients have absolute value at most four. A nonzero integer
polynomial vanishing at p/q must have leading coefficient divisible by
q=128. Clearing negative powers gives a contradiction. Thus every such
move satisfies Delta Phi=F(S)Delta epsilon coefficient by coefficient.

Any two Y-configurations equal outside a finite interval can be joined by
these three-site moves. The bridge fact is finite: between any allowed
two-bit left and right boundaries there is a legal two-bit connector.
The checker retains all 16 cases. Sweep a splice from left to right,
using the target left prefix, a two-bit connector, and the original right
suffix. Consecutive splices differ at most in three sites. Start and end
outside the differing interval using the unchanged connector. This proves
connectivity with fixed far exterior.

Phi(epsilon)-F(S)epsilon is consequently constant on each homoclinic
class. Such a class is dense in Y by the same bridge fact, and the
difference is local. It is the constant integer d on all of Y. The
integer-filter classification above applies. No linearity of Phi was assumed.

**Theorem R_Y.** Set X_Y={z in X: code(z) in Y}, with the one-sided
no-triples condition, and retain the domains D_(kappa,j) above, whose output may
use the full binary grammar. If kappa r^j<1, then

    D_(kappa,j) intersect (X_Y minus sigma X)

has empty relative interior in X_Y minus sigma X. Finite unions have
open dense complement; countable unions are meagre.

**Proof.** Suppose a nonempty relative cylinder B is covered, and write
v=2^a0 3^b0 v'', gcd(v'',6)=1. If v''>1, concatenate the legal blocks
U,V between fixed compatible connectors. Modulo v'' they have multiplier
p^5/q^5 and

    T_U^(-1)T_V(z)=z+q/p^2 mod v''.

This is a unit translation. Their finite permutation semigroup is a group
and is transitive. Keep long fixed past/future connectors to fix
g_i mod 2^a0 3^b0. All v'' other residues occur, whereas E has fewer
than v'' entries in that fixed class. This contradicts coverage as in
Theorem R's Lemma A. The new exact tests check the translation and
transitivity for all 99 coprime-to-six moduli between 5 and 300; the
finite-group proof is uniform in v''.

For v''=1, after the ternary transient the output is a finite local rule
Phi on Y. Every allowed context can be placed far into B. Finite changes
far beyond B's fixed prefix leave e_0 fixed. The bounded-carry tail
identity yields (4.2), so local rigidity applies.

For the resulting F, write w_i-F(S)g_i after enough initial indices to
make any negative shifts legal. Since F(r)=kappa, the coefficient of
g_i cancels. What remains is a bounded rational combination of carries
and finite affine offsets. It is also profinitely integral, hence is a
rational integer. Its recurrence has the unique bounded solution c in
(4.1). Every case except Phi=shift^h, kappa=r^h, is eliminated. Since
kappa<1, h=-m<0. The backward-shift lemma of Theorem R gives
sigma^j(z) in sigma^m X. The condition m>j and injectivity of sigma
give z in sigma X, contradicting B's predecessorless restriction.
Closedness and Baire finish the union assertions. QED.

The tail comparisons fix the initial odd residues and a sufficiently long
initial code, hence e_0. Locality makes the output change finitely
supported; no equality of whole real completions is assumed. The bridge
table and coefficient-four bound are reconstructed by the local-rigidity evidence;
the sweep proof supplies all lengths.

**Still open:** R_Y does not separate a positive integer from a meagre
domain union. Source-dependent operations without finite local rules,
different output grammars, or nonconstant/irrational completion ratios are
outside its scope. The no-triples integer subproblem itself is unresolved.

The relevant published single-interval result is read at its own hypotheses in [[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|the fractional-parts source]].

The relative delay step uses openness of sigma on the no-triples source
space. On each fixed prefix cylinder its image is the allowed tail
cylinder intersected with the clopen predecessor residue. Applying the
undelayed relative argument to that image is therefore legitimate.

The proofs are obstructions to formal open-cylinder coverage. A meagre
union can contain every ordinary integer under consideration. An argument
selecting an actual source using additional arithmetic, a different output
grammar, or a variable output clock is outside the conclusion. The
3x-1 and 5x+1 control cycles are not excluded by either formal theorem.
