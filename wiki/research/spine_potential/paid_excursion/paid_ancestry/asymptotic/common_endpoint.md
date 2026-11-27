---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint
desc: "A conditional primitive-return requirement, an exactly admitted tall-excursion family, and the paid but insufficient live-chain cover."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint

***

The global mixed supplier remains open. These author arguments refine
the actual native input needed by the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/ordinary_tail|common-endpoint tail test]].
They provide no proof or refutation of L529 and no strictly weaker
classification of a hard step.

## A primitive return forced by the supplier

For integer X>=2 let E(X) be the largest odd count of any positive
native primitive path ending at y<=X at its first arrival there;
put E(X)=0 if there is none. Its start a satisfies a<y, by positive
carry and terminal coefficient greater than one. There are finitely
many pairs(a,y), and the deterministic orbit gives at most one first
arrival for each pair. Thus E(X) is a finite integer. This observation
supplies no effective upper bound or procedure deciding non-arrivals.

For each live ancestor n of z<=X choose its first arrival at z. The
shortened word is still live and has no repeated state: a repeat
would trap the orbit in a cycle which either already contained z or
could never first reach it later. The
[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|unique primitive factorization]]
has strictly increasing boundary states, all at most z. Hence, for
this same word,

    h(n,z)<=N(n,z) E(X)<=D(z) E(X).

Each distinct ancestor supplies a different first-arrival word. The
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|complete cylinder multiplicity bound]]
therefore yields, including the empty word,

    A(z)<=H_(D(z)E(X))(z)<=(D(z) E(X)+1)^3.              (1)

This does not use a disjoint sum of ancestor sets or exclude a periodic
future of z. First arrival is the distinctness condition actually used.

Assume the GLOBAL mixed supplier at C>=1 and q=8/5. Since its complete
payments are at most z+1, it gives q^D(z)<=C(z+1). Put

    L_X=floor(log(C(X+1))/log q),
    kappa=2log(q)/(3log3).

At the least endpoints c_r<X=27^r, the
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|forced native population]]
gives A(c_r)>=X^kappa/C for sufficiently large r. Substitution in(1)
forces

    E(X)>=((X^kappa/C)^(1/3)-1)/L_X.                   (2)

Thus the supplier requires actual primitive first-arrival segments
with odd count at least a constant times X^(kappa/3)/log X. A bound
E(X)=O(X^delta) with delta<kappa/3, or even
E(X)=o(X^(kappa/3)/log X), would contradict it. Such a bound is
OPEN. The non-native density counterprofile supplies no such paths.
The primitive cut does not transfer an individual source constant C_m:
only the explicitly global supplier authorizes the uniform rank bound.

The eleven finite optima check the entire primitive decomposition and
the addition of odd counts. Original31 has one primitive word with
35 odd inputs, length55, endpoint46 and peak4616. The original63728127
at horizon375 has a first primitive segment of length369 and odd count233 ending
at78255547, with peak483308017730. These are finite native controls,
not instances of the conditionally required large population.

## A linear interior-height bound is false even with prefix price one

The following exactly admitted family refutes any assertion that a
finite primitive path with full prefix price C=1 has its interior
bounded by a universal constant times its endpoint.

Choose h>=2 such that, with t=floor(log2(3^h)),

    1<3^h/2^t<=3/2,       e=t-h>=1,       P=3^h.

There are infinitely many choices. If h fails the upper inequality,
h+1 satisfies it: its normalized ratio is three quarters of the
previous ratio in(3/2,2). Let r be the representative in[1,2^e-1]
with P r=1 mod2^e, and define

    A=2^e+r,       m=2^h A-1,       z=(P A-1)/2^e.       (3)

Since A is odd, the first h actual steps from m are odd. Their last
state is P A-1, divisible by2^e, so the next e actual steps are even.
The admitted word is1^h 0^e and its peak is exactly2^e z. Every
proper nonempty prefix coefficient is larger than the terminal
coefficient in(1,3/2), so the whole word is primitive.

It is a first arrival. The original is below z by positive carry.
The first odd state exceeds z, because2^e times their difference is

    A(3*2^(t-1)-P)-(2^e-1)>0.

The positive integer in parentheses is at least one and A>2^e.
Later odd states are larger, and intermediate even states are2^k z
for k>=1. All states are distinct.

For every original prefix j, N_j<=h and x_j>=m. Thus its full price
is paid at the unchanged original:

    (8/5)^N_j<2^h<=m+1<=x_j+1.                         (4)

Yet peak/z=2^e is unbounded. At h=7 the original is2431, the endpoint
2597 and peak41552. At h=40 the ratio is8388608. The formula, rather
than a fit to finite data, proves the all-constant failure. More
precisely P<z<2P and2^e>=(2/3)(3/2)^h. For
beta=log(3/2)/log3,

    peak >= (2/3) 2^(-beta) z^(1+beta),
    1+beta=2-log2/log3>1.

Even a height upper exponent below1+beta cannot follow from the
finite C=1 prefix hypothesis alone.

This changes m with h and proves no infinite ordinary admission.
Indeed m>2^t: the full prefix lies inside its original binary precision.
Its length is O(log z), so it does not refute the return-length input
needed in(2), the global mixed supplier, or the source-price assertion.
The repair must control admitted primitive return length directly.
The existing conditional polynomial height envelope remains valid but
insufficient. Even a linear height ceiling, if it were true, would
give only exponent39/40 by the L6000 census, above kappa/3. Sharpening
that envelope within the same census argument cannot supply(2).

## What a complete paid live-chain cover gives

[[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_index|L9032 charges every failed link between consecutive selected visits]]
to a distinct first relative coefficient dip. For B bad links at
selected times i_0<...<i_s, it proves, when B>0,

    sum_(bad k) m/x_(i_k)<=sum_(bad k) 1/lambda_(i_k)
       <2(Gamma_(i_s)-Gamma_(i_0)),
    B<(2X/m)(Gamma_(i_s)-Gamma_(i_0))

if selected states are below X. Every selected visit lies in one of
B+1 contiguous native live chains. The original and both boundary
terms are paid; the first-selected-endpoint shortcut is not used.
For a nonrepeating prefix this is at most the linear height bound
B<2X(B_m-m)/m, with B_m from L6000 at the same original.

The lost mass is therefore controlled only with reciprocal weights.
A large coefficient makes its marker cheap. The estimate can permit
B=s, giving only singleton chains. It does not supply B=o(s), nor
does a long valid chain itself give an exponential ancestry price.
For a fixed original, a finite weighted sum is compatible with
X_j^gamma bad links at geometric scales X_j=3^j, because
sum_j X_j^(gamma-1) converges for
gamma=log(500/483)/log3<1. This numerical compatibility does not invent
native paths; it identifies why the inequality does not contradict
L9026's selected-visit exponent.

At original11 the selected states17 and20 require a cut, with charge4/9.
At original63728127,H375 the four-aligned list has94 visits and65 bad
links, hence66 chains by this rule, the longest with3 visits. These
tests retain every interval; optimality of the cover is not asserted.
No phase-corrector evaluation, selected mu0 correction or complete
R_W,O_W payment is canceled by this new inequality.

The two unresolved inputs are a sufficiently small bound on actual
admitted primitive return length, or a sharper unweighted loss bound
on the actual selected visits. Neither generic Haar moments nor the
non-native stopping profile supplies them. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/_index|re-runnable exact checks]]
retain all eleven original optima, nine formula-family members
through h=320, and the native sign and multiplier controls. No larger
ancestry census or independent verification is claimed.
