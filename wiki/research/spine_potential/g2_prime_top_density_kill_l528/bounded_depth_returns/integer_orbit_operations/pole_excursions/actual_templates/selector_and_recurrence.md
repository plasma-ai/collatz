---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence
title: "Joint valuation-gain selection and donor recurrence"
desc: "Exact positive inverse selection from actual future segments, its cofinal recurrence criterion, and ordinary counterexamples to uncoupled repairs."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Joint valuation-gain selection and donor recurrence

This is the author-recorded proof of [[theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion/_index|L8406's delayed-template criterion]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/_index|source-descent argument]] defines
$z_t,A_t,P_t,K_t,\kappa$ and H2.

## Guard and complete price

Fix $t<s<u$, let $V=W[s,u)$, $L=u-s$ and $a=A_u-A_s$.
Since $F_V(z_s)=z_u$, its inverse at $z_t$ is

$$
m=z_s+\frac{2^L(z_t-z_u)}{3^a}.
$$

It is an integer exactly when $3^a\mid z_u-z_t$.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds|inverse-word induction]] proves positivity and every literal parity,
including all internal ternary divisions. If the original diverges,
[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390's common-future identity gives]]

$$
\frac{\kappa(m)}{\kappa(n)}
=\frac{P_t}{P_V}
=\frac{P_tP_s}{P_u}.
$$

Thus strictness means $P_V>P_t$. The prefix to $s$ supplies no additional
credit. The statement concerns one fixed ordinary $n$ and its actual
future, not a newly selected binary cylinder or a formal 2-adic source.

## Exact endpoint selector

Fix $t<u$ with $z_u\ne z_t$ and $P_t\ge1$. Set
$r(t,u)=v_3(z_u-z_t)$. Let $j_a(u)$ be the position of the $a$-th
most recent odd input before $u$, where it exists, and set

$$
G_t(u)=
\max_{\substack{1\le a\le\min(r(t,u),A_u)\\j_a(u)>t}}
\frac{3^a}{2^{u-j_a(u)}},
$$

with empty maximum zero. A strict delayed template ending at $u$ exists
if and only if $G_t(u)>P_t$.

Indeed, a donor with $a$ odd inputs satisfies its exact guard precisely
when $a\le r(t,u)$. A zero-weight word cannot beat $P_t\ge1$.
For a fixed positive $a$, its shortest suffix starts at $j_a(u)$;
any other suffix of the same weight merely adds leading zeroes.
Removing those zeroes preserves a positive integral inverse and increases
the multiplier. Taking the displayed maximum is therefore exhaustive.

In particular $(3/2)^{r(t,u)}>P_t$ is necessary but not sufficient.
The original-source residue update, for a fixed target $x=z_t$ and
$R=z_v-x$ modulo $3^a$, is

$$
R_{\rm even}'=(R-x)/2\pmod{3^a},\qquad
R_{\rm odd}'=(3R+x+1)/2\pmod{3^{a+1}}.
$$

The original future must supply the bits. This recurrence does not
authorize choosing a favorable ternary digit.

A successful donor can be shortened by reversing from $z_t$ and stopping
at the first multiplier above $P_t$. The retained suffix still comes
from the actual future and satisfies

$$
P_t<P_V\le(3/2)P_t.
$$

Every nonempty proper forward prefix $R$ of the retained word has
$P_R\ge P_V/P_t>1$: the complementary suffix has multiplier at most
$P_t$ by first crossing. The first bit is odd, including the one-bit case.
This reduction preserves strict completion descent, but may increase the
integer source; it does not automatically preserve $m<n$.

The concrete first test is
$n=31$, $t=0$, $s=3$, $u=6$, where $z_s=107$, $z_u=121$ and
$V=110$. Since $121-31=90=10\cdot3^2$,

$$
m=107-10\cdot2^3=27,\qquad T^3(27)=31,\qquad P_V=9/8.
$$

The original starts $111$, so this uses a different actual future phase.

## Contact coordinates and their scope

An exact rational contact can encode the same literal inverse without
supplying its occurrence. Let $W$ be an actual original prefix, let the
integer $p$ be fixed by a native word $Z$, and let $V=Z^rB$ in forward
word order. Set $c=F_W^{-1}(F_B(p))$. Then

$$
F_V^{-1}(F_W(n))=p+\frac{P_W}{P_V}(n-c).
$$

Indeed $F_V(p)=F_B(p)=F_W(c)$, and subtracting these affine identities
proves the formula. The inverse at the ordinary endpoint $F_W(n)$ has
only a power of three as a possible denominator. Since $p$ is integral,
its ternary integrality condition is exactly the integrality condition
on the displayed difference from $p$; the inverse-word induction then
pays every intermediate division and positivity.

This is a correspondence of labelled histories. It is not a bijection
of unlabelled parameter choices, since different phases or factorizations
can name the same history. Deriving $c$ from an already known inverse is
not an occurrence rule, but the identity does not exclude an a priori
arithmetic choice of contacts. Nor does it classify finite positive affine
companions whose endpoints do not merge.

## Large valuation without gain

For any $h\ge1$, put $e=2\cdot3^{h-1}$, $n=2^e$, $t=0$ and
$u=e+2h$. The orbit halves $e$ times to $1$ and then makes $h$ laps
of the cycle $1,2$. Consequently $z_u=1$ and

$$
r(0,u)=v_3(2^e-1)=h.
$$

The valuation formula follows by starting with $v_3(4-1)=1$ and cubing:
if $3\nmid b$, then
$v_3((1+3^k b)^3-1)=k+1$ for $k\ge1$.

All $h$ recent odd inputs occur after $t$. The shortest suffix with
$a$ of them is $(10)^a$, so

$$
G_0(u)=\max_{1\le a\le h}(3/4)^a=3/4<P_0.
$$

Its inverse is $1+(4/3)^a(n-1)$, a positive integer larger than $n$.
The full original depth envelope is $D_n(0)=0$: the initial powers of two
have depth zero, and the first depth-one phase occurs at clock $e\ge2$.

This refutes a supplier based only on large valuation, available odd
inputs, the original price $P_0=1$ and shallow full depth. The family is
convergent and fails the forward multiplier floor at later times. It
does not refute a fixed-source divergent occurrence statement.

## A merge need not occur as a future word

There is a strict positive merge $3\stackrel{110}{\longrightarrow}4$
of gain $9/8$, and $D_4(0)=0$. Nevertheless no expanding delayed
template exists at its target cut zero.

Every future phase of $4$ is on the alternating cycle $2,1$.
After deleting leading zeroes, an even-length word has gain $(3/4)^k$;
an odd-length word has gain $(3/2)(3/4)^k$, greater than one only for
$k=0,1$. Thus only $1$ and $101$ need consideration. Their inverses at
$4$ are $7/3$ and $25/9$, respectively.

For complete convergent test trajectories, the same argument closes the
otherwise infinite future search. Any word starting at $z_s\ge3$ and
ending in $\{1,2\}$ has gain at most $3/(z_s+1)\le3/4$, by the
$x+1$ inequality. Starting at $2$ gives gain below one. Thus, at targets
with $P_t\ge1$, it suffices to check the finite prefix through first $1$
and the two tail words. Exact enumeration gives no success at the
pre-floor targets of $4,13,27$. In particular the strict merge
$11\stackrel{110}{\longrightarrow}13$ does not supply a delayed word
at either pre-floor cut of $13$. All these sources converge.

## Cofinal representation

For a divergent ordinary source $n$, define $\omega_2(n)$ by

$$
m\in\omega_2(n)
\quad\Longleftrightarrow\quad
\text{for every }b,S\text{ there is }s>S
\text{ with }z_s\equiv m\pmod{2^b}.
$$

A strict merging ancestor is a positive integer $m$ having a literal
merge with $n$ and $\kappa(m)<\kappa(n)$. Then strict delayed templates
exist at cofinally many target cuts if and only if some strict merging
ancestor belongs to $\omega_2(n)$.

For the forward implication, every successful inverse satisfies

$$
m+1\le(z_t+1)/P_V<K_t\le\kappa(n).
$$

Completion finiteness and $K_t\le\kappa(n)$ follow from
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924's completion bound at $z_t$, where $\kappa(z_t)=P_t\kappa(n)$]].
There are only finitely many candidate integers. Choose a fixed $m$
occurring at cofinally many target cuts. One merge
$T^{L_0}(m)=z_{t_0}$ fixes an integer clock offset $d=L_0-t_0$:
$T^{t+d}(m)=z_t$ for every $t\ge t_0$.
The orbit diverges and has no repeated value, so every later visiting
clock is unique. Thus the relevant donor lengths equal $t+d$ and tend
to infinity. Their starts $s>t$ tend to infinity, and equal parity
words imply $z_s\equiv m\pmod{2^{t+d}}$. This proves $m\in\omega_2(n)$.

Conversely, given a strict merging $m\in\omega_2(n)$ and any sufficiently
late $t$, put $L=t+d>0$. Choose $s>t$ with $z_s=m\bmod2^L$.
The two ordinary sources have the same first $L$ parity bits. The actual
segment $W[s,s+L)$ therefore maps $m$ to $z_t$, and L8390 gives its
unchanged strict completion ratio. This works at every sufficiently
late target.

The required accumulation point is an ordinary positive integer and a
strict ancestor. An arbitrary 2-adic accumulation point is insufficient.
Also this is a characterization of a stronger cofinal strategy; one
successful event already supplies descent and needs no recurrence premise.

For the convergent example $27\stackrel{110}{\longrightarrow}31$,
the complete finite orbit and its two eventual phases give

$$
\max_{s\ge0}v_2(T^s(31)-27)=8,
$$

attained at $s=27$, $z_s=283=27+256$. The tail valuations are $1,0$.
The persistent merge lengths are $t+3$, and the word has a delayed
representation exactly for target cuts $0,\ldots,5$. The analogous
maximum for $59\stackrel{110}{\longrightarrow}67$ is $4$, attained
at $s=9$, $z_s=11$, with represented target cuts only $0,1$.
The evidence checks the complete finite trajectories, all common-prefix
lengths, first parity disagreements and the eventual phases. Ratios
$8/9$ for these examples refer to finite original prefix multipliers;
their infinite completions are not asserted finite.

## Controls, standing and the remaining link

The unchanged $110$ inverse $m=(8n-5)/9$ has formal endpoint residual
$-5/4$ for $3x-1$ and $(64n-31)/36$ for $5x+1$; the latter is
$217/4$ at $n=31$. The specific contraction therefore does not persist
unchanged. General word transport, the valuation guard and parity-prefix
identity have analogues for both controls; they cannot by themselves
supply a multiplier-three-specific occurrence theorem.

The finite-capped recurrence proof uses the positive $x+1$ inequality.
The native positive $3x-1$ cycle of gain $9/8$ violates that inequality.
For $5x+1$ a corresponding cap uses $x+1/3$ and needs its own finite
completion premise. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds|height bounds]] isolate the separate exponent
distinction $\log_2(3/2)<1<\log_2(5/2)$.

Both criteria and the counterexamples are author-recorded. No independent
review is claimed. On a fixed least-completion divergent H2 source,
existence of a pair with $G_t(u)>P_t$ is still unproved: no argument
forces even one pair. Large valuation alone,
automatic representation of a merge and bounded donor displacement are
insufficient replacements. No H2-dependent joint occurrence estimate is
held.
