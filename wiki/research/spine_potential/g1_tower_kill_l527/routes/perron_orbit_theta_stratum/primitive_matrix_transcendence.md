---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence
title: Primitive matrix seed transcendence under the exact-unit input
desc: |
  Conditional author proof of seed transcendence for positive-run,
  positive-gap primitive-matrix schedules. The exact-unit consequence
  of Corvaja–Zannier Theorem 1 is an explicit premise; the general
  near-unit formulation fails. Signed restriction handles proper cosets.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Primitive matrix seed transcendence under the exact-unit input

**Standing.** This is an alternative conditional author argument for
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821's
statement]], by Plasma AI, at tier 0. L821's
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof|finite-unit
proof]] establishes that statement without the premise below, using
Corvaja–Zannier (2002), Theorem 4, and has a
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|whole-conclusion
independent review and passing grade]]. The coset-restriction argument
retained here remains conditional at author standing and has its own
source-use gap.
The exact-unit consequence of Corvaja–Zannier Theorem 1 is an explicit
premise, denoted (CZ-unit) below. The
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|common-scale
counterexample]] defeats the general printed Theorem 1 and Lemma 3.
It does not refute the exact-unit specialization, which remains a
separate unproved premise of this conditional argument.
Subject to (CZ-unit), the argument proves the value assertion on the primitive-matrix stratum of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|Perron
route]]. It proves neither the general tower horn nor a general
nonarchimedean Mahler lifting theorem.

## Statement and scope

**Arithmetic premise (CZ-unit).** Let K be a number field embedded in C_2,
nu its induced place above 2, and P a finite set of places containing the
archimedean places and nu. Let f in `K[[z_1,...,z_m]]` converge near zero.
Suppose beta_k in (K^*)^m tends to zero at nu, every coordinate is a
P-unit, every coordinate height tends to infinity, and

```text
sum_i h(beta_(k,i)) = O(-log max_i |beta_(k,i)|_nu),
f(beta_k) is a P-integer,
h(beta_k) -> infinity,
h(f(beta_k)) = O(h(beta_k)).
```

Here h(beta_k) is the projective height of its m coordinates. Then all
but finitely many beta_k lie in finitely many cosets of connected
algebraic subgroups of G_m^m, on each of which f agrees locally near
zero with a polynomial. This is the exact-unit, integer-value
specialization of the published theorem needed here. Its source
qualification is part of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|shared
arithmetic interface]].

Let S be a primitive nonnegative integer n by n matrix, with Perron root
rho>1. Here primitive means that some positive power has every entry
strictly positive. Let q_0 be a nonzero nonnegative integer column, and let
v be a positive right Perron eigenvector of S. Choose integer columns a,b
such that

```text
a^t v > 0,                    b^t v > 0.
q_j = S^j q_0,
N_j = a^t q_j,                W_j = b^t q_j,
d_j = W_(j+1)-W_j,
g_j = N_(j+1)-N_j-d_j.
```

Suppose d_j and g_j are positive integers for every j>=0. Define the
literal binary word and its seed by

```text
w = 1^d_0 0^g_0 1^d_1 0^g_1 ... ,
O_t = sum_(s<t) w_s,
nu(w) = -sum_(t>=0) w_t 2^t / 3^O_(t+1),       in Z_2.
```

**Conditional theorem.** Assuming (CZ-unit), the number nu(w) is
transcendental over Q. The same conclusion
holds after attaching any finite binary prefix to w. Consequently, the
conclusion also holds for a word with such a schedule only after finitely
many blocks.

All constants in the proof may depend on the fixed matrix, initial column,
and observations. No uniform transcendence measure is asserted.
Coordinate observations are included, since each coordinate of v is positive.
The theorem allows singular S and a reducible characteristic polynomial;
primitivity of the matrix itself is retained. It also allows bounded positive
gaps, so positivity of the Perron projection of the gap stream is not assumed.

The conclusion gives infinitely many nonzero seed bits for every member,
independently of DIV* or H1. In particular it supplies TIF* on every DIV*/H1
member of this stratum, with H1's literal implication quantifier, including
its pd-free cases. The
[[theory/g1_tower/L601_tape_infinitude_form/_index|tape-infinitude
formulation names that consequence]]; its wider equivalence is not a premise
of this proof. No assertion of integer realizability is made.

## 1. Positive coordinates and the finite-prefix identity

Let ell be a positive left Perron eigenvector. The Perron theorem gives

```text
S^j q_0 = c rho^j v + o(rho^j),
c = (ell^t q_0)/(ell^t v) > 0.
```

For any fixed real column u with v^t u>0, it also gives

```text
(S^t)^j u = rho^j ell (v^t u)/(ell^t v) + o(rho^j).
```

Thus every component of the last column is eventually positive and
comparable to rho^j. This applies to a, b, S^t a, S^t b, and
a+(S^t-I)b: their respective projections on v are positive, and the last
one is a^t v+(rho-1)b^t v>0.

Choose a single J after which all these components are positive. Replace
a,b by (S^t)^J a,(S^t)^J b, leaving S and q_0 unchanged. This replaces
N_j,W_j by N_(J+j),W_(J+j), and therefore gives precisely the tail of the
original word starting at block J. Commutation with S^t justifies the
simultaneous shift of all five columns.

This loss of a finite prefix does not change transcendence. If u is a
binary word of length L with o ones, set

```text
sigma(u) = sum_(0<=t<L) u_t 2^t / 3^(sum_(s<=t) u_s).
```

Splitting the defining seed series gives the exact identity

```text
nu(uw) = -sigma(u) + (2^L/3^o) nu(w).                 (1)
```

The affine coefficients are rational and the multiplier is nonzero.
From now on relabel the shifted data by a,b,N,W; all carrier exponents
below are positive. Formula (1) restores the original word at the end.

## 2. Literal block telescope

Put

```text
r_j = N_j-N_0,        A_j = W_j-W_0,        e_j = r_j+d_j,
u_j = 2^r_j/3^A_j,   v_j = 2^e_j/3^A_(j+1).
```

Block j occupies positions r_j through r_(j+1)-1, with ones exactly
before e_j. Its contribution to the positive seed sum is the finite
geometric sum

```text
sum_(h=0)^(d_j-1) 2^(r_j+h)/3^(A_j+h+1) = u_j-v_j.
```

Therefore, for every M>=1,

```text
sum_(t<r_M) w_t 2^t/3^O_(t+1)
    = 1 + sum_(j=0)^(M-1) (u_(j+1)-v_j) - u_M.       (2)
```

All exponents r_j,e_j tend to infinity, so all the corresponding terms
tend to zero 2-adically. The seed series itself converges because the
term at position t has valuation at least t. Passing to the limit in (2),

```text
-nu(w) = 1 + (3^W_0/2^N_0)
                sum_(j>=0) [
                    2^N_(j+1)/3^W_(j+1)
                    - 2^(N_j+d_j)/3^W_(j+1)
                ].                                  (3)
```

Both the constant 1 and the normalization are part of the identity.

## 3. The signed analytic carrier

Use two blocks of n independent variables z=(x,y), and define

```text
F_x(x) = sum_(j>=0) x^q_j,
F_y(y) = sum_(j>=0) y^q_j,
f(x,y) = F_x(x)-F_y(y).
```

The q_j are distinct. Indeed ell^t q_j=rho^j ell^t q_0 is strictly
increasing. Their total degrees tend to infinity like a positive multiple
of rho^j. Thus these are formal power series with integer coefficients,
convergent on the open unit polydisc over C_2.

Fix the monomial-map convention

```text
(Tz)_i = product_l z_l^(S_(l,i)),       (Tz)^q = z^(Sq).
```

The matrix of this monomial map is S^t; it need not be invertible.
Use it on each variable block, and take the rational point

```text
x_i = 2^((S^t a)_i) / 3^((S^t b)_i),
y_i = 2^(a_i+((S^t-I)b)_i) / 3^((S^t b)_i),
alpha_k = (T^k x,T^k y).
```

All its coordinates are nonzero and have positive 2-adic valuation.
Direct multiplication of exponents gives, for all j,k>=0,

```text
X_j(alpha_k) := (T^k x)^q_j
              = 2^N_(k+j+1)/3^W_(k+j+1),
Y_j(alpha_k) := (T^k y)^q_j
              = 2^(N_(k+j)+d_(k+j))/3^W_(k+j+1).       (4)
```

Equations (3) and (4), and then a shift of the convergent series, give

```text
-nu(w) = 1 + (3^W_0/2^N_0) f(alpha_0),                (5)
f(alpha_k) = f(alpha_0)
            - sum_(i=0)^(k-1) [X_i(alpha_0)-Y_i(alpha_0)]. (6)
```

The values in (6) are nonzero. The numerator exponents of the two streams
satisfy

```text
N_k+d_k < N_(k+1) < N_(k+1)+d_(k+1).
```

Thus the first negative term is the unique term of smallest 2-adic
valuation in f(alpha_k); specifically v_2(f(alpha_k))=N_k+d_k.
No value-independence statement about F_x and F_y separately is needed.

## 4. All four arithmetic height hypotheses

Assume for contradiction that nu(w) is algebraic, so f(alpha_0) is
algebraic by (5). Let K contain that value, and fix its place nu above 2
induced by the chosen embedding into C_2. Let P be a finite set of places
containing the archimedean places, the places above 2 and 3, and the
denominator places of f(alpha_0). The letter P denotes places, not the
recurrence matrix. By (6), every f(alpha_k) belongs to O_(K,P).

We apply [[../library/corvaja_zannier_2005_ens/_index|Corvaja–Zannier's
Theorem 1, printed page 78]], with its height notation on page 77.
That theorem distinguishes projective height h(beta) from the sum of
coordinate heights. To control both, append one redundant coordinate:

```text
Z_k = (T^k x)_1,        beta_k = (alpha_k,Z_k^2).
```

Regard f as a power series in 2n+1 variables, independent of the last
variable. The source theorem concerns a sequence of points; it does not
require an additional dynamical equation for this coordinate.

The logarithmic coordinate columns of alpha_k are obtained by applying
(S^t)^k to the three exponent columns in Section 3. Section 1 therefore
gives positive constants bounding every coordinate's 2-adic valuation
above and below by multiples of rho^k. Its ordinary height is O(rho^k):
for a rational number 2^u/3^v with positive u,v it is
max(u log 2,v log 3). The square coordinate has the same estimates.
In particular beta_k tends to zero at the chosen place.

Here are the four hypotheses, in the source's order.

1. Every coordinate of beta_k is an exact P-unit, as is its inverse.
   Their outside-P heights vanish. Each ordinary coordinate height tends
   to infinity, so the required little-o comparison holds.
2. The sum of the 2n+1 coordinate heights is O(rho^k), whereas
   minus the logarithm of the largest local coordinate norm is bounded
   below by a positive multiple of rho^k. The source's normalization
   of the place above 2 changes that logarithm by only a fixed positive
   factor.
3. The outside-P height of f(beta_k)=f(alpha_k) is zero. The projective
   height tends to infinity, as shown just below.
4. Formula (6) and the elementary height inequalities give
   h(f(beta_k))=O(k+sum_(i<k) rho^i)=O(rho^k). The same projective
   lower bound makes this O(h(beta_k)).

The required projective lower bound uses a ratio of two of beta_k's
coordinates:

```text
h(beta_k) >= h(Z_k^2/Z_k) = h(Z_k) >= c_0 rho^k
```

for a fixed c_0>0 and all sufficiently large k. For any nonzero tuple,
the height of a coordinate ratio is at most its projective height:
at every place use the maximum of the numerator and denominator
coordinate norms, and then use the product formula for the denominator.
This proves the displayed inequality without adjoining a constant
coordinate, which would prevent convergence to zero.

All four hypotheses are now checked. Premise (CZ-unit) supplies finitely many
cosets of connected algebraic subgroups of G_m^(2n+1) covering beta_k,
apart from finitely many initial points, on each of which f restricts
to a polynomial.

## 5. Nonpolynomiality on every returned infinite coset

Choose one such coset containing infinitely many beta_k. Pick one point
beta=beta_(k_0) in that subsequence and write the coset as beta H.
Since the subsequence tends to zero, its Zariski closure in affine space
contains zero. Multiplication by beta^(-1) shows that H also passes through
zero in the sense of Corvaja–Zannier Definition 1.

Two monomials have equal restrictions to H exactly when their ratio is
identically 1 on H. Their ratio is then constant on beta H. Consider
the support monomials

```text
X_j = x^q_j,          Y_j = y^q_j,
```

each with last-coordinate exponent zero. No support monomial at index j
is equivalent on H to a support monomial at a different index l.
Otherwise its ratio would be constant along the infinite subsequence
of beta_k. By (4), the 3-adic valuation of that ratio would be

```text
-W_(k+j+1)+W_(k+l+1).
```

But W_m=c(b^t v)rho^m+o(rho^m), with c(b^t v)>0.
For fixed j!=l the absolute value of this difference tends to infinity.
It cannot be the valuation of a constant nonzero rational number.
The constant is rational because its value at beta is rational.

Within index j there are only two possibilities. If X_j,Y_j are
inequivalent, each has a nonzero singleton coefficient after translation
by beta. If they are equivalent, their combined coefficient is

```text
X_j(beta)-Y_j(beta)
    = Y_j(beta) [2^g_(k_0+j)-1] != 0,                  (7)
```

since g_(k_0+j)>=1. Thus infinitely many distinct equivalence classes
have nonzero translated coefficient sum.

Corvaja–Zannier Lemma 1, printed page 83, makes each equivalence class
of nonnegative monomials finite when H passes through zero. Their
Proposition 2', printed page 84, says that a convergent series agreeing
with a polynomial on a neighborhood of zero in beta H has zero
translated coefficient sum in all but finitely many classes. Applying
it to f contradicts (7). An ambient polynomial involving the redundant
square coordinate still has only finitely many classes, so that
coordinate cannot remove the contradiction.

Hence, under (CZ-unit), f(alpha_0), and by (5) nu(w), is transcendental.
Formula (1) restores every discarded or attached finite prefix.
This proves the conditional theorem.

## 6. Explicit controls and a new TENDING member

The following examples identify necessary scope distinctions; finite
computations of them supplement the proof and do not replace it.

**Reducible characteristic polynomial and bounded gaps.** Take

```text
S = ((4,3,0),(1,2,4),(2,2,3)),      q_0 = (1,2,3)^t,
W_j = (q_j)_1,                    N_j = (q_j)_3.
```

S^2 is positive, and direct multiplication proves by induction

```text
q_j = (2*7^j-1-3j, 2*7^j+3j, 2*7^j+1)^t,
d_j = 12*7^j-3,                  g_j = 3.
```

The characteristic polynomial is (X-7)(X-1)^2. Equation (4) gives
X_j(alpha_0)=8Y_j(alpha_0) for every j, hence F_x=8F_y at this
evaluation point. Full linear independence of the two values with 1
is false. Their signed difference is 7F_y, and (7) remains nonzero.
This is a counterexample to that stronger proposed interface, not to
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765's
more restricted value-independence statement]].

**Singular matrix.** Put u=(2,3,1)^t, S=u(1,1,1), q_0=u, and use
the first and second coordinates for W and N. All entries of S are
positive, but it has rank one. Here

```text
W_j=2*6^j,    N_j=3*6^j,    d_j=10*6^j,    g_j=5*6^j.
```

No matrix inverse occurs anywhere in the argument.

**Outside every tail of the finite cone.** Let B have initial values
(30,35,41,48,56) and satisfy B_(j+5)=B_(j+1)+B_j. Put W=7B,
N=11B. This has a primitive-matrix representation with q_0=e_1,
S=M^t, a=11B_initial and b=7B_initial, where M shifts this
five-coordinate recurrence state. The graph of M has cycles of lengths
4 and 5 and is strongly connected, so M is primitive. Its Perron
root satisfies rho^5=rho+1 and 1<rho<5/3.

The differences B_(j+1)-B_j satisfy the same recurrence and have
initial values (5,6,7,8,9); hence they are positive and grow
asymptotically like a positive multiple of rho^j. Consequently d_j>0,
g_j=(4/7)d_j>0, and

```text
Q_j := 3d_(j+1)-2g_j,     Q_j/d_j -> 3rho-8/7 > 0,
D_j := 5d_j-Q_j,          D_j/d_j -> 43/7-3rho > 0.
```

Thus Q_j tends to infinity and D_j is eventually positive with a
divergent sum. At anchor r_j=N_j-N_0 put Bscore_j=3d_j-2r_j.
The exact relations are

```text
Bscore_(j+1)-Bscore_j = -D_j,
Bscore_(j+1)+2e_j = Q_j.
```

All sufficiently late anchor scores strictly decrease to minus infinity;
inside a run the score decreases by 5 per letter, and at zero letters
it is -2t. Positivity of Q_j makes the next anchor dominate the
preceding gap. Hence all sufficiently late anchors are pd, there are
no sufficiently late pd points in gaps, and at a point of remaining
run depth h in run j,

```text
pd(t) if and only if 5h >= Q_j.
```

Since Q_j tends to infinity, this is the TENDING quantifier: for each V,
all sufficiently late pd positions have depth exceeding V. This proves
membership directly on the word and does not apply a realized-orbit
claim to an unrealized word.

At block starts, with P_t=3^O_t/2^t,

```text
P_(r_j) = (3^7/2^11)^(B_j-B_0) -> infinity,
```

because 3^7>2^11. Within a block P_t increases on the ones and
decreases on the zeros, so its minimum is at an endpoint. Therefore
P_t tends to infinity at all times, and the nonnegative real seed
partial sums imply DIV*. In contrast,
3W_j-2N_j=-B_j has strictly negative first differences at every j.
No tail meets L765's positive-difference condition on that stream.
This supplies a nonvacuous DIV*/TENDING family beyond that finite cone.

## Source reading, evidence and remaining boundary

The external input proposed for (CZ-unit) is Corvaja–Zannier, *S-unit points on analytic
hypersurfaces*, Ann. Sci. ENS (4) 38 (2005), 76–92,
[Theorem 1 and Section 2](https://numdam.org/articles/10.1016/j.ansens.2004.09.003/).
The theorem's statement on printed page 78, Lemma 1 and the restriction
definitions on page 83, and Proposition 2' on page 84 were checked
against the held journal page images. The restriction proof is the
grouping argument given above. The source's arithmetic theorem is the
published input proposed to discharge (CZ-unit). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source
audit records its Subspace Theorem and S-unit-equation dependencies and
the limits of their verification]]. Neither those external inputs nor
this whole conclusion have acquired independent verification here.
The general near-unit formulation fails on the linked common-scale
family. That family does not settle the proof's exact-unit specialization.
No repair of that specialization is asserted here. The conditional
argument retains its precise premise rather than treating that question
as answered.

For reading fidelity, printed Proposition 2 on pages 83–84 is about
`K[[X]]`, while the held transcription displays `K[X]` at that occurrence.
The printed Proposition 2' explicitly states the convergent-series
version consumed in Section 5. The proof uses that printed version,
not the mistyped polynomial-only reading.

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/_index|exact
controls compare literal seeds, cylinder carries and the signed carrier]],
including finite-prefix restoration, an observation needing a positive
coordinate shift, the examples above, and orientation and normalization
mutations. Their bounded coverage proves no infinite transcendence or
membership statement.

The editable sketch supplies the implication on its stated stratum: the literal
telescope, positive-coordinate shift, four height hypotheses and
nonpolynomial coset restriction compose with (CZ-unit) into transcendence.
Discharging that arithmetic premise despite the source concern, and
independent scrutiny of the whole implication, remain obligations. The method
uses algebraic coefficients and one fixed primitive matrix. Arbitrary
C_2-coefficient lifting, nonprimitive or non-Perron-growth schedules,
zero-projection observations and arbitrary DIV*/H1 words remain
outside this argument. The separate L823 criterion covers schedules
without a matrix representation, and L822 excludes the literal cascade
by a fixed three-unit approximation. Neither result establishes a
representation placing arbitrary words in this stratum.
