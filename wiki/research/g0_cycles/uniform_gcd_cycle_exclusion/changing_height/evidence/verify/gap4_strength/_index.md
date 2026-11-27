---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/gap4_strength
title: Coverage and strength of the constant-height exclusion
desc: "The two half-coordinate gaps cover even-even least-period sources, but no inspected link covers all odd-gcd or coprime sources. The constant-height exclusion remains unclassified relative to L526."
tags: []
sources: []
created: 2026-10-26T16:53:39Z
updated: 2026-10-26T16:53:39Z
---

# Coverage and strength of the constant-height exclusion

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/gap4_strength/main.py|main.py]]: ...

***

**Ruling: open relative to L526; no strictly weaker keystone is confirmed.**
The nonconstant-half-height selector and the residual constant-height
exclusion, together with the stated held links, exclude an **even-even
countercycle of globally least primitive odd period**. The inspected links
do not show that a countercycle of that form must exist. Primitive sources
with odd common divisor, including coprime totals, retain separate open
obligations. This is a failure of the proposed coverage argument, not a
disproof of the implication from the two unproved assertions to L526.

For the constant-height step alone, L526 implies both its restricted
actual-cycle form and the full-integrality formal-word form defined below.
Neither converse is established. The formal return equations reconstruct
the same restricted integer source; they do not cover arbitrary cycle
shapes merely because their variables have different names.

**Subject.** This focused examination concerns the changing-height page's
**End-to-end sketch and exact gaps**, especially the interaction of its
large-discrepancy, constant-height, other-common-divisor and coprime cases,
and the target in the sum-fold-complement page. Examination date:
2026-10-26 UTC. The public mathematical subjects are preserved in
[the subject snapshot](../../assets/gap4_strength_subject.txt); paths mark
each source. The reviewer is separate from the construction and its
supervision. The supplied context included existing strength ratings, and
the earlier focused selector assessment was read. This is not a blind
whole-statement audit, and it confers no verification tier.

## Exact target, source, and selector

Write $W$ for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
for every integer $n\ge1$ and $p\ge1$,
$T^p(n)=n$ implies $n\in\{1,2\}$, where $T(n)=n/2$ for
even $n$ and $T(n)=(3n+1)/2$ for odd $n$.

A nontrivial positive cycle has a primitive odd exponent word
$w=(e_0,\ldots,e_{K-1})$, with positive integer letters, total
$A$, and

$$
\Delta=2^A-3^K>0,\qquad
\rho(w)=\sum_{j<K}3^{K-1-j}2^{e_0+\cdots+e_{j-1}},\qquad
x_i=\frac{\rho(\operatorname{rot}_i w)}{\Delta}.
$$

Ordinary closure is $\Delta\mid\rho(w)$. It makes all phases
positive odd integers and gives exact valuations in
$2^{e_i}x_{i+1}=3x_i+1$. Primitivity of the word is equivalent to
primitive odd orbit period. A nontrivial cycle cannot contain 1, so its
product identity gives $3^K<2^A<4^K$. A globally least primitive
period is selected among **all** nontrivial positive integer cycles, not
only among a chosen height or parity class.

Let $\mathcal I_{r,b}$ be the set of positive exponent words of length
$r$, total $b$, positive conductor, and full ordinary closure;
repeated presentations are allowed in this target set. For an even-even
source put $K=2t,A=2a$,

$$
D=2^a-3^t,\quad M=2^a+3^t,\quad
h_i=\sum_{j<t}e_{i+j}-a,\quad h_{i+t}=-h_i.
$$

The half-target form of part (i) is

$$
\mathsf H:\quad
\text{every primitive ordinary nontrivial even-even source with
nonconstant }|h_i|\text{ has }\mathcal I_{t,a}\ne\varnothing.
$$

The more permissive matching-slope form $\mathsf F$ permits any
occupied target cell

$$
(r,b)=(jK/g,jA/g),\qquad 1\le j<g,\qquad g=\gcd(K,A),
$$

on that same source domain. L1074's nonzero formal weight calculation gives
$Kb=Ar$; it does not impose this restriction on every conceivable
nonlinear integer operation. L1080's affine coefficient transport applies
once such an integral target has been found. For an integral source, its
half-target criterion is already $D\mid\rho(v)$, not a proof that a
suitable $v$ exists.

Either target form supplies a genuine primitive-period decrease. Its
primitive target period is at most its displayed length, strictly below
$K$; matching slope and $A/K<2$ prevent the all-2 presentation of
the trivial odd cycle. Determinism prevents it from sharing a value with
the primitive source. These are consequences of target occupancy, not
additional existence results.

One must not identify $\mathsf F$ with $\mathsf H$. Repeating an
occupied target at level $j$ gives the half cell when
$j\mid g/2$. L2111 proves the equivalence with occupancy at **some
divisor level** of $g/2$; it supplies no converse from unrestricted
levels $1\le j<g$. Both selector forms are nevertheless sufficient
to contradict a globally least source in their own domain.

## The complete case partition

Take a hypothetical nontrivial cycle of globally least primitive odd
period. The following partition is by **primitive source totals**.

| Source case | What the inspected links supply | Obligation remaining |
| --- | --- | --- |
| $g$ even, $\lvert h_i\rvert$ nonconstant | The source lies in the domain of part (i). L1068 already excludes maximum absolute half discrepancy at most two. | Part (i) at the remaining profiles; if assumed, it gives the shorter integer target contradiction. |
| $g$ even, $\lvert h_i\rvert\equiv H$ | $H=0$ contradicts primitivity. L1082 excludes $1\le H\le20$. L1071 gives a shorter nontrivial integer cycle if $\gcd(2^H+1,D)=1$. The difference test excludes $\gcd(2^H-1,M)\le3$. L1084 forces a large positive reversal output in any remaining ordinary source. | Exactly part (ii): the large-output, noncoprime constant-height residual. |
| $g>1$ odd | Eligible balanced shifts and matching-slope targets have order dividing an odd number; no integral half cell exists. L1068 excludes a source if any eligible shift has one-sided maximum discrepancy at most two. L2900 supplies a descent in its constant-odd-trace-mass, coprime-normalizer classes, including some order-three cases beyond discrepancy two. | A uniform exclusion or an original-rank-decreasing integer target for the complement of these scoped classes. Variable odd trace mass and surviving normalizer factors remain. No reduction to (i) or (ii) is supplied. |
| $g=1$ | There is no proper balanced integral shift, no proper matching-slope formal affine target, and no nontrivial trace order dividing both totals. L1070 excludes a particular two-point crossing method throughout the cell $(306,485)$. | An integer-specific exclusion or operation outside those interfaces. L1070 is a method obstruction, not an exclusion of all integer cycles in that cell. |

The constant-height difference test follows directly from the normalized
difference equation. Put $L=2^H-1$, $p=\gcd(L,M)$.
Ordinary difference integrality and the half return imply
$L/p\mid U_i$. A positive-to-negative crossing, supplied by
antiperiodicity, satisfies $0<3U_i<L$. Thus $3L/p<L$, or
$p>3$. For $H=0$, the identity
$h_{i+1}-h_i=e_{i+t}-e_i$ makes the word half-periodic, so a
primitive even word cannot occur. These deductions account for the
boundary cases in the table.

This resolves the overlap among the five named parts:

- Large **half** discrepancy, part (iii), introduces no third half-height
  shape: it is nonconstant or constant and is covered by (i), (ii), and
  their held consumers. Large discrepancies for odd-order shifts remain
  within the odd-gcd row.
- If the nonhalf language in part (iv) means a target level
  $j\ne g/2$ for an even-even source, those targets are alternative
  operations, not extra primitive source cases. One successful selector
  suffices; it need not produce every eligible target. If it means source
  totals that are not both even, those sources remain in the last two rows.
- The coprime case, part (v), remains genuinely outside the half-coordinate
  hypotheses. No inspected identity moves it into their domain with a
  useful primitive-rank comparison.

Consequently the established conditional conclusion is

$$
(i)+(ii)+\text{the held links}
\Longrightarrow
\text{every globally least countercycle, if one exists, has odd }g.
\tag{1}
$$

It is **not** established that the hypotheses of (1) imply $W$.
Nor does (1) assert that every even-even countercycle is excluded: a
shorter target could lie in an omitted odd-gcd class.

If both (i) and (ii) are worded only over globally least countercycles,
their conjunction, with the held links, is exactly the assertion that
no globally least countercycle is even-even. The forward direction is the
table; the reverse makes both restricted premises empty. This precise
intermediate assertion is not the absence of every countercycle.

The stronger author-recorded constant-height refinements narrow the
least-period residual to $H\ge37$, $H\ne39,43$, and $r\ge19$
reversals per half, **conditional on their stated finite evidence and the
L328/Rhin input**. They do not change the source partition. L328 derives
$|\log_2 3-p/q|>1/(360q^{143/10})$ from Rhin's published Proposition;
the source's recorded standing is **claims checked, proof not verified**.
The underlying proof is not rederived here. The same qualification is
owed by the one/two-block base if it is used. The elementary implication
ruling and (1) need neither that base nor L328.

## Part (ii): actual and formal statements

For constant $|h_i|=H>0$, put

$$
B=2^H,\quad b=3^{\nu_3(B-1)},\quad c=(B-1)/b,\quad
U_i=2^{-\min(h_i,0)}(x_i-2^{h_i}x_{i+t}),\quad
W_i=\operatorname{sgn}(h_i)U_i/b.
$$

Let $\mathcal R$ be the family of **primitive positive rational
source words** with even-even totals, $D>0$, constant $H\ge21$,
$\gcd(B+1,D)>1$, $\gcd(B-1,M)>3$, integral difference
coordinate (equivalently $M\mid\rho(w)$), and a reversal with
positive output $W$ satisfying $3W\ge c$. These are the exact
residual guards of part (ii); no full sum integrality is put into the
definition of $\mathcal R$.

The all-source formal assertion is

$$
\mathsf E_{\rm form}:\quad
\forall w\in\mathcal R,\quad D\nmid\rho(w).
\tag{2}
$$

Equivalently, $\mathsf E_{\rm all}$ says there is no ordinary
positive integer cycle whose primitive word lies in $\mathcal R$.
The equivalence uses $\gcd(D,M)=1$: in this family, ordinary
source closure holds exactly when $D\mid\rho(w)$.

The least-period version $\mathsf E_{\min}$, which the
sum-fold-complement target explicitly uses, says there is no **globally
least-period** countercycle in this residual family. It need not exclude
a nonminimal cycle of the same shape if some smaller cycle has another
shape. The statements therefore satisfy the established chain

$$
W\Longrightarrow\mathsf E_{\rm form}
\Longleftrightarrow\mathsf E_{\rm all}
\Longrightarrow\mathsf E_{\min}.
\tag{3}
$$

For the first arrow, a violation of (2) supplies $DM\mid\rho(w)$,
hence a nontrivial positive ordinary cycle, contradicting $W$.
The last arrow is set inclusion. Both converses to $W$ remain open;
the reverse from the least-period to the all-source statement is also not
established. Part (ii) alone leaves nonconstant even-even least sources as
well as the odd-gcd and coprime cases.

Vacuity proves the first arrow of (3). It does **not** prove equivalence
for a statement restricted to one shape of counterexample. An unrestricted
assertion excluding every countercycle, or supplying a smaller countercycle
from every globally least one, would be equivalent to $W$. Replacing
the present restricted domain by that unrestricted domain changes the
question.

## The normalized return-ring form retains the same source

The family used by L2005 and L2051 is an exact alternative to (2), not a
relaxation to independently chosen local data. A positive half word
$\alpha$ of length $t$, total $a$, and an odd number $r$
of designated reversals determines the source. Require
$\alpha_i>H$ at reversals. Starting at sign $+1$, normal
positions have paired exponents $(\alpha_i,\alpha_i)$, and a
reversal at sign $s$ has
$(\alpha_i+sH,\alpha_i-sH)$, then flips the sign. This reconstructs
one positive-letter word with the specified half heights. Primitivity,
both gcd guards, the difference condition and the large-output guard from
$\mathcal R$ must still be tested on that word.

Orient each pair as $(l,\sigma)$, with
$S=l+B\sigma$, and put

$$
G=\gcd(B+1,D)\gcd(B-1,M),\qquad F=(B^2-1)/G.
$$

Break $\alpha$ into runs from immediately after a reversal through
the next reversal. On run $k$, use its **actual** length $q_k$,
total $A_k$, and numerator $R_k=\rho(\text{run }k)$, and set

$$
z_k=\frac{l_k-\sigma_k}{F2^{A_k-H}}.
$$

The exact cyclic return is

$$
2^{A_k+A_{k+1}}z_{k+1}
=3^{q_{k-1}+q_k}z_{k-1}+GR_k.\tag{4}
$$

All $z_k$ have the same reduced denominator as the source phases.
Here is the integrality seam. One integral $z_k$ propagates by the
index-advance-two recurrence to every index, since $r$ is odd and
the known denominators are prime to two. Put
$\tau_k=2^{A_k-H}z_k$,
$\kappa_k=3^{q_{k-1}}z_{k-1}$. The block equations modulo $G$
swap these coordinates with multiplier
$3^{q_k}/2^{A_k-H}$. Around the odd run loop that multiplier is
$3^t B^r/2^a\equiv-1\pmod G$: use $B=-1,2^a=3^t$
modulo $\gcd(B+1,D)$ and $B=1,2^a=-3^t$ modulo
$\gcd(B-1,M)$. Thus
$\tau_k+\kappa_k=0\pmod G$, and the actual inverse phases

$$
\sigma_k=\frac{\tau_k+\kappa_k}{G},\qquad
l_k=\sigma_k+F\tau_k
$$

are ordinary integers. Forward transport to an interior phase leaves only
power-of-two denominators, while its known rational denominator is odd;
it is integral too. Positivity and oddness follow from the same rational
source and the literal word. Conversely ordinary closure gives integral
$z_k$ through the two conductor divisibilities and exact binary
division. Scaling by the least odd denominator proves equality of reduced
denominators, not just simultaneous integrality.

The purely formal version, with unknown cyclic $z_k$ satisfying (4),
has the same meaning when the block data are genuine. The advance-two
cycle has total gain $3^{2t}/2^{2a}<1$, hence a unique rational
solution. It is the normalized solution of the reconstructed word.
There is no freedom to choose unrelated return coordinates or artificial
numerators $R_k$.

Thus excluding integral $z_k$ on this residual formal family is
equivalent to $\mathsf E_{\rm all}$, with the same one proved
direction from $W$ and the same open converse. Extra inverse
congruences do not supply a new gap after full normalized integrality.
Conversely, removing ordinary sum integrality and merely prohibiting
every difference walk would be a different, stronger assertion. The
unrestricted difference-only version is the refuted L1083. Its height-31
example is not a counterexample to the guarded residual assertion: the
sum-conductor coprimality and small-output distinctions must be retained.

The normalization theorem itself does not require a primitive presentation
and does not prove that its source has globally least period. If the
proposed formal exclusion quantifies over **all** admissible residual
presentations, including repeated ones, call it $\mathsf E_{\rm pres}$.
Then $W\Rightarrow\mathsf E_{\rm pres}\Rightarrow\mathsf E_{\rm all}$.
No reverse from $\mathsf E_{\rm all}$ to
$\mathsf E_{\rm pres}$ is asserted: repetition changes the conductor
factors and can change the gcd guards. This broader formal wording also
has no established converse to $W$. The presentation formula below
still prevents an odd-total primitive orbit or a nonconstant primitive
half profile from becoming a nonzero constant-height source by repetition.

## Representation and control tests

For a primitive source word with totals $(p,q)$, display it $d$
times with even length and total. If $d$ is even, every displayed
half contains whole primitive periods, so all half heights are zero.
If $d$ is odd, both $p,q$ were already even, and deleting the
$(d-1)/2$ whole periods from a displayed half leaves exactly the
primitive half-height formula. Rotation only rotates that list.
Consequently repetition and rotation cannot turn an omitted primitive
parity class into either nonconstant or nonzero constant half height.

Changing values while enlarging a source is not enough either. If an
omitted cycle of primitive totals $(p,q)$ is used to construct an
even-even source of totals $(2p,2q)$, its old word is already an
occupied half cell of the new source. Part (i) may return that old word.
The decrease must be below the **original** least primitive period, not
only below the artificially enlarged word.

The checker directly verifies these comparison cycles:

| Map | Odd states | Primitive exponent word | Totals |
| --- | --- | --- | --- |
| $3x-1$ | $5,7$ | $(1,2)$ | $(2,3)$ |
| $3x-1$ | $17,25,37,55,41,61,91$ | $(1,1,1,2,1,1,4)$ | $(7,11)$ |
| $5x+1$ | $1,3$ | $(1,4)$ | $(2,5)$ |
| $5x+1$ | $13,33,83$ | $(1,1,5)$ | $(3,7)$ |
| $5x+1$ | $17,43,27$ | $(1,3,3)$ | $(3,7)$ |

All have coprime primitive totals. In the family formed by these fixed
cycles and all their rotations and repetitions, both half-height source
domains are empty, while exclusion of nontrivial positive cycles fails
(use 5 for the minus map and 13 for the multiplier-five map). This is an
exact **family separation of the domain-and-descent logic**. It neither
proves the universal constant-height assertion for all cycles of those
maps nor separates (3) within positive integer $3x+1$ arithmetic.
No assertion about divergence of $5x+1$ is needed.

Keeping $D>0$ unchanged for positive $3x-1$ cycles would make
the premise globally empty, because their full conductor is negative.
Keeping $A<2K$ for $5x+1$ would also discard every positive
cycle, since $2^A=\prod(5+1/x_i)>5^K$. These are artificial
separations, not natural transports of the forcing-one theorem. The
natural analogues change those signs and slopes; the primitive-domain
obstruction in the table remains. The no-lift-of-1 argument must also be
adjusted: the multiplier-five map has two odd values on the cycle of 1.

A same-map rational control is the primitive word $(1,1,3)$, with
cycle $19/5,31/5,49/5$. It has odd 2-adic-unit phases, positive
values above one, coprime totals, and zero half height in every even
repetition. It separates these restricted domains from cycle exclusion
only in that rational/2-adic sense. It is not a positive ordinary integer
countercycle and does not establish strict weakness for $W$.

An additional structural diagnostic is
$w=(1^{12},2,3,7)$, with primitive totals $(15,24)$, three
letters above one, and reduced source denominator $2428309$.
The only proper balanced shifts are 5 and 10; their maximum positive
discrepancies are 6 and 3. The order-three normalized trace has odd
masses $5,37,73$. Thus neither the maximum-two condition nor the
constant-odd-mass condition is automatic on formal odd-gcd words. This
is a rational diagnostic for those precise structural predicates, not
a source surviving all integer exclusions or a refutation of a uniform
integer-specific repair.

## Reading depth, execution, and the remaining question

The source encoding, primitive-period arguments, normalized half split,
balanced crossing calculation, constant-height gcd and small-return
consumers, affine target criterion, return-ring integrality seam, and
constant-odd-mass trace proof were checked algebraically. These consume
the mathematical content of L1068, L1069, L1071, L1074, L1080, L1084,
L2005, L2051, L2111, and L2900 at their stated scopes. Their corpus tiers
are not changed by this focused report.

The L1082 graph reduction was read and its full evidence replayed.
The L1070 two-point obstruction was rederived and its complete 305-case
remainder replayed. The existing full evidence entry points for L1068,
L1071, changing-height reconstruction and half-coordinate integrality
passed; the sum-fold-complement entry point passed its complete
`--section normalization` check. The latter covers 500 source-identity
tests and 3,999 return rings. These are author-code replays, with their
declared finite scopes.

The supporting proofs for L2001--L2004, L2006 and L2007 were read for
their hypotheses and reductions. Their large finite census and tail
remainders were **not** independently replayed here. The tighter
$H,r$ frontier above is an explicitly conditional use of those
author-recorded results, not new certification of them. The statements
of L2008, L2012, L2014 and L2017 were inspected for scope: all retain
constant-height or explicit local premises and supply no general source
representation. Their proofs are not checked by this report. L1083's
statement and described rational counterexample were inspected; its long
return was not replayed. L328's normalization and source qualification
were read, without a new proof audit or PDF-image check of Rhin. The G0
failure account was read after the relevant source mathematics.

The [independent diagnostic](main.py) uses exact integers and fractions,
the repository evidence harness, no cached inputs, and an explicit failure
guard effective under optimized Python. It checks 345 primitive words of lengths one
through five over $\{1,2,3\}$, their 5,121 eligible rotated repeated
presentations with repetition count at most six, the nine signed,
multiplier and trivial cycles, the two structural fixtures, and all
2,461 admissible return rings with half length at most four, letters in
$\{1,2,3,4\}$, and heights one through three. It also checks the
forcing-one normalized return $19/59$, which becomes integral at
forcing 59. All tests passed. These finite diagnostics corroborate the
identities and scope distinctions; none proves an open implication.

From the repository root, run the complete diagnostic with:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/gap4_strength/main.py
```

The expected runtime is a few seconds. All fixtures are literal inputs in
the program; it writes no output files. A failed check returns a nonzero
status, including with optimized Python.

For $\mathsf E_{\min}\Rightarrow W$, a decisive missing result
would be: if any countercycle exists, a globally least one lies in the
residual constant-height family. For
$\mathsf E_{\rm all}\Rightarrow W$, it would suffice to construct
some genuine residual constant-height countercycle from an arbitrary
countercycle, preserving positivity, literal forcing one, and full
ordinary closure. For (i)+(ii) to imply $W$, a weaker bridge to a
globally least even-even source, or an independent exclusion of the
surviving odd-gcd/coprime cases, would suffice. None is supplied by the
inspected links.

The first representation test, rotation or repetition of the same orbit,
fails by the exact primitive-height formula. The first test of an enlarged
source construction is its rank against the original countercycle; an
already occupied old target fails that test. A strict-weakness ruling
instead needs a separation satisfying the relevant universal formal
assertion while preserving the intended source arithmetic. The checked
control families establish only the limited separations explicitly stated
above. No such full separation or coverage bridge is held. The one-pass
answer is therefore **unclassified/open, with the exact coverage gaps
identified**, not equivalence and not a strictly weaker K claim.
