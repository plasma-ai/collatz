---
name: theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel/_proof
desc: "Kernel recurrence, positive constant-A native fiber and exact rare-cylinder obstruction."
tags: []
sources: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel/_proof

***

Use the word and completion conventions of
[[theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_index|L12178, which supplies the explicit paid cylinders]].
The only other consumed claim is
[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172's native integer potential]],
used below to exclude early crossings on the constant-A word. All statements
are author-recorded. The probability space is symbolic word data times a
native ternary coordinate; it is not a measure on ordinary divergent integers.

For a prefix with length t, odd count O_t and carry C_t, write
A_t=3^O_t/2^t and y_t(nu)=A_t*nu+C_t/2^t in Z_3. A finite inverse
head is admitted when each division by3 is integral in Z_3. Its clock
is3^o/2^s. Its original price is A_t divided by that clock. For
F(nu)=5(nu+3)/2 the original threshold is (5/2)A_t^F. The companion
emits110 on A and011 on B; direct affine composition and the next source
bit verify these identities and the native parities. A complete next source
block provides sufficient finite lookahead. Its limiting completion ratio
is5/2, by comparing the bounded affine offsets at equal block clocks.

R_K is the set with no admitted head of strictly smaller price at any
own or F target at times0 through3K. It is a measurable set, since the
removed certificates form a countable union of finite ternary cylinders.
The full native fiber below excludes strict paid heads, and its equal-price
heads cannot give an additional ordinary integer tie-break.


## Haar first-crossing bound

The needed square-tail estimate has the following self-contained proof.
For an inverse word H of length s and odd count o, write c=3^o/2^s.
It is admissible on one ternary cylinder of mass 3^-o. First crossings
of a clock X>=1 are prefix free in backwards order. The binary product
weights 1/4 for an even inverse and 3/4 for an odd inverse give

    weight(H)=3^-o c^2,   sum_first_crossings weight(H)<=1.

Let V(y) be the supremum of admitted finite head clocks. Strict
threshold crossing is attained by a finite head, so
P_Haar(V(y)>X)<=X^-2. Correlation between different
inverse heads does not affect this union bound. Both signs of 3x+/-1
obey it. For multiplier 5, the corresponding weights 1/2,1/2 give the
X^-1 bound instead.



## Keeping the source's known ternary history

Define G_J(r) to be the sum of c(H)^2 over all admissible inverse words
stopped exactly at their J-th odd inverse, with target r modulo 3^J.
Allow any number of even inverses before each odd one. Set G_0=1.
This positive finite sum has the exact recurrence

    G_J(r) = (9/4) sum_{e>=0, 2^e r=2 mod3} 4^-e
                  G_(J-1)(((2^(e+1)r-1)/3) mod3^(J-1)). (3.1)

For J>=1, G_J(r)=0 if 3 divides r; for every J, G_J<=3^J. The latter bound
follows by dropping all admission restrictions: each odd-step group has
total square-clock weight (9/4)sum_e 4^-e=3. For each fixed e, admitted residues r map bijectively to the next
residues modulo3^(J-1). Summation multiplies the preceding sum by3,
so sum_r G_J(r)=3^J and its Haar average is one.

Suppose a deviation point is y=3^J a nu+b with a a ternary unit, nu
Haar, known residue r=b modulo 3^J, and initial clock c0. Every path
through its first J odd inverses has admission determined by r alone.
After them its endpoint is an affine ternary-unit image of nu, hence
Haar again. By the square-tail estimate and the union bound, the probability of a paid
continuation using at least J odd inverses is at most

    (c0/X)^2 G_J(r).                                   (3.2)

Heads paid before J odds require a separate finite test; (3.2) does not
count those which cannot be extended to J odds. If c0*c(H)>X, the
square bound is above one and remains a valid upper bound. No
independence between the competing boundary paths is used.

This is a genuine replacement for the crude 3^J factor, not an asserted
summability theorem. It retains the exact residue forced by the same
source prefix. For an own odd arrival use J=O_t and c0=1/2; for an
available odd alternative after an even arrival use J=O_t-1 and c0=3/2.
For F use its own prefix odd count and X=(5/2)A_t^F, including its
initial additive constant 15/2 when computing b.



## An exact endpoint identity

Use the kernel G_J just defined. Let a finite source word
start with 1, let A_t be its clock, and let O_t be its odd count. Its endpoint
is 3^O_t times a ternary-unit multiple of the initial coordinate plus r_t.
At every source point take the available inverse edge different from the
edge just traversed. If that edge has clock c_s and odd count e_s (zero or
one), its endpoint has known residue r'_s modulo 3^(O_s-e_s). Then

    G_(O_t)(r_t)/A_t^2
       = 1 + sum_(1<=s<=t) (c_s/A_s)^2
                         G_(O_s-e_s)(r'_s).                 (1.1)

The sums over infinitely many even inverse steps converge absolutely.
Partition the inverse words stopped at their O_t-th odd step by their first
deviation from the reversed source prefix. The path that never deviates
has square clock A_t^2 and stops at the initial source, because its first
forward bit is odd. A path first deviating at s has a forced reversed
suffix of clock A_t/A_s, then the alternate edge c_s, and then exactly
O_s-e_s remaining odds. This gives (1.1). It does not count a paid head
which ends before the stopping cut and cannot be extended to that cut.

For the F companion, use its own word and divide the right-hand increment
by (5/2)^2 to express original prices. Its word also starts 1 under the
required AAA entrance. Thus the accumulated kernel bounds are increments
of a nondecreasing endpoint quantity. Boundedness of its expectation on
surviving types would be useful; monotonicity alone gives no such bound.

The exact rational tables through J=6 check 21 own/F identities. This
includes every A/B word of at most three blocks for which the corresponding
output word starts 1. No floating tolerance is used in that check.

## A rigorous infinite tail for the constant-A forced residues

Write lambda=9/8 and rho=162/169. The reference source -5 has the native
cycle -5,-7,-10 under 3x+1. The two inverse deviations per A block have
reference targets -14 and -20. Their positive negatives are off the native
3x-1 cycle 5,7,10.

Every native 3x-1 path into q=14 or 20 avoids 1,3,5,7: their forward
orbits enter the fixed point 1 or the cycle 5,7,10 and never hit q. Hence
every odd input on such a path is at least 9. For the square potential,

    S(k)^2/k^2 >= 169/81   on each odd step,
    S(k)^2/k^2 = 1/4       on each even step.

For a path of j odds and s steps from m to q, with clock c=3^j/2^s,

    c^2 <= (q/m)^2 (729/676)^j.                            (2.1)

For fixed j, each endpoint m supplies at most one path into q: otherwise
q would recur on its forward orbit and would be periodic. The stopping
convention makes m odd when j>=1, so m>=9. By convexity or an integral over
the intervals [m-1,m+1],

    sum_(odd m>=9) 1/m^2 <= 1/16.

Consequently, for all j>=1,

    lambda^(-j) G_j(-q) <= (q^2/16) rho^j,  q=14,20.       (2.2)

This is an all-j estimate, not an extrapolation of the kernel tables.
The first and second deviations in A block k, numbered from zero, have
J=2k+1 and 2k+2. Their normalized bounds are respectively

    (1/8) lambda^(-(2k+1)) G_(2k+1)(-14),
    (1/16) lambda^(-(2k+2)) G_(2k+2)(-20).

The F word is also A at every block, with the same forced residues and
an additional price factor 4/25. Thus the sum of own/F kernel bounds in
all blocks k>=K is at most

    (29/25) [ (196/128)rho + (400/256)rho^2 ]
                  rho^(2K)/(1-rho^2).                    (2.3)

At K=100,150,200 this is below 0.008789, 0.000128 and 0.000001861.
The evidence recomputes these exact rational upper bounds. Small-j exact G tables
independently check (2.2).

For completeness, a whole own head paid before its J=O_t-th odd cannot
exist on a constant-A source prefix. Admission of a head with j<=J odds
uses only the source-forced residues. Evaluating that inverse path at the
reference -5 therefore gives an actual negative integer path. Negate it
to a native minus-map path ending at q=5,7 or10. L12172's potential V
multiplies by at least2 on odd steps and1/4 on even steps. Every
predecessor of this cycle has V at least25: smaller candidates enter the
fixed point1, while V(5)=25,V(7)=50,V(10)=100. Hence a head of length s
and j odds satisfies c^2<=V(q)*lambda^j/25. At the source anchor,

    A_t^2 = (V(q)/25) lambda^J.

A head with j<=J odds therefore has c^2 <= A_t^2 lambda^(j-J) <= A_t^2.
At equality the reference start is 5 and the head follows the same cycle;
its original affine source is n. F has the stricter original threshold
(5/2)A_t, so those early heads are also unpaid. This uses the ordinary
negative integer cycle only as a proof of a word identity/admission bound,
not as a positive divergent source.

## A positive native fiber on the constant-A word

This is a fiber statement, not positive measure in the Bernoulli product.
Fix the infinite word A^infinity and condition its native coordinate on
n=0 modulo 3. Both the own root and F root are then divisible by 3; their
inverse trees have only even edges, so no paid root head exists. The constant-A argument
already excludes early heads at every later anchor.

An inverse path from -q, q=14 or 20, stopped at its J-th odd has a unique
odd integer endpoint -m. Let s be its length. For q=14 use odd J and put
h=s-(3J-3)/2. For q=20 use even J>=2 and put h=s-3J/2+2. The complete
head at the corresponding own anchor has original price gamma=2^h,
and its boundary source is

    b(n)=gamma(n+5)-m.

Early-head exclusion gives gamma>=1. Conditional on n=0 modulo 3,
b has the known residue r=5gamma-m modulo 3. After one more admitted odd
inverse its remaining native coordinate is Haar. Since an all-even
continuation cannot become paid, the square-tail estimate bounds its paid continuation
probability by gamma^(-2) G_1(r), where

    G_1(0)=0, G_1(1)=3/5, G_1(2)=12/5.

For F the original price is (5/2)gamma. Since 5/2=1 modulo 3, its
conditional residue is the same; adding own and F gives the factor
1+4/25=29/25. No independence between heads is assumed.

Enumerate odd m from 9 through B=10,000 under the native 3x-1 map. Each
either first reaches 14 or 20, reaches one of the explicitly checked
cycles, or repeats a point. All 4,996 cases terminate: 1,347 reach 14,
274 reach 20, and 3,375 do not reach either target. Keep only the indicated
parity of J. The exact conditional probability upper sum of their
contributions is less than296776/1000000.

For every omitted endpoint, the weaker form of (2.1) gives

    2^(3J-2s) <= q^2/m^2.

The entire omitted odd-endpoint tail is therefore at most

    (29/25)(12/5)(196/8+400/16)/(2B) = 0.0068904.

The total conditional probability of any paid own/F head is below
303666/1000000. The conditional residual has probability above
696334/1000000, and its measure in the full native Z3 fiber is above

    696334/3000000 > 232111/1000000.

These strict bounds are weakenings of the exact rational
numbers recomputed by `evidence/util/fiber.py` on the linked research page. No search cap or
unproved stopping assertion is hidden in the estimate. The script permits
unresolved endpoints and would charge their reciprocal-square bounds;
none occurs in this finite enumeration.

Equal-price descent does not spoil this fiber. An own head of price one
must have exactly the source length and odd count by unique factorization;
the constant-A argument makes it the identical source head. An F price-one head is
impossible because its original threshold contains the factor 5.

The set of these native coordinates, denoted E_A, is therefore contained
in every finite-past own/F residual on the word A^infinity. This constructs
no ordinary divergent integer. In fact that word has only the negative
ordinary reference -5.

## Exact failure of raw mean-kernel summability, and its repair test

Use the optimized head in L12178: W has length 24, H has length 71
and 46 odd steps. For every M>=3, the cylinder C_M beginning A^M W has
the complete head 1^(2M+2) H, with

    p_M=2^(1-M), b_M=p_M(n+5)-1.

The head has the same odd count as its source and M-1 fewer steps. Its
first bit is 1, so it is one of the paths counted in G at the corresponding
source endpoint. Appending the actual future preserves this property and
the original price. Hence, for the endpoint quantity H_T=G_(2T)/lambda^(2T),

    H_T >= p_M^(-2)=4^(M-1) on C_M whenever T>=M+24.

The cylinders C_M are disjoint: W starts B and M is the initial A-run
length. Under the Bernoulli word law conditional on AAA,

    P(C_M)=2^(-M-21),  sum_(M>=3) P(C_M)=2^-23.

Since H_T>=1 everywhere, for T>=27,

    E[H_T-1] >= sum_(M=3)^(T-24) 2^(-M-21)(4^(M-1)-1)
      = 2^(T-46)-2^-20-2^-23+2^(3-T).                    (8.1)

This diverges exponentially. By (1.1), the mean sum of the raw new-anchor
kernel bounds is infinite. Thus extending the early numerical mean bounds
to an unconditioned summable kernel was not merely unproved: it is false.

Nor does conditioning once on a fixed finite past repair it. Let R_K be
the residual after complete own/F head tests through K source blocks.
For M>=K+1, the word C_M agrees with A^infinity on all of those source
and F prefixes. The native set E_A from the preceding fiber argument is consequently still
inside R_K on C_M. Thus

    P(R_K intersect C_M) >= 0.232111 * P(C_M).

Using these cylinders in (8.1), with M>=max(3,K+1), proves

    E[ 1_(R_K) (H_T-1) ] -> infinity for every fixed K.    (8.2)

This counterexample concerns the upper kernel, not the true first-event
probabilities and not positive measure of the full residual. All C_M are
actually paid and must be removed when they first become certified. A
progressive test must charge that event by its probability and then remove
it from subsequent bounds; it must not charge the oversized raw kernel at
the current first event. In particular, deterministic early crossings
through and including the J-th odd cut must be tested before the remaining
kernel is used. Assigning each explicit head its actual word event, or
clipping its conditional probability at one before integrating, charges this entire
family at most 2^-23, and the terms with M>K at most 2^(-K-21).
That is an exact successful first test of the removal/clipping repair for
the offending family.

What remains unknown is a summable estimate for every other first paid
head after this progressive removal, with all native cells and all
ordinary-source prices retained. The raw mean and the once-conditioned
mean cannot provide it. No positive Bernoulli-product residual theorem,
no own/F-or-null classification, and no ordinary-minimum exclusion follows
from the positive constant-A native fiber.

## Verification record

Author-recorded. Exact finite tables, the native endpoint enumeration and
all-parameter deductions have not received independent review.
