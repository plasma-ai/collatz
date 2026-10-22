---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_decoder_qdifference
desc: |
  The literal time-indexed decoder of a natural H1 source cannot
  satisfy a finite linear q-difference equation: long odd runs give
  forbidden coefficient gaps. A run-indexed ramp control shows why
  this rejects one representation, not all value methods.
tags: []
sources: []
created: 2026-10-21T20:00:00Z
updated: 2026-10-21T20:21:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_decoder_qdifference

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

***

The attempted link is a functional-equation exclusion of every
positive natural H1 seed, serving step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
The proposed construction first places the literal decoder in a
finite linear q-difference class, then applies a value theorem.
The first step fails: the full natural H1 hypothesis forces
coefficient gaps prohibited by every such equation. This is an
exact source-eligibility failure, not evidence of seed irrationality.

## The literal series and the positive carrier

For a parity word `w`, put `O_k=sum_(j<k)w_j` and

```text
B_w(X)=sum_(k>=0) w_k 3^(-O_k-1) X^k,
Z_w(X)=sum_(k>=0) (1-w_k)3^(-O_k) X^k.                    (1)
```

Both converge at `X=2` in the 2-adic field, because their
coefficients have odd denominators. The literal carry decoder gives
`B_w(2)=-nu(w)`. The exact identity

```text
(X-1)Z_w(X)=(3-X)B_w(X)-1
```

proved in
[[theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_proof|L834's coefficient argument]]
then gives `Z_w(2)=-nu(w)-1`. Thus a natural seed `n` would impose
`Z_w(2)=-(n+1)`, retaining the sign and the literal `+1`.
This is an identity at the wild place 2; positivity of the
coefficients in the ordinary real order is no contradiction.

The source test proposes a fixed `q` of infinite multiplicative
order, such as `2/3`, and a nontrivial finite equation

```text
sum_(j=0..r) P_j(X) F(q^j X)=R(X),    P_j,R in K(X),      (2)
```

for `F=Z_w` or `B_w`. Its coefficients may depend on the entire
word; the order and degrees need only be finite for that word.
No uniform order bound over sources is assumed.

## The whole H1 hypothesis contradicts this eligibility

On a positive natural source, the tier-0 natural-realizer argument
of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies recurrent pd times and unbounded depths under H1]].
Every such depth is the number of subsequent odd steps, by
`T(x)+1=3(x+1)/2` on odd `x`. There are also infinitely many even
steps: an all-odd tail from a positive integer `x` would require
`2^k` to divide `x+1` for every `k`, which is impossible. Hence the
actual parity word has infinitely many zeros and arbitrarily long
one-runs.

These are precisely the hypotheses of
[[theory/g1_tower/L834_literal_decoder_qdifference_obstruction/_index|L834's finite linear q-difference obstruction]],
proved at author tier 0. Clearing denominators in (2) produces a
bounded-width coefficient recurrence with an eventually nonzero
leading term. A sufficiently late block of zero coefficients then
propagates forever. The series `Z_w` instead has arbitrarily long
zero blocks followed by nonzero coefficients. Its rational affine
relation with `B_w` transfers the contradiction to that series too.
Finitely many rational linear auxiliary coordinates cannot repair
the failure, since they eliminate to a scalar equation.

The infinite quantifier is essential: a finite prefix can satisfy
many accidentally fitted equations, and long natural finite pd
controls do not refute a word-dependent finite order. The theorem
uses the unbounded odd-run lengths of one whole hypothetical source.
It does not test H1 through a finite census, and it does not infer
that an arbitrary pd-free H1 word is a natural realizer.

## Exact outside-source boundary

Matala-aho's 2002 paper,
[[../library/matala_aho_2002_diophantine_approximations_q_functional_equations/_index|the source of the place-general functional-equation method]],
Theorem 4.1 and displays (4.1)--(4.4), printed page 648, require a
finite linear equation with polynomial coefficients at fixed `q`.
The literal analytic series in (1) cannot meet even that equation
hypothesis under natural H1. No numerical improvement of the
theorem's place or height window repairs this particular application.

The statement and equation were checked against the primary page.
The source proof and its approximation construction are not consumed,
and its recorded status remains claims checked. In particular the
source's more general linear-form criteria are not refuted: a direct
construction of forms could bypass the equation hypothesis. Its
allowance for other, even noncontinuous, solutions also does not make
the literal analytic decoder a solution. A different function sharing
one value needs its own identification and hypotheses.

## Reindexing is a real change, not an excluded method

A concrete control prevents an overbroad conclusion. Take the word

```text
w=1^2 0 1^3 0 1^4 0 ... .
```

Write `d_i=i+2` for its runs and `s_i=i(i+5)/2` for their starts.
The start of run `i+j` is at distance
`j(d_i+1)+j(j-1)/2`, while its depth increases by `j`; therefore
the pd inequality holds at every later run start. Inside each run
the depth decreases and elapsed time increases, and at its terminal
zero the depth is zero. Thus each run start is pd against the whole
future. At a position of remaining depth `r` in
run `i`, the next run start requires, for pd,

```text
3(d_i+1)<=3r+2(r+1),  hence 5r>=3d_i+1.
```

A zero position is not pd, since the next run starts one step
later with depth at least three. The necessary lower bound on `r`
tends to infinity, proving the full word condition H1. No natural
realizer of this word is asserted.

Its zero positions and preceding odd counts are

```text
t_i=(i^2+7i+4)/2,        O_(t_i)=(i^2+5i+4)/2.
```

At `q=2/3`, direct substitution gives

```text
Z_w(2)=q^2 Theta_q(2q^3),
Theta_q(Y)=sum_(i>=0) q^(i(i-1)/2)Y^i,
Theta_q(Y)=1+Y Theta_q(qY).                               (3)
```

Thus the literal time series is excluded by L834, while its value
has a different, run-indexed q-series representation. This is the
kind of distinction recorded by the existing
[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|structured-family q-difference instrument]];
no value theorem or unexamined result is imported here. Equation (3)
follows term by term and proves no irrationality by itself.

## Post-mortem and remaining obligation

The attempted fixed-q linear closure of the literal decoder is
incompatible with the infinite H1 source conditions. This decides
against constructing a larger finite system in the same time
variable. It leaves nonlinear equations, nonstationary systems,
different indexing variables and direct approximation forms outside
its scope. None of those alternatives has a whole-H1 eligibility
theorem on this page.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/_index|global inverse-mass attempt]]
leaves its original-height comparison open for a separate reason.
Neither result supplies the full H1 exclusion. A renewed functional
method must construct a representation or forms from an arbitrary
actual natural H1 source and prove the consumed nonvanishing,
denominator and height properties. The structured control (3) cannot
stand for that construction. No credible replacement completing that
link is supplied here; the keyhole conjunct and L527 remain open.

The argument, application boundary and explicit control are
author-recorded by Plasma AI. L834 has no independent verification
or formalization, and this source test changes no source or claim
standing outside its own new result.
