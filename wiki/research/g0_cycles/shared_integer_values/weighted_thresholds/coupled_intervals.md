---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals
desc: A closed record-phase height bound, two-incidence integer thresholds, counterexamples to independent selection, and the exact common-anchor comparison still requiring a global exclusion.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals

***

The construction uses one actual closed source
2^e_i y_(i+1)=3y_i+1, of primitive length K, with positive exponents,
E=sum e_i and rho=3^K/2^E<1. Rational cycles with a common odd
denominator prime to six are test objects. An ordinary integer cycle
must meet all the constraints below using the same value at every
occurrence of a vertex. Independent choices in different residue cells
do not meet that requirement.

## A height bound that does not use global spread

Put S_i=sum_(j<i)e_j and u_i=3^i/2^S_i. At a phase r minimizing
u_i, every nonempty incoming segment of length at most K has gain
less than one: without wraparound it is u_r/u_j, and with wraparound
it is rho*u_r/u_j. Distinct powers of two and three prevent a proper
segment from having gain exactly one. Call any phase satisfying this
incoming condition a homogeneous record phase. It need not be the
minimum of the actual vertices.

The exact incoming closure identity gives, at such a phase,

    0<y_r<H,                  H=K/[3(1-rho)].

Each of its K summands is one third of an incoming gain below one.
For positive offset c and odd multiplier m, use
rho=m^K/2^E and H=cK/[m(1-rho)]. The forcing sign and multiplier
are part of the hypotheses. This bound can be far smaller than the
full spread and does not assume that the reduced denominator exceeds one.

## Two incidences at the same threshold

For a future segment of length f, exponent sum A and unit carry C,
odd integer input and output require

    r_2=(2^A-C)*3^-f mod 2^(A+1).

For h incoming edges, the same actual integer has residue

    r_3=sum_(j=1..h)3^(j-1)2^-B_j mod 3^h,
    B_j=e_(i-1)+...+e_(i-j).

Let r_(f,h) be the least nonnegative CRT solution, of modulus
M=2^(A+1)3^h. Then r_(f,h)>=H excludes an ordinary source at
the record phase. With offset c, multiply both carries by c; with
multiplier m, replace the powers of three by powers of m.

The following exact certificates use one outgoing edge and h incoming
edges. Each displayed residue is greater than the corresponding exact H.

| Word | K,E | Record phase | h | CRT residue |
|---|---|---:|---:|---:|
| Retained L2183 fixture | 17,27 | 12 | 4 | 199 |
| Retained L1105 fixture | 46,73 | 13 | 5 | 811 |
| Retained Z fixture | 306,485 | 169 | 10 | 169795 |
| Retained L2185 fixture | 15601,24727 | 0 | 17 | 416953079 |

This is a useful construction test, not a uniform certificate theorem.
The scalar decoder itself has prior interfaces: L895 gives a minimum
parity decoder and a one-period floor counterexample; L896 relates a
strict minimum-residue gap to coefficient stopping; L1140 and L1141
give canonical-carry closure criteria. No stopping-time statement or
unverified source count is used here.

## Counterexamples to local overflow

The ordinary path 27 to 23 has the word

    (1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,
     1,3,1,1,1,4,2,2,4,3).

It has K=37,E=59 and a unique homogeneous record phase at zero.
Its closed rational minimum is
1100931843921811423/126176846412426125>1. The global bound is
H=37*2^59/[3(2^59-3^37)]>27. Every future residue through one
whole period is at most 27, because the open integer path realizes
it. Thus the proposed one-period overflow rule is false. Two-sided
conditioning repairs this instance: f=h=2 gives 59 modulo 144,
which exceeds H. This ordinary path actually descends; it supplies
no counterexample to coefficient stopping.

A longer ordinary patch defeats short two-sided overflow. The retained
`patch306` word has K=306,E=485, a reduced denominator of 476 bits,
all rational vertices greater than one and a unique record phase zero.
It copies thirty ordinary forward edges from 31 and thirty positive
odd inverse edges into 31; a high middle bridge joins their words.
Every pair 1<=f,h<=30 has CRT representative 31 modulo M, or its
smaller representative when M<31. At f=h=30, M equals

    905518775176123833957482496.

The representative is still 31<H. A modulus greater than the height
does not force overflow. Every one of the 46665 pair cores exceeds
the reduced denominator. The largest repeated word has length 17;
only h=f=17 can meet the conservative rectangle scale, and that
context graph has no C4. Thus this example also survives pair tests
and lies outside the class C of the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles|rectangle
construction]].

## Transport the interval to every phase

Rotate a homogeneous record phase to zero and retain the literal
affine rows y_i=u_i*y_0+beta_i. An ordinary source has 1<=y_0<H,
so its vertex at phase i must lie in

    I_i=[u_i+beta_i, u_i*H+beta_i).

For r modulo M at that phase, the first admissible integer at or
above the lower endpoint is

    p_i=r+M*ceil((u_i+beta_i-r)/M).

If p_i>=u_i*H+beta_i, the interval contains no admissible integer.
Equivalently the weighted threshold (p_i-beta_i)/u_i-H is
nonnegative. This functional is conditioned on the whole source,
retains the literal unit in H and beta_i, and uses both incidences
of the same vertex. It is not a pointwise monotone local potential.

On `patch306`, phase 30 with f=1,h=14 gives p_i=9569015 above
the transported upper endpoint. Thus transport repairs the particular
failure of local conditioning. But the proposed universal budget
B=ceil(log2 H)+2 fails:
[[theory/g0_cycles/L2587_short_transported_threshold_supplier/_index|L2587
retains a primitive K=1277,E=2024 closed rational counterexample]].
For B=20, every one of its 242630 phase/window tests with f,h>=1
and f+h<=B contains an integer. In 3558 tests the modulus is even
greater than the interval width. Its largest repeat has length 28,
while X>3^56, so it too lies outside C.

This witness copies thirty-one ordinary edges from 159487 up to a
large homogeneous gain, and one hundred ordinary inverse edges into
159487. A high bridge changes rational closure without changing
those local paths. Independent interval fillings may pull back to
different starting values. This is the precise missing constraint;
the example is not an ordinary cycle.

## Couple the forced endpoint values

Choose h>=1 with 3^h>=H. Use one future edge and h incoming edges
at phases 0 and K-1. Each transported interval has at most one
admissible integer. If both exist, call them p_0 and p_last and form

    Delta=(p_last-beta_last)/u_last-p_0.

[[theory/g0_cycles/L2588_coupled_endpoint_closure/_index|L2588 proves
that both intervals are nonempty and Delta=0 exactly when the word
has a positive odd integer cycle]]. The complete prefix coefficients
u_last,beta_last retain the global arithmetic. Short residue windows
have not eliminated it.

When both candidates exist, the same proof gives
Delta=(1-rho)(p_0-y_0)/rho. Thus the remaining nonvanishing is
the exact fixed-point residual at the selected integer anchor.

| Witness | h | p_0 | p_last | Sign of Delta |
|---|---:|---:|---:|---:|
| `coarse37` | 4 | 23 | 61 | positive |
| `patch306` | 11 | 31 | 41 | negative |
| `bridge1277` | 12 | 159487 | 850597 | positive |

For the first row the last pullback is exactly 27. All four hard
fixtures in the earlier table already have an empty endpoint
interval. On the trivial unit cycle Delta=0. The multiplier-five
controls through 13 and 17, offset-five controls through 187 and
19, and offset-59 control through 217 also have Delta=0 when the
correct multiplier and literal offset are used. Negative-forcing
controls are outside the positive-forcing contraction hypothesis.

One-signed strictness is therefore false, even on these rational
comparison objects. Replacing Delta by its absolute value does not
prove nonvanishing. The remaining uniform input is:

    [GAP] For every primitive nontrivial positive unit source, one
    endpoint interval is empty or the two candidates have Delta!=0.

By L2588 this is equivalent to the target, not a strictly weaker
keystone. No finite search proves the gap. The tested continuation
is to analyze the zero structure of this exact common-anchor
comparison, while retaining the alternative rectangle selector.
Increasing moduli or counting independently empty cells does not
by itself supply the common-anchor condition.

**Standing and evidence.** All derivations are author-recorded.
The shared `evidence/main.py` reconstructs the six retained words,
checks the complete finite counterexample domain and the repaired
endpoint comparisons, and checks all required literal controls.
The three long threshold words and their ordinary path inputs are in
`evidence/assets/closure_words.json`. L526 remains open.
