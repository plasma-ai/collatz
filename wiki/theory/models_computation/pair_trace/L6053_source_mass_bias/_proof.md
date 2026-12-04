---
name: theory/models_computation/pair_trace/L6053_source_mass_bias/_proof
desc: "Exact actual-source mass and slack identities retain a strict ternary deficit and the exit-root flux."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6053_source_mass_bias/_proof

## Source-mass identities

Let D be a nonempty set of positive integers closed under the forward shortcut map and all its positive integer predecessors. It does not assume any frequency
law for the original orbit. Assume a label L(a)>a is given and has the two covariance laws displayed below; set E(a)=L(a)-a. Finite completion is an application of these hypotheses. For s > 1 define absolutely convergent sums

    F(s) = sum_D L(a)^(-s),
    G(s) = sum_D E(a) L(a)^(-s-1),

and let F_2,G_2 restrict a to 2 mod 3. Convergence follows from L(a)>a
and 0<E(a)<L(a). D is closed under the actual forward map and every
positive integer predecessor. Its real labels satisfy

    L(2a)=2L(a), E(2a)=2E(a),
    L((2a-1)/3)=(2/3)L(a),
    E((2a-1)/3)=(2E(a)+1)/3       when a=2 mod 3.

Partitioning actual sources into even and odd ones, with their exact
integer guard, gives

    F_2(s) = c_s F(s),
    G_2(s) = c_s G(s) - (1/2) F_2(s+1),
    c_s = (2^s-1)/3^s.                              (10)

Every iterated odd predecessor retains its full conductor through
membership in the same actual class. This is not an independent-residue
replacement. No source is counted once per suffix extension.

In particular

    F_2(2)=F(2)/3,
    G_2(2)=G(2)/3 - 7 F(3)/54.                     (11)

The square-clock mass is exactly uniform on this one ternary residue,
but the positive slack-weighted mass has a strict deficit. A proposed
lower bound G_2(2) >= G(2)/3 would contradict the existence of D and
therefore supply no divergence. Equation (11) does not prove that lower
bound. Treating it as ordinary Haar equidistribution erases the needed
positive-intercept term. Such a lower bound would need new arithmetic
beyond these transfer identities.

This is a useful exact interface for a spatial estimate; it has not made
the supplier weaker than no divergence. The proof remains open precisely
at the independent lower residue estimate or at a different inequality
that uses actual physical source height to force entry.

### First test and the essential boundary flux

A finite calibration uses every positive source reaching 7, with terminal
label L(7)=8. For a source a with its actual head clock W(a,7), put
L(a)=8/W(a,7). The entire head is followed, with no incoming-length or
odd-count cutoff. Each L(a)>=a+1. This backward tree is closed under
predecessors but its root exits to 11. Accordingly (10) becomes

    F_2(s) = c_s F(s) - 12^(-s),
    G_2(s) = c_s G(s) - (1/2)F_2(s+1) - 1/(8*12^s).     (12)

A complete physical pool 1,...,10000 has 1848 sources reaching 7. Every
other trajectory closes into the explicit 1,2 cycle; no timeout counts
as a nonhit. The sums at s=2 and s=3 satisfy (12) with rigorous tails
bounded using L(a)>a. At s=2 the clock and slack residuals are approximately
-1.77e-8 and -2.30e-9; the rigorous bound is 0.000133336. At s=3 the
rigorous bound is 6.30e-9. The finite values are diagnostics; the displayed
tree identities and the analytic tail supply their stated scope.

This actual tree refutes a residue-lower-bound proposal based only on
positive source height and full incoming guards. It does not refute that
proposal with the additional forward-closed divergent-class hypothesis.
The latter is the unknown input, not a false theorem.

Two repairs were examined:

* Keeping all s does not create independent source information: the
  identities are the exact pushforward of the same guarded predecessor
  maps. Differentiation also retains their correlations.
* Bounding E by the dense shadow bound inside these sums is invalid.
  Arbitrary earlier joining heads are in D, and E(2^k a)=2^k E(a).
  In the root-seven test E(7*2^k)=2^k already proves unbounded slack.
  Restricting to dense entrances deletes these predecessors and introduces
  a boundary flux; dropping that flux is not an allowed repair.

The full physical-cutoff recurrence does expose what a valid next repair
must control. With F_M,G_M restricted to a<=M and
Y=(3M+1)/2, a forward-closed D satisfies

    F_M(s) = 2^(-s) F_(M/2)(s) + (3/2)^s F_(2,Y)(s),
    G_M(s) = 2^(-s) G_(M/2)(s) + (3/2)^s [G_(2,Y)(s)+(1/2)F_(2,Y)(s+1)].  (13)

The subscript 2 denotes residue 2 mod 3, with the integer floor understood
in the cutoffs. A new estimate would have to couple the two moving physical
bands and the original class's slack; an ambient residue average cannot
replace them. This is a concrete next source-conditioned transport attempt,
not a proved signed estimate. The root-seven version has the explicit
exit-root term (12), so any proposed inequality can first be screened there.

## Physical bands and forward closure

Use the source class D above, with L(a)>a and E(a)=L(a)-a.
For integer M put Y=floor((3M+1)/2), and write

    G_(u,v](s)=sum_(a in D, u<a<=v) E(a)*L(a)^(-s-1).

Solving the exact cutoff recurrence (13) for the residue sum gives

    G_(2,Y)(s)-c_s*G_Y(s)
      =3^(-s)*G_(M/2,Y](s) -(2/3)^s*G_(M,Y](s)
                         -(1/2)*F_(2,Y)(s+1).       (24)

The subscript 2 here is the ternary residue, not an exponent; all
floor operations are retained. Equation (24) is exact on a forward-closed
class. For a predecessor-closed tree whose root b lies on no
cycle and exits the tree, it has the additional term

    -(2/3)^s * E(b)*L(b)^(-s-1) * 1_(b<=M).         (25)

This holds for even roots as well as odd roots: in either case the
root is the one source omitted by the predecessor partition.

Since 0<E(a)<L(a) and L(a)>a, both moving-band masses in (24) tend to
zero for s>1. The limit is exactly

    G_2(s)-c_s G(s)=-(1/2)F_2(s+1),                (26)

the strict deficit. A nonempty forward-closed positive class
has an odd source, and its next value is 2 modulo 3, so F_2(s+1)>0.
Thus simply extending the physical cutoff and treating the new bands
as negligible cannot produce G_2>=c_s G. The non-negligible deposit
term is in the original finite-source-weighted sum. Calling an
independent lower bound false under the hypothetical divergent-class
hypothesis would be premature: that lower bound would contradict the
class's existence. No such independent estimate is established here.

The full finite-band identity was tested exactly at 108 (s,M) choices,
s=2,3 and M=1,...,50,100,250,500,1000, on the complete tree reaching 7
with L(7)=8. The pool was completed through Y=1501; nonhits ended in
the explicit 1,2 cycle, and none was declared by timeout. For example
at s=2,M=1000, the three terms in (24)--(25) give

    moving bands       -1.1430010341865277e-7,
    half deposit        1.2728725683534684e-4,
    root flux           1/1152,
    residue deficit    -9.95457112494321e-4.

These displayed decimals are diagnostics; the checks use exact
rationals and exact equality, not a floating sign tolerance.

**Forward-closure repair.** On a hypothetical divergent original with
finite completion, let D_t be all sources reaching x_t. Then D_t is
increasing, its union is the joining class D, and a source in two such
trees has the same L-label, by concatenation of its actual head with
the actual intervening original word. The root's label is
L(x_t)=A_t L(n), which tends to infinity. The root flux in (25) tends
to zero, because E(x_t)<L(x_t). Dominated convergence, using a^(-s),
therefore passes the tree identities exactly to (24)--(26). This
establishes closure of the identity, not an extra residue inequality.
The tree sets, labels and fluxes were tested on a fixed source 27 at
six cuts through time 16 with one auxiliary label L(27)=100. No
overlap was relabeled or reseeded. The finite auxiliary label is a
calibration, not a claimed completion of the convergent 27 orbit.

**Annular-rescaling repair.** Removing the small original sources and
renormalizing a moving band also loses the leading positive-intercept
term. For s>1 and M>=1,

    M^(s-1) * sum_(a in D, a>M) L(a)^(-s-1)
      <= M^(s-1) * sum_(a>M) a^(-s-1)
      <= 1/(s*M) -> 0.                             (27)

Thus a leading band limit at the natural M^(s-1) scale sees no deposit
term. To retain it one would need the next signed order, with a
controlled discrepancy for the same source class and a quantified
subtraction of the leading band mass. No such discrepancy estimate is
proved. This limitation is of this scaling, not a barrier to every
spatial method. The sums also retain L-dependent weights, so no
transfer to the original annular Z weights is supplied.

## Dependency and controls

The identities use only the set, height and covariance hypotheses;
there is no unproved distribution premise. In a divergent joining
class, [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the finite-completion construction]]
is the proposed application, not an additional input to the abstract
identities. The exact path for that application is also described in
the arithmetic-selection sketch. Each source is counted once, not once
per word or suffix extension. The labels and full integer guards are
not replaced by Haar probabilities.

For 5x+1 the analogous coefficient is (2^s-1)/5^s, with predecessor
residue 3 modulo 5. The identities provide no contradiction there.
The signed three-map changes the deposit sign and does not inherit
the positive slack hypothesis. These formulas do not establish the
original annular CUT estimate, whose weights are different.
