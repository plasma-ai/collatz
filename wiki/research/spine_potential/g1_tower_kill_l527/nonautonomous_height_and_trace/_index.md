---
name: research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace
title: "Nonautonomous height and multiplication-trace interfaces"
desc: |
  Exact source-interface obstructions for G1: degree-one affine words
  cannot use nonlinear dynamical height finiteness, rational-base
  normalization does not certify integrality, and the exact orbit clock
  is not one autonomous multiplication trace. Includes an irregular H1
  test word, integer-prefix diagnostics and transported controls.
tags: []
sources: []
created: 2026-10-26T05:03:39Z
updated: 2026-12-09T06:46:49Z
---

# Nonautonomous height and multiplication-trace interfaces

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence/_index|evidence/]]: Exact finite diagnostics for the irregular H1 word, affine height and
reset identities, rational-base halving, and transported controls.

***

The direct dynamical-height and autonomous-multiplication-trace applications
examined here do not supply a proof of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's tending-depth
exclusion]]. The deciding tests are algebraic degree, exact reset errors,
and the distinction between finite digit normalization and integer
admissibility. These are obstructions to the stated applications, not to
all arithmetic dynamics, digit methods or cellular-automaton encodings.

The source statements below were inspected in the published PDFs' text
layers; this is not a page-image fidelity audit. Their complete proofs
were not independently verified. The elementary interface calculations, word
argument and finite diagnostics here are author-recorded. There is no
new verification tier, no excluded general H1 class, and no assertion of
an infinite positive integer orbit with the test word.

## Target and an irregular word

Use the shortcut map

\[
T(x)=\begin{cases}x/2&x\equiv0\pmod2,\\(3x+1)/2&x\equiv1\pmod2.\end{cases}
\]

Write \(d_k=v_2(T^k(n)+1)\). A time \(k\) is present-dominated when
\(3d_k\geq3d_{k+t}-2t\) for every \(t\geq0\). H1 says that, for every
bound \(V\), all sufficiently late present-dominated times have depth
larger than \(V\). It does not say that every odd-run depth tends to
infinity. The following particular word does have that stronger
property, which makes it a convenient diagnostic without using it as a
hypothesis for general H1.

For \(i\geq1\), let \(\tau(i)\) be the parity of the binary digit sum of
\(i\), and put

\[
v_i=4+\lfloor\log_2(i+1)\rfloor+\tau(i),\qquad
 e_i=\lfloor v_i/2\rfloor,\qquad
 \omega=1^{v_1}0^{e_1}1^{v_2}0^{e_2}\cdots .
\]

Here \(1\) selects the odd branch. Let \(K_i\) be the start of block
\(i\). Then \(-1\leq v_{i+1}-v_i\leq2\), \(v_i\geq4\), and
\(K_{i+1}-K_i=v_i+e_i\geq6\). The peak scores
\(3v_i-2K_i\) strictly decrease. All starts \(K_i\) are therefore
present-dominated: every later peak has smaller discounted score, and
scores also decrease within an odd run. These estimates also make the
word's discounted maximum attained.

At an odd position in block \(i\), let \(r\) be the number of remaining
ones, including the present one. The current depth is \(r\). The next
peak lies \(r+e_i\) steps away and dominates every later peak. Thus this
position is present-dominated exactly when

\[
5r\geq3v_{i+1}-2e_i.
\]

No zero position is present-dominated, since
\(3v_{i+1}-2e_i\geq2v_i-3>0\). Consequently the least
present-dominated depth in block \(i\) is

\[
 m_i=\left\lceil\frac{3v_{i+1}-2e_i}{5}\right\rceil
 \geq\left\lceil\frac{2v_i-3}{5}\right\rceil\longrightarrow\infty.
\]

This proves the literal tending condition for the word. Both run lengths
grow logarithmically, their adjacent ratios tend to one, and the word is
not eventually periodic: it has infinitely many zeros and unbounded
one-runs. Neither a periodic phase nor a lacunary run hypothesis is being
used.

If a positive integer orbit realized this entire word, its values at
block starts would satisfy

\[
x_{K_{i+1}}=
 \frac{3^{v_i}}{2^{v_i+e_i}}x_{K_i}
 +\frac{3^{v_i}-2^{v_i}}{2^{v_i+e_i}}.
\]

Set \(\gamma=\log_2 3-3/2>0\), using \(9>8\). The multiplier is at
least \(2^{\gamma v_i}\), and the additive term is positive. Hence

\[
\log_2 x_{K_i}\geq\log_2 x_0+
 \gamma\sum_{j<i}v_j.
\]

Within a block, the odd values increase and the following even values
remain at least the smaller of the two endpoints, so all values would
tend to infinity. More importantly for the height audit,

\[
\frac{v_i}{\log_2 x_{K_i}}\longrightarrow0.
\]

This is a conditional calculation on a hypothetical positive realization,
not an existence assertion. Every finite prefix has actual positive
integer realizers, as follows.

For a length-\(N\) word with \(O_N\) ones, define \(C_0=0\) and update
\(C_{t+1}=3C_t+2^t\) on a one, and \(C_{t+1}=C_t\) on a zero. Then

\[
 2^N x_N=3^{O_N}x_0+C_N,\qquad
 r_N\equiv-C_N(3^{O_N})^{-1}\pmod{2^N},\quad0\leq r_N<2^N.
\]

The residue \(r_N\) realizes the whole parity prefix; equivalently this
follows by lifting the next parity bit, one bit at a time. These
residues are compatible. Each tested word begins with a one, so its
least nonnegative residue is positive. Different rows in the following
table use different finite realizers.

| Blocks | Parity steps | Seed bit length | Last peak depth | Bit length at that peak | Least pd depth in that run |
| --- | --- | --- | --- | --- | --- |
| 4 | 37 | 36 | 7 | 37 | 3 |
| 8 | 79 | 78 | 8 | 82 | 3 |
| 16 | 170 | 169 | 9 | 180 | 4 |
| 32 | 374 | 371 | 10 | 398 | 4 |
| 64 | 825 | 824 | 11 | 884 | 4 |
| 128 | 1821 | 1819 | 12 | 1951 | 5 |
| 256 | 4000 | 3997 | 13 | 4286 | 5 |

The bit-length ratios are exact diagnostics, not logarithms rounded and
substituted into a proof. The infinite height conclusion above follows
from the recurrence, not from this table.

## Nonautonomous dynamical height

Mello, *On quantitative estimates for quasiintegral points in orbits of
semigroups of rational maps*, New York J. Math. **25** (2019), 1091–1111,
[Theorem 5.2, pp. 1100–1101](https://nyjm.albany.edu/j/2019/25-47v.pdf),
uses a finite family of rational maps over a number field, all of degree
at least two, and a wandering rational point. Its target must have no
repeated point along the prescribed orbit, or no point in that orbit may
be totally ramified for any map in the family. It bounds visits with
local proximity at least a fixed
positive fraction of the shifted canonical height. Corollary 5.8 gives
vanishing local proximity divided by composition degree under those
hypotheses. The theorem statement and the start of its ramification
argument were read; the full proof was not checked. No source conclusion
is imported as a premise here.

Apply the hypothesis audit to
\(f_0(x)=x/2\), \(f_1(x)=(3x+1)/2\), target \(A=-1\), and a supposed
positive H1 seed. The fixed number field, finite family and wandering
point would be available. The following obstructions remain.

1. Every word gives \((3^{O_N}x+C_N)/2^N\), whose algebraic degree is
   exactly one. A coefficient's exponential growth is not algebraic
   degree growth. Grouping any number of branches preserves degree one.
2. Every point of every such map has ramification index one. The ratio
   of ramification index to degree is therefore one, not decaying. The
   target \(-1\) is fixed by the odd branch, so the initial repeated
   odd steps of the test word also violate the no-repeat alternative.
3. A nonconstant rational semiconjugacy cannot repair degree. If
   \(h\circ f=g\circ h\) with rational \(h\) of finite positive degree
   and degree-one \(f\), multiplicativity of degree gives
   \(\deg h=\deg g\deg h\), hence \(\deg g=1\).
4. Even an additional theorem giving
   \(v_2(x_k+1)/\log_2 x_k\to0\) would be consistent with the test
   word's H1 condition. H1 supplies increasing absolute depth, not a
   fixed positive fraction of height. The source's canonical height
   cannot simply be replaced by ordinary height in degree one.

The degree restriction cannot be dropped in a general affine analogue.
For \(f(x)=x+1\), \(P=1\), \(A=-1\), both forward orbits have no
repetitions, but at \(t=2^j-2\) the value is \(2^j-1\) and its
2-adic proximity to \(-1\) is \(j\log2\), of the same order as its
ordinary height. There are infinitely many such visits. This is a
control for a proposed general degree-one extension, not a Collatz
counterexample.

A higher-dimensional or non-rational construction is not covered by the
semiconjugacy calculation. No such construction with the source's
hypotheses is supplied here. A new orbit-specific affine theorem would
need a conclusion stronger than normalized depth avoidance and a proof
using the exact branch and integer restrictions; calling it a canonical
height theorem does not supply it.

## Rational-base normalization keeps an integrality obligation

The
[[../library/eliahou_verger_gaugry_2025_cras/corollary_8|published append-one
law]] gives \(\langle T(n)\rangle=\langle n\rangle1\) for odd positive
integers in base \(3/2\). Its short derivation was checked directly from
word evaluation. The
[[../library/akiyama_frougny_sakarovitch_2008/_index|AFS digit-conversion
mechanism]] supplies finite carry transducers. The general source proof
is not claimed independently verified here; the following specialized
recurrence is derived directly.

For digits read least significant first, write
\(\pi(a)=\tfrac12\sum_i a_i(3/2)^i\). To halve, start \(z_0=0\),
and choose \(b_i\in\{0,1,2\}\) from

\[
2z_i+2b_i=3z_{i+1}+a_i.
\]

The reachable carry states lie in \(\{0,1,2\}\), with entries
\((b_i,z_{i+1})\):

| Carry | Input 0 | Input 1 | Input 2 |
| --- | --- | --- | --- |
| 0 | (0,0) | (2,1) | (1,0) |
| 1 | (2,2) | (1,1) | (0,0) |
| 2 | (1,2) | (0,1) | (2,2) |

The exact telescope is

\[
2\pi(b)-\pi(a)=z_L(3/2)^L.
\]

When the input is an even integer's canonical word, the canonical
half supplies the finite solution with terminal carry zero; uniqueness
of each transition identifies it. Leading zeros may be suppressed.
Terminal zero alone is not the integer test: input word \(2\), of value
one, yields word \(1\), of value one half, with terminal state zero.
Thus successful normalization must not replace membership in the
integer language.

This realization is not a new G1 route.
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|The
existing AFS tape route]] already records finite-state halving, external
restriction of both tapes to the canonical integer language, and the
remaining tail-coherent integrality obligation. The present tests are
consistent with that restriction; they do not refute the held machine.

The most direct local charge fails even on valid integer inputs. For
\(n=2^d-1\), the first \(d\) odd steps lead to the even integer
\(3^d-1\), whose word is \(\langle n\rangle1^d\). Halving scans the
appended suffix by

\[
(0,1)\mapsto(2,1),\qquad (1,1)\mapsto(1,1)
\]

where each arrow maps (carry, input) to (output, next carry): the first
digit creates carry one and the next \(d-1\) digits keep carry one and
output one. This gives
arbitrarily long nonzero carry propagation in successful integer
computations. A potential depending only on the carry, or on carry and
a fixed number of adjacent unchanged input/output digits, cannot charge
a strictly positive coboundary on every such interior transition: its
state before and after is identical. This excludes that local charge,
not a potential depending on the complete row or interactions across
successive rows.

The same self-loop occurs at every odd-run exit of every tested
realizer of the irregular word. At its last exits the tested self-loop
counts are \(6,7,8,9,10,11,12\). The independent long-run fixtures use
\(d=2,4,8,16,32,64,128\).

A fixed suffix also misses parity. For every radius \(r\), the
integers \(27\) and \(27+3^r\) have the same length-\(r\) base-\(3/2\)
suffix, allowing leading zero padding, but opposite parity. The suffix
identity follows from the modified division algorithm, or
[[../library/akiyama_frougny_sakarovitch_2008/proposition_10|AFS's exact
residue/suffix dictionary]]. Both halves normalize finitely, with one
output nonintegral and the other integral. Radii \(1,2,4,8,16\) were
checked; the corresponding base-\(5/2\) pairs were checked too.

For a word of length \(L\), the full integer condition is

\[
P_w=\sum_{i=0}^{L-1}a_i3^i2^{L-1-i}\equiv0\pmod{2^L}.
\]

This is a length-dependent boundary condition, not the terminal state
of the halving transducer. A finite word has a nonnegative dyadic
rational value. If it also represents the compatible seed in
\(\mathbb Z_2\), that value is an integer. Fixing one such initial word
is essential; a separately chosen word for every finite prefix does not
fix the seed.

## Autonomous multiplication traces and the reset defect

Kopra, *Rapid left expansivity, a commonality between Wolfram's Rule 30
and powers of p/q*, Theoretical Computer Science **946** (2023), 113668,
[Theorem 3.5 and Corollaries 3.8, 4.9](https://doi.org/10.1016/j.tcs.2022.12.018),
applies to an autonomous rapidly left-expansive cellular automaton and
an initial configuration with a leftmost nonzero symbol. It excludes
eventually periodic traces of the specified width and gives infinitely
many limit points of the right tails. Fractional multiplication by
\(p/q\) in base \(pq\), for coprime \(p>q>1\), is a covered example.
The statements and the periodic-trace propagation argument were
inspected; the full hypotheses and proof for a new automaton were not
verified. The journal PDF is available from the
[author's institutional repository](https://www.utupub.fi/bitstream/handle/10024/174540/1-s2.0-S0304397522007502-main.pdf?isAllowed=y&sequence=1).

There is a useful finite-seed feature here: a terminating integer digit
configuration has a leftmost nonzero symbol. An arbitrary 2-adic digit
configuration need not. But the exact Collatz clock does not evolve by
one autonomous multiplication rule. For the transported family
\(T_{a,c}\), with odd branch \((ax+c)/2\), set

\[
 y=(a-2)x+c.
\]

On an odd step \(y'=ay/2\); on an even step
\(y'=(y+c)/2\). Consequently

\[
2y'-ay=\begin{cases}0&x\text{ odd},\\
c-(a-1)y&x\text{ even}.
\end{cases}
\]

The irregular 170-step integer realizer has 55 nonzero reset defects.
For the actual orbit of 27, the first 70 steps have 29. The first
occurs at \(x=62\), \(y=63\), with defect \(-125\). Long pure odd
runs are pieces of multiplication diagrams restarted from different
values; they are not one trace from one initial configuration.

Even a simultaneous change of coordinates to commuting homogeneous
multiplications cannot remove the affine difference on the whole
branch domains. Directly,

\[
f_1(f_0(x))-f_0(f_1(x))=c/4\ne0.
\]

An injective simultaneous conjugacy preserves commutation. This rules
out that global repair. It does not rule out phase-dependent,
higher-dimensional or history-retaining encodings, or identities
restricted to different admissible domains.

There is a second, independent gap: the source conclusion would not
contradict H1 merely from seeing long constant runs. The explicit test
word is aperiodic. Its shift tails even have infinitely many distinct
limit words \(0^r1^\infty\), one for every \(r\geq1\): start \(r\)
places before the end of a zero-run and let the following one-run tend
to infinity. These words are displayed by a direct two-block
construction, without assuming anything about a positive integer
realizer. Neither eventual periodicity nor a finite set of tail limits
follows from the tending condition. This tests the proposed word-level
supplier; parity shift tails are not identified with the source's
space-time right tails.

A related source, Kari and Kopra, *Cellular automata and powers of p/q*,
RAIRO **51** (2017), 191–204,
[Theorem 5.9, p. 203](https://www.numdam.org/item/10.1051/ita/2017014.pdf),
proves the existence of finite unions of intervals, of measure arbitrarily
close to one, which cannot contain the whole fractional-part orbit of
any positive real under repeated multiplication by \(p/q\). The
existence proof is nonconstructive. The conclusion is about those sets
and all times of one homogeneous orbit.
Neither membership in the specified set nor the homogeneous-orbit
hypothesis is supplied by H1. No generic density inference is used here.

The first test of a nonautonomous cone replacement also exposes what it
must add. Two seeds differing by \(2^m\), \(m\geq N\), with the same
length-\(N\) branch word satisfy

\[
x_N'-x_N=a^{O_N}2^{m-N},\qquad v_2(x_N'-x_N)=m-N.
\]

The dyadic information-loss rate is identical for \((a,c)=(3,1),
(3,-1),(5,1)\). A scalar cone estimate using only that rate does not
supply a distinction. Ordered reset errors and a finite initial
boundary remain additional data, not consequences of expansivity.

## Controls and the one-integer boundary

The Collatz-family controls use the transported clock above. For nonzero
clock its valuation counts the remaining consecutive odd steps. The
zero-clock fixed point \(x=1\) of \(3x-1\) is avoided. For the displayed
cycles the discounted maximum is attained, so the same present-dominated
comparison is legitimate; no general attainment assertion for every
\(5x+1\) orbit is imported.

| Map | Exact shortcut cycle | Clock depths | Consequence |
| --- | --- | --- | --- |
| \(3x-1\) | \(5,7,10\) | \(2,1,0\) | Bounded recurrent pd depths; no H1 |
| \(5x+1\) | \(1,3,8,4,2\) | \(2,1,0,0,0\) | Bounded recurrent pd depths; no H1 |

For \(3x-1\), the odd action appends the signed digit \(-1\) followed
by AFS normalization. For \(5x+1\), it appends \(1\) in base \(5/2\).
Halving uses \(2z+2b=pz'+a\), with \(p=3\) or \(5\). The complete
cycle identities and clock depths were checked. Both controls also
realize the prescribed irregular 79-step parity prefix at their own
explicit integer seeds. A further 256-step prefix from seed 7 for
\(5x+1\) is an actual finite orbit sample, not a divergence claim.

The positive orbit from 27 was checked for 180 steps; it first reaches
one at step 70 and then follows \(1,2\). Its maximum observed depth is
six, and its infinite-tail pd decisions can be checked exactly using
that known two-cycle. Its role is a genuine fixed-seed comparison,
whereas the rows of the irregular-word table are changing finite
realizers.

The cycles refute an overbroad intermediate claim that finite seed and
successful transduction forbid an infinite periodic sequence of rows.
They do not refute a divergence-only or H1-conditional exclusion.
Similarly, a literal time-independent digit-map realization of all
Collatz orbits cannot itself satisfy Kopra's no-periodic-trace
hypotheses on every finite input, because these cycles remain periodic
configurations. An encoding with extra changing history is outside
that observation.

For the compatible residues \(r_N\), one terminating nonnegative
binary seed exists exactly when the sequence eventually stabilizes.
Indeed, a fixed nonnegative integer is its own residue once \(2^N\)
exceeds it. Conversely, stabilization fixes all binary digits to that
integer. Since the word has odd steps, that integer would be positive.
A rational seed with odd denominator, an arbitrary 2-adic seed, or
positive realizers chosen anew for each prefix does not meet this
condition. This is where the one-positive-integer requirement enters;
none of the inspected source statements proves stabilization impossible
from H1.

## Route decision and the remaining construction

The two strongest outside candidates after the hypothesis audit are
nonautonomous dynamical-height finiteness and finite-seed expansivity
for fractional multiplication. The first has a false degree interface
and insufficient normalized conclusion for the explicit H1 word. The
second has an absent autonomous encoding and no contradiction between
its conclusion and H1. The rational-base repair reaches the already
recorded AFS tape integrality gap; its finite-state and suffix-local
shortcuts fail the exact tests above.

The conditional proof skeleton is precise:

1. A positive integer H1 counterexample supplies one finite admissible
   initial word and the exact affine rows. This implication is proved.
2. Odd appends and even normalization reproduce those rows. This is
   established arithmetic, also recorded by the existing AFS tape route.
3. **Missing:** a boundary-sensitive theorem for this nonautonomous
   sequence of rows forces a bounded-depth subsequence at pd times.
4. Such a theorem would contradict H1 and prove L527.

Step 3 is equivalent to L527 when stated for all these integer-start
rows. It is not a smaller keystone and has no independently confirmed
weakening here. The sources do not furnish it. The finite transition
tables are a concrete representation, but their availability alone
makes no progress on this remaining implication.

The attempted repairs teach different things. Grouping or a rational
one-dimensional coordinate change cannot create dynamical degree.
Retaining full digits avoids the false finite-normalization inference,
but fixed-radius carry potentials have a zero-charge loop and suffixes
miss parity. Reset-sensitive expansivity must keep the affine
injections: the homogeneous trace and scalar dyadic cone tests discard
exactly those data.

A possible next experiment is to construct the causal map of complete
reset-normalization rows, retaining the growing congruence
\(P_w\bmod2^L\) and the signed reset sequence, and test a boundary
functional against the irregular word and both controls. Its initial
screens have been run here: terminal carry, every tested fixed suffix,
fixed-radius positive coboundaries, homogeneous conjugacy, and scalar
dyadic sensitivity do not suffice. No surviving boundary functional is
claimed. A new construction must show what extra arithmetic it measures
before it warrants an attack on the full target.

This is a supported rejection of the direct source applications and a
precise failure point for their tested repairs. It is not a theorem that
all outside approaches fail.

## Executable scope

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence/main.py
```

The driver uses exact integer and rational arithmetic,
the shared optimization-safe checker, and no network or Lean. It checks
the finite realizers through 4000 parity steps, digit identities on the
smaller prescribed prefixes, normalization on integers through 512 for
both bases, long carry loops, opposite-parity suffix pairs, the actual
orbit prefixes, clock defects, and the transported controls. It also
checks explicit finite prefixes of the distinct tail-limit words.

The infinite word and asymptotic arguments are the prose deductions
above. Cached JSON is disposable output, not a certificate. No finite
sample is used to claim an infinite integer H1 orbit or its exclusion.
