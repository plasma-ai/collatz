---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/controls
title: "Controls with the original bank retained"
desc: "Complete formal H1 boundary examples, known cyclic banks, sparse integer banks, and cubic precision ceilings at their actual hypothesis scopes."
tags: []
sources: []
created: 2026-10-28T02:49:22Z
updated: 2026-10-28T10:22:16Z
---

# Controls with the original bank retained

***

A control refutes only an implication whose hypotheses it meets. The
positive integer, complete-word, H1, and coefficient-height conditions are
separate. The same original bank must be used in every image.

## Formal H1 does not force real convergence

Take $d_j=j+4$, $S_{j+1}=S_j+d_j$ and
$G_j=\lfloor S_j\log_2(3/2)\rfloor$. Then $1\le g_j\le d_j$ and
$1/2<C_j\le1$. Each real source deposit is
$C_{j+1}(1-2^{-g_j})>1/4$, so the real sum diverges, despite critical
weighted coefficient growth.

At an odd point of remaining depth $r$, pd requires
$5r\ge3(d_j+1)-2g_j\ge d_j+3$. Even points are not pd. Run depths
grow linearly while elapsed time grows quadratically, so the discounted
maxima are attained and the word has formal H1. This disproves the
formal-H1 real-convergence inference. It is not a divergent integer orbit.
Indeed [[theory/g1_tower/L8883_h1_source_ratio_exclusion/_index|L8883]] excludes its balanced $C_j$ bank, and even
$x_0\ge2^{d_j}C_j-F_j\ge2^{j+3}-(j+1)$ would contradict fixed $x_0$.

[[theory/g1_tower/L8886_logarithmic_formal_h1_words/_index|The logarithmic H1 family]] is a more discriminating test.
Its $\beta=0$ member passes all pointwise size bounds for one fixed
large integer yet is excluded by distinct-integer pd packing. Its
$\beta=2$ member has reconstructed real height $\Theta(j^2)$ and
unbounded $R_j$, so neither exclusion settles its bank.

## Shallow letters are part of the source

The complete shallow test consists of the cells

$$1^{4(n+1)}0(10)^{2(n+1)+\tau(n)},\qquad n\ge0.$$

Every length-one run is retained in the contact matrix. It has formal H1:
from a shallow or even position the next large run of depth $4(n+2)$
has greater discounted depth; within a large run, comparison with that
next large start forces $5r\ge4n+10$ for any pd point of remaining
depth $r$. Quadratic cell time and linear large depths ensure attainment.
No ordinary integer realization is asserted. Its many shallow starts
prevent replacing arbitrary H1 by the assumption $d_j\to\infty$ at
every start.

## Integer-bank and algebraic controls

[[theory/g1_tower/L8898_prescribed_support_integer_bank/_index|The prescribed-support bank]]
strengthens the analytic control: positive subexponential coefficients
with the exact strict-TM support and coefficient valuations can still
evaluate to the fixed dyadic integer -3. A variant has dyadic radius
$\sqrt2>1$. It violates the complete-word odd-part identity, so it
does not refute an estimate that actually uses that identity.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/specialized_arithmetic|fixed-branch resultant control]]
also preserves a bank root despite nonzero branch values, irreducible
branch polynomials and all-root clustering. This refutes generic norm
nonvanishing only. [[theory/g1_tower/L8900_quadratic_denominator_precision/_index|The discriminant precision ceiling]]
pays the algebraic root denominators; zero discriminants are retained.


[[theory/g1_tower/L8887_sparse_negative_integer_bank/_index|L8887]] constructs a sparse nonnegative source with growing gaps,
subexponential coefficient height, positive finite real value, and exact
dyadic bank $-7$. Its full-word/H1 structure is not asserted. Paying the
constant in its tested homogeneous near-constant relations removes their
apparent budget advantage. The bounded $\{0,1\}$ digit expansion of
$-7$ is another control; all its retained exact bank roots remain in the
assets. Small finite positive surpluses are compatible with its fixed
integer ceiling and do not imply a cofinal conclusion.

[[theory/g1_tower/L8894_irreducible_contact_integer_bank_zero/_index|The degree-seven quadratic counterexample]]
strengthens this particular specialization test: formal irreducibility
and positive fully paid contact still retain the original bank $-7$.
It supplies no complete-H1 counterexample. Separately,
[[theory/g1_tower/L8895_finite_prime_alphabet_h1_obstruction/_index|constant-gap complete formal H1 words]]
force root one modulo every prime in a prescribed finite alphabet.
The [[theory/g1_tower/L8896_adaptive_prime_quadratic_image/_index|variable-prime operation]]
repairs that fixed-alphabet obstruction only when sufficiently cheap
independent images are supplied.

[[theory/g1_tower/L8885_cubic_prescribed_precision_bound/_index|The cubic resultant control]] extends the quadratic mechanism of
[[theory/g1_tower/L3523_quadratic_prescribed_precision_bound/_index|L3523]].
For the dyadic root of $z^3+2z-1$, a nonvanishing image of precision
$\nu$ pays $W_3^3\ge2^\nu$, in every polynomial degree. Its exponent
is matched by degree-two pigeonhole images. No H1 realization is supplied.

For the generalized shortcut map $(px+e)/2$ on odd $x$, the correct
coordinate is $(p-2)x+e$ and the original source bank is
$-e(p-2)x_0$. The actual cycles give:

| Multiplier, offset, start | Complete period | Source scale | Bank | Real source |
| --- | --- | --- | --- | --- |
| $3,+1,1$ | $10$ | $4/3$ | $-1$ | Divergent |
| $3,-1,5$ | $110$ | $8/9$ | $5$ | Converges to 5 |
| $3,-1,17$ | $(d,g)=(4,1),(3,3)$ | $2048/2187$ | $17$ | Converges to 17 |
| $5,+1,1$ | $11000$ | $32/25$ | $-3$ | Divergent |

All fail H1. The $3x-1$ fixed point 1 has an infinite odd run, outside
the finite-run parsing convention. Negative-bank positivity does not
exclude the positive banks of the minus map, and the multiplier-five
coefficient price is $\log_25$, not $\log_23$.
Finally $\Delta(s)=9(s-7)/4096$ retains its admissible original root
$s=7$ exactly. No root removal or resetting of the bank is licensed by
any of these controls.
