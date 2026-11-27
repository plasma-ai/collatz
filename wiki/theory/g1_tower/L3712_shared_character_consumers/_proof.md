---
name: theory/g1_tower/L3712_shared_character_consumers/_proof
title: Shared characters, recurrence exclusion and the full boundary
desc: Two markings retain the actual integer orbit and have exact periodic controls; the shared marking has an explicit complete mixed-boundary norm.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# Shared characters, recurrence exclusion and the full boundary

For a positive rational q, write its finite prime factorization as a
vector of integers and let chi(q) be the corresponding Laurent monomial
on the product of prime circles. Multiplication of characters multiplies
their rational arguments. Distinct arguments are orthogonal. Both parity
branches use this same family.

The proof is author-recorded. The integer-Hardy quotient lemma inside
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|the depth criterion's proof]]
applies to these countably many Laurent parameters: each determinant
uses finitely many variables and has nonnegative logarithmic Haar mean.
Weak compactness with h_0 identically one, as proved there, converts any
cofinal bounded complete energy into rationality over the character field.

## Recurrence exclusion for the shared marking

An unbounded deterministic positive integer orbit has distinct states
and tends to infinity. It has infinitely many even-to-odd run starts.
An all-even tail cannot stay in the positive integers. An all-odd tail
would make the positive integer (a-2)x+c divisible by every power of two,
since each odd step multiplies it by a/2. The zero argument was excluded.

Put b=a-2. At a run start t compare z_t with z_(t-k) for a fixed k>=1,
writing the intervening word as x_t=A x_(t-k)+B. If x_(t-k) is odd,

    z_t=A z_(t-k)+(bB+c-Ac).

The intercept is nonzero. Indeed the odd branch fixes x_*=-c/b.
The first even branch moves x_* toward zero, strictly to one side of
x_*, and both affine branches preserve that open half-line. A word
containing an even step therefore cannot fix x_*. The displayed intercept
is b times its displacement of x_*. The word here contains its last
even step into t.

If x_(t-k) is even, then

    z_t=A z_(t-k)+(bB+c).

B has the sign of c or is zero, so this intercept is nonzero too.
For each of the finitely many words of length k, a specified ratio
z_t/z_(t-k) thus prescribes at most one prior state.

A rational time series gives an eventual linear recurrence whose
coefficients, after clearing denominators, are fixed finite Laurent
polynomials. Take one monomial of its nonzero leading coefficient.
Cancellation with a past summand prescribes one of finitely many ratios
of rational character arguments. At sufficiently late run starts all
such possibilities are excluded by the preceding paragraph and escape
of the states to infinity. The leading monomial cannot cancel, a
contradiction. Hence rational Phi forces a bounded orbit.

## The untwisted marking

For Y_t=2^t x_t/a^o_t the exact source identity is

    Y_0=n,
    Y_(t+1)/Y_t=1 if x_t is even,
                  1+c/(a x_t) if x_t is odd.               (1)

The ratios remain positive even at the signed fixed point. On an
unbounded orbit there are infinitely many odd steps. Choose t immediately
after one. For each fixed k>=1 its intervening word has an odd step, so

    x_t=(a^o x_(t-k)+c C)/2^k,  C>0,
    Y_t/Y_(t-k)=1+c C/(a^o x_(t-k)).

Ratio one is impossible; any other specified rational ratio fixes at
most one prior state for each word. The same finite-coefficient-support
argument excludes a time recurrence. Thus rational U forces boundedness.

Conversely, a bounded state orbit with preperiod K and period p gives
periodic Phi. Its multiplier 1-s^p has full energy at most 2+2K+2p.
For U, if o is the number of odd steps in the period, let rho=2^p/a^o.
Then Y_(t+p)=rho Y_t after the preperiod, and

    h=1-s^p chi(rho)

has the same bound, by charging every uncancelled row. Its time-zero row
is one. This also handles the signed fixed point. These arguments prove
the two rationality and energy equivalences, retaining all controls.

## The complete shared boundary

Let r_o=chi(a/2), r_e=chi(1/2), A_o=1-s r_o, A_e=1-s r_e.
Within a homogeneous parity run the shared marking is geometric with
ratio s r_o or s r_e. At a transition time t let v_t=b x_t and set
sigma_t=1 for even-to-odd, -1 for odd-to-even. Finite geometric sums give

```text
Q Phi_N = chi(z_0) A_other(first)
  + sum_transitions sigma_t s^t
                   [A_e chi(v_t+c)-A_o chi(v_t)]
  - s^N r_last chi(z_(N-1)) A_other(last).                  (2)
```

The other factor is the one for the opposite parity. All character
arguments in (2) are positive under the stated hypothesis. The terminal
term is part of the identity.

We verify the norm rather than dropping the cross terms. Q has squared
norm four, since its two characters at time one are distinct. The initial
and terminal vectors in (2) have squared norm two each. A transition has
two distinct characters at each of its two time degrees, so squared norm
four. Equality of its time-(t+1) arguments would say c=(a-1)v_t,
impossible for a>=3, v_t>=1 and c=+-1.

Only adjacent transitions or endpoints can overlap in time. Their second
and first character pairs are respectively

    {(v+c)/2, a v/2} and {v'+c,v'}.

For even-to-odd followed by odd-to-even, `v'=(a v+(a-2)c)/2`.
The possible cross coincidences reduce to v+c=0, c=0,
(a-2)c=0, or `(a-1)v=(3-a)c`. The first is the excluded zero
marking, the next two are impossible, and the last forces v<1 or
v<=0. For odd-to-even followed by even-to-odd, v'=v/2 at an even
state, so v>=2(a-2). Coincidences reduce to c=0, v=0, or
`(a-1)v=2c`, all impossible.

At the initial endpoint the same comparisons reduce to the corresponding
subset of these equations. At the terminal endpoint the last branch
character is a(v+c)/2 if odd and v/2 if even; comparison again requires
v+c=0, c=0 or v=0. If N=1 the initial and terminal vectors overlap
at time one, but their characters are r_o chi(z_0) and r_e chi(z_0),
which are distinct. Thus all cross inner products vanish. Equation (2)
gives

    ||Q||^2+||Q Phi_N||^2=4+2+4R_N+2=8+4R_N.

This norm grows with the number of parity changes on any divergent orbit.
It is an exact starting construction, not a uniform H1 estimate.
