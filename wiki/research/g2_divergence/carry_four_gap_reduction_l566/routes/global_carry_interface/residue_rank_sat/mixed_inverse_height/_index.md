---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height
desc: |
  Mixed positive inverse paths have exact block guards and a height cost
  for boundedly many interruptions. A uniform positive-word construction
  defeats ranks using binary length and finitely many polynomial valuations.
  The adaptive smaller-ancestor supplier still needs ordered unit digits.
tags: []
sources: []
created: 2026-10-21T22:03:33Z
updated: 2026-10-21T22:03:33Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/evidence/_index|evidence/]]: Exact positive inverse blocks, eighteen valuation-preserving lifts,
four convergent replenishments and bounded mixed-height controls.
Mutations test the prime-139 return and positive input boundary.

***

The attempted theorem is the all-cap SAT exclusion: the least positive
seed n of a hypothetical whole-future capped divergent class has a
future endpoint with a positive capped predecessor below n. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|well-ordering
consumer]] would then give a contradiction. The proposed supplier
distributes nonmaximal blocks between maximal ones and controls the
result by real height and ternary divisibility. Its deciding test is
whether the *same actual integer path* pays both costs below the
original n. Descent below a later orbit value is insufficient.

Two proposed simplifications fail. A bounded number of interruptions
leaves a finite height window. Allowing arbitrarily many interruptions,
but replacing the ordered unit digits by finitely many valuations,
also fails as a universal rank construction. The latter obstruction
below covers arbitrary polynomial valuation observations and arbitrary
readouts with binary length. Neither result excludes a divergent orbit
or refutes a supplier using its entire future.

## Exact mixed inverse blocks

Write `F_j(x)=T^(j+1)(x)` when the actual next word is `1^j0`.
For `0<=j<=B`,

\[
 F_j(x)=\frac{3^j x+3^j-2^j}{2^{j+1}}.       \tag{1}
\]

Given a positive capped endpoint y, its inverse block is

\[
 x=\frac{2^{j+1}y-(3^j-2^j)}{3^j}.           \tag{2}
\]

Equivalently, for j>=1,

\[
 I_j(y)=2^j\frac{2y+1}{3^j}-1,\qquad 3^j\mid 2y+1.             \tag{2a}
\]

This divisibility is necessary and sufficient. The quotient is a
positive odd integer, so positivity follows as well. Its value satisfies
`x=2^j-1 mod 2^(j+1)`, so its depth is exactly j. Its successive odd
depths are j through one, followed by an even input and the given y.
This proves the actual-word and cap assertions, rather than only an
affine formula. For j=0 the inverse is `2y` and is always valid.
An inverse controller can therefore retain the exact quotient in
(2a), including its ordered unit digits. Keeping only its vanishing
order is a strictly weaker operation.

At B=2 put `z=x+5`. The inverse blocks are

\[
 E(z)=2z-5,\qquad A(z)=\frac{4z}{3}-2,
 \qquad C(z)=\frac{8z}{9}.                    \tag{3}
\]

Their forward words are respectively 0, 10 and 110. The last two
require `3|z` and `9|z`; a composed path must also keep its recovered
x positive. These conditions are checked at every block. In particular,
an endpoint x divisible by three has only the even inverse `2x`:
its entire inverse tree consists of successive doublings. A choice
that reaches such a point above n has lost the smaller-ancestor goal.
Immediate real contraction does not certify a useful continuation.

## Boundedly many interruptions still have a height ceiling

At depth two the forward maps in the z coordinate are

\[
 z\longmapsto\frac{z+5}{2},\qquad
 z\longmapsto\frac{3(z+2)}4,\qquad
 z\longmapsto\frac{9z}{8}.                    \tag{4}
\]

The first two do not increase z for positive integer x, since z>=6.
Suppose r consecutive maximal blocks start at z. Integrality forces
`8^r|z`, so, with `gamma=log(9)/log(8)>1`, their final value obeys

\[
 z(9/8)^r\le z^\gamma.                       \tag{5}
\]

If a capped path from m<n has at most q strings of nonmaximal blocks
between its maximal runs, there are at most q+1 maximal runs. Arbitrary
numbers of nonmaximal blocks within each string cost no additional
height in (4). At every completed block endpoint y,

\[
 y+5\le (m+5)^{\gamma^{q+1}}
       \le (n+4)^{\gamma^{q+1}}.              \tag{6}
\]

An endpoint inside a final odd run is at most `9/4` times the preceding
block-start z value. Thus a fixed q also bounds such endpoints. The
power two can replace gamma in (6) to give an elementary, weaker bound
with integer exponents and no numerical logarithm evaluation.

There is a uniform version for every B>=2 if q counts individual
nonmaximal blocks. Put

\[
 a_B=3^B-2^B,\quad d_B=3^B-2^{B+1},\quad z=d_Bx+a_B,
 \quad \gamma_B=\frac{B\log3}{(B+1)\log2},
 \quad c_B=\max\left(1,(3/2)^{B-1}-\frac12\right).
\]

A maximal run sends z to at most `z^gamma_B`, by the same divisibility
argument. A nonmaximal block sends it to at most `c_B z`: for x>=1,
(1) is at most `((3/2)^j-1/2)x`, and the positive shift preserves
this bound when `c_B>=1`. Since `1<gamma_B<2`, a convenient exact
upper bound at completed block endpoints after at most q nonmaximal blocks is

\[
 d_By+a_B\le
 c_B^{\,2^{q+1}-2}(d_Bm+a_B)^{\,2^{q+1}}.     \tag{7}
\]

Induction applies the map `u -> (c_B u)^2` after the first maximal-run
bound `u -> u^2`. It also covers empty maximal runs. For B>=3 no claim
is made that a whole lower-depth string is nonincreasing: its individual
blocks must be counted in (7).

**Post-mortem.** Interspersing a fixed number of nonmaximal strings
does not repair the terminal-spacer route at B=2. It merely replaces
one height window by (6). An arbitrarily late endpoint of a fixed
divergent orbit requires an unbounded number of interruptions. This
does not reject a theorem forcing an earlier useful endpoint, or an
unbounded mixed path. It explains why a finite menu of spacer slots
cannot supply arbitrarily late coalescence by itself.

## A nonmaximal block can replenish an arbitrarily large run

Counting the spent binary valuation does not close that unbounded
controller. For every r>=1 and positive V, put

\[
 x=4\,8^rV-7.
\]

Its actual word `10(110)^r` ends at `3\,9^rV-5`. The starting
z has binary valuation one, while the first nonmaximal block creates
z=`3\,8^rV`, allowing r maximal blocks. For r>=3 the final value
exceeds x, and its ratio to x can grow without bound as r grows.
Every input depth along the displayed word is at most two. Its terminal
endpoint must separately satisfy the cap; the choices below ensure this.

These can even be whole capped convergent controls. Choose J with
`2^J=-5 mod 3^(2r+1)` and set `V=(2^J+5)/3^(2r+1)`. Arbitrarily
large such J exist. Indeed the binomial induction
`v_3(4^(3^t)-1)=t+1` shows that two has order `2*3^(h-1)` modulo
`3^h`, the number of units there, and hence generates all units.
The displayed endpoint is then `2^J` and reaches one by halvings.

**Post-mortem.** A single real-height decrease can replenish an
arbitrarily long maximal run, with actual integrality and the entire
future cap preserved. A budget that charges only the number of such
decreases or the length of the next maximal run has no decreasing
renewal estimate from (4). These controls have an initial descent,
so they are not counterexamples under the least-divergent-seed
hypothesis. That hypothesis still needs an additional use.

## Finite polynomial valuations cannot supply the proposed rank

Here is a uniform information obstruction to retaining height and
more valuations in that renewal budget. Let M>=1 be arbitrary. Choose
finitely many primes `p_i` and nonzero integer polynomials `P_i`.
Use `v_p(0)=infinity` and define the data

\[
 D(x)=\left(x\bmod M,\ (v_{p_i}(P_i(x)))_i\right).                \tag{8}
\]

There is no real-valued function

\[
 R(x)=H(\operatorname{bitlength}(x),D(x))                         \tag{9}
\]

that tends to positive infinity with x and is weakly decreasing on
every actual guarded step `x>=2`, `v_2(x+1)<=2`. There is likewise
no strictly decreasing rank of these data into a well-founded order.
No regularity, sign or finite-dimensional restriction is imposed on H.
The same obstruction applies at every larger cap.

The proof constructs a fixed finite positive word and an arithmetic
progression of positive starts such that both endpoint data (8) are
identical and fixed. At every sufficiently large input bitlength the
progression supplies an endpoint with a fixed positive increase in
bitlength. Only the readout identifies endpoints from different
segments. They are not identified as one integer orbit.

### An expanding block with a movable negative rational fixed point

For r>=3 let `w_r=(110)^r10`, of length `h=3r+2`, with `k=2r+1`
odd steps. Its affine map is

\[
 f_r(x)=\lambda_r(x+5)+\frac32-5,
 \quad \lambda_r=\frac{3^{2r+1}}{2^{3r+2}}>1,
 \quad \xi_r=-5-\frac{3/2}{\lambda_r-1}.       \tag{10}
\]

The rational fixed points xi_r are negative and distinct. Their
denominators in reduced form are coprime to two and three. Choose r
so that no polynomial in (8) vanishes at xi_r; only finitely many r
are excluded. In particular xi_r is an element of both `Z_2` and
`Z_3`, and all the required polynomial valuations there are finite.

For any t>=1, an integer sufficiently close to xi_r modulo
`2^(ht+3)` realizes the actual word `w_r^t`, including the cap at
its final endpoint. To check this directly, its terminal affine
numerator is divisible by `2^(ht)`. Reducing that numerator modulo
the successive powers of two forces every intermediate value to be
integral. At an even branch the next integrality requires an even
input; at an odd branch it requires an odd input. Also
`xi_r+5=-3*2^(3r+1)/(3^(2r+1)-2^(3r+2))`, so `xi_r=3 mod 8`.
The endpoint retains this residue and has depth two. The same argument
works for xi_r as a two-adic address, but the constructed starts
themselves are ordinary positive integers. Every partial affine map
has positive leading coefficient, so sufficiently large starts have
all intermediate values greater than one.

### Preserve the finitely many local data

At p=2 or p=3 choose a positive exponent a_p greater than all relevant
`v_p(P_i(xi_r))`, at least `v_p(M)`, and at least three for p=2.
Polynomial evaluation preserves congruences in `Z_p`, so the
neighborhood `x=xi_r mod p^a_p` fixes all these valuations.

For each other prime p occurring in (8) or dividing M, choose an
integer c with every relevant `P_i(c)` nonzero. Choose a_p greater
than their valuations and at least `v_p(M)`. The affine map f_r
is a permutation of `Z/p^a_p Z`: its linear coefficient and its
power-of-two denominator are units. A common positive power t of
these finitely many permutations acts as the identity on each of
these residue rings. No claim about its order being small is needed.

Impose the following compatible prime-power congruences:

\[
 \begin{aligned}
 x&=\xi_r\pmod{2^{ht+a_2}},\\
 x&=\xi_r\pmod{3^{a_3}},\\
 x&=c\pmod{p^{a_p}} &&(p\ne2,3).
 \end{aligned}                                                   \tag{11}
\]

The elementary Chinese remainder construction gives one arithmetic
progression. Its sufficiently large positive members have the actual
capped path in (10). Since

\[
 f_r^t(x)-\xi_r=\lambda_r^t(x-\xi_r),             \tag{12}
\]

the first congruence gives `f_r^t(x)=xi_r mod 2^a_2`; the second is
preserved, and even strengthened, at three. The other congruences
are preserved by the chosen permutation power. Thus `D(f_r^t(x))`
and D(x) equal one fixed datum D_* throughout the progression.
This also proves equality of residues modulo M. An arbitrary tuple
of independent residues has not been substituted for an integer.

### The real-height increase closes the rank contradiction

Put `lambda=lambda_r^t>1`. This rational is not a power of two.
Choose the positive integer d with `2^(d-1)<lambda<2^d`, and
rationals u,v satisfying `2^d/lambda<u<v<2`. For every sufficiently
large ell the interval

\[
 u\,2^{\ell-1}<x<v\,2^{\ell-1}                 \tag{13}
\]

contains a member of (11). It has ell bits, and its endpoint has
ell+d bits. The fixed additive term in `f_r^t` does not affect this
conclusion once ell is sufficiently large, because the two chosen
inequalities are strict.

If (9) were weakly decreasing on the guarded steps, the actual
segments would give, for every sufficiently large ell,

\[
 H(\ell+d,D_*)\le H(\ell,D_*).                 \tag{14}
\]

Iteration along one residue class modulo d contradicts coercivity.
For a strict well-founded rank the same identifications produce an
infinite strict descent. This proves the stated obstruction.

The negative fixed point in (10) is only a device for specifying
compatible congruences. It is never admitted as a positive start or
as a divergent orbit. The actual witnesses in (11)--(13) retain the
positive boundary and every depth guard.

### A short explicit valuation-preserving control

At r=3 write `x=1024U-5`. Its actual word `11011011010` ends at

\[
 y=\frac{2187U-7}{2},\qquad y-x=\frac{139U+3}{2}>0.              \tag{15}
\]

For s>=11 and a>=2, impose

\[
 139U+3=0\pmod{2^{s+1}3^a}.                   \tag{16}
\]

Then both `x+5` and `y+5` have binary valuation 10 and ternary
valuation one, and x and y agree modulo `2^s3^a`. This already
rules out `c log(x+5)+A v_2(x+5)+B v_3(x+5)` for every c>0 and
arbitrary real A,B as a weak universal guarded-step rank: all the
valuation terms cancel and the logarithm strictly increases.
The general proof allows any finite additional polynomial
valuations, rather than just these two.

**Post-mortem.** The finite valuation repair remembers vanishing
orders but forgets the unit digits. A mixed expanding word can be
returned to the same finite local neighborhoods while increasing
real size. More primes, polynomials, valuation coefficients or
nonlinear length readouts do not repair that stated class. This
does not reject a construction using ordered unit expansions,
an unbounded hierarchy of observations, or a bound needed only on
a proved restricted whole-future language. Nor does it reject
arbitrary functions of the exact real value: such a function can
already encode the integer itself.
No obstruction to a joint readout of binary-window counts and these
valuations is inferred by combining separate obstructions to its
two parts. That joint class would need its own argument.

## Remaining supplier and route choice

The mixed inverse formula (2) and the well-ordering consumer are
held, and (6)--(7) identify a necessary unbounded interruption cost
for a supplier using arbitrarily late endpoints. No adaptive path
meeting its original threshold has been constructed. The real-height
and finite-valuation renewal rank fails by (8)--(14); its replacement
must retain unit-digit order or an actual whole-future restriction.
The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|anticipatory
word comparison]] tests a different way to retain that order. Its
fixed-window selectors fail, and a separate provisional obstruction
rejects the same complete sparse reader as a universal scalar rank,
regardless of the comparison certificate. A different reader or
a proved whole-future restriction is required for that alternative.
The positive-path continuation is parked as the unexecuted literal
inverse operation below, retaining the ordered unit digits.

No case of bounded-depth divergence is excluded here. In particular,
the hardest all-B SAT link has not moved merely because these
suppliers were tested. An unrestricted mixed inverse construction
still owes a future endpoint y of the *same* least hypothetical seed
n, a positive capped path from m to y, and m<n. The ternary
congruences, real-height inequality and endpoint arrival must be
proved together. The global CARRY argument retains its separate
DEEP and CT obligations.

### Parked literal inverse policy

The following is a candidate operation, not a checked policy or a
coverage theorem. Retain the state `(B,n,y_0,y,stack,A,C)`: the cap B,
the ORIGINAL least hypothetical divergent seed n, a chosen actual future
endpoint y_0, the current positive capped inverse value y, the full list
of inverse blocks, and exact rational coefficients satisfying
`y=A*y_0+C`. In particular, retain the entire integer quotient in (2a),
not merely its valuation. Start with `y=y_0`, `A=1`, `C=0` and an empty
stack. A proposed endpoint must itself be justified on the same future.

At each step, success means `y<n`. Otherwise set `nu=v_3(2y+1)` and
`j=min(B,nu)`. If j>=1, propose the smallest immediate child I_j(y).
If that child is below n, accept it. If it is at least n and divisible
by three, replace j by j-1 when j>=2; when j=1 instead propose I_0(y).
If initially j=0, also propose I_0(y). Check positivity, the exact
forward block and every cap guard before appending the block and
updating the affine coefficients. Repeat without imposing a fixed
valuation-state cutoff. The dead-end test is motivated by the exact
doubling-only inverse tree of a multiple of three; it does not prove
that the amended policy eventually descends.

This policy has not been executed. Its reopening test must check that
it avoids those dead ends while paying real height below n at a
justified actual endpoint. It must recover the complete fixed-endpoint
forests, replenishment controls and bounds (6)--(7). Comparing its first
inverse choices with every actual smaller-start first-hit path in a
complete finite forward forest can refute a proposed policy claim
without a larger truncated inverse search. Such a finite convergent
control cannot refute a theorem restricted to divergent whole futures.
Even successful depth-two controls would leave the general-B policy
and actual-future endpoint supplier open. No branch-selection invariant,
termination argument or net-height estimate is claimed for this policy.

All arguments here are author-recorded by Plasma AI. The uniform
proofs are elementary; the finite controls in the evidence folder
test the displayed lifts and boundaries and do not prove the
unbounded rank obstruction by enumeration. They do not test the parked
policy.
