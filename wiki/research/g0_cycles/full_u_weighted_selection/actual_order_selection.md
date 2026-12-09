---
name: research/g0_cycles/full_u_weighted_selection/actual_order_selection
desc: "Fixed-coefficient denominator descent, ordinary order exclusions, rational binary reset admission, and the remaining actual-source target-selection gap."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/full_u_weighted_selection/actual_order_selection

***

The complete target remains the changing-height half-target implication
for a globally least nonfixed primitive positive ordinary unit cycle of
totals $(2t,2a)$. The [admission sketch](target_admission.md) keeps the
ordinary target, nonfixedness and primitive-period comparison in that
order. The results below concern one literal-template remainder, with
author standing throughout. They do not decompose arbitrary source words.

## The exact remaining source domain

For the twenty-one-edge template, set $g=1004872583$, $M_0=3^{21}$
and $R=1398020$. A surviving least source has an odd number J of
blocks, labels $l_j\ge0$, and

$$
L_f=4J+Rk,\quad k\ge1,\qquad
t=25J+Rk,\quad a=40J+Rk,\quad D=2^a-3^t>0.
$$

Its same-source ordinary boundary coordinate satisfies

$$
2^{36+l}N'=3^{21+l}N+2^lg,\quad
\gcd(N,g)=1,\quad v_2(N)=l,\quad251N\equiv16\pmod{M_0}.
$$

The [conductor refinement](resonant_selection.md) explains why all proper
g divisors already supply a target. In particular,
[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/_index|the simultaneous ordinary residues force $J\ge47518826196561$]],
using every label, not a bounded source census. The first rational
approximation at that denominator is not an ordinary source construction.

The signed positive integer coordinate

$$
Z=(251N-16)/M_0,\qquad
2^{36+l}Z'=3^{21+l}Z+16\cdot3^l-81\cdot2^l
$$

retains both ordinary directions. It is available for actual-order target
selection even when some labels lie below four.

## What the fixed-coefficient repair settles

[[theory/g0_cycles/L12162_stationary_minus_one_obstruction/_index|No stationary correction -1 works, for any rational slope chosen for the source]].
Allowing different corrections is therefore a substantive repair.
Consider one fixed $\gamma\in\mathbb Z[1/3]$ and a nonempty set S
of odd rational corrections. Requiring a legal $(21+l,36+l)$ word
and a successor in S at every state and every $l\ge0$ imposes

$$
\rho(w)=\gamma2^lg+2^{36+l}\delta'-3^{21+l}\delta.
$$

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/_index|Complete carry enumeration classifies this total-closure condition without a denominator bound or a finite-state assumption]].
It forces $\gamma=53\cdot2^{26}/3^{13}$ and the two corrections
$-50264659/3^{13},-40698721/3^{13}$. Every label swaps them.
The corresponding words are exactly the two physical tracks recut
thirteen odd steps earlier. Their odd-block seam does not close.

This proof retains two essential corrections to tempting shadow arguments:
negative slope valuation leaves source bits unpaid, and valuation at
least 37 permits the block to end inside a run of ones. The
[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/shadows|shadow account gives exact local counterexamples and the corrected cases]],
while the
[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/inverse_tree|inverse-tree account gives the complete restricted-lattice reduction]].
The faster paired carry proof covers arbitrary powers of three in
denominators and retains an unbounded-depth control.

No periodic correction path can escape to unbounded depth when gamma is
fixed at that coefficient: every such path lies in a finite depth-13
core. Long abstract positive resonant odd orders with one non-four
label therefore defeat the total supplier. They are not ordinary-source
counterexamples. Recutting or borrowing clocks along a physical orbit
cannot shorten its primitive period; a disjoint target remains possible.

Total closure is stronger than actual-order selection.
[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|The returning signed patterns (5), (4,5), (4,0,5,5) supply a positive partial-graph control]],
and [[theory/g0_cycles/L11063_inverse_lattice_resets/_index|the paid inverse lattice supplies every order over four through seven]].
The classification does not rule out a coefficient selected from a
source with only that source's required transitions, moving coefficients,
or target cuts selected using the whole ordinary order.

[[theory/g0_cycles/L12169_total_closure_denominator_descent/_index|Allowing rational coefficients with new denominator primes does not evade total closure when those primes are coprime to g]].
The unbounded-label shadow forces every correction into
$\mathbb Z[1/3]$ without first restricting the coefficient denominator.
The label-zero identity then forces $\gamma g\in\mathbb Z[1/3]$.
Thus coefficients whose reduced denominator is coprime to g fall back
under L12163. This restriction does not apply to a state whose outgoing
labels are selected from the actual source order.

## Ordinary repairs of the obstruction orders

Let m count non-four labels and L be the longest cyclic four-run.
Remove that run at the final cut, leaving signed affine numerator $B_Q$.
The full source equation is $DZ=3^{25L}B_Q$. Ordinary Z and
$\gcd(D,3)=1$ force $D\mid B_Q>0$. Signed word weights then give

$$
0<a\log2-t\log3
<\frac{65m}{3^{21}}(81/16)^m(2^{40}/3^{25})^J2^{-40L}.
$$

[[theory/g0_cycles/L12165_sparse_nonfour_exclusion/_index|The published additive Matveev bound makes this impossible for $J\ge2^{43}$ and $m\le64$]].
Combining with the ordinary J floor excludes every surviving order with
at most 64 non-four labels, including the cofinal sparse orders used
against total closure. The source theorem uses the actual full conductor,
not the abstract supplier's failure. Matveev (2000), Corollary 2.3,
p.1219, display (2.6) and its $B^*$ clause are explicit published input;
their proof is not re-derived or independently verified here.

For dense orders the displayed majorant can grow. A tested repair uses
a repeated non-four macro. If $P(x)=(ax+c)/b$, $Q(x)=(Ax+C)/B$,
then an ordinary fixed point of $P^h$ followed by Q forces

$$
Bb^h-Aa^h\mid(A-B)c+(b-a)C.
$$

[[theory/g0_cycles/L12166_repeated_macro_conductor_obstruction/_index|For P=(0,9) and Q=(5), the full conductor exceeds the fixed nonzero right side for every positive case]].
Thus every $(0,9)^h,(5)$ order is excluded at arbitrary length. It
has no label four, so this is a distinct dense repair. It uses no
logarithmic form theorem.

## Rational coefficients and exact admission

[[theory/g0_cycles/L12168_rational_reset_admission/_index|A rational reset coefficient supplies every binary order over four and 4+r when its remaining denominator is paid]].
For $q=3^r-2^r$, its coefficient is

$$
H_r=(1689149457835110\cdot3^r-636724606664704\cdot2^r)/(27q),
\qquad z=(H_rZ+Y)/251,
$$

with two states $Y=27781,29287$. Four swaps the states; label $4+r$
resets both to 27781. The positive word identities hold for all r.
For J blocks and m non-four labels, $t=25J+rm$, $a=40J+rm$.
The exact boundary denominator is

$$
q/\gcd(q,4192927693906Z).
$$

In particular $\gcd(D,q)=1$ makes the periodic target ordinary. Internal
phases become integers by their simultaneous dyadic and odd denominators.
Their exact valuations, positivity and nonfixedness precede the least-period
comparison. The target is box-free, not a constructed boxed height profile.

Different merger words give explicit admission certificates for each of
$\{4,5\},\ldots,\{4,34\}$ separately when J is odd. These are not
one supplier on the union alphabet. The denominators remaining after the
ordinary source congruence are paid by prime-order constraints on the
closed conductor. This repairs the integer-coefficient restriction without
claiming arbitrary-order selection.

[[theory/g0_cycles/L12168_rational_reset_admission/controls|The common-prime and clock-interface controls mark the remaining failure points]].
A positive rational closed order satisfying the aggregate resonance is a
71-adic unit in Z while its target still has a pole at 71. Thus that
prime-local admission alone is insufficient. The thirty retained coefficients
also have thirty different rational cores after removing powers of two and
three, so formal redistribution of target clocks and lengths cannot join
this pool. Neither test excludes new matching coefficient classes,
source-dependent corrections or other states.

The [common-coefficient family and its local repairs](../../../theory/g0_cycles/L12169_total_closure_denominator_descent/affine_constructions.md)
retain exact affine words for large labels in a chosen rational class.
The physical Z coefficient is $3^{21}\gamma_0$, not $\gamma_0$.
Congruence-preserving rescalings with genuine denominator 5 or 53 give
locally legal rational targets in the checked range, but their successor
corrections retain those poles. Such states cannot support arbitrarily
large outgoing labels. They are concrete inputs to a restricted return
problem, not a total supplier or an admitted closed target.

For resonant totals, a prime p is excluded from D for every odd J if
$\operatorname{ord}_p(3/2)\mid1398020$ and
$\operatorname{ord}_p(2^{40}/3^{25})$ is even. This includes 5 and 53.
It can pay a denominator only after a closed target exists and its other
denominator factors are cleared. Since $2^{40}-3^{25}=251g$, none
of these primes divides g, so they cannot enlarge the coefficient class
of a total graph. Partial selection must supply the missing return paths.

## Controls on the ordinary conjunction

[[theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/_index|Six strict-band changed-forcing controls have ordinary normalized S and no half admission, but their normalized U is nonordinary]].
Five boundary controls instead admit fixed all-two halves. The identity
$2^{H_i}=1+3|U_i|+2^{\alpha_i}|U_{i+1}|$ at a strict sign crossing
holds for rational normalized coordinates too. Its proposed deficit is
exactly $|U_{i+1}|$; full ordinary U therefore cannot make its smooth
normalization strictly less than one. A mixed coordinate or global
word-dependent selection is needed.

On the literal template, odd-block reflection already pays the full signed
U closure for every rational cyclic boundary order. Requiring it again
cannot distinguish the ordinary residue problem. Conversely, forward and
inverse ordinary congruences admit arbitrarily large finite windows by CRT.
Those windows need not close or have their chosen boundary as global minimum.
The simultaneous global ordinary conjunction remains the required input.

A binomial fraction of suffix words is not a conditional probability of
admission on the actual source residues. Multiplying such fractions around
an order assumes an unproved independence. The existing supplier for all
labels from four through seven is a countercontrol to that proposed obstruction.

## The next missing input

The ordinary conjunction has not supplied a bound on m, a long repeated
context in every order, or a strict word-dependent numerator bound in
the dense complement. A general repeated-macro complement varies with
the whole word; its commutator is no longer a fixed constant. The missing
inequality is unknown, not false by a rational control.

The live construction link is a legal periodic disjoint target with
the full D divisor on the actual ordinary source. One concrete next test
starts with the repaired rational successors and asks for return paths
whose allowed labels follow the actual order. Each pole-bearing state has
only finitely many possible outgoing labels; an unrestricted large-label
entry cannot be assumed. Uniform affine identities require a common
rational coefficient class modulo powers of two and three. That necessity
does not cover pointwise corrections chosen after evaluating the source.
The current thirty-coefficient pool fails the uniform interface test and
cannot be concatenated unchanged. The tested returning
macros show that partial, order-dependent transitions can pay a seam
which total closure cannot. The alternative live link is a nonzero
mixed ordinary form with a paid strict envelope at every surviving
minimum root. The [large-minimum controls](discriminating_controls.md) and [cut analysis](cut_selection.md) retain exact weighted repairs;
the present finite-design theorem does not refute them.

Arbitrary physical-source block coverage remains a separate open link,
even if this literal-template remainder were excluded. Constant absolute
half-height and omitted parity are also separate. No ordinary nonfixed
source, complete half-target implication, or independently confirmed weaker
keystone is claimed.

The classical Collatz conjecture implies absence of nonfixed ordinary
sources and hence the restricted target implication vacuously. The
[rational-image account](resonant_selection.md) gives only a finite-fiber
finiteness consequence of Lagarias's Finite Primitive Cycles Conjecture
for the broader conductor-unit stratum without leastness, not emptiness
or this half-target implication. Neither conjecture is used as a theorem.

All native sign and multiplier controls retain their domains. The
forcing-251 source has $N=16/251$ and Z=0, so its physical-copy targets
are rational; it cannot disprove ordinary admission. Changed forcing
can pay a conductor which unit forcing does not. The absence of native
primitive even-even antecedents gives no sign or multiplier separation.
