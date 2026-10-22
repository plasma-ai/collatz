---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests
desc: |
  Exact tests of the actual balanced factors: the (6,3) coarse norms
  with both trivial carries retained, the rounding discrepancy at width
  16, the asymptotic entropy-thin family, and incompatible-address
  false closures at both half-length and protected-prefix coarse scales.
  A deep-strip literal half-map also refutes scalar endpoint ordering.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests

***

These are author checks for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|conditional
flattening sketch]]. The exact inputs are retained in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|local
evidence]]. A finite positive test does not certify an asymptotic gain.

## The prescribed coarse balanced test

At `(A,K)=(6,3)`, `a=b=3`, `D=37`, the maximum carry is `152`.
Normalize the original integers by `256=2^8` and choose coarse window
`W=8=2^3`, so the dyadic grid has `m=5`. This is coarser than
integer atoms. All factors and sums are in `[0,256)`, and their
normalized versions in `[0,1)`; there is no sum wrap. The arithmetic
conductor remains 37, not 256 or 32.

| j | alpha S(u) | beta S(v) | p_j |
| ---: | --- | --- | --- |
| 0 | {0} | {152} | 1/20 |
| 1 | {9,18,36} | {40,56,80} | 9/20 |
| 2 | {15,21,30} | {8,16,32} | 9/20 |
| 3 | {19} | {0} | 1/20 |

Here `alpha=3^(3-j)` and `beta=8`. Since `W|beta`, the true
quotient is exactly the sum of the two separately rounded factors.
Using counting `L2` norms gives:

| j | Left quotient | Right quotient | Left norm squared | Right norm squared | Sum norm squared |
| ---: | --- | --- | ---: | ---: | ---: |
| 0 | {0} | {19} | 1 | 1 | 1 |
| 1 | {1,2,4} | {5,7,10} | 1/3 | 1/3 | 13/81 |
| 2 | {1,2,3} | {1,2,4} | 1/3 | 1/3 | 5/27 |
| 3 | {2} | {0} | 1 | 1 | 1 |

The central nine sums, in the original integer coordinates, are

\[
 \begin{split}
 j=1:&\quad49,58,65,74,76,89,92,98,116,\\
 j=2:&\quad23,29,31,37,38,46,47,53,62.
 \end{split}
\]

The closing carries `74` and `37` remain in these two fibers. The
full mixture's coarse bin counts, over twenty words, are

\[
 \begin{array}{c|rrrrrrrrrrrr}
 z&2&3&4&5&6&7&8&9&11&12&14&19\\
 \#&2&2&2&2&2&2&1&2&2&1&1&1 .
 \end{array}
\]

Its squared norm is `9/100`. The atom-scale squared norm would be
`1/20`; the coalescing bins and the conditional gains are genuinely
different quantities. This small grid is not a valid invocation of
Shmerkin's unspecified sufficiently-large multiple of its block length.

At the same normalization but `W=16`, `m=4`, rounding matters.
In the `j=1` fiber, `(9+40)//16=3` but `9//16+40//16=2`;
the pair `(9,56)` has the same carry defect. The true sum's squared
norm is `19/81`, whereas convolution of the separately rounded
factors gives `5/27`. In the full mixture these squared norms are
respectively `4/25` and `3/20`. Thus the carry in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence|rounding
recurrence]] cannot be silently omitted.

## Why nonsingleton is not the required entropy hypothesis

The all-length counterfamily is
[[theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_index|L891]].
At `(A,K)=(24n,14n)`, choose `j=2n+1`, half-length `12n`,
window `2^(12n)`, and normalization `2^(33n)`. The grid has
`m=21n`, and both factors are nonsingleton. The right factor has
only `12n` atoms, and positivity proves

\[
 \|\mu*\nu\|_q\ge(12n)^{-1/q'}\|\mu\|_q.
\]

No fixed exponential-in-`m` gain is possible on the whole family.
The failure remains on arbitrarily large permitted block multiples.
At `n=1` the coarse sum has `2640` distinct atoms and squared norm
`1/2640`, attaining the elementary lower bound against the left
factor's squared norm `1/220`.

The failed implication was from nonsingleton support to sufficient
branching of every retained source subset. The source can keep one
atom of mass `1/(12n)`, larger than its permitted exponentially
small retained mass. The
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|central
rotation cover]] repairs the demand on the root by covering every
closing rotation orbit with an entropy-rich central fiber. It does
not claim that the inverse theorem's remaining structural hypothesis
has been discharged.

## Decorrelation invents a closing address in the deep strip

The next candidate kept the remainder and quotient marginals but
replaced their joint law by the independent product. It fails even
with genuine binary words, without introducing zero orientations.

Take

\[
 A=22,\quad K=13,\quad a=b=11,\quad j=6,\quad
 D=2599981>2^{21},\quad W=2048,\quad\alpha=2187.
\]

The ratio `13/22` is in the required strip, and `j=6` is the
central index. At the integer `n=9`,

\[
 nD=W\cdot11425+1429.
\]

The three literal half-words, read from the first step to the last,
are

| Word | Weight | Carry | Role |
| --- | ---: | ---: | --- |
| 10111010010 | 6 | 1631 | Actual eleven-bit prefix of 9; supplies remainder 1429. |
| 11101010001 | 6 | 1873 | A different prefix; supplies quotient 2000. |
| 10010111110 | 7 | 9425 | Right half; adds 9425 to the quotient. |

Exact arithmetic gives

\[
 \begin{split}
 2187\cdot1631&=2048\cdot1741+1429,\\
 2187\cdot1873&=2048\cdot2000+251,\\
 2000+9425&=11425.
 \end{split}
\]

Thus `(r,z)=(1429,11425)` belongs to the Cartesian product of the
two marginal supports. It does not belong to their joint support:
the remainder uniquely requires the first word, whose needed right
carry would be `11425-1741=9684`, absent from the weight-seven
eleven-bit carry set. Its actual prefix sends 9 to 4, and the next
eleven actual steps from 4 end at 2, not 9.

The cell itself has no closing word: its carry bound gives
`1<=n<=312`, and the retained exact driver checks every one of
these integers for a 22-step return with thirteen odd steps. This
finite exhaustion certifies this cell only. It is not used to infer
an unbounded exclusion.

Here `Nu=462`, `Nv=330`. The product marginals have total closing
mass `13/70436520`: the three compatible marginal lattice points
have `n=9,18,25`, with quotient multiplicities `9,3,1` respectively.
The actual central joint table has zero closing mass.
In the exact decomposition (5) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/phase_interface|phase
interface]], covariance cancels that positive product contribution.
The broken implication was that preserving both marginal supports
preserves the binary address relation. It does not. The repair is
to retain the joint relation, or prove a signed correlation estimate
for it; another marginal norm bound is not a repair.

The same defect remains when `K` is even and the two halves have
equal weight, the regime of the central involution. Take
`(A,K,a,j)=(34,20,17,10)`, `W=131072`, `alpha=59049`,
`D=13693084783>2^33`. At `n=39`, the quotient and remainder
of `nD` are `(4074327,117993)`. The actual prefix
`11101100011001101` has carry `318529` and supplies that remainder.
The different prefix `01001001011011111` has carry `1910614`;
its quotient, added to the right carry `3213580` of
`00100001110111111`, gives `4074327`. All three half-words
have weight ten. The needed right carry for the actual prefix is
absent from the complete length-17 weight-ten carry set. The actual
first half sends 39 to 20, and the next half sends 20 to 2.
The retained checker verifies this false address directly; it makes
no exhaustive no-cycle claim for this larger cell.

Thus restricting to even `K` does not repair marginal independence.
The precise positive replacement is the
[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_index|protected-prefix
coarse gain]]: it retains a specified prefix and its weight, proves
uniform gain for the still-independent suffix factors, and leaves
their next address relation intact as an open signed input.

## The same failure at the protected-prefix coarse scale

The residual-address warning can also be tested at the actual scale
of L892. Take

\[
 A=40,\quad K=24,\quad a=20,\quad j=12,\quad
 t=5,\quad h=2,\quad V=4,\quad\alpha=531441,\quad
 D=817082091295>2^{39}.
\]

The retained prefix is `p=10111`, with weight four, and its
remainder is `r=23`. The suffix has length 15 and weight eight;
`Np=6435`, `Nu=Nv=125970`. The original normalization from L892
is `2^55`, and its quotient normalization is `2^48`. There is
no wrapping in those normalized coarse laws.

At `n=9`, write the exact target as

\[
 9D=23+32(4\cdot57451084544+0).                        \tag{1}
\]

The genuine central words

\[
 u=10111000111011011001,\qquad
 v=01010101111011001110
\]

have carries `3426503` and `5276446` and the same retained
prefix `p`. Their full carry is `9D+64`, so their conditional
coordinates are `Zp=57451084544`, `E=2`. The target `E=0`
also belongs to the conditional remainder marginal: the left word
`10111011111111000000` supplies it. The prefix extension for
`E=0` is `01`, and its exact conditional mass is

\[
 \Pr(E=0\mid p)=\frac{\binom{13}{7}}{\binom{15}{8}}
              =\frac4{15}.                            \tag{2}
\]

The four possible integer carries in this coarse column are
`23+32(4*57451084544+e)`, `0<=e<4`. Complete carry-set
membership shows that its joint support contains only `e=2`,
with the displayed pair. Thus `mp(Zp)=1/(Np*Nv)`, whereas
`Kp(0,Zp)=0`. Equivalently, the actual first twenty steps from 9
have ten odd steps, not the twelve needed for this central fiber.

Replacing `Kp` by its two independent marginals assigns the false
target conditional mass `4/(15*Np*Nv)`. The prefix's weight
`Np/Nu` makes its contribution to the full central probability
`4/(15*Nu*Nv)`, strictly positive. No claim is made about all
other coarse columns or all closing words in this cell.

This counterexample retains the protected prefix and uses the very
window where the uniform conditional norm gain is proved. It rules
out independence of the next address and quotient as the phase step
for that gain. The post-mortem therefore retains (6) of the sketch
and rejects the independence bridge: the next attempt must estimate
the true signed residual covariance or the corresponding common-child
increments. A smaller unspecified decorrelation error is not a repair.

The earlier full-order peak and scalar-interval counterexamples in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests|common
phase tests]] remain separate. They do not refute (4) of the sketch,
the inverse theorem, or every construction retaining compatible
addresses.

## Literal half-maps are not ordered by their endpoints

A different candidate would exclude an exchange of two unequal endpoints
by claiming that the equal-weight half-map is increasing on its candidate
interval. This claim is false, even in the positive deep strip. The test
keeps actual parity itineraries throughout; it does not use the scalar
interval relaxation from the common phase tests.

Let a half have length `a`, weight `j`, and `X=2^a`, `Y=3^j<X`.
Every carry for that half lies between `Y-2^j` and
`2^(a-j)(Y-2^j)`. If two such halves exchange positive integer
endpoints `n,m`, their equations `Xm=Yn+S(u)` and
`Xn=Ym+S(v)` force both endpoints into

\[
 I=\left[\left\lceil\frac{Y-2^j}{X-Y}\right\rceil,
          \left\lfloor\frac{2^{a-j}(Y-2^j)}{X-Y}\right\rfloor
       \right].                                      \tag{3}
\]

For example, eliminating `m` gives
`n=(Y S(u)+X S(v))/(X^2-Y^2)`; the two carry extrema prove (3).
An increasing half-map restricted to its actual weight-`j` itineraries
in `I` could not exchange two unequal endpoints. That sufficient
ordering claim fails at

\[
 a=18,\quad j=11,\quad X=262144,\quad Y=177147,
 \quad I=[3,263].
\]

The following are literal eighteen-step shortcut trajectories:

| Start | End | Binary itinerary | Carry |
| ---: | ---: | --- | ---: |
| 218 | 155 | 010010111110101101 | 2014274 |
| 219 | 152 | 110111001010011011 | 1050695 |

Both itineraries have weight eleven and both ends remain in `I`,
but `218<219` while `155>152`. The full cell is `(A,K)=(36,22)`,
with `D=37338417127>2^35` and `K/A=11/18>4/7`, so imposing
the required strip does not repair the implication. The retained driver
recomputes both trajectories and all interval and conductor inequalities.

The obstruction is to this scalar ordering supplier. The pair is not a
closing cycle, and no impossibility of all unequal endpoint exchanges is
claimed. The ordering argument would in any case still owe a treatment
of equal endpoints and of unequal half weights. Its post-mortem rejects
monotonicity: actual parity changes make the half-map discontinuous in
this order. A narrower no-exchange assertion requires a new argument;
it cannot be inherited from the disproved stronger assertion. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator|length-generating
replacement]] therefore keeps the actual affine maps and all exponents
rather than ordering their endpoints.
