---
name: theory/models_computation/L9700_transient_state_descent/_proof
title: "Proof of L9700"
desc: "Exact two-state identities, a decreasing loop and complete affine envelopes give an ordinary same-type descent."
tags: []
sources: []
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# Proof of L9700

Words are read in application order. For an exponent word t,
$F_t(x)=(3^{|t|}x+N_t)/2^{E(t)}$, where
$N_t=\sum_{j=0}^{|t|-1}3^{|t|-1-j}2^{a_1+\cdots+a_j}$.
Thus $F_{uv}=F_v\circ F_u$. A string of digits below denotes individual
exponents. Put $A=(1,2)$ and $B=(1,2,4)$.

## Ordinary cuts and compatible identities

By [[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697's cut calculation]],
an ordinary closed A/B source has cuts $x=48w-5$ with $w$ a positive
integer. The macro maps on w are $w\mapsto9w/8$ and
$w\mapsto(27w+11)/128$. An A input has $8\mid w$; a B input has
$w\equiv47\pmod{128}$. Both macros have full production maximum
$216w-20$ for $w\geq1$.

The maps

$$
H(x)=68w-7=\frac{17x+1}{12},\qquad
K(x)=34w-3=\frac{17x+13}{24}
$$

are positive odd integers at every ordinary cut. Direct affine composition
gives the following identities. Each row means
$F_tH_{\rm in}=H_{\rm out}F_s$.

| Incoming | Source s | Target t | Outgoing |
|---|---|---|---|
| H | A | 21 | H |
| H | B | 512 | K |
| K | BB | 121712 | K |
| K | BA | 12141 | H |
| K | ABBA | 3211132141 | H |
| K | AABBA | 311131132141 | H |
| K | AAABB | 311111121244 | H |

An entry B, followed by k copies of the BB loop and one exit, gives
exactly the four source and target families in the statement. On each
H-to-H path the slope factors telescope. Unique factorization of the
resulting equality $3^{n_t}/2^{E_t}=3^{n_s}/2^{E_s}$ gives equality
of both types.

A positive exponent word with positive odd integer endpoints has only
ordinary native intermediate phases. Forward calculation gives a power
of two as each intermediate denominator; backward calculation from the
final integer gives a power of three. Thus every intermediate phase is
an integer. The equations $3y_j+1=2^{a_{j+1}}y_{j+1}$ force oddness,
and oddness of the next phase forces each valuation to be exactly
$a_{j+1}$. Positivity follows from forward calculation. This applies
on every row of the table, using the actual integer source cuts.

## Every production, uniformly in the number of loops

The target entry 512 starts at $68w-7$ and ends at

$$
z_0=\frac{459w-5}{64}.
$$

For $R=(1,2,1,7,1,2)$, the slope of $F_R$ is $729/16384$ and
its fixed point is $f=71/101$. For $w\geq1$, $z_0>f$.
Successive loop inputs therefore decrease and remain above f. Every
production in a fixed positive word is increasing in its input. All
loop productions are consequently bounded by those of the first loop;
all exit productions are bounded by those of that exit at $z_0$.

Here is a finite exact certificate for the required uniform envelopes.
From an affine input $pw+q$, record the production $(3p)w+3q+1$,
then divide its coefficients by $2^e$ to process exponent e. For each
of the following words, starting at $68w-7$, every resulting production
$pw+q$ has $p\leq204$ and $p+q\leq184$:

$$
512121712,\quad51212141,\quad5123211132141,\quad
512311131132141,\quad512311111121244.
$$

The same certificate holds for 21. These rational coefficient inequalities,
recomputed in the local evidence, imply $pw+q\leq204w-20$ on the
entire half-line $w\geq1$. The first production is $204w-20$, so
this is the exact maximum. The decreasing-loop argument extends the
finite certificate to every k, including every intermediate production.
The source entry contains $216w-20$, giving strict margin $12w>0$.

The last exit AAABB cannot instead be charged solely against its own
K-input cut: its production ratio to $216w-20$ reaches
$1004345/401408$ at $w=1$. Its charge is the earlier H-entry B
production, retained throughout the excursion. The proof above uses
that charge throughout.

For comparison, the six H-to-H rows A, BBA, BABBA, BBBBA, BAABBA and
BAAABB have source maximum $216w-20$ and target maximum $204w-20$.
For their target productions with slope below 204, the largest thresholds
$(q+20)/(204-p)$ are respectively

$$
\frac2{17},\quad\frac{1215}{8177},\quad
\frac{171393}{1002575},\quad\frac{1215}{8177},\quad
\frac{1416585}{7909063},\quad\frac{5450193}{8791295}.
$$

All are below one. This independently displays the full half-line
obligation for the finite rows; it is not a check at selected inputs.

## Closure and the covered language

Glue the H-to-H rows along the assumed cyclic partition. Every target
phase is positive ordinary and native by the endpoint argument. The
type is unchanged, and $E<2n$ excludes a terminal repetition. Each
target block is strictly below an actual source production in that
block. The finite whole-cycle maximum therefore strictly decreases;
the halving phases lie below their positive unhalved productions.

If every maximal B-run has even length, consume that run together
with one following A as $B^{2k+2}A$, and leave the surplus A's as
single A rows. The case with no B uses only the A row. This proves
the partition corollary. Descent contradicts global minimality of a
hypothetical ordinary nonterminal source; it does not prove that every
ordinary source has the required partition.

For the signed control, the negative A cycle has cut $x=-5$, hence
$w=0$; H sends it to $-7$, merely rotating that cycle at equal whole
height. The positive integer cut condition is essential. The maps
and identities use coefficient three and offset one; no coefficient-five
analogue is inferred. Rational word closure alone does not provide
the positive integer cuts used here.
