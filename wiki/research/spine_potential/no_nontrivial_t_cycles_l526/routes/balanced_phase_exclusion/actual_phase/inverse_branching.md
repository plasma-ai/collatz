---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching
desc: |
  Powers of the full positive Green function give an exact branching
  credit. Complete word entropy and a positive transient defeat two
  uniform suppliers. A finite-exception lemma isolates a sharper
  contraction question, retaining every periodic return.
tags: []
sources: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching

***

This is an editable proof sketch for a strict improvement of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|positive
inverse Green bound]]. It uses the actual integer inverse branches,
including their literal additive term and full integrality condition.
The quantitative target remains open. All constructions and conditional
implications here are Plasma AI author work at tier 0; no external
source theorem or independent verification is consumed.

## Target and argument map

For `s>1` and positive odd `n`, put

\[
 R_a(n)=\frac{2^a n-1}{3},\qquad
 T_s f(n)=\sum_{a\ge1\atop 3\mid 2^a n-1}
                   (3/2^a)^s f(R_a(n)).                 \tag{1}
\]

Every branch in (1) is positive and odd. An exponent word of length
`m` consumes the full address modulo `3^m`; large exponents are not
discarded. The normalization is `P_p=Lambda_p T_s` for
`p=1-2^(-s)`. The finite potential

\[
 V_s=\sum_{m\ge0}T_s^m1,\qquad
 T_sV_s=V_s-1,\qquad
 V_s(n)\le(3n+1)n^s Z_s,
 \quad Z_s=\sum_{z\ge1\ {\rm odd}}z^{-s}              \tag{2}
\]

is supplied by
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]].
Its strict drift has no uniform slack. The direct full-cycle target,
in this normalization, is some `u>1` and common `d>u/600000` with

\[
 T_u^m1(n)\le C(n)e^{-dm},\qquad C(n)<\infty
 \quad\hbox{for every positive odd }n.                \tag{3}
\]

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|finite
entry check]] through 200000 gives the density fence
`p_0=(log_2 3+1/(600000 ln 2))^(-1)` for any nontrivial
cycle. If it has `K` odd steps and total exponent `A`, then

\[
 0<A\ln2-K\ln3\le K/600000.
\]

At any root on that cycle, its `j` repetitions contribute at least
`exp(-u jK/600000)` to `T_u^(jK)1`. This contradicts (3)
as `j` tends to infinity. Thus (3), with its stated strict constant,
would imply all of L526. There is no primitive-word restriction or
uncovered finite interval in this implication. No converse is claimed.

The argument now has four parts.

1. Separate first arrivals from periodic returns. Both need the
   improvement in (3); a first-arrival estimate alone is insufficient.
2. Power the finite function (2). This proves a local collision credit
   without losing integrability of the complete inverse sum.
3. Test two proposed uniform suppliers. Full finite-horizon word
   entropy can stay bounded at positive roots. A positive transient
   also defeats the required powered-function drift for every `s>=3`.
4. Absorb any finite verified set of transients into the initial
   constant. This gives an explicit sufficient inequality outside
   that set. Its uniform quantitative supplier is still missing.

## First arrivals do not remove the return obligation

Let `U` be the actual positive odd map, and set
`q_s(z)=(3z/(3z+1))^s`. Write `tau_n(z)` for the first
time its orbit reaches `n`, including time zero. Define

\[
 a_t(n)=\sum_{\tau_n(z)=t}z^{-s}
              \prod_{i<t}q_s(U^i(z)),\qquad
 u_m(n)=\frac{T_s^m1(n)}{n^s}.                        \tag{4}
\]

If `n` is not periodic, it can be visited at most once, and
`u_m(n)=a_m(n)`. If it is periodic with least odd period `ell`
and total exponent `A_C`, put

\[
 Q=\prod_{i<\ell}q_s(U^i(n))
   =(3^\ell/2^{A_C})^s<1.
\]

The deterministic forward map gives the exact renewal identity

\[
 u_m(n)=\sum_{j\ell\le m}Q^j a_{m-j\ell}(n).          \tag{5}
\]

Consequently, with nonnegative sums, an exponential generating
sum at `e^d` is finite precisely when both the first-arrival sum
is finite and `Q e^(d ell)<1`. In that case it equals

\[
 \sum_{m\ge0}e^{dm}u_m(n)
 =\frac{\sum_{t\ge0}e^{dt}a_t(n)}{1-Qe^{d\ell}}.     \tag{6}
\]

The necessity of the return condition already follows from
`a_0(n)=n^(-s)>0`. It cannot be removed by a bound on late
first arrivals. For a hypothetical cycle at the density fence,
`Q>=exp(-s ell/600000)`, so the desired `d>s/600000`
fails that condition. Calling the return inequality an independent
supplier would assume the crucial cycle exclusion.

For example, a bound `tau_n(z)<=B(n)+C log z` on first
arrivals, with `0<C<600000(s-1)/s`, would make their weighted
tail decrease faster than the required rate: compare the remaining
sum with the integral of `z^(-s)` above
`exp((m-B(n))/C)`. Even this strong first-arrival input would
not discharge the separate periodic factor in (6). It is not an
available proof of (3).

**Post-mortem.** The attempted gain from incidence of large starting
integers breaks at a precise implication: exponential decay of
first arrivals does not imply exponential decay of all visits.
The repair must act on the full operator, or control returns by
additional arithmetic. No assertion that every orbit reaches a
finite set is used.

## A convergent nonlinear functional with a local gain

Fix `s>1,r>1`, put `u=rs`, and let `W=V_s^r`. For an
admissible exponent write

\[
 x_a(n)=(3/2^a)^s V_s(R_a(n)),\qquad
 \pi_a(n)=\frac{x_a(n)}{V_s(n)-1}.
\]

When `3` does not divide `n`, these are a probability law, and
the exact powered identity is

\[
 \theta(n):=\frac{T_uW(n)}{W(n)}
 =\left(1-\frac1{V_s(n)}\right)^r\sum_a\pi_a(n)^r<1.  \tag{7}
\]

For a row divisible by three set `theta(n)=0`. Crucially,
`sum x_a^r<=(sum x_a)^r<infinity`; the power construction
is integrable even though substituting the polynomial envelope
in (2) into each branch would not establish that fact.
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904]]
proves (7) and its convergence. This is a new local gain, not a
uniform estimate for (3).

A tempting supplier would bound branching dispersion at every
fixed block of inverse time. For the finite-horizon law with
weights `b^(sum a_i-m)`, that assertion is false.
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
keeps the entire geometric exponent law and proves that, when
`n=-1 mod 3^m`, its entropy is bounded independently of `m`.
More precisely, for `b=2^(-s)` and `rho=(3/4)^s`,

\[
 \Pr(a_1=\cdots=a_{m-t}=1)
 \ge1-\frac{\rho^{t+1}}{2(s-1)(1-\rho)}.
\]

The positive roots `2*3^m-1` therefore have arbitrarily long
almost deterministic initial blocks. This rules out the proposed
uniform block supplier for that law. It does not equate that law
with `pi` in (7), which includes the full Green terminal weight,
or refute a bound with a separate constant at each fixed root.

The Green-weighted proposal has its own exact test. L904 proves

\[
 \theta(3077)>
       (999997/1000000)^r>e^{-rs/600000}
       \qquad(s\ge3,\ r>1).                          \tag{8}
\]

The root is an actual positive transient. Its incoming branch
through `2051` contains the path from 27 with 32 odd steps and
exponent sum 44. A complete finite first-arrival classification
and an infinite-source tail bound show that this branch dominates
the whole Green mass. This defeats a uniform adequate bound for
(7) on all positive odd integers in the stated parameter range.
The witness lies in the verified finite region.

**Post-mortem.** Finite-horizon entropy loses its uniform credit
on positive approximants to a negative address. The powered
functional does retain a different local credit, but an ordinary
positive excursion can make that credit too small. Neither
counterexample defeats a fixed-root asymptotic bound. The next
repair is to retain the initial cost of finite transients, not to
declare a positive entropy rate for a different law without proof.

## Removing a finite set of verified exceptions

Here is a quantitative repair that applies to the full powered
function. Let `F` be a finite set of positive odd integers,
containing one, each of which is known to reach one under `U`.
Put `J=|F|-1`. Suppose the additional, unproved input is

\[
 \theta(n)\le q<e^{-u/600000}\qquad(n\notin F),
 \qquad q>0.                                         \tag{9}
\]

This hypothesis includes all roots outside `F`, with the same
`q`. It is not a statement about typical addresses. Define
`a=(3/4)^u`. Choose

\[
 \max(q,a)<\bar q<e^{-u/600000}.
\]

Such a choice is possible because `log(4/3)>1/600000`.
Then (9) implies, at every positive odd root and every `m>=0`,

\[
 T_u^m1(n)\le C W(n)\bar q^m,                       \tag{10}
\]

where the following constants are finite and explicit:

\[
 S=\sum_{k=0}^J\frac{\bar q}{(\bar q-q)^{k+1}},
 \qquad
 C=\max\left(S,
       \frac{1+(1-a)S/\bar q}{1-a/\bar q}\right).    \tag{11}
\]

Thus finite exceptions cost a starting constant and an arbitrarily
small deterioration from `max(q,a)` to `bar q`; the known
loop at one has rate `a`. Taking `d=-log bar q` in (10)
would give (3), including repetitions.

To prove this, conjugate by the positive function `W`:

\[
 B(n,z)=\frac{T_u(n,z)W(z)}{W(n)}.
\]

Its row sum is `theta(n)<=1`, and outside `F` is at most
`q`. An inverse path starting at `n>1` cannot visit one, since
`U^j(1)=1` for every `j`. It cannot visit any member of
`F` twice either: that would put the member on a cycle other
than its known eventual fixed point. A length-`m` path therefore
has at most `J` transitions whose input is in `F`. Summing
over their possible positions and using the row bounds gives

\[
 B^m1(n)\le S_m:=\sum_{k=0}^{\min(J,m)}
                         {m\choose k}q^{m-k}
                         \qquad(n>1).                \tag{12}
\]

For each fixed set of positions the product of the applicable row
bounds is `q^(m-k)`; imposing the path's actual addresses can
only decrease that sum. Its generating sum is exactly

\[
 \sum_{m\ge0}\bar q^{-m}S_m
   =\sum_{k=0}^J\frac{\bar q}{(\bar q-q)^{k+1}}=S.
\]

At root one, the unique self-loop is exponent two and has
`B(1,1)=a`. Once an inverse path leaves one, it cannot return.
The total weight of exits is at most `1-a`, so

\[
 B^m1(1)\le a^m+(1-a)\sum_{j=0}^{m-1}a^j S_{m-j-1}.
\]

Summing at `bar q^(-1)` gives the second quantity in (11).
Each nonnegative coefficient is bounded by its generating sum.
Finally, `W>=1` implies
`T_u^m1(n)/W(n)=B^m(1/W)(n)<=B^m1(n)`, proving (10).
This proof retains the self-loop and every other repeated word.
It does not assume eventual entry into `F` for an arbitrary root.

For example, the retained finite entry result permits
`F={1,3,...,199999}` and `J=99999`. The large constant in
(11) is harmless for the repetition consumer, which fixes a root
before taking arbitrarily many repetitions. The test in (8) is
then an allowed finite exception, not a refutation of (9).

There is a simpler exact criterion for whether any power can
supply (9). Define the largest full incoming branch fraction

\[
 M_s(n)=\sup_a\frac{(3/2^a)^s V_s(R_a(n))}{V_s(n)},
\]

with value zero on an empty row. For any fixed `s,F`, some
`r>1` gives (9) if and only if there is a common constant

\[
 M_s(n)\le\kappa<e^{-s/600000}\qquad(n\notin F).       \tag{13}
\]

Indeed (9) implies (13) with `kappa=q^(1/r)`, since every
summand in `theta` is at most `theta`. Conversely the sum
of all branch fractions is `1-1/V_s(n)<=1`, so (13) gives
`theta(n)<=kappa^(r-1)`. Taking

\[
 r>\frac{-\log\kappa}{-\log\kappa-s/600000},
 \qquad q=\kappa^{r-1},                              \tag{14}
\]

makes this an adequate strict factor. A zero upper bound may be
replaced by any small positive `kappa`. These inequalities give
all the parameter losses; searching over powers is not necessary
before testing (13). The required extra information is that no
single actual incoming branch owns almost all the complete Green
mass, uniformly outside the specified verified set.

## An averaged gain and its exact address loss

The range `1<s<2` has a useful norm estimate, but it does not
give (13). Extend each finite-depth function to the ternary
integers by its complete residue law, and let `dx` be normalized
Haar measure, obtained from uniform counts on residues. For a
function depending on `k` ternary
digits, the inverse branch `R_a` is a bijection from its
one-third domain at level `k+1` to the level-`k` residues.
Consequently, for `v>=1`, its contribution has norm
`3^(-1/v)||f||_v`. Minkowski's inequality and the complete
geometric exponent sum give

\[
 \|T_s f\|_v\le\gamma_s(v)\|f\|_v,
 \qquad \gamma_s(v)=\frac{3^{s-1/v}}{2^s-1}.         \tag{15}
\]

For `1<s<2`, `gamma_s(1)<1`: strict concavity of
`x^(s-1)` at the midpoint of one and three gives
`3^(s-1)<2^s-1`. Thus some `v>1` still has
`gamma_s(v)<1`, and the nonnegative Green series satisfies

\[
 \|V_s\|_v\le\frac1{1-\gamma_s(v)}.                 \tag{16}
\]

These conclusions follow first for finite residue sums and partial
Green sums, then by monotone convergence. They require no source
flattening theorem. Choose `1<r<=v` also with `u=rs<2`.
Then `W=V_s^r` is integrable, and the exact integral identity
for `T_u` gives a strict average of the same local credit.
Equation (7) defines `theta` wherever `V_s` is finite; its
remaining null set does not affect these integrals:

\[
 \frac{\int\theta W\,dx}{\int W\,dx}
   =\frac{3^{u-1}}{2^u-1}<1.                         \tag{17}
\]

This proves an averaged gain for the actual infinite-address
functional. It does not give its value at a specified integer.
Already for a single depth-`m` cylinder, converting (15) to a
pointwise bound costs `3^(m/v)`, giving only

\[
 T_s^m1(n)\le3^{m/v}\|T_s^m1\|_v
       \le\left(\frac{3^s}{2^s-1}\right)^m.          \tag{18}
\]

Its factor exceeds one and does not approach the target rate in
(3). More refined norm information would still need to locate the
exceptional cylinders: the negative fixed address has a growing
all-one contribution, and L903 transfers each finite law to
positive representatives. Positive integer roots themselves have
ternary measure zero, so (17) neither proves (13) nor an occupation
estimate from those starting points. The choice `1<s<2` earns
real average contraction; upgrading that gain at the actual integer
addresses is the unresolved inference.

## Where the repaired proof still stops

The required input (9) is a uniform bound on the actual complete
Green branch law at every sufficiently large positive odd integer.
No such bound, or its equivalent criterion (13), is held, for
`1<s<3` or for `s>=3`. Its dependence on the full infinite
address is essential. The estimate
(2) gives only

\[
 \theta(n)\le(1-1/V_s(n))^r,
\]

whose known slack tends to zero with the height bound. It gives
no fixed `q` in (9). Replacing the Green law by the
finite-horizon law would require a uniform control of the remaining
Green tails; neither (2) nor the bounded entropy theorem supplies
that comparison. In particular the latter is a counterexample to
one attempted supplier, not evidence of mixing for the former.

A weaker alternative would accumulate the local credits in (7).
On nonzero rows let `K(n,z)=B(n,z)/theta(n)`, and kill a
path at a zero row. Then the exact path identity is

\[
 T_u^m1(n)=W(n)\,\mathbb E_n\left[
       \frac{\prod_{i<m}\theta(X_i)}{W(X_m)}\right].   \tag{19}
\]

For example, if `theta<=e^(-delta)` on a specified set `G`,
an estimate
`E_n exp(-delta N_m(G))<=C(n)e^(-dm)` with
`d>u/600000` would suffice. Here `N_m(G)` counts actual
visits under this `K`, with all other rows and the terminal weight
retained in (19). It is an additional occupation estimate, not a
consequence of pointwise strictness. No such estimate is proved.
The finite-exception argument proves one concrete case of this
idea by controlling the number of exceptional visits; it does not
extend that control to an infinite collection of weak-credit roots.

**Post-mortem and supported next choice.** The first-arrival-only
route leaves the periodic factor unpaid. Uniform finite-horizon
entropy and uniform powered drift on the whole domain fail by
exact controls. The finite-exception repair survives those controls
and makes a precise stronger test available: (13) for a fixed
`s,kappa,F`, or a counterexample to it outside `F`. If that
test fails, the alternative needs a proved bound on repeated visits
to the actual weak-credit set, not a scalar entropy assertion.
The attempt to derive either input from critical summability stops
at this missing arithmetic information. The full gain (3) and L526
remain open.

The conditional flattening source controls specified norm
concentration. It does not presently supply (9), a comparison to
this Green law, or the occupation estimate in (19). No implication
from this inverse estimate to the conditioned coarse kernel is
claimed. The inverse construction has its own full-cycle consumer;
an interface to the other contribution would need a separate proof.

## Essential checks

The separate entry points attached to L903 and L904 use exact
arithmetic and retain their complete inputs. L903 checks full
geometric exponent sums at small ternary levels and separately
checks literal positive/negative matching. L904 follows all 50000
positive odd starts through 100000, retains the four off-branch
arrivals at 3077 and the path from 27, and checks the rational
infinite-tail constants. Their unbounded conclusions use the
displayed proofs. Equations (5)-(7) and (10)-(19) are proof
identities and inequalities, not conclusions from a finite census.
