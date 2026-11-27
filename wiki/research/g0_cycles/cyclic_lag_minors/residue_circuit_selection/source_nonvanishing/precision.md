---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/precision
desc: "Local strictness forces compatible roots to vanish but does not exclude a separately proved source nonvanishing argument."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/precision

***

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/_index|The paid local-circuit sketch]] retains the uniform selection gap. The following deductions and counterexamples are author-recorded; they do not settle L526.

## What a compatible local lift proves

Let \(I=[l,H]\), \(Q=2^R3^s\), and let \(r+Q\mathbb Z\) be the
complete ordinary class for a specified finite row window. Write

\[
E=(r+Q\mathbb Z)\cap I.
\]

Suppose \(P\in\mathbb Q[X]\) and \(M=2^h3^t\) satisfy

\[
P(r+Qk)\in M\mathbb Z\quad(k\in\mathbb Z),
\qquad \sup_I|P|<M.
\]

Then \(P(n)=0\) for every \(n\in E\). In particular a nonzero polynomial
of degree \(d\) requires \(|E|\le d\). Two linearly independent affine
forms cannot both satisfy the strict bound when \(E\ne\varnothing\).
These follow respectively from integral spacing, the number of roots of a
polynomial, and the impossibility of two independent affine forms sharing
a root. They apply to the affine circuits of L2988 and to nonlinear forms
whose divisibility is certified on this same whole class.

This is a ceiling on local information alone. It does **not** say that
every \(n\in E\) is consistent with the closing equation, source
primitivity, or an independently proved nonvanishing assertion. A strict
form can force the actual source into \(E\cap Z(P)\), after which another
source property can exclude these zeros. Including that property in a
smaller allowed set is valid bookkeeping; proving it is still mathematical
work, not an impossibility result for selected minors.

## Two exact counterexamples to the stronger interpretation

For the minimum-rooted word \((1,1,3)\), \(D=5,S=19\) and

\[
z=19/5,\quad I=[9/4,16/3],\quad Q=4,\quad r=3.
\]

The interval is the \(J=1\) instance of L2983. It contains the compatible
integer \(3\). Nevertheless \(P(X)=X-3,M=4\) has normalized bound

\[
\sup_I|P|/4=7/12<1.
\]

Closure supplies \(5P(m)=19-15=4\), so \(P(m)\ne0\). This is a
valid contradiction for an ordinary closed source, despite the compatible
local integer. Its nonvanishing proof uses closure and is not offered as
a new method for proving the full target. Literal clearing gives

\[
P_h(X,C)=X-3C,\qquad P_h(19,5)=4,
\]

whose two-three norm is one, as required.

A literal evaluation minor also exhibits the distinction. Take the
primitive word \((1,2,2,2,2,2)\), rooted at its actual minimum. It has

\[
D=1319,\quad S=1805,\quad z=1805/1319,\quad
I=[729/1319,4096/1319].
\]

The preceding odd label, across the seam, is \(y=(4X-1)/3\). The
shortcut window \([-2,1]\) gives \(X\equiv1\pmod6\). Both \(X\)
and \(y\) are odd on every such integer lift. The determinant of the two
evaluation rows for columns \(1,x\), with the indicated orientation, is

\[
F(X)=X-y=(1-X)/3\in2\mathbb Z.
\]

The class meets \(I\) only at \(1\), and \(F(1)=0\), but

\[
\sup_I|F|/2=2777/7914<1,\qquad F(z)=-162/1319\ne0.
\]

Nonvanishing follows without evaluating \(S/D\): distinct phases of a
primitive ordinary closed source have distinct labels. Equality would
give a shorter deterministic period. Here it would specifically force the
trivial fixed odd label \(1\), incompatible with the full word.

The divisor window has three shortcut rows; the nonvanishing argument
consumes the full primitive closed word with \(A=11,K=6\). Neither
the full word nor the closing seam is omitted from the charge. A proof
using an additional local parity row instead of primitivity simply enlarges
the local class, which is consistent with the local ceiling. Literal
clearing multiplies this degree-one minor by \(1319\), giving \(-162\)
of two-three norm one. This is a small rational test of the inference,
not a nontrivial ordinary cycle and not a uniform selection theorem.

## The sufficient completeness threshold

Write the closed root in lowest terms as \(z=p/q\in I\), where
\(q>0\) and \(\gcd(q,6)=1\). If \(n\in E\), then

\[
Q\mid qn-p,\qquad |qn-p|\le q(H-l).
\]

Consequently \(Q>q(H-l)\) implies \(n=z\). At this sufficient
precision the class meets \(I\) exactly when \(z\) is an integer, and
then it contains only that integer. Replacing \(q\) by \(D\ge q\)
is valid but weaker. The condition is not necessary: the class can miss
the interval much earlier. Nor is it necessary for a strict form together
with source-based nonvanishing, as the examples show.

Full two-sided windows give \(Q=2^A3^K\). Thus \(H-l<3^K\)
is sufficient for completeness since \(D<2^A\). Under the qualified
L2921 minimum-height premise, \(H(K)<3^K\) for all \(K\ge11680\).
The initial comparison is the exact integer inequality

\[
2^{55299}11680^{17}<3^{35043}.
\]

The ratio of the right side to the left increases with \(K\ge17\),
since \(27(K/(K+1))^{17}>1\). This verifies the numerical threshold
conditionally; it does not strengthen the imported premise.

## Closure is not automatically an ideal certificate

For integer polynomials and \(\gcd(D,M)=1\), the exact modular statement is

\[
P(r_M)\equiv0\pmod M
\quad\Longleftrightarrow\quad
P\in(M,S-DX)\subset\mathbb Z[X],
\qquad r_M\equiv S D^{-1}\pmod M.
\]

Indeed, modulo \(M\), \(S-DX\) is a unit times \(X-r_M\), so
division by the monic linear polynomial gives the assertion. This concerns
an algebraic modular certificate. A bare implication restricted to
integer solutions of \(DX=S\) is different: \(5m=19\Rightarrow2\mid1\)
holds vacuously, whereas \(1\notin(2,19-5X)\), as evaluation at
\(X=1\) modulo two shows.

There is a weaker, tautological existence statement. For any nonintegral
\(z\), choose the closest representative \(r'\in r+Q\mathbb Z\).
Then \(P=X-r'\), \(M=Q\) has \(0<|P(z)|\le Q/2<Q\) for \(Q>1\).
This is an actual-value statement, not an interval bound or a uniformly
selected charged minor. The converse follows from integrality when \(z\)
is an integer. The equivalence exposes the remaining nonvanishing problem;
it does not prohibit a constructive proof of an equivalent formulation.

## A fully charged finite root filter

Suppose \(E=\{n_0,n_0+Q,\ldots,n_0+(d-1)Q\}\ne\varnothing\).
Set

\[
B(X)=\frac{\prod_{j=0}^{d-1}(X-n_0-jQ)}{Q^d d!}
     =\binom{(X-n_0)/Q}{d}.
\]

It is integer-valued on the whole class, vanishes exactly on \(E\)
inside \(I\), and satisfies \(\sup_I|B|<1\). To prove strictness,
write \(t=(X-n_0)/Q\in(-1,d)\). On either outer subinterval every
factor is strictly smaller in absolute value than its corresponding factor
of \(d!\). On \(t\in(k,k+1)\), \(0\le k\le d-2\), the product is
less than \((k+1)!(d-1-k)!\le d!\); at an integer it is zero.
Compactness of \(I\) gives the strict supremum. Thus degree \(d=|E|\)
attains the preceding degree lower bound. A nonintegral rational \(z\in I\)
is not a root, but proving nonvanishing for a hypothetical ordinary source
still requires a source input excluding every \(n_j\).

The full normalization is \(Q^d d!\), not just \(Q^d\). Realizing the
polynomial as a Vandermonde quotient with \(d\) auxiliary nodes and one
variable node has denominator

\[
Q^{d(d+1)/2}\prod_{j=1}^{d}j!.
\]

The auxiliary nodes are not asserted to be actual shifted source labels.
This construction is an integer-valued root filter, not automatically a
selected cyclic minor in the original monomial model.

There is a further literal-clearing cost. Homogenize as

\[
B_h(X,C)=\frac{\prod_j(X-n_j C)}{Q^d d!}.
\]

For \(z=p/q\) reduced, \(B_h(p,q)=q^d B_h(z,1)\). At any prime
\(\ell\mid q\), all numerator factors \(p-n_jq\) are units, so

\[
v_\ell(B_h(p,q))=-v_\ell(d!)
\]

when \(Q\) has only primes two and three. Hence the factorial part
supported on primes dividing \(q\) is a further unavoidable denominator.
For \(d=5,Q=2,n_j=1,3,5,7,9,z=19/5\),

\[
B_h(19,5)=-182/5.
\]

The degree-five factor \(5^5\) alone does not make this normalized form
integral. Multiplying by the additional index five repairs it and changes
the norm. Raw monomial determinants retain their ordinary \(q^d\)
clearing law; this failure comes from normalizing an integer-valued basis.

## First-test disposition

With the retained 16-bin paid intervals, take

\[
R=\max(1,\lfloor\log_2(H-l)\rfloor-1).
\]

The five retained sources have the following small local root sets. The
complete future precision includes the first mismatching parity row for
every candidate, counted from zero plus one.

| Source | Initial \(R\) | Candidate roots | Complete future precision |
| --- | --- | --- | --- |
| Original 306 | 4 | 1407, 1423, 1439, 1455 | 7 |
| Modified 306 | 5 | 1471, 1503 | 13 |
| Third 306 | 7 | 11047, 11175, 11303, 11431 | 11 |
| Long trial 1 | 10 | 92095, 93119, 94143, 95167 | 13 |
| Long trial 3 | 11 | 147071, 149119, 151167 | 15 |

All candidates fail by parity before completing one period. The longer
class then misses the interval. This finite implementation is an adaptive
residue test; the polynomial has not supplied a new uniform delay bound.
All 31 native and cleared controls retain their ordinary source as a zero
of the freshly constructed filter, and 2307 nonzero actual phase-pair
values have native norm at least one. The offset remains 5077565.

Primitive nonvanishing alone also does not repair the pair-height bound.
In the five previously declared phase windows, with
\(h\in\{2,4,6,8\}\), \(t\in\{0,2,4\}\), all same-residue pairs
were checked. Only the third 306 source has a strict pair in this family
\(best bound below (0.122)\); the other best bounds exceed \(6,6,74,12\),
respectively. No strict pair in this test needed rescue from an integer
root inside the interval. These are limitations of this declared pair
family, not of bounded circuit combinations or nonlinear selected minors.

## Prime counting remains a separate open input

For odd-rooted words,

\[
2^{e_0}S_{\sigma w}=3S_w+D.
\]

For any modulus \(v\mid D\), the zero class is therefore rotation-stable.
If \(\gcd(A,K)=1\), every word is primitive and its orbit has size \(K\),
so the number of words with \(v\mid S_w\) is a multiple of \(K\).
The expected count \(N/v\) is not an upper bound. For \(A=23,K=14\),

\[
D=3605639=79\cdot45641,\qquad N=\binom{22}{13}=497420,
\]

the word

\[
(1,1,1,2,2,2,1,1,1,5,1,1,2,2)
\]

has \(S=17571785=385\cdot45641\), although \(N/45641<14\).
Thus a mean below one rotation orbit does not exclude zero. The declared
finite count gives 6342 zeros modulo 79, 28 modulo 45641 and no joint
zero. This refutes the mean-as-bound shortcut; it does not refute a
source-conditioned choice of modulus or a quantitative joint-residue
estimate. No such uniform estimate is proved here.

## Remaining link

The live gap is a uniform paid selector with an independently justified
source nonvanishing or root-exclusion argument, or a sufficient context,
repetition or strict-target supplier. The compatible-lift theorem and the
sufficient completeness threshold do not close that gap and do not close
the line. Equivalence with a target is not a method-impossibility theorem.
No additional recognized open-problem implication is known beyond the
assigned L526 relation; no strictly weaker keystone standing is asserted.
