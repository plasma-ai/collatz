---
name: theory/models_computation/L10957_payer_polynomial_degree_transfer/_proof
title: "Payment transfers maximal polynomial degree — proof"
desc: "Argument, imported premises, and exact scope."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Payment transfers maximal polynomial degree — proof

***

Author argument, conditional on the author results L10954 and
L10956. This is not a rank or an independent examination.
P denotes strict unit-odd payment. All matrices below have already been gated
to canonical odd units greater than one and trimmed. Their word products are
polynomially bounded and their within-SCC entries belong to {0,1}.

## 1. The degree visible in the binary average

Call an SCC complete if every binary word has a nonzero product restricted to
it. Every other SCC has a fixed killing word. Include acyclic single states
among the latter. Put B=(A_0+A_1)/2. A complete SCC has Perron root one for
B: all of its products have norm between one and a fixed constant, so the
same bounds hold for their average. An incomplete SCC has Perron root less
than one: in disjoint blocks of the length of its killing word, avoiding
that word has probability at most (1-2^-m)^floor(N/m); a product containing
it is zero. The finitely many within-component entries are uniformly bounded.

Let s be the largest number of complete SCCs on one productive component
path, and h=s-1. There is at least one such SCC under P. Equivalently, the
scalar rational function a(I-zB)^(-1)b has a pole of order s at z=1.
To see the order, expand the inverse by paths in the component DAG. Each
complete diagonal block contributes its simple Perron pole with a strictly
positive left/right projector. An incomplete block has a finite nonnegative
inverse at z=1. Every productive path through s complete components therefore
has a positive coefficient at pole order s, and no path has a higher order.
There is no cancellation because all these leading coefficients are positive.
This also shows that the uniform binary average has polynomial degree h,
in the pole/limsup sense; a fixed length phase can have a smaller value.

Let k be the smallest uniform polynomial degree of the scalar readout. The
same degree bounds all entries of the trimmed representation: for each entry
choose fixed positive initial/final collars. Thus k is well defined. The
average is bounded by the maximum, so h<=k. One precise way to make the last
comparison is to sum C(N+1)^k z^N: its pole order is at most k+1, whereas
a(I-zB)^(-1)b has pole order h+1.

## 2. A bounded-gap word cannot spend a long time in an incomplete SCC

Fix one killing word for each incomplete SCC. Suppose every sufficiently
long interval of a word contains each of these killing words, with the
interval bound G fixed. Any path segment inside an incomplete SCC has length
at most G, up to the fixed word lengths. An accepting path visits finitely
many SCCs, and at most s complete ones. Fix its SCC path, its crossing edges
and its boundary states. The lengths of all incomplete segments have only
boundedly many possibilities. If r>=1 complete segments remain, their lengths
sum to N-O(1), giving O((N+1)^(r-1)) possibilities. Each internal segment has
at most one path; the finitely many crossing/end weights are bounded.
Consequently the readout on such a word is O_G((N+1)^h). With no complete
segment an accepted word has bounded length. Fixed end collars can be absorbed
by increasing G.

## 3. Literal inverse lifts of a multiperiod family have bounded gaps

Consider any family

    y_t = val(c_0 v_1^t c_1 ... v_r^t c_r),   |v_j|>0,

accepted for all large t in an arithmetic progression. Its length is linear
in t. Choose one accepted t_0, and write y_0=y_(t_0)>1. For e large choose K
with 2^(K-1)y_0=-1 mod 3^e. Refine t to t_0 modulo a sufficiently large period
so that y_t=y_0 mod 3^(e+1), and so that all powers of two occurring in its
prefix formulas have the corresponding fixed residues. The ordinary lift is

    n_t=(2^(e+K-1)y_t+2^e-3^e)/3^e.

If n_t is divisible by3, start at S(n_t). The choice is fixed on this
progression. The resulting formula has e replaced by E=e or e-1 and the
same K. It is one positive original with E literal odd edges to y_t; for
large t every vertex exceeds one. Its word length differs from that of y_t
by a constant depending on e, not t.

Here is why each long phase of the source contains every fixed killing word.
At the start of input phase v_j^t, let l_j(t) be the number of earlier digits
and P_j(t) their integer value. Put D_j=2^|v_j|-1 and

    X_j(t)=P_j(t)-2^l_j(t)*val(v_j)/D_j.

This is the rational 2-adic completion obtained by continuing that phase
forever. At t_0, X_j(t_0)<y_0: its second term is nonpositive, its first term
is a proper low prefix, and y_0 has a positive remaining high part. Hence
nu_j=v_3(X_j(t_0)-y_0) is finite. Its value stays nu_j on the refined
progression; all denominators are fixed and powers of two can be fixed modulo
any desired power of3. This works also for v_j consisting entirely of zeros
or entirely of ones.

For q=3^E, alpha=2^(E+K-1), beta=2^E-3^E, the binary division carry obeys

    q*n=alpha*y+beta,
    b=c mod2,  c'=(c+alpha*d-q*b)/2.

The carries are bounded by a constant depending only on e,K. At the start of
phase j, the infinite output for input v_j^infinity is the rational

    R_j=(c-alpha*val(v_j)/D_j)/q.

Its reduced denominator has 3-adic exponent E-nu_j for large E. Indeed,
after multiplying by the unit 2^l_j, its numerator before division by q
differs from alpha*X_j(t)+beta only by q times an integer. The latter equals
alpha*(X_j(t)-y_0)+(alpha*y_0+beta); the parenthesized final term is divisible
by3^E, while the first has valuation nu_j<E. The part of the reduced odd
denominator prime to3 divides D_j.

L10954's elementary rational-period window count now applies. As E increases,
each such period contains every fixed binary word, uniformly in its numerator.
Choose e once sufficiently large for all killing words and all phases. For
this fixed e, the deterministic finite carry map on repeated v_j has a bounded
preperiod and one of finitely many periods. Hence the source word consists
of finitely many long blocks having bounded gaps between the killing words,
separated by bounded collars. The final carry flush is bounded as well.
Section 2 gives f(source_t)=O_e(t^h). Payment implies f(y_t)=O_e(t^h).

Order of limits: choose e sufficiently large first, then let t tend to infinity
on the resulting progression. No uniform-in-e remainder, irrational normality,
independent CRT pair, or realization of an infinite parity word is used.

## 4. Why this covers the maximum degree

The one imported classical fact is the polynomial-ambiguity characterization:
a trim polynomially ambiguous automaton of degree k has a chain of k pairs
p_i!=q_i and words u_i with same-label paths p_i->p_i, p_i->q_i, q_i->q_i,
and paths connecting q_i to p_(i+1). This is Weber--Seidl (1991), Theorem 4.2,
pp.338--342, also summarized as Theorem 7.1 in the published Waldmann (2010),
Polynomially bounded matrix interpretations, Section 7. Its summary omits the
distinct-state condition; the exact original statement is used here. This is a published
automata premise, not a new Collatz premise or an unrefereed result. The source
statement and its constructive lower-bound direction were checked; a fresh
full reproof of its converse is not claimed here.

Apply it to the skeleton: all recurring weights are one, and a path crosses
each other weighted edge at most once, so ignoring weights changes values
by fixed multiplicative constants only. The k independent choices of which
repetition crosses from p_i to q_i give at least t^k accepting paths on

    c_0 u_1^t c_1 ... u_k^t c_k.

This lower bound remains on every infinite progression. Section 3 therefore
forces k<=h. Together with section 1, **k=h**, and k>=1 under P: the odd-unit
family 2^(2m+1)-1 has at least 2m successive odd steps before any possible
halt, so a bounded readout cannot pay.

This closes the degree-transfer gap, using the stated published automata
fact. It does not transfer a leading coefficient. A rare high-degree summand
can remain in the representation; it simply cannot raise the maximum degree
above that already present in the complete-component chain.

## 5. A full-matrix collision can retain that degree

This section uses only finite nonnegative matrix algebra in addition to k=h.
Take the direct product of the finite within-component semigroups for all
complete SCCs. Choose a word p whose diagonal products have the minimum ranks
in all of them, whose diagonal products in every incomplete SCC are zero,
and whose complete diagonal products are idempotent. Such a word exists:
concatenate the killing words and words attaining each minimum rank (later
multiplication cannot increase rank), then take a power in the finite diagonal
semigroup. Write E=A_p and e_J=E|_J. The e_J have positive ranks.

The simultaneous compressed products e_J A_w|_J e_J form a finite group H
on the direct sum of their ranges. Minimum rank makes every such restriction
invertible; finiteness supplies its inverse. Each individual projected group
acts transitively on the extreme rays of C_J=e_J R_+^J. For completeness:
each extreme ray x has an exclusive coordinate j. In x=e_J x, every nonzero
column with x_j>0 lies on that ray; choose a nonzero such column. No other
extreme ray can have that coordinate positive. Given two rays, strong
connectivity supplies a word taking a positive coordinate of the first to
an exclusive coordinate of the second after projection. A compressed group
element maps an extreme ray to an extreme ray, so this sends the first to
the second. This proves transitivity even when the finite group is not cyclic.

Any word p.w.p can be followed by a word realizing the inverse of its group
element. The resulting full matrix has complete diagonal blocks e_J and
incomplete diagonal blocks zero; all additional off-diagonal terms are
nonnegative. For each link in a path through k+1 complete components, use
strong connectivity and a connecting path to obtain such a matrix with a
nonzero link between the projected cones. Conjugating it by realizers of
H and H^-1 preserves the identity diagonals and can align that link with
the preceding one. Transitivity just proved guarantees a positive composite.
Taking a product of these link matrices gives a word z whose matrix Z has
those identity diagonals and a positive chain of k links. Thus Z^t has a
scalar entry at least c*binomial(t,k); its degree is exactly k, by the global
bound. Fixed productive collars make the same lower bound an accepted
scalar output.

Polynomially bounded integer matrices have only polynomially many possible
values at length m, so distinct same-length a,b with A_a=A_b exist. Pad both
by p and the same group-inverse word, obtaining equal full matrices C with
complete diagonals e_J. Prefix both by z. Their equal matrix V=ZC retains
the positive k-link chain (all other contributions are nonnegative), hence
V^t still has degree k. Fixed positive collars yield

    f(val(Q.w_1...w_t.R))=c*t^k+O(t^(k-1)),  c>0,
    w_i in {a',b'},  A_(a')=A_(b').

Every choice is an ordinary canonical unit because the entire representation
is gated and the identical full product gives the same positive accepting
output. This repairs the rare-language countermodel given by a rare all-one summand: under P,
there is a collision family carrying the full polynomial degree.

## 6. First tests and exact remaining input

degree_examples.py replays five literal inverse families refuting the rare
all-one linear countermodel. It checks a parity-gated linear collision and
a twelve-state example with three complete components whose permutation
group is C2 x C2. The latter has coefficient 2 on one intercomponent edge,
full-matrix collision 00111100/11000011, and output 4t^2 between the unit
collars 11 and 1. These are exact tests of the mechanisms, not a finite proof
of the universal statements.

**OPEN:** the leading mass c of this collision family need not equal the
global maximal leading mass. Shortening the inverse source by O(e) only
changes a degree-k upper bound by O(e*L^(k-1)), while an unknown leading
mass gap costs order L^k. Degree transfer alone cannot compare these terms.
The exact division-moment calculation must retain that mass and sign, or a
new construction must use the remaining freedom. No universal negative
collision drift, coefficient transfer, payer, terminal cones, or ordinary
infinite-survivor exclusion is proved here.


## Published premise

The exact IDA and IDA_d statements used above are Theorems 3.1 and 4.2
of [[../library/weber_seidl_1991_degree_ambiguity/_index|Weber–Seidl's published ambiguity characterization]].
The source card records the edition and reading depth. Distinctness of the
two states in each pair is required. The converse is imported, not claimed
as a fresh reconstruction. The explicit lower-bound family is rederived
above. Theorem 7.1 of
[[../library/waldmann_2010_polynomially_bounded_matrix_interpretations/_index|Waldmann's matrix interpretation paper]]
is background only; its omitted distinct-state condition is not used.
