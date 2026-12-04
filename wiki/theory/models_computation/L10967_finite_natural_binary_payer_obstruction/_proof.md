---
name: theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_proof
title: "No finite natural binary payer — argument"
desc: "Capped degree layers, residue-preserving junction edits, exact rational strips and shrinking-density telescoping."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# No finite natural binary payer — argument

***

## Statement and premises

Let U be the odd positive integers not divisible by three, and put
S(n)=oddpart(3n+1). There is no finite nonnegative-integer binary matrix
series f(w)=alpha M_w beta, evaluated on canonical LSB-first words, with
f(1)=0 and

    f(n) >= f(S(n))+1                 (n in U, n>1).

This is an author-recorded argument, with no independent examination or
formal verification. Its retained inputs and reading limits are:

1. L10956: payment forces uniform polynomial growth of the trimmed,
   ordinary-gated natural representation. This is an author result,
   dependent on L10954; its independent scrutiny remains outstanding.
2. Weber–Seidl, *On the degree of ambiguity of finite automata*, TCS 88
   (1991), Theorem 4.2 and the IDA_d definition, pp.337–338. The published
   criterion supplies integer polynomial degrees and their pumping lower
   bounds. The distinct-state requirement is retained. The [source card](../../../../library/weber_seidl_1991_degree_ambiguity/_index.md)
   records the checked statements and constructive direction. The converse
   is imported, not independently reconstructed.
3. L10963's neutral-edit estimate and finite additive-basis consequence
   of Kneser's theorem. The latter imports DeVos, *A Short Proof of Kneser's
   Addition Theorem for Abelian Groups*, 2014, Theorem 1,
   DOI 10.1007/978-1-4939-1601-6_3. Its use is stated explicitly below.
4. L10964's finite-monoid rigid-language confinement. Its elementary
   automaton argument is summarized below; the fixed-family ancestor theorem
   of L10964 is not needed here.

The argument uses a single periodic run and a bounded junction edit.
It requires no uniform-overhead assertion for unedited adaptive ancestors;
that auxiliary assertion is not proved here.

## 1. Re-layering by capped entry degree

Absorb the regular predicate “canonical odd unit greater than one” into
the reader and trim. On that predicate the value is unchanged; off it the
value is zero. Let

    A_ij(L)=max_{|w|<=L} (M_w)_ij.

For each reachable pair, the published ambiguity criterion gives an integer
d(i,j)>=0 with A_ij(L)=Theta((L+1)^d(i,j)); unreachable pairs are ignored.
Here and throughout this statement is about **length caps**. An entry can
vanish on an entire exact-length congruence class. A two-state swap matrix
already does so at odd lengths.

To apply the criterion to weighted matrices, use L10956's recurring-weight
conclusion: every recurring edge has weight one. All other weighted edges
cross the component DAG, so each accepting path uses at most a fixed number
of them. Replacing their positive weights by one changes path counts by
bounded multiplicative factors. The criterion applies also with any chosen
entry as initial/final states. Its IDA pumping family gives the lower bound
on caps, not merely a claim that an integer upper degree exists.

Concatenating words maximizing two entries at cap L gives

    A_pj(2L) >= A_pi(L) A_ij(L).

Consequently d(p,j)>=d(p,i)+d(i,j). Define

    lambda(s)=max_{p:alpha_p>0, p reaches s} d(p,s).

Then every nonzero transition goes from a weakly smaller to a weakly larger
lambda, and

    (M_w)_ij <= C(1+|w|)^(lambda(j)-lambda(i))

whenever i reaches j. Group states of equal lambda into layers. Their
diagonal products are bounded integer matrices, hence form a finite
monoid. Since lambda cannot decrease, no path leaves a layer and returns;
these diagonal products are the products of the diagonal letter blocks.

Let k=max_s lambda(s). Trimness gives a fixed positive terminal collar
from every state, so k is exactly the capped scalar growth degree. With

    G(L)=max{f(n):1<n<2^L, n in U},

we have G(L)=O((L+1)^k) and a positive degree-k limsup (indeed the pumping
lower bound gives G(L)>=c L^k for all large L). Unbounded literal unit
chains show k>=1 under payment. One such family is 2^(2r+1)-1, with at least
2r valuation-one odd edges before its first possible halt.

Refine the simultaneous diagonal product morphism by the finite residue tag

    sigma(w)=(val_2(w) mod3, 2^|w| mod3),
    (r,p)*(s,q)=(r+p*s mod3, p*q mod3).

It is a morphism because val_2(uv)=val_2(u)+2^|u| val_2(v). The tag has at
most six values. Write phi for the product of the diagonal morphism and
sigma, and K for the size of its finite image. This imposes no new
hypothesis on f; it merely narrows the allowed edits. It changes none of
the entry-degree bounds or the scalar readout. In particular,
phi(u)=phi(v) implies val_2(u)=val_2(v) mod3.

If equal-width words u,v satisfy phi(u)=phi(v),
then E=M_u-M_v has zero diagonal blocks. For fixed width at most b,

    |f(pus)-f(pvs)| <= C_b(1+|pus|)^(k-1).             (1)

Indeed every term in alpha M_p E M_s beta has a strict layer crossing in
E. The degrees of its other factors sum to at most k-1. The estimate is
uniform in p,s; h disjoint replacements cost at most h times its bound.

## 2. Rigid words, junctions and the short-run alternative

A word is rigid if it is the sole word of its length with its phi-product.
Rigid words form a factorial language and there are at most K at each
length. Its finite automaton keeps the current product m and the set S of
products of all different words of the same length. On letter d it sends

    (m,S) -> (m phi(d), S phi(0) union S phi(1) union {m phi(1-d)}).

Acceptance is m not in S; rejection persists. In the accessible accepting
graph a cyclic component is a simple cycle: two different same-length
return choices would give arbitrarily many accepted words at one length.
An accepting path cannot visit two cyclic components, since trading their
repetitions also gives arbitrarily many words at the same length. Thus,
for constants l0,C, every sufficiently long rigid word lies in one of
finitely many x v^t y families with collars of length at most C. The
primitive period is at most K, since factoriality puts all its rotations
among the at-most-K rigid words at large lengths.

Choose a fixed W larger than l0+2C+4K+4. A p-run means an interval on which
the word is p-periodic, p<=K; it need only be maximal at the endpoint being
used. A run of length at least 4W with upper endpoint b and

    b+W < length(word)

has a nonrigid width-2W junction window [b-W,b+W). If that window were
rigid, its periodic middle would have some period q<=K and would overlap
the old run by more than p+q bits. Fine–Wilf makes the two periodic words
agree with a common period on the overlap and hence on their continuations.
The old p-periodicity would extend beyond b, a contradiction. The strict
inequality above keeps the canonical high bit outside the edited window.
The run length keeps the canonical low bit outside it too.

Here is the small-run alternative with its quantifiers made explicit.
For any Q>=4W, if the word has no period-at-most-K interval of length Q,
then every interval of length Q+2C+2W+4 contains a nonrigid width-2W
window. Otherwise the periodic middles of all successive width-2W windows
overlap by more than 2K bits. Fine–Wilf glues them into one periodic
interval of length at least Q. Taking disjoint intervals gives at least

    length(word)/(Q+O(1))-O(1)

disjoint editable windows, all of the same fixed width. Only a bounded
number is discarded to protect the two canonical end bits.

## 3. Exact periodic regions of ordinary ancestors

Suppose an interval [a,a+l) in the binary word of y consists of full copies
of a p-bit pattern v, with l a multiple of p. Let

    beta=val(v)/(2^p-1), H=y>>(a+l), U=H+beta.

Then

    y=N_low+2^a beta(2^l-1)+2^(a+l)H,
    m/2^(A+a)=2^l U/3^D-beta/3^D+epsilon              (2)

for every literal depth-D inverse

    m=(2^A y-c)/3^D.

Here 0<=N_low<2^a and

    epsilon=N_low/(3^D 2^a)-c/(3^D 2^(A+a)).

The inverse offset satisfies
c/(3^D 2^A)<=2^(-D)-3^(-D), since every valuation is at least one.
Thus the perturbation in (2), including -beta/3^D, has uniformly bounded
absolute value (a bound of two is more than sufficient).

For fixed D,p the reduced odd denominator q of x=U/3^D is bounded,
independent of the upper word H. Also x>0: a zero pattern with H=0
would put the entire canonical high part of y equal to zero. Write
T=A+a and eta=-beta/3^D+epsilon, so |eta|<=2. Choose an integer J>=3
with 2^J>4q. If q>1 and l>=J, then

    floor(m/2^(T+J)) = floor(2^(l-J)*x).               (2a)

Indeed the fractional part of 2^(l-J)*x lies between 1/q and 1-1/q,
since q is odd and reduced. The perturbation eta/2^J has absolute value
strictly less than 1/q, so it cannot change that floor. This is an exact
quotient equality. The lowest l-J bits on its
right are a segment of the purely periodic fractional binary word of x,
with primitive period ord_q(2), reversed under the LSB convention.

The canonical top must also be protected. Since x>=1/q, for l>=2J,

    m/2^T >= 2^l/q-2 > 2^(l-J).

Thus the interval [T+J,T+l-J) lies strictly between the two canonical
end bits. It has length l-2J and inherits the stated periodic word. Both
discarded strips have uniformly bounded width because q is bounded. No
digit-distribution or normality assertion is used.

If q=1, x is a positive integer and
floor(m/2^T)=2^l*x+floor(eta), with floor(eta) in {-2,-1,0,1,2}.
Bits at offsets J through l-J-1 are consequently all zero or all one;
J>=3 and l>=2J again keep this constant strip inside the canonical word.
The distinction is essential: an assertion that the actual bits always
equal the fractional digits outside bounded end strips is false. For every l>=2,

    y=9*2^l-1, m=(2y-1)/3=6*2^l-1

are ordinary units and m->y is a literal edge. U/3=3, but bits [1,l+1) of
m are all ones. The correction preserves exactly the period information
used below.

The 3-part of q is 3^max(0,D-v_3(U)). When that exponent is H0>=1,

    ord_q(2) is divisible by 2*3^(H0-1).                (3)

There are only finitely many possible denominators for bounded D and p<=K.
All periodic-strip bounds and all period upper bounds are therefore uniform.

## 4. A long run can be regularized at bounded cost

We prove the following uniform statement. There are constants B0,C0,b2,
rho0>0 and J0, depending only on the reader, such that any sufficiently
long run of period at most K in an ordinary unit y produces an ordinary
unit z with

    length(z)<=length(y)+C0,
    f(z)>=f(y)-B0(1+length(y))^(k-1),                  (4)

and an interior window of length at least length(run)-J0 in z in which
every width-b2 block is editable. The production uses bounded literal
inverse depth and at most one neutral edit. Payment is used only on the
literal inverse edges; the edited word is compared by (1).

Let [a,b) be the run, extended maximally upward with its period p<=K.
Keep b as that actual endpoint. First use l=p*floor((b-a)/p) in (2), so
fewer than K high run bits are omitted. Its positive U has denominator
dividing 2^p-1. If b lies within W+1 of the canonical high end, the remaining
upper word has at most W+K+1 bits. The numerator of U consequently has
bounded height, and v_3(U) has a fixed upper bound.

Otherwise section 2 gives the editable window [b-W,b+W), centered at the
actual endpoint b, not at the trimmed one. For this case use

    l=p*floor((b-W-a)/p),   P=b-W,   o=P-a-l in {0,...,p-1}

in (2). Only W+K run bits have been discarded. Removing a whole period
from the top multiplies U by 2^p, so this additional trimming preserves
v_3(U). A neutral replacement of the window, with numerical difference
delta, changes it exactly to

    U' = U + delta*2^o.                               (5)

Every difference is nonzero with |delta|<2^(2W), hence has bounded 3-adic
valuation. Let V>=2 bound these valuations and the near-top valuations;
an enlarged constant 4(W+K+2) suffices. If v_3(U)<=V, leave y unchanged.
If v_3(U)>V, make the junction edit. Equation (5) gives
v_3(U')=v_3(delta)<=V.

The residue tag is the guard: delta=0 mod3, so

    y'=y+delta*2^P = y mod3.

The edited interval excludes both canonical end bits. Thus y' has exactly
the same length, remains positive odd, exceeds one, and is an ordinary
unit. Its readout loses at most C_(2W)(1+length(y))^(k-1) by (1). No
payment comparison is asserted across the edit. This construction requires
neither a preparatory ordinary ancestor nor a comparison of different
post-division junctions.

Choose H0 with 2*3^(H0-1)>K. If h=v_3(U) (or v_3(U') after an edit), take

    D=max(1,h+H0) <= V+H0.

Then D-h>=H0. The depth can vary only over a fixed finite range; choosing
the larger common depth V+H0 would also work. Starting from the unchanged
or edited ordinary unit, take D ordinary unit ancestors with valuations
at most four.
Such an inverse always exists: the two integral candidates with valuations
1,3 or 2,4 have relation u'=4u+1, so they cannot both be divisible by
three; they exceed one whenever the starting unit does. Their total length
overhead is at most 4(V+H0), and every edge is literal. Payment raises f along
this path. Equation (3) now makes the output region's primitive period P
strictly larger than K. Its upper bound Pmax is fixed.

Take b2 larger than l0+2C+Pmax+K+2. A width-b2 word in this region cannot
be rigid: a rigid periodic middle of period at most K would overlap the
P-periodic region for more than P+K bits, forcing a smaller primitive
period by Fine–Wilf. Thus all such windows are editable. Choose disjoint
windows and discard the canonical endpoint strips; one fixed rho0>0
works. This proves (4) with all constants uniform in y and in the position
of its run.

## 5. Steering from a window whose editable density may decrease

Fix a width bound b and one neutral alternative for every editable word
of every allowed width. Let Delta be the finite set of nonzero numerical
differences, d=|Delta| and V1=max_delta v_3(delta). Write C1=d*3^V1 and
A0=max(1,V1). Suppose an interior interval of length l supplies at least
rho*l disjoint editable locations.

For q=3^t, t>V1, and P=ord_q(2)=2q/3, a fixed residue can occur as
delta*2^p mod q at at most

    C1*(l/P+1) <= 3*C1*l/q                            (6)

locations when q<=l. This estimate uses arbitrary bit positions, not an
assumed common block grid. For each fixed delta there are at most
3^V1 exponent classes modulo P giving a specified residue. The interval
contains at most l/P+1 representatives of each class.

Choose

    h=ceil(12*C1/rho)+1,
    q<=rho*l/(4h).

Deleting residues with fewer than h occurrences removes at most hq
locations. At least rho*l/2 survive. By (6) the set S of surviving residues
has |S|>=rho*q/(6*C1). Thus h>2q/|S union {0}|. The finite additive-basis
consequence of Kneser's theorem in L10963 says h(S union {0}) is the
subgroup generated by S. That subgroup contains 3^V1 Z/qZ, since every
element of S has valuation at most V1.

Every prescribed displacement divisible by 3^A0 modulo q can consequently
be made with at most h neutral edits. A repeated residue is assigned to
distinct original locations, available because it had at least h of them.
The locations are disjoint, so the integer changes add exactly. Canonical
end bits are untouched and the unit class modulo three is preserved.

The conditions hold, with constants depending only on the reader, whenever

    3^t <= c*rho^2*l.                                (7)

Taking the largest admissible power gives
t=log_3(rho^2*l)-O(1), once rho^2*l tends to infinity. Notice that (7)
is a **threshold**, not an assertion that one gets this steering from
arbitrary density at an arbitrary modulus.

To turn the residue into a literal shrinking ancestor, choose the first
A0-1 inverse valuations in {1,2,3,4} to give unit ancestors and the last
valuation in {1,2} for integrality, as in L10963. On the preserved residue
class modulo 3^A0 their affine formula is

    m=(2^J*y-c0)/3^A0.

For e=t-A0-1 prescribe the single residue

    y=(c0-3^A0)*2^(-J) mod 3^t.

It lies in the original class modulo 3^A0. Steering one original word to
it makes m=-1 mod 3^(e+1). Then

    n=2^e*(m+1)/3^e-1

is a positive odd unit and has exactly e valuation-one edges to m; the
preparatory ancestors finish its path to the edited y. The first A0-1
unit guards persist, and the last m is a unit by the imposed congruence.
For the applications below e=O(log length(y)), so all these values exceed
one uniformly once the lengths are large. In particular no shrinking
path is being extended through the halt.

If the starting z has length at most L+C0 and
f(z)>=G(L)-B0 L^(k-1), (1), payment, and the inverse size formula give

    G(L+C0-s) >= G(L)-B L^(k-1),
    B <= B0+C2/rho,
    s >= (log_2(3)-1)t-C3.                            (8)

The constants C2,C3 are fixed; h accounts for the entire edit loss.
The preparatory depth is A0, independent of t and rho. This proves the
shrinking-density form of the steering lemma, including its ordinary guards.

## 6. Telescoping and the dichotomy

For completeness, if a nondecreasing G satisfies

    G(L)-G(L-s_L) <= B_L L^(k-1),
    1<=s_L<=L,     B_L/s_L -> 0,

for all sufficiently large L, then G(L)=o(L^k). Given epsilon>0, iterate
L_(i+1)=L_i-s_(L_i) until the first value below a fixed threshold where
B_L<=epsilon*s_L. Every decrement costs at most
epsilon*s_(L_i)*L_start^(k-1); the sum of the s_(L_i) is at most L_start.
The bounded final value contributes O(1). Divide by L_start^k and then let
epsilon tend to zero. In this application s_L=O(log L), so its range
conditions hold for all sufficiently large L.

Now choose y attaining G(L), of actual length L'<=L. Every such choice has
L' tending to infinity, since a payer is unbounded. Set Q=sqrt(log(L'+2)).
For large L this exceeds the fixed run thresholds.

* If y has no period-at-most-K interval of length Q, section 2 gives
  rho>=c/(Q+O(1)) on a window l=L'-O(1). In (7), rho^2*l tends to infinity.
  Equation (8) has B=O(Q), s>=c4 log L'-O(log log L'), and B/s tends to zero.

* Otherwise section 4 gives a z satisfying (4), with a window
  l>=Q-J0 and density rho0 fixed. Equations (7)–(8) now have B bounded and
  s>=c5 log Q-O(1), tending to infinity. Subtract the fixed length overhead
  C0: the net shrink still tends to infinity and B/(s-C0) tends to zero.

Use the resulting net integer shrink on each cap L. Even if the maximizer
has length L'<L, it supplies an integer of length at most L minus that
shrink; the edit bound in L' is at most its corresponding bound in L.
All ratios tend to zero because L' tends to infinity. Section 6 therefore
gives G(L)=o(L^k), contradicting section 1. This proves the stated barrier
relative to its named inputs.

## Scope and verification

The conclusion excludes scalar finite natural binary payers, hence complete
paying cones for any readout in the finite natural closure supplied by
L10951. It does not decide feasibility of any finite row sample. It does not
exclude arbitrary well-founded orders, unbounded-memory readouts,
signed or cancelling series, or arbitrary ternary representations.
An unrestricted natural payer exists if and only if every positive integer
reaches 1: payment gives natural descent, and termination supplies the
remaining odd-step count. The representation barrier does not refute that
unrestricted statement or settle the Collatz conjecture.

Every inverse path is a literal path of one positive integer. The finite
residue tag protects the edited unit class, canonical ends are excluded
explicitly, and the final shrinking path retains all integrality and halt
guards. The rational numbers U and beta describe integer digit regions;
they are not proposed orbit points. Complete native 3x-1 and 5x+1 cycles
still obstruct every full well-founded rank by telescoping. This negative
representation result constructs no rank on either control map.

The [evidence](evidence/_index.md) reproduces exact junction, residue-tag,
moving-collar, sparse-steering and canonical-strip instances. They are
finite author checks, not a verification of this unbounded argument.
Independent scrutiny remains outstanding for the full statement, the
L10954/L10956 growth chain, the L10963/L10964 interfaces and the imported
published premises. No recognized open-problem consequence of this barrier
is established here.
