---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment
desc: Exact source-normalized odd quotients retain growing ternary denominators and an unpaid signed switching sum.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment

***

The [periodic-defect telescope](periodic_defects.md) pays a repeated
word but leaves a signed switch whenever the word changes. This
repair normalizes each evaluated defect by the multiplier from the
same original source. Its exact denominator survives source-digit
stabilization.

## Transport and the denominator

For an actual complete block at original clock $n$, put
$\mu=3^{S_n}/2^n$, $\Delta=y-x\ne0$, and
$u=|\Delta|/2^{v_2|\Delta|}$. Define $\eta=u/\mu$.
If the block has multiplier $p/q=3^a/2^K$, its old defect's odd
part changes from $u$ to $pu$. Normalizing at the terminal
clock, where $\mu'=\mu p/q$, changes $\eta$ to $q\eta$.

For weight $w_j=R_j/K_j$, let $Q_j=-w_j\log_2\eta_j$ at
the start of block $j$. The old potential at its end is
$Q_j-R_j$. The switch to the next block is exactly

$$
Q_{j+1}-(Q_j-R_j)=R_j+Q_{j+1}-Q_j.
$$

This is still accounting, with every switch retained. The
normalized quotient need not be an integer or at least one.
[[theory/g1_tower/coherent_carry/L12618_normalized_odd_floor/_index|L12618 refutes that floor]]
on the actual source $27$, after its original height and with
expanding multiplier:

$$
n=11,\quad S_n=8,\quad x=91,\quad y=103,\quad
v=110,\quad \mu=\frac{6561}{2048},\quad
\eta=\frac{2048}{2187}<1.
$$

The endpoints are consecutive full-future pd run heads of depths
2 and 3. Their envelopes are 6 and 9. The prefix is 11011111010,
with carry 9221. Its complete continuation reaches 1 at clock 70.

Writing $g=v_3(u)$ and $u=3^gh$, with $h$ coprime to 6, gives
the exact expression

$$
\eta=2^n h\,3^{g-S_n}.
$$

The reduced denominator is $3^{\max(S_n-g,0)}$.
The integer floor $h\ge1$ gives
$\log_2\eta\ge n-(S_n-g)\log_2 3$.
It does not give a bound depending only on the original $B$.
For the displayed source-27 cell $h=1$, so the correction is sharp.

## Primitive determinants do not pay the local switch

At a shared state $y$, two defects $F_i(y)=\alpha_i y+A_i$
obey
$\alpha_0F_1(y)-\alpha_1F_0(y)=\alpha_0A_1-\alpha_1A_0$.
For the successive unit-gap depths $d,d+1$ this determinant is
$-6^d$. Its primitive absolute part, after removing 2 and 3, is
one. The depth-weighted switch remains $(d^2+5d+3)/2$.
Thus a logarithm of that primitive determinant and a constant
clock charge cannot bound the switch locally.

The finite completion theorem
[[theory/g1_tower/coherent_carry/L12617_late_pd_completion/_index|L12617]]
places every such three-run pattern on a convergent positive
integer orbit, at genuine pd heads after the original bitlength.
Its proof first completes the finite word to a power of two,
then constructs a long integer predecessor. This removes a
finite-prefix or pre-stabilization escape from the local test.
It does not keep one $B$ for the whole family, and does not claim
the entry multiplier is greater than one in every family member.
The separate source-27 cell does have that latter property.

The resulting obstruction
[[theory/g1_tower/coherent_carry/L12619_local_switch_obstruction/_index|L12619]]
is confined to this local determinant payment. It does not rule
out every gcd estimate or a cumulative source reserve.

## Arbitrary consecutive-block memory

For the ramp $\mathcal R=\prod_{j\ge1}1^j0$, a finite actual
realizer with original source $M\equiv0\pmod3$ has, for every
available complete block from head $j\ge2$ to head $j+m$,

$$
v_2(x_{j+m}-x_j)=j,\qquad
v_3(x_{j+m}-x_j)=j-1.
$$

Its original clock and odd count are
$n_j=(j-1)(j+2)/2$, $S_j=j(j-1)/2$. Consequently the normalized
odd quotient has reduced denominator

$$
3^{H_j},\qquad H_j=\frac{(j-1)(j-2)}2,
$$

independently of $m\ge1$. Adjacent differences, after removing
their 2 and 3 factors, are coprime; a common prime would divide
the determinant $6^j$.

For the one-run weight $w_j=j/2$, the positive denominator
increments already sum to

$$
\sum_{j=1}^{J-1} w_j(H_{j+1}-H_j)
=\frac{J(J-1)(J-2)}6.
$$

This is cubic, while the elapsed clock is quadratic. Signed
summation by parts retains the endpoint and changing-weight
terms; it does not turn this correction into a free linear
payment.

[[theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation/_index|L12620 proves that all resulting separate primitive floors]]
admit one real shadow with $M_*=2^{64}-1$:

$$
|X_{j+m}-X_j|\ge2^j3^{j-1}\qquad(j,m\ge1).
$$

The full affine branches, including every zero and carry, are
used. The binary and ternary valuations above belong to actual
finite realizers; they are not assigned to this parity-wrong
real shadow. For each finite horizon CRT supplies a suitable
integer realizer exceeding $M_*$, but that integer depends on
the horizon. None of these constructions gives an integer H1 orbit.

## Exact remaining link

The attempted repairs retain complete source equations, true
pd status after the original height, exact normalization
denominators, primitive contents and arbitrary block memory.
They leave the same unknown estimate:

$$
W(x_N)-W(M)+D(N)-2N\le G(B)+C_0N.
$$

A sufficient restriction to the H1 complete pd-run endpoints
would also close the target. No actual integer counterexample
to either supplier is known here. An assertion that all
normalized quotients exceed $2^{-G(B)}$, or an unproved bound
on their signed switches, is an additional supplier, not a
constructed certificate.

The positive information from repetition used one integer
defect several times. Changing the word replaces it by a new
endpoint difference. Source normalization leaves a growing
ternary denominator, and primitive coefficient content can
be one despite quadratic depth refill. These are exact
failures of the tested repairs; they do not establish
impossibility of every piecewise rational potential.

The $3x-1$ and $5x+1$ control cycles have zero endpoint
differences at return and are outside the nonzero-defect
calculation. The rational $-1/11$ source requires its additional
denominator; its primitive integer floor cannot be used for
free. The unchanged-source form $9(M-7)/4096$ retains its zero.
The [evidence](evidence/_index.md) reconstructs these controls,
the actual pd counterexample, the finite completions and
the formal all-memory floors without an infinite-orbit inference.
