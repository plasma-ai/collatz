---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources
title: "Source applicability at rational base 243/128"
desc: "Exact hypotheses and constants for aperiodicity, complexity, interval, span, language and adic results; none supplies fixed-source stopping for digits 0 and 115."
tags: []
sources: []
created: 2026-10-26T11:30:22Z
updated: 2026-10-26T11:30:22Z
---

# Source applicability at rational base 243/128

The [paired-path dictionary](_index.md) fixes
p=243, q=128, R=p-q=115 and r=p/q, with one positive integer
y_0=106 mod 115. Here gcd(p,q)=1, 1<q<p<q^2, but p<2q-1=255.
All applications below retain these values. The question is exclusion of
the bottom word whose digits stay in {0,115}, not exclusion of arbitrary
aperiodic words.

## Aperiodicity and complexity

[[../library/akiyama_frougny_sakarovitch_2008/_index|Akiyama–Frougny–Sakarovitch (2008)]],
Sections 3–4, supplies the forward edge qn'=pn+a and the bottom map
U(n)=ceil(pn/q), as detailed in the owning note. Lemma 8, printed page
65, gives the following finite obstruction: if w=uv is an integer
representation, then uv^k can also be one only when
q^((k-1)|v|) divides pi(uv)-pi(u). For a positive growing prefix the
difference is positive and fixed, so indefinite pumping is impossible.
Proposition 26, page 75, excludes every eventually periodic infinite root
path other than the all-zero path. It does not exclude an aperiodic path
on two digits. The positive unrestricted U controls in the evidence obey
the same nonperiodicity conclusion.

AFS Proposition 13, pages 68–70, gives finite right digit-set conversion,
with carry equation qs+d=ps'+a. It preserves finite values; it does not
make the integer representation language regular. In particular, already
canonical digits 0 and 115 need no conversion. Their words can still have
noninteger values unless the integer prefix is retained.

AFS Proposition 30, page 77, writes its special seed-one trajectory G_k
as floor(r^(k+1) gamma) minus an integer error between zero and
(q-1)/(p-q). Here 127/115>1, so an error of one remains possible.
Corollary 31, its zero-error statement, requires p>=2q-1 and is
inapplicable. AFS Theorem 3 has the same failed threshold. Its content is
an existence/countability result for a specified union of intervals,
not the missing two-digit exclusion. At base 3/2, Corollary 4 and the
following paragraph, page 57, give infinitely many positive real seeds
with nearest-integer distance below 1/3 at every iterate. This does not
settle the one-sided Mahler band [0,1/2).

[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009), Glasgow Mathematical Journal]],
Theorem 3, printed page 245, applies to every fixed positive integer y_0
and its full U-orbit. With a_j=qy_(j+1)-py_j in {0,...,q-1}, its
factor complexity satisfies

~~~text
liminf_(m to infinity) P(a,m)/m >= log(q)/log(p/q)
                                = 7.5691018154... .
log_2(p/q) = 0.9248125036... .
~~~

The binary restriction gives only P(a,m)<=2^m, compatible with this
linear lower bound. Full complexity q^m is conjectured on page 246;
it is not Theorem 3. The proof on page 249 was checked directly: equal
length-m blocks at s<t imply q^m divides y_t-y_s. Strict growth makes
this difference nonzero, while exponential growth bounds it. For the
present binary recurrence the sharper elementary bound is
y_t+1<=r^t(y_0+1). These facts reproduce the stated slope.

Pigeonholing binary blocks at positions 0,...,2^m yields the necessary
inequality y_0+1>q^m/r^(2^m). Since its right side tends to zero as m
increases, this argument supplies only a fixed finite seed floor. It
does not give a lower bound for h(k) tending to infinity. The evidence
checks the equal-window divisibility on all matching windows of lengths
one through eight in the complete finite fixture.

The same paper's Theorem 1 concerns a **fixed** linear combination of
iterates: boundedness requires its polynomial to be divisible by the
minimal polynomial qX-p. Its hypothesis does not cover filters whose
width and coefficients change. Theorem 2 rules out eventual periodicity
of the minimal-polynomial output when the multiplier is a nonintegral
rational, since that multiplier is neither Pisot nor Salem. Neither
statement forces the binary word to be periodic.

## Fractional parts: exact interval tests

The owning note derives two necessary conditions:
xi=C/115 has fractional parts in the interval
I=(106/115,107/115), and eta=C/128 has nearest-integer errors in
(-1/243,1/243). The latter is a torus arc of width 2/243.

[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington (1995)]],
Theorems 1.1–1.4, printed pages 127–129, gives the following exact tests.
Write s=106/115, t=1/115.

| Result | Required hypotheses beyond coprime p>q>=2 | Substitution and consequence |
| --- | --- | --- |
| Theorem 1.1 | 0<t<=1/q and fractional part of (p-q)s <= q-pt | The second condition is 0<=14477/115, but 1/115>1/128 violates the first. Its counting exponent cannot be imported. |
| Theorem 1.2 | [s,s+t] subset [0,1], t>=1/q, and qt-1<=(p-q)s<=q-pt | All hold: 13/115<=106<=14477/115. Thus at most one admissible xi lies in each unit interval [m,m+1). |
| Theorem 1.3 | p>=2q-1, with further interval conditions | 243<255 fails already. |
| Theorem 1.4 | xi>0 | The limsup-minus-liminf spread is at least 1/p=1/243, smaller than t=1/115; there is no contradiction. |

Theorem 1.2 proves uniqueness per unit interval, not emptiness. Here
xi is in (v_0-9/115,v_0-8/115); different positive v_0 already put
these candidates in different unit intervals. There is no upper height
bound or new exclusion of an origin. The tempting exponent
log_128(243/128)=0.1321160719... belongs to Theorem 1.1's failed
application, not to Theorem 1.2.

[[../library/dubickas_2009_powers_small_interval/_index|Dubickas (2009), Acta Arithmetica]],
Theorem 1, printed page 234, strengthens the interval obstruction:
for coprime 1<q<p<q^2 and every real xi!=0, the fractional parts
of xi(p/q)^n leave **every closed torus interval of length 1/p**
infinitely often. The arithmetic hypotheses hold here. Neither
1/115 nor 2/243 is at most 1/243. The theorem therefore excludes no
path by either shadow. Its Theorem 3's Sturmian conclusion assumes
confinement at width 1/p; it cannot be applied to the present
three-valued integer carry epsilon_(j+1)-epsilon_j in {-1,0,1}.

[[../library/dubickas_2006_fractional_parts_lacunary/_index|Dubickas (2006), on lacunary sequences]],
Theorem 1, printed page 136, has a different quantifier. If positive
t_n satisfy t_(n+1)>=(1+1/rho)t_n, then for each fixed real shift nu
there exists some positive real xi with

~~~text
{xi t_n+nu} <= min(rho,1-2/(3rho+6)^2) for all n.
~~~

For t_n=(243/128)^n, take rho=128/115. The upper bound is exactly
563513/576738. The theorem constructs a real seed and avoids a much
smaller interval; it neither prescribes C nor supplies an integer
origin. Theorem 4's nested-interval construction has the same
existential issue. These facts apply equally to the legal finite
fixture and an escaping U-orbit: neither identifies the theorem's
constructed xi with its own shadow.

## Successor instruments and their missing bridges

[[../library/akiyama_marsault_sakarovitch_2018_subtrees_rational_base/_index|Akiyama–Marsault–Sakarovitch (2018)]],
arXiv:1706.08266v3, constructs an **infinite** sequential transducer
in Theorem I for the map from the bottom word of n to that of n+1.
Its span alphabet is

~~~text
D = {p-(2q-1),...,p-1} = {-12,...,242}.
~~~

Theorem 37 identifies the closure of span words with the accepted
infinite paths of the span automaton. Theorem II, pages 4 and 22, says
the real span closure is an interval when p<=2q-1 and a measure-zero
Cantor set when p>2q-1. Our parameters fall in the **interval** case.
Use the printed theorem: the arXiv abstract reverses those inequalities.
The span alphabet even contains the full canonical alphabet here; its
size alone gives no restricted-digit prohibition. Problem 71, page 32,
asks for finite cosequential transducers between adjacent bottom words;
it supplies none.

The finite first test is the identity top(n)=bottom(n+1)+R digitwise,
with the corresponding states differing by one. Subtracting the bottom
and top transitions also gives qd'=pd+(a_top-a_bottom), with labels
in D. Both identities hold for the complete paired fixture and the
escaping U controls. Converting this infinite-state description into
an integer-sensitive stopping theorem is an additional unsupplied step.

[[../library/marsault_sakarovitch_2013_rationally_represented_sets/_index|Marsault–Sakarovitch (2013)]],
arXiv:1208.5412v2, Definitions 8–9, Proposition 11, Lemma 12 and
Proposition 13, pages 6–7, treats bounded left iteration (BLIP).
It forbids arbitrarily long repetitions of one fixed nonempty word
after one fixed prefix. Sublanguages inherit BLIP; a language is
BLIP exactly when its prefix closure contains no infinite regular
sublanguage. Theorem 14 extends BLIP to representations of finitely
generated additive submonoids of the finite value set. Theorem 1's
nonregularity conclusion concerns nontrivial such monoids.

Intersecting the integer language with a regular two-digit constraint
does not make the intersection regular. Its infinitude is thus
consistent with BLIP: the prefixes of a fixed infinite word that is not
eventually periodic give an infinite BLIP example (Example 10). Neither
the finite fixture nor the U controls supplies additive closure or regularity. The first
test fails at precisely that attempted extra hypothesis, not at the
source's language theorem. The numbering here is that of the retained
arXiv version, not a different author-manuscript typesetting.

[[../library/frougny_klouda_2012_padic_rational_base/_index|Frougny–Klouda (2012)]],
Theorem 3.26, printed pages 102–103, characterizes eventual periodicity
for its GMD representations in Q_l, where l divides p: the represented
number must be rational and the representation must be its distinguished
MD expansion. At p=243 the field is Q_3; Theorem 3.20 gives uniqueness
because p is a power of 3. This is not the Q_2 reciprocal-base series
for the original source derived in the owning note.

Theorem 4.1, page 104, does give a finite letter-to-letter **right**
converter, with a finite right inverse, between the evaluations
sum a_i(p/q)^i and sum (b_i/q)(p/q)^i. Its transitions obey
q(a+s)=ps'+b and its carry bound is pq/(p-q)=31104/115.
The finite test converts both kinds of fixture correctly. Finite
representations of their growing terminal integers do not assemble
into a single fixed-origin periodic expansion. Thus neither the
converter nor the periodicity characterization supplies the missing
bridge.

## The stopping question is still conditional

[[../library/andrieu_eliahou_vivion_2026_rational_base_normality/_index|Andrieu–Eliahou–Vivion,
arXiv:2510.11723v2 (7 April 2026)]] proposes normality of every nonzero
bottom word in Conjecture 1.2. Conjecture 1.6 asserts equidistribution
of every positive integer U-orbit modulo every q^k. Theorem 1.7
equates them. Its elementary mechanism was re-derived here: the first
k bottom digits determine exactly one residue of the starting state
modulo q^k, and every such residue determines one k-digit block.
Equal frequencies on the two sides are therefore equivalent.

Question 3.12, page 14, asks for termination of U when continuation is
allowed only on a nonempty **proper** residue set S. Properness is
essential; read its subset symbol strictly, since the full residue
set gives an immediate counterexample. Proposition 3.13 obtains
termination conditional on normality; Remark 3.14 relates the general
stopping question to occurrence of every digit. For the present
application S={0,127}; the target asks less than all-digit occurrence.
The implication is elementary, but its premise is unproved and is not
used here. The complete finite fixture tests the recurrence conventions,
not this asymptotic conjecture.

The source attributes the stopping question to Section 1 of
Dubickas–Mossinghoff, *Lower bounds for Z-numbers*, Mathematics of
Computation 78 (2009), 1837–1851,
[DOI 10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
The original full text was not accessible in this examination. Its
algorithms, numerical bounds and original formulation are therefore
not claimed as inspected or used as premises. The attribution above
is to the directly read successor's Question 3.12, not an independent
reading of the 2009 original. This source limitation does not turn the
conditional normality statement into an exclusion theorem.

## Reading depth and warrant

This is a reading and applicability record, with the following scope.
Statements inspected are distinguished from arguments checked;
none received an independent
verification tier here.

| Source edition | Inspected locations | Proof depth |
| --- | --- | --- |
| AFS 2008, author copy of Israel J. Math. 168, 53–91 | Sections 3–4; page images 57, 65, 70–71, 75, 77; Section 6 definitions and statements in text | Edge orientation, pumping implication and bottom-map specialization re-derived. No full source audit. |
| Dubickas 2009, Glasgow 51, 243–252 | Theorems 1–3 and the full Theorem 3 proof; page images 245, 249 | Theorem 3 proof checked and specialized end to end. Other proof routes not audited. |
| FLP 1995, Acta Arith. 70, 125–147 | Theorems 1.1–1.4 on page images 127–129 | Hypotheses and consequences checked; their source proofs not verified. |
| Dubickas 2006, Mathematica Scandinavica 99, 136–146 | Theorem 1 and Corollary 7 page images 136, 139; Theorem 4 and its proof in text | Nested-interval calculation read; no full Theorem 1 proof audit. Corollary 7 is not used. |
| AMS 2018, arXiv:1706.08266v3 | Theorems I, II, 37, span construction and Problem 71 in text; Theorem II page 4 image | Local span/successor identities re-derived; full infinite-transducer and span proofs not audited. |
| MS 2013, arXiv:1208.5412v2 | Pages 2, 6–7, 10–11 in text, with definitions and proof of Proposition 13 | BLIP implications checked; full additive-monoid proof not audited. |
| FK 2012, journal pages 87–106 | Theorems 3.20, 3.26, 4.1 and surrounding text; page 104 image | Converter transition and bounded-carry proof checked; no full GMD periodicity audit. |
| AEV 2026, arXiv:2510.11723v2 | Conjectures 1.2, 1.6; Theorem 1.7 proof; Section 3.3, including page 14 image | Residue/block equivalence and conditional stopping implication re-derived. Normality remains a conjecture. |
| Dubickas 2009, Acta Arith. 137, 233–239 | Theorems 1 and 3 in text; page 234 image | Exclusion statement and width checked; its Sturmian proof not verified. |

The finite evidence checks the dictionaries on actual positive integer
states. It cannot verify an infinite source theorem. No theorem here
promises that every aperiodic word is a positive integer path, that a
real constructed existentially has the required origin, or that
surviving finite lifts share one ordinary integer source.
