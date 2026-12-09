---
name: theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance/_proof
desc: "A closed uncountable set avoiding four nonidentity germ shapes, with identity entrances and ordinary integers kept separate."
tags: []
sources: []
created: "2026-10-29T12:08:54Z"
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance/_proof

***

## Standing and meaning of formal equality

This is an author-recorded theorem about 2-adic parity words. Formal
equality means equality of both coefficients in the affine expressions
in Y supplied by two finite native words. It is stronger than equality
at a single specialized Y. The words are synchronous from their germs,
not from arbitrary canonical heads.

Write O for an odd step and E for an even step. Every infinite binary
word is the native parity sequence of a unique 2-adic integer: a prefix
of length t fixes one residue modulo 2^t, by reversing the affine maps
and using the invertibility of 3 modulo powers of 2. These residues nest.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
The first four O letters give x=-1 mod16, hence Y=x+10=9 mod16.

## E-sum obstruction

Let o_t be the source odd count and define

    mu_t=3^o_t/2^t,
    S_t=sum_(i<t, source letter E) 2^i/3^o_i.

Direct substitution in the shifted coordinate gives

    x_t+1=mu_t*(Y-9+S_t).

For z_0=3^d*Y-c, let b_t and S'_t be its own odd count and E-sum.
Formal equality at clock t requires d+b_t=o_t and

    S'_t=(c-1)+3^d*(S_t-9).                         (1)

Both E-sums are nonnegative rational numbers, even though Y is 2-adic.
Keeping S_t<1/2 makes the right side negative for c=1 and every d;
for c=5,7 and d>=0; and for c=10 and d>=1. Apart from the excluded
identity germ, only c in {5,7,10} and d<0 remain.

## Control of all negative offsets

Use the integral relative state

    u*(z+1)=v*(x+1)+g,
    u=3^max(-e,0), v=3^max(e,0), e=d+b-o.

The initial state is (d,9*3^d+1-c) for d>=0 and
(d,9+(1-c)*3^(-d)) for d<0. Formal equality is exactly (e,g)=(0,0).
The donor bit equals the source bit plus g modulo 2. Direct substitution
shows that a source O cannot increase e<0. At e=-1 it gives

    (-1,g) -> (-1,3g/2)       if g is even,
    (-1,g) -> (-2,3(g+3)/2)  if g is odd.

For nonzero g, at most v2(|g|)+1 successive O letters therefore reach
e<=-2. The state (-1,0) is fixed under O, and e<=-2 stays there.
Call e<=-2 or (e,g)=(-1,0) safe for an E. An E sends a safe state
to e<=-1, never to (0,0); in particular (-1,0) goes to (-1,1).
These facts can also be read from the four exact updates:

    g even, source O: (e,g) -> (e,3g/2);
    g even, source E: (e,g) -> (e,(g+u-v)/2);
    g odd, source O:  (e-1,(g+u)/2) if e>=1,
                     (e-1,3(g+u)/2) if e<=0;
    g odd, source E:  (e+1,(g-v)/2) if e<=-1,
                     (e+1,3(g-v)/2) if e>=0.

## Infinite construction and topology

Start with OOOO. After m source E letters, every negative offset has
e=d+b-o<=d+m, since b<=t and o=t-m. Before the next E, all offsets
d<=-m-2 are already safe. Only the finite list -m-1<=d<=-1 and
c in {5,7,10} needs a wait. Inductively its states have e<=-1.
Take the least nonnegative L such that L further O letters make this
list safe and make 1/mu_before_E<=2^(-m-2). Such an L exists:
the preceding transition calculation gives safety after finitely many
O letters, and every additional O multiplies mu by 3/2.

Choose either O^L E or O^(L+1) E, independently at every stage.
Additional O letters preserve safety. The E adds at most 2^(-m-2)
to S, so S_t<1/2 at every finite cut. Every negative-offset germ
keeps e<=-1. Equation (1) excludes all remaining nonidentity germs.

Different infinite choice sequences first differ at an E versus O,
so they produce different native words. The construction is continuous:
finitely many choices determine any fixed finite output prefix. Its
image is compact and injectively parametrized by {0,1}^N, hence closed
and uncountable. Native parity coding transfers it to the claimed set
of Y in 9+16*Z_2.

Put A0=121033243190 and D=125524238436. Since v2(D)=2 and A0=2 mod4,
the elementary even-exponent valuation formula gives, for ordinary i!=j,

    v2(3^(A0+D*i)-3^(A0+D*j))=4+v2(i-j).

Thus Y(j)=3^(A0+D*j) extends continuously to a scaled isometry from
Z_2 onto 9+16*Z_2. Surjectivity follows by binary digit lifting: at
each stage the two possible next digits have exactly the two residues
above the already fixed residue. A finite union of clopen formal guards
is closed. If it contained every nonnegative ordinary integer, density
would make it all of Z_2, contradicting the constructed nonempty set.

## Exact finite tests and the price limitation

The shared evidence retains three explicit 40-bit choice vectors. Their
native prefixes have lengths 177,177,178. It replays respectively
871,871,875 germs with d=-40..length and c in {1,5,7,10}, excluding
the identity. No offset outside this band can merge in the prefix:
negative offsets satisfy e<=d+40, and positive offsets exceed the
available source odd count. The checker separately reconstructs Y by
inverse parity coding, lifts an ordinary j, and replays the native
residues and both affine constants. This tests the construction; the
infinite proof is the induction above.

The identity exception is substantive. One retained finite prefix has
the ordinary positive lift

    j=46106380810549314577481713390736490791937051582510445,

which has the same 177-letter blocked prefix and j=25 mod27. For its
L5511 original n, the full ternary entrance of
[[theory/models_computation/source_elimination/L10026_early_ternary_donation/_index|L10026]]
has normalization r=3 and price Q=(64R-16)/81<R. It meets at source
clock 4 and donor clock 10. The modular valuation and both parameters
are checked by the evidence; L10026 supplies the native entrance word.
Thus a positive original realizing a long blocked prefix may already
be paid through the identity germ. No price or positive-integer
assertion follows from the infinite 2-adic construction.

The theorem neither rules out an infinite arithmetic guard cover nor
settles a pointwise full-bank supplier. The elementary parity-word
construction is not a global argument about positive orbits, so it
does not exclude the positive cycles of 3x-1 or 5x+1.
