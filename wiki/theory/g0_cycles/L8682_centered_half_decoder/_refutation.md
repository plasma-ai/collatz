---
name: theory/g0_cycles/L8682_centered_half_decoder/_refutation
desc: "Complete centered affine half-period coverage fails at every actual phase of a primitive gcd-two rational unit cycle."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8682_centered_half_decoder/_refutation

Use the actual $R_B$ padding list $(1,3,3,3,3)$. The physical word
is reconstructed by following a label for two oriented traversals;
all its rows and paired values are checked by the retained entry point.
It is primitive with $K=66,E=106$, $\gcd(K,E)=2$, and

$$\min x_i=\frac{24697809990025747}{3448138688185469}>5.$$

Set $k=33,B=53,D=2^B-3^k$. For every actual phase $x_i$,
$C_i=Dx_i$ is an integer. A target word has numerator $N$ and
initial value $N/D$. A centered chart would require

$$\alpha=\frac{N+D}{C_i+D}>0,\qquad
M_i=\operatorname{core}_{6}(C_i+D)\mid N+D.$$

Here $\operatorname{core}_{6}$ removes all factors two and three.
This divisibility is equivalent to $\alpha\in\mathbb Z[1/6]$.
Every positive-exponent word of length $k$ and sum $B$ satisfies

$$3^k-2^k\le N\le
3^{k-1}+2^{B-k+1}(3^{k-1}-2^{k-1}).$$

Thus every possible $N$ lies in one explicit finite progression
$N=qM_i-D$ over this entire interval. Since $N,D,M_i$ are odd,
only even $q$ can occur. The exact greedy inverse subtracts
$3^{k-1}$ from $N$, takes the dyadic valuation as the first
exponent, divides, and repeats on the remaining rows. The final
residual must be one and the last exponent must be positive.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/decoder_limits|decoder
proof]] establishes completeness, including arbitrarily small positive
$\alpha$; no extra lower bound on $\alpha$ is imposed.

The executable check traverses these progressions without a cutoff.
Twenty retained representatives cover every one of the 66 actual
values: for each value $x$ some representative $r$ has
$(x+1)/(r+1)$ a positive unit of $\mathbb Z[1/6]$. Multiplying
$\alpha$ by that unit preserves and reflects the existence of a
centered decoder. The evidence reconstructs the representatives from
the actual matched rows and checks this equivalence for every value.
All twenty progressions contain no decodable numerator. The largest
full interval contains 6,627,259 integers before the even-$q$ restriction.
This complete finite calculation refutes the stated universal claim.

For calibration the same complete test fails at all 40 actual values
of each padding list $(0,4,4),(0,5,3),(1,4,3)$, whose gcd is eight.
Their maxima are respectively 115739,255118,106498 progression indices.
They alone would not refute the gcd-two statement, which is why the
66-row witness is essential.

Translations repair these examples. At rotation one of the 66-row
source, $\alpha=65/48,s=0$ gives a literal target of length 33 and
sum 53. The evidence retains and re-evaluates that target. This refutes
only centered rational coverage, not translated compatible coverage,
ordinary integer source coverage, or L526.
