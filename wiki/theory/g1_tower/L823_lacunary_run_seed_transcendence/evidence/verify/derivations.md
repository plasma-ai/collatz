---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/derivations
desc: "Independent derivations and counterexample attacks for the frozen batch."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/derivations

Read depth: all frozen statement, consequence and proof excerpts; the retained
L822 block calculation; literal definitions and comparison interfaces; the
permitted printed Corvaja–Zannier sections; and all supplied mathematical
programs. This document records mathematical reasoning, separately from the
finite checks and operational receipts.

## L823: the three consequential steps

### 1. Literal sums, height, and nonvanishing

Write `A_j=Σ_(i<j)d_i`, and let

```text
U_j=2^r_j/3^A_j,
Y_j=2^(r_j+d_j)/3^A_(j+1),
X_j=U_(j+1).
```

The sum over the ones of block j is

```text
Σ_(h=0)^(d_j-1) 2^(r_j+h)/3^(A_j+h+1) = U_j-Y_j.
```

Therefore the positive seed sum through r_m is
`1+Σ_(j<m)(X_j-Y_j)-U_m`. Since r_m≥2m, U_m tends to zero in
Q_2. The literal seed consequently satisfies `-ν=1+F`, where
`F=Σ_(j≥0)(X_j-Y_j)`.

Both positivity assumptions are consumed in the strict ordering

```text
r_j+d_j < r_(j+1) < r_(j+1)+d_(j+1).
```

They are the valuations of Y_j, X_j, Y_(j+1). A remainder after deleting
finitely many of these signed terms has a first remaining term of strictly
least valuation. Divide by that term: the result is an odd 2-adic unit.
Thus every such remainder is nonzero, with that least valuation. In
particular `F_k=Σ_(j≥k)(X_j-Y_j)` has valuation r_k+d_k.

For r=r_k and A=A_k, the finite positive sum is `C_r/3^A`, where

```text
C_r=Σ_(t<r) w_t 2^t 3^(A-O_(t+1)).
```

For a nonzero summand, the exponent of 3 counts later ones before r and is
at most r-t-1. Hence `0≤C_r≤3^r-2^r`. The finite signed sum
`P_k=Σ_(j<k)(X_j-Y_j)` is
`(C_r-3^A+2^r)/3^A`. Both the absolute numerator and the denominator
are at most 3^r: the numerator is at most 3^r-3^A and at least
2^r-3^A. Reduction of the fraction cannot enlarge its rational height.
This proves `h(P_k)≤r_k log 3`, including k=0 with P0=0.

Under the algebraicity hypothesis, put K=Q(F), of degree D. F and ν generate
the same field. The given embedding is in Q_2, and the completion of K at
its induced place is exactly Q_2: its closure contains the dense Q and is
contained in Q_2. Consequently the local degree is one and the normalized
absolute value of 2 is `2^(-1/D)`. This factor cannot be replaced by 1/2
when D>1.

Take S to contain the archimedean places, all places over 2 and 3, and the
finitely many denominator places of F. Then each X_j,Y_j is an S-unit of
positive height, and each nonzero F_k=F-P_k is an S-integer. The usual
additive height bound, applied once, gives

```text
h(F_k) ≤ r_k log 3 + h(F)+log 2.
```

No sum of k separate height errors, recurrence, bounded gap, or upper growth
bound is hidden in this estimate.

### 2. The finite-cluster contradiction

Fix J≥1. If its claimed bound fails, choose a real
`a>D log_2(3)` below its limsup and an infinite subsequence with
`R=r_(k+J)≥a r_k`. Put λ=(log 2)/D and μ=λ-(log 3)/a>0.
For all sufficiently late indices on this subsequence,

```text
h(F_k) ≤ (λ-μ/2)R.
```

Apply precisely the specialization examined in `source_interface.md` to

```text
(-F_k, X_k, Y_k, ..., X_(k+J-1), Y_(k+J-1))
```

with signs `(1,1,-1,...,1,-1)`. Each of the 2J unit heights is at most
R log 3. Thus its hhat is at most `BR`, with `B=λ+2J log 3`.
Choose δ=μ/(4B), fixed before k varies. The sum is `-F_(k+J)`, so

```text
-log |sum|_v = λ(R+d_(k+J)) ≥ λR
             > h(F_k) + δ hhat(tuple).
```

There is a strict margin of at least μR/4 in the last comparison. The
number of coordinates, field, S, signs and δ are all fixed. A subsum
containing -F_k is minus an infinite signed tail after some of the
displayed finite set has been removed. Step 1 proves it nonzero. The
Y_k coordinate has strictly increasing valuation, so the tuples on the
subsequence are distinct. The source finiteness conclusion gives a
contradiction.

This establishes the bound for every fixed J with exactly the claimed
constant D log_2(3). The proof does not assert sharpness or equality
attainment. It covers isolated large cluster ratios on infinitely many
indices and arbitrarily large gaps.

### 3. Quantifiers and finite prefixes

If the supremum of the fixed-J limsups is infinite, any hypothetical finite
degree D has some fixed J violating its necessary bound. J may depend on D,
but never on the subsequently varying k. If
`r_(j+h)≥ηr_j` eventually with η>1, iteration gives
`r_(k+mh)≥η^m r_k` for every fixed positive m and all sufficiently
large k. The required supremum is therefore infinite.

For any finite binary u of length L containing o ones, define its finite
positive seed sum σ(u). Directly splitting the literal series gives

```text
ν(uw)=-σ(u)+(2^L/3^o)ν(w).
```

Both coefficients are rational and the multiplier is nonzero. Solving for
ν(w) proves `Q(ν(uw))=Q(ν(w))`, not merely preservation of
transcendence. This covers the empty prefix and prefixes ending inside a
run, containing only zeros, or ending in ones that merge with a tail run.
It does not require a new maximal-block decomposition of uw.

## L823 applications and strongest attacks

For the paired dyadic family, write its scale as M≥1 to distinguish it from
algebraic degree. The sum of the preceding paired runs gives

```text
r_(2m)=2M(2^m-1)+Σ_(j<2m)g_j,
r_(2m+1)=M(3·2^m-2)+Σ_(j≤2m)g_j.
```

If 1≤g_j≤G, the two gap sums are O(m), with constants permitted to depend
on G. Both parities give `r_(j+2)/r_j→2`. Any fixed η in (1,2)
works eventually. No periodicity, functional equation, L699, or membership
theorem is consumed. The seed conclusion survives the attack allowing
completely aperiodic bounded positive gaps.

For the cascade, write `u-3=5D+s`, with 0≤s≤4. Its update is
`u'=3u/5+(2s-4)/5`. While u exceeds κ≥50, D is positive, u' is
positive and smaller, and `u'-2≤(3/5)(u-2)`. Thus each block terminates;
R_i=O(i) and the terminal U_i is at most κ_i=O(i).
Also `u'+2≥(3/5)(u+2)`. For every fixed number of steps the
headroom still exceeds κ_i when i is large, so R_i tends to infinity.
The initial inequality `3L_i>κ_i` holds at i=1 and persists because
L doubles while κ grows by less than a factor two.

The seed identity in the supplied L822 interface follows independently as
well. With one initial zero, starts A_j, exclusive endpoints E_j and total
ones M_j through a run, put Y_j=2^E_j/3^M_j. Successive starts are E_j+1.
Summing the elementary run identity through run J gives the positive sum
`2+Σ_(j<J)Y_j-Y_J`. Thus `-ν(w*)=2+Σ_jY_j`. The 2 records the
initial zero; the terminal term cannot be omitted at finite J. Strictly
increasing E_j proves the stated nonvanishing of finite-deletion tails.
This establishes all of the consumed seed interface without using L822's
irrationality theorem.

Let q_i be the sum of generated depths and n_i the block start. Summing the
updates gives `2q_i=3L_i-U_i-2R_i`. There are R_i+1 zeros in the
block, including its first zero and the zero before its anchor. Therefore

```text
t_i-n_i=(3L_i-U_i)/2+1,
n_(i+1)-n_i=(5L_i-U_i)/2+1.
```

Using `Σ_(h<i)L_h=L_i-32` yields
`n_i=(5/2)L_i+O(i²)`, `t_i=4L_i+O(i²)`, and
`n_(i+1)=5L_i+O(i²)`. The first two generated depths are
`(3/5)L_i+O(1)` and `(9/25)L_i+O(1)`, and occur in reverse
order in the literal word. The start of the final three runs is consequently
`a_i=t_i-D_(i,1)-D_(i,2)-2=(76/25)L_i+O(i²)`.
Three runs later the next run starts at n_(i+1)+1. Removing the initial
zero changes these starts to a_i-1 and n_(i+1), giving ratio 125/76.
The exact comparisons `625>608` and `3^5<2^8` show
`125/76>8/5>log_2(3)`. The degree-one case of L823 and the prefix
identity exclude rationality of the original cascade seed.

For any fixed h, the first h one-runs of a sufficiently late block are the
last h generated depths. Iterating the reverse bound
`u≤(5/3)u'+4/3` a fixed number of times from U_i=O(i)
shows their total length, including zeros, is O(i). Their initial position
is comparable to 2^i. Their h-step start ratio tends to one, disproving
every proposed eventually uniform factor η>1 for that fixed h. This
justifies the stated failure of uniform lacunarity. It does not establish
cascade transcendence or an unbounded supremum of cluster ratios.

The strongest attack on the general criterion was to make the source's
exceptional subsum vanish despite a large cluster jump. The finite-deletion
argument above defeats it uniformly, without assuming the moving tail is
a unit. The neighboring hypotheses are necessary for that argument:
allowing g_j=0 and taking d_j=2^j yields the all-ones word with seed -1,
while its artificial run starts have unbounded fixed-cluster ratios.
Allowing d_j=0 and exponentially growing gaps similarly yields seed zero.
These are exact counterexamples to weakened hypotheses, not to L823.
With all lengths positive, the cancellation they exploit is impossible.

Starts with the explicit regular asymptotic r_k∼Ck^p have ratio one for
each fixed J and remain outside this sufficient transcendence test.
Polynomial boundedness, even two-sided polynomial comparability, does not
imply that asymptotic. `polynomial_boundary.md` gives a positive schedule
with r_k=Θ(k²) and every fixed-J limsup equal to 4. This refutes the
complement description under the broader growth reading; the frozen text
does not specify which reading it intends. No argument here or in the
frozen proof shows that arbitrary DIV*/TENDING words violate the rational
necessary condition.

## L821: the three consequential steps

### 1. Perron growth and every matrix case

Use the primitive nonnegative-matrix Perron theorem in precisely its stated
form: positive left and right vectors ℓ,v, spectral radius ρ>1, and

```text
S^j q0 = ρ^j v (ℓ^t q0)/(ℓ^t v) + o(ρ^j).
```

The leading coefficient is strictly positive because q0 is nonzero and
nonnegative and ℓ is strictly positive. Signed observations cause no
problem: the scalar leading coefficient of N_j is positive by a^t v>0.
The definitions telescope to `r_j=N_j-N_0`, so
`r_(j+1)/r_j→ρ`. For any 1<η<ρ, L823 applies with h=1.
This proof uses neither an inverse matrix nor an irreducible characteristic
polynomial nor a positive Perron projection of the gap stream. It holds
for every dimension, including one, and q0 may have zero coordinates.

For a description beginning after finitely many blocks, apply this argument
to the described tail and restore the discarded literal prefix by the
same rational affine identity. No alignment assumption is needed for an
additional arbitrary binary prefix.

### 2. Signed observations, monomials, and exact normalization

The transposed Perron asymptotic makes `(S^t)^J c` componentwise positive
for all large J whenever c^t v>0. Apply this to a, b, S^t a, S^t b, and
`a+(S^t-I)b`; the last projection is
`a^t v+(ρ-1)b^t v>0`. A common J works for this finite list.
Replacing a,b by their transposed J-shifts changes N_j,W_j exactly to
N_(J+j),W_(J+j). It discards a finite block prefix. The columns commute
with the shift as required.

With `r_j=N_j-N_0`, `A_j=W_j-W_0`, and `e_j=r_j+d_j`,
the finite telescope is

```text
positive seed sum through r_M
 = 1 + Σ_(j<M)(2^r_(j+1)/3^A_(j+1)
               -2^e_j/3^A_(j+1)) - 2^r_M/3^A_M.
```

Passing to the limit and expressing the absolute N,W exponents leaves
exactly the constant 1 and multiplier `3^W_0/2^N_0` in the frozen
carrier identity. The independent reverse-branch computation tests this
normalization and the finite terminal term separately.

For the monomial map with column i equal to the exponents of `(Tz)_i`,
the identity is `(Tz)^q=z^(Sq)`. Thus the map's displayed matrix is
S^t. Substitution of the proposed x,y coordinates gives

```text
(T^k x)^q_j=2^N_(k+j+1)/3^W_(k+j+1),
(T^k y)^q_j=2^(N_(k+j)+d_(k+j))/3^W_(k+j+1).
```

The positive shifted coordinates lie in the open 2-adic unit polydisc.
Each q_j is nonzero; `ℓ^t q_j=ρ^jℓ^t q0` proves distinctness.
Their total degrees tend to infinity exponentially, so the formal
series are well-defined and converge at every point of that polydisc.
For singular S none of these identities requires an inverse.

The displayed numerator exponents interlace strictly because d_j,g_j>0.
The first negative carrier term is therefore the unique term of least
valuation in every shifted carrier value. Its valuation is N_k+d_k.
Changing finitely many initial values gives the claimed moving-tail
identity. No independence of the two carrier values is used.

### 3. Word-level membership and tape consequence

For 7B/11B, the recurrence matrix M maps
`(b0,...,b4)` to `(b1,b2,b3,b4,b0+b1)`.
It has the stated strongly connected graph with cycles of lengths four
and five. An independent exact computation also verifies M^17 is positive.
Writing S=M^t and q0=e1 gives the stated representation. The positive root
of x^5-x-1 is in (1,5/3), since the polynomial is negative at one,
positive at 5/3, and strictly increasing there. Its vector
`(1,ρ,ρ²,ρ³,ρ⁴)` is positive, identifying the Perron root.

Here ΔB has initial values (5,6,7,8,9) and satisfies the same recurrence.
Thus d=7ΔB and g=4ΔB are positive, and the Perron limits of the frozen
argument are `Q_j/d_j→3ρ-8/7>0` and
`D_j/d_j→43/7-3ρ>0`.

An independent route establishes the required signs and divergence without
those limiting inequalities. Q and D satisfy the same recurrence, and their
five initial values are respectively

```text
Q: 86, 99, 112, 125, 159;
D: 89, 111, 133, 155, 156.
```

Every sequence U with this recurrence and five positive initial values stays
positive. If five consecutive terms are at least m, the next five are at
least 2m. Hence Q tends to infinity and the sum of D diverges. This is an
infinite induction with an explicit lower-growth argument, not an
extrapolation from five numerical samples.

Define a_t as the number of consecutive ones starting at t, with zero at
zero letters, and the literal score B_t=3a_t-2t. Define pd(t) by
`B_t≥B_s for all s≥t`. Direct substitution at anchors gives

```text
Bscore_(j+1)-Bscore_j=-D_j,
Bscore_(j+1)+2e_j=Q_j.
```

Anchor scores strictly decrease to minus infinity. Within a one-run the
score drops by five per letter; within a gap its value is -2t. Since
Q_j>0, the next anchor has score greater than every point of the preceding
gap. Thus the greatest later score beyond run j is precisely the next
anchor's score. At a point of remaining depth h in run j, the score is
`5h-2e_j`; comparison gives `pd(t) iff 5h≥Q_j`.
All anchors are pd because D_j>0, and no gap point is pd. The infinite
maxima are justified by the decreasing anchor scores, not borrowed from
a realized integer-orbit theorem.

Given V, choose j so large that Q_j>5V thereafter. Every later pd position
then has depth greater than V. This is the eventually-always TENDING
quantifier and includes infinitely many pd anchors. It is not mere
unboundedness of a sampled depth sequence.

At anchors,
`P_(r_j)=(3^7/2^11)^(B_j-B_0)→∞`, since 2187>2048.
Within a block P rises on ones and falls on zeros, so its minimum is at
one of the block endpoints. Both endpoints tend to infinity, proving
P_t→∞ for all times. The real finite seed sums are nonnegative; therefore
`P_t(1+S_t)→∞`, exactly DIV*.

Finally, `3W_j-2N_j=-B_j` has strictly negative increments. Every
tail fails the positive-increment cone condition of L765. Adding constants
to W,N or reindexing a tail cannot alter the increments
`3d_j-2(d_j+g_j)=-ΔB_j`; another presentation of the same maximal
run/gap tail cannot remove this obstruction. This is the stated
subcritical-stream comparison, not an all-times density classification.
An arbitrary tail beginning with zero cannot have the cone's displayed
initial one-run. A tail beginning inside a one-run changes at most its
first run; subsequent full blocks still have negative h increments.
It therefore cannot satisfy all five initial positive-increment tests either.

For any member of the matrix class, the established transcendence rules out
nonnegative integer seed values. A 2-adic integer with finitely many one
digits is precisely such an integer. Hence every member has infinitely
many one digits. Restricting this conclusion to the DIV*/H1 members gives
the claimed TIF* statement, including the implication-form convention
when pd positions are eventually absent. No equivalence with the whole
L527 problem or assertion of integer realizability is used.

## L821 controls and strongest counterexample attacks

For the bounded-gap matrix, direct substitution proves

```text
q_j=(2·7^j-1-3j, 2·7^j+3j, 2·7^j+1),
d_j=12·7^j-3,  g_j=3.
```

The initial vector matches and the displayed closed form obeys the matrix
recursion. Its characteristic polynomial is `(X-7)(X-1)^2`, and its
square is positive. The two carrier exponents differ by the constant gap
three, so `F_x=8F_y` at the evaluation point. Their signed difference is
7F_y and is nonzero by the least-valuation argument. This defeats a
stronger independence requirement while leaving the stated theorem intact.

For `S=u(1,1,1)` with u=(2,3,1), S is positive of rank one and
Su=6u. Thus `W_j=2·6^j`, `N_j=3·6^j`, `d_j=10·6^j`,
and `g_j=5·6^j`. This directly tests the singular case. Signed
observations requiring a shift are also checked by exact literal prefix
restoration, rather than by replacing the original seed with an
unidentified tail value.

The strongest attempt to break the Perron step was to put q0 entirely in
a slower invariant subspace despite a positive Perron eigenvector. Removing
only primitivity supplies an exact witness:

```text
S=((2,0,0),(1,1,1),(1,0,1)), v=(1,2,1), ρ=2,
q0=(0,0,1), a=(1,2,1), b=(1,1,1).
```

Then `q_j=(0,j,1)`, `N_j=2j+1`, `W_j=j+1`, and d_j=g_j=1.
Both observations have positive projection on v, but the literal word is
(10) repeated and its seed is the rational number 1. The matrix is not
primitive. This attempt identifies exactly why the positive left Perron
vector and its nonzero projection on q0 are indispensable; in the stated
primitive class this slower-subspace construction is impossible.

A second exact boundary keeps the primitive bounded-gap matrix and q0 but
chooses `a=(-1,1,0)`, `b=(-1,0,1)`. Both Perron projections are zero.
Then `N_j=6j+1`, `W_j=3j+2`, and the word is (111000) repeated,
with rational seed 19/37. It violates the observation hypotheses. Thus
positivity of the literal differences alone would not justify the Perron
growth step. Both rational values follow from a convergent 2-adic geometric
sum and are independently checked as finite residues.

Neither witness satisfies all hypotheses of L821. No counterexample within
the frozen domain was obtained. The paired, cascade, bounded-gap, singular,
signed-observation and 7B/11B applications all retain their distinct scopes.
