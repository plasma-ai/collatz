---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/repeated_word_bridges
title: "Integer restrictions on repeated words and long reset templates"
desc: "A repeated-word divisibility invariant, exact finite return-language coverage, and one- and two-parameter bridge tests delimit the ordinary realization gap."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# Integer restrictions on repeated words and long reset templates

***

**Standing.** Author-recorded arguments and exact finite tests. These
results constrain constructions of the missing ordinary supplier in the
[descent sketch](_index.md); they do not exclude ordinary coasting.
All finite checks run through the [evidence entry point](evidence/_index.md).

## Repeated-word integrality

Let $F(z)=(az+c)/d$ be a nonempty parity word, where $a=3^o$ and
$d=2^\ell$. Set $H_w(z)=(a-d)z+c$. Direct substitution gives

$$
H_w(F(z))=(a/d)H_w(z).
$$

If the same ordinary integer $z$ follows $r$ repetitions, its final
state is integral. Since $\gcd(a,d)=1$,

$$
d^r\mid H_w(z),\qquad
r\ell\le\log_2|H_w(z)|\quad\hbox{if }H_w(z)\ne0. \tag{1}
$$

For a positive expanding word $a>d,c>0$, this shadow is positive at
every positive $z$. Contracting words may have shadow zero at positive
periodic points; that exception is essential. The same identities hold
for the signed ternary and positive quinary maps.

For the [return block $B$](exact_returns.md),
$H_B(z)=588665z+10007417$, and $2^{22r}\mid H_B(z)$.
The least sources for $B^r$, $r=1,2,4,8$, have shadow valuations
$23,45,94,179$. Increasing finite starting heights permit arbitrarily
long finite repetitions. At a coasting cut (1) limits repetitions to
$O(\log(x_t+1))$, but no premise supplies a repetition exceeding
that length there. Word completeness allows repetitions at much larger
later heights, and a recurrent path can interleave different blocks.
Thus repetition supply is an open input to a coasting exclusion.

## Complete finite viability of two return blocks

The two legal return domains from [exact returns](exact_returns.md) are

$$
A:\ z\equiv2\pmod4,\qquad
B:\ z\equiv1607679\pmod{4194304}.
$$

The evidence covers every $2\le z<2^{96}$ by disjoint parity cylinders.
A concatenated prefix $(az+c)/2^\ell$ has least source residue
$r=-ca^{-1}\bmod2^\ell$. Appending either block refines its cylinder;
the cylinders are disjoint because the blocks begin with different bits.
If the least member at least two exceeds the source bound, discard it.
Once the modulus exceeds the bound, at most one source remains. Its
literal block continuation is followed until exit or repeated state;
an exhausted computation cap is a failure, not an exit certificate.
Integers outside both next cylinders have already left the language.

The complete finite result is: the sole infinite survivor in this range
is $z=2$, following $A$ forever and the shared $2,1$ cycle. The check
uses 14287 cylinder nodes and 1384 isolated leaves; the longest completed
noncycling block prefix has length 108. The 32- and 64-bit checks use
63/8 and 967/95 nodes/leaves, respectively, with the same sole survivor.
This is coverage of the stated finite source interval and two-word
language, not every path in the twelve-state palette or all integers.
The fixed endpoint $239406129505223$ from the post-last-bit example lies
in neither return domain, so that particular hit does not continue by
$A$ or $B$.

Positive quinary cycles make the scope of (1) concrete. The disjoint
integer cycles

$$
(27,68,34,17,43,108,54),\qquad
(26,13,33,83,208,104,52)
$$

have words $1001100$ and $0111000$, both multiplier $125/128$,
and endpoint row $y=x-1$. Both shadows are zero. The signed reflection
of the expanding rational $B$ cycle also has zero shadow. Neither
positivity nor a finite palette can silently remove these exceptions.

## One variable repetition count

Fix positive-slope endpoint rows, one input word and output words
$U,V,W$, with $V$ nonempty. For the output template $UV^kW$, the
pointwise endpoint equation has the form

$$
(A\lambda^k-D)x=E+F\lambda^k,\qquad A,D>0,
$$

with all constants fixed and $\lambda\ne1$, the multiplier of $V$.
At a nonexact edge the coefficient is nonzero, so $x$ is the displayed
Möbius ratio. As $k\to\infty$ it has a finite limit, whether
$\lambda<1$ or $\lambda>1$. Its earlier nonsingular values form a
finite set. The denominator can vanish at most once; that case gives
an affine identity if the constant vanishes too, and no event otherwise.
Nonexact input values are therefore bounded. A finite catalogue of
these templates cannot supply cofinal nonexact edges on a divergent
input. This argument also holds for the two cousins and uses no
ordinary-source integrality.

Two independently growing counts fall outside that argument. The concrete
test takes $V=110$, $W=10$, row $y=x-1$ at both ends, and one even
input step against output $V^pW^q$ or $W^qV^p$, $p,q\ge1$.
The full output clock is $3p+2q$.
[[theory/g2_divergence/L9338_two_pump_reset_exclusion/_index|L9338 excludes both templates]]:
integer divisibility makes the multiplier defect exponentially small;
L328 gives a polynomial lower bound and reduces the remaining cases
to two exact finite boxes. Its proof retains the external source rider
and does not extend to arbitrary words.

The exploratory positive-three scans through $p=1000$ in both orders,
signed-three scan through $p=200$ with row $y=x+1$, and positive-five
scan through $p=1000$ with $V=110,W=100$ find no ordinary resets.
For positive maps the remaining $q$ tail is excluded by the exact
monotone limiting interval or the initial-word divisibility; floating
logarithms only seed indices corrected by exact comparisons. For signed
three, positivity excludes the range past the multiplier crossing.
These control scans are finite tests, not infinite cousin exclusions.

The deciding ordinary restriction is that one and the same endpoint
has an exponentially large dyadic divisor. It need not hold for
assigned positive real branches. The tested alternative outside the
two templates is the [irregular 47-step actual reset](merger_hits.md).
Its legal continuation reaches an exact merger cylinder, leaving the
occurrence of such a reset for fixed paid sources as the next open link.

The [unit-tail obstruction](descent_resets.md) excludes every one-halving
return to this row once both ternary tails are past their first odd step,
regardless of the output word. Allowing two input halvings and an output
descent instead gives the family $11\,0^r(110)^p(10)^q$.
[[theory/g2_divergence/L9339_descent_reset_classification/_index|L9339 classifies all its parameters]]:
its only positive reset starts at $x=116$, in the bounded component of
1,2. Arbitrary interleavings without a long initial repeated block remain
outside both finite reductions.
