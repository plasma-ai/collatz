---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/auxiliary_forms
title: "Collision-form domains, fixed fixtures and implication scope"
desc: "Original-coordinate collision forms are evaluated at three specified integers, including an identically zero merger form; no nonvanishing premise or classical Z-number implication is inferred."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-29T04:22:02Z
---

# Collision-form domains, fixed fixtures and implication scope

***

The [actual-pair construction](_index.md) uses the collision forms
$AN-B$ of [the point gate](pair_state.md), not a theorem asserting
that auxiliary forms are nonvanishing. Their variable is the
**original positive source $N$**, and their output original is
$\lfloor N/2^j\rfloor$. As polynomials they can be evaluated on all
integers, but their stated orbit meaning holds only on the specified
word cylinders. These are not forms in a current endpoint coordinate.

The three fixed evaluation arguments are

$$
y_0=173654016,\quad
\zeta=14038596381612258492094717403681372,\quad
x_0=14038596381612258492094717403681371=\zeta-1.
$$

Here $x_0$ is the positive original in
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292's counterexample to a different nonvanishing assertion]].
L4292's own form uses a $v$ coordinate. The present evaluations do
not substitute one coordinate for the other.

## Two point-merger forms

After scaling the nonzero coefficient to one, the $9/4$ merger at
12/11 has form $G_9(N)=N-9$ on $N>0$, $N\equiv9\pmod{4096}$,
$j=1$. The $270271/8445$ merger at 250/104 has
$G_s(N)=N-270271$ on $N>0$, $N\equiv270271\pmod{2^{250}}$,
$j=5$.

| argument | $G_9$ | $G_s$ |
| --- | ---: | ---: |
| $y_0$ | 173654007 | 173383745 |
| $\zeta$ | 14038596381612258492094717403681363 | 14038596381612258492094717403411101 |
| $x_0$ | 14038596381612258492094717403681362 | 14038596381612258492094717403411100 |

All evaluations are nonzero, and all three arguments are outside
both word cylinders. Each form vanishes at its own actual positive
source, as a merger test should. The external evaluations say
nothing about those arguments' actual merger histories.

## Forms at the first-height returns

Nine finite return cuts give these seven distinct primitive forms,
all for $j=1$. Each orbit domain includes $N>0$ and the listed
congruence. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|exact evidence]]
derives the coefficients from both literal words and computes all
three evaluations, including domain membership.

| form in $N$ | orbit congruence | at $y_0,\zeta,x_0$ |
| --- | --- | --- |
| $N+1$ | $N\equiv7\pmod8$ | all nonzero |
| $217N+3133$ | $N\equiv507\pmod{2^9}$ | all nonzero |
| $2187N+27319$ | $N\equiv4091\pmod{2^{12}}$ | all nonzero |
| $10700991N+114641851$ | $N\equiv5038075\pmod{2^{24}}$ | all nonzero |
| $1225548873N+11103507821$ | $N\equiv1783422971\pmod{2^{36}}$ | all nonzero |
| $58629334013397N+438543386971433$ | $N\equiv1783422971\pmod{2^{48}}$ | all nonzero |
| $15708460844343311949501N-1422350267583544573250035$ | $N\equiv47634810561719087951471\pmod{2^{77}}$ | all nonzero |

All three arguments are outside all seven orbit domains. The signs
or nonvanishing of these algebraic evaluations supply no ordinary
recurrence or precision-versus-height bound.

## Forms at the large fixed pair

Put $h=6894$ and $n_*=61\,2^{6897}-1$. For $j=1$ the three
cuts of L9343 and L9342 give:

| form in original $N$ | orbit domain, with $N>0$ | at $y_0,\zeta,x_0$ |
| --- | --- | --- |
| $1$ | $N\equiv n_*\pmod{2^{6904}}$ | all nonzero |
| $5\,3^{h+9}(N+1)+139813\,2^{h+3}$ | $N\equiv n_*\pmod{2^{6911}}$ | all nonzero |
| $0$ identically | $N\equiv n_*\pmod{2^{7607}}$ | all zero |

Again every fixture lies outside every orbit domain. The last row
is genuinely the zero polynomial: the two frozen orbit branches
agree identically. It is an equality certificate, not a
nonvanishing premise. Its zero evaluations do not assert that the
three fixtures have these literal words or this merger.

## Equality and growth forms for the two short bridges

The [growing-return construction](growing_return.md) uses the
unchanged original coordinate $N$, with formal prefix $(N-1)/2$.
First fix $h=3088$ and the word domain

$$
N=2^{3091}u-1,\qquad u>0\text{ odd},\qquad
u3^{3088}\equiv615493\pmod{2^{21}}.
$$

Let $X,Y$ be the two gate states and $R,S$ the return states
given by the specified word branches. Their affine extensions define

$$
G(N)=Y-3X-2\equiv0,\qquad C(N)=R-S\equiv0,
$$

$$
H(N)=2^{3112}(R-Y)
=2404971\,3^{3088}(N+1)+8854825\,2^{3091}.
$$

For the second bridge, fix $h=28012$ and the domain

$$
N=2^{28015}u-1,\qquad u>0\text{ odd},\qquad
u3^{28012}\equiv754545\pmod{2^{20}}.
$$

Its equality forms $G_1,C_1$ are likewise identically zero, and

$$
H_1(N)=2^{28035}(R-Y)
=801657\,3^{28012}(N+1)+4707479\,2^{28015}.
$$

| original argument | in either word domain? | $G,C,G_1,C_1$ | $H,H_1$ |
| --- | --- | --- | --- |
| $y_0=173654016$ | no | all zero | positive, nonzero |
| $\zeta=14038596381612258492094717403681372$ | no | all zero | positive, nonzero |
| $x_0=\zeta-1$ | no | all zero | positive, nonzero |

These are exact evaluations: in the displayed formulas the factors
$N+1$ are respectively 173654017,
14038596381612258492094717403681373 and
14038596381612258492094717403681372. No decimal expansion
of the large powers is required. The zeros are identities, not
exceptional violations of a nonvanishing premise. Since the
arguments are outside the word domains, they certify no actual
orbit gate for those three inputs.

For each delayed family of L9345 the domain is the selected
finite-word cylinder together with $N=2^{h+3}u-1$, $u$ positive
odd, $h\ge1$. In the same original coordinate put

$$
Z_h(N)=\frac{3^h(N+1)}{2^{h+3}},\qquad
X_b=\frac{81Z_h-1}{64}\ \text{or}\ \frac{243Z_h+1}{128},
$$

$$
X_{\rm gate}=(3/2)^\ell(X_b+1)-1.
$$

The gate and merger forms are identically zero; the growth form is

$$
H_{\rm family}(N)=
\frac{9897X_{\rm gate}+243c_1+128c_2-32768}{16384}>0.
$$

For every positive $N$, $h\ge1$ gives $Z_h(N)>3/16$,
which makes both $X_b$ positive; $\ell\ge0$ preserves that
positivity and the constant numerator is at least 60353.
Thus every selected delayed-family form has the same
zero/zero/nonzero answers at all three arguments.
Their $v_2(N+1)$ values are 0,0,2, whereas these domains require
$h+3\ge4$. They are outside every such selected domain.

No height-versus-precision nonvanishing premise is selected.
The carry and ceiling changes of coordinates are identities.

## Limits of the separate source-tool argument

The following are reported limitations, not new premises or results
derived by this construction:

1. Fixed-term S-unit rewriting leaves the endpoint's $\{2,3\}$-free
   part with quadratic logarithmic height.
2. The S-unit constant reported in L9906 is ineffective and is not
   uniform in switch count.
3. Two-place $p$-adic repetition requires a word-complexity bound or
   its full power identity.
4. Only eventually periodic words have been excluded by that tool
   program.

L9906 is a contextual report, not a consumed theorem here. L9570
is likewise unexamined in this argument; its conditional Z bridge
is not a premise asserting Z-nonexistence. The elementary periodic
case of the [ceiling representation](pair_state.md) is proved
directly. Nonperiodic ordinary-source exclusion remains open.

## Recognized open problems: the directions actually known

The whole-target minimum supplier implies L528 by its paid descent
consumer; L528 implies that supplier vacuously. The immediate
all-source exit statement is GE exclusion itself. Independently,

$$
\text{Collatz}\ \Longrightarrow\
\text{no positive divergent orbit}\ \Longrightarrow\
\mathrm{L528}\ \Longrightarrow\
\text{GE-, A- and B-exclusion}.
$$

The last implication is proved from the literal languages in the
[sketch](_index.md). A published contextual implication is

$$
\text{Lagarias Periodicity Conjecture}
\ \Longrightarrow\ \text{Divergent Trajectories Conjecture}
\ \Longrightarrow\ \mathrm{L528}.
$$

The source is J. C. Lagarias, *The 3x+1 Problem and Its
Generalizations*, American Mathematical Monthly **92** (1985),
3–23, [DOI 10.2307/2322189](https://doi.org/10.2307/2322189),
printed page 18. The
[[../library/lagarias_1985_generalizations/_index|source card distinguishes the published statement from the revised HTML text]].
Its Periodicity Conjecture is
$Q_\infty(\mathbb Q\cap\mathbb Z_2)=\mathbb Q\cap\mathbb Z_2$.
It would give an eventually periodic parity word to every positive
integer. Such a tail gives a periodic orbit: the repeated word has
a unique fixed point in $\mathbb Z_2$, since its affine fixed-point
denominator is odd, and parity cylinders give uniqueness. It cannot
be the tail of a divergent positive orbit. This rederives the
implication; neither conjecture is used as a proved premise.

No recognized open problem implied by GE exclusion, A exclusion,
B exclusion or L528 beyond these internal consequences is known
here. No converse or proof of strict weakness is claimed. There
is no asserted implication in either direction involving the
classical $3/2$ Z-number problem.

The [integral ceiling dictionary](shadow_limits.md) also identifies
GE exclusion with the coset-106 instance of the restricted-residue
stopping question for $U(y)=\lceil243y/128\rceil$ and
$S=\{0,127\}\pmod{128}$. The all-source stopping assertion
therefore implies GE exclusion; no reverse implication from that
one coset is claimed. The inspected contextual source is
Andrieu--Eliahou--Vivion,
[arXiv:2510.11723v2](https://arxiv.org/abs/2510.11723v2),
Question 3.12, page 14. It is a preprint and is not a theorem
premise here. Its attribution to Dubickas--Mossinghoff,
*Mathematics of Computation* **78** (2009), 1837--1851,
Section 1, [DOI 10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X),
is indirect: that published original has not been inspected for
this account. The coset calculation itself is rederived here.

## Polynomial pair forms and their coordinates

The [polynomial coupling](polynomial_coupling.md) uses exact relation
and collision polynomials, with no nonvanishing premise. Its fixed
source pairs and complete word branches are part of their domains.
The following evaluations distinguish the original source coordinate
from a current output coordinate.

For a fixed tested source $n_*=u2^e-1$ and its chosen prefix, freeze
both literal words. In the **original coordinate $N$**, the relation
residual $X(N)-P(Y(N))$ is a nonzero scalar multiple of

$$
R_{n_*}(N)=(N+1)(N-n_*).
$$

The initial domain is $N>0$ and $N\equiv n_*\pmod{2^{e+1}}$;
later cuts require both complete frozen words as well. The tested
$n_*$ are $31,127,511,8191,2097151,2^{2053}-1,270271$.
Every $R_{n_*}$ is nonzero at $y_0,\zeta,x_0$. Every argument lies
outside every initial domain, since its depth is respectively 0,0,2
and all these sources have depth at least five. Transport through
later frozen words multiplies the relation residual by a nonzero
input affine multiplier, preserving these zero/nonzero answers.
The cubic relation for 511/7 has normalized original-coordinate
residual $(N+1)(N-511)(N+513)$, with initial domain
$N\equiv511\pmod{1024}$; it too is nonzero at all three, outside
the domain.

A concrete quadratic residual for 31/7, at clocks 8/4 and words
11111010/1110, is

$$
Q_3(N)=-\frac{729}{8192}(N+1)(N-31).
$$

All three specified values are negative and nonzero. The literal
lift $N=287$ with prefix 71 preserves the words but gives states
820/121 and $Q_3(287)=-6561$. Thus the special source's polynomial
relation cannot be preserved merely by retaining its word cylinder.

The scalar collision forms $H(Y)=P_{U,V}(Y)-Y$ instead use **current
output state $Y$**. Their orbit meaning is restricted to the specific
pair and word branches in the evidence. There are 15 tested quadratic
forms, at the smaller and 1027-pair entries, advancing-clock cuts and
mergers, and the two fixed 270271/8445 cuts. There are also two cubic
collision forms, at the entry and advanced-output merger of 511/7.
Substituting each of the three number values $y_0,\zeta,x_0$ as $Y$
gives a positive, nonzero value for all 17. These are polynomial
extension evaluations, not assertions about the three originals'
actual current states at those clocks.

Each discriminant used in these tests is a rational number fixed by
the selected polynomial's coefficients, not a separate form with a
free original or output argument. Its square or nonsquare value is
reported at that pair and cut. No substitution of an original fixture
for a current output state is made in that test.

The eight two-input-block/one-output-block identity residuals
$P_{U,V}(Y)-Y(Y+1)/2$ use that same current-output coordinate.
All are negative and nonzero at the three arguments. Their nonzero
coefficients already disprove preservation of the fixed curve;
these fixture evaluations add no merger or exclusion theorem.
The [exact evidence](evidence/_index.md) derives all coefficients
from literal words, checks the normalized original forms and records
these answers separately by coordinate and domain.

The [two-arc reformulation](symbolic_constraints.md) introduces no
auxiliary nonvanishing form. Its geometric parameter belongs to an
infinite GE boundary path with an actual entry. A first non-GE word
alone does not exclude eventual membership. The three specified
positive originals are instead followed completely to 1, at clocks
118,605,887 respectively, so none belongs to the eventual class.
Their first seven letters are 0000000,0011100,1101110; in particular
$x_0$ does start in GE. Neither these coordinate tests nor the
reformulation changes the four source-tool limits above.
