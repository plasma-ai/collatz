---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/auxiliary_methods
title: "Auxiliary polynomial images and two-prime compactness"
desc: "Complete height and rank correct a polynomial exclusion inference; a two-sided skew system and explicit CRT lifts locate the lost fixed-source hypothesis."
tags: []
sources: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T17:44:48Z
---

# Auxiliary polynomial images and two-prime compactness

***

These are scoped audits of proposed suppliers for L528 and its positive
binary subclass. The elementary consumers remain valid; none is a theorem
prohibiting every digit-sensitive supplier. All deductions and finite checks
are author-recorded, with no independent verification asserted.

## Integral identity, complete height and nonvanishing

### The integral identity and its boundaries — proved

For coprime p>q>=2 and the full-digit integer map

    y_k=q a_k+s_k, 0<=s_k<q, y_(k+1)=p a_k+s_k,
    S(X)=(1-X) sum_(k>=0) s_k X^k,
    U(X)=sum_(k>=0) a_k X^k,

one has

    S(X)-y0=(pX-q)U(X).

This is an identity of formal power series with integer coefficients.

The constant coefficient is s0-y0=-q a0; at k>=1 it is
s_k-s_(k-1)=p a_(k-1)-q a_k. This is valid for any full-digit integer
orbit and is not a binary exclusion. The exact tests check 80 coefficients
at (243,128,1000), (3,2,27), (3125,128,1000), and (243,128,4).

The two-adic substitution at r=q/p requires p odd and q even. The original
q=128 satisfies this. For a general coprime p,q the substitution is available
at primes dividing q, not automatically at two. In the binary growing case,
the real identity reads S(r)=y0-q xi and U has a simple pole at r. For a
fixed point y0=s0<q, U=0; the unqualified assertion of a simple pole for
every nonnegative integer seed is false. The real Taylor radius of U in
the growing case is r, not one; its meromorphic continuation can reach the
unit disk because S has bounded coefficients.

Any natural-boundary observation needs a separate theorem applied through
the bounded digit series and then the rational factor; a radius-one
Taylor-series theorem cannot be applied directly to U. No Borel--Dwork,
Pólya--Bertrandias or capacity theorem is imported as a proof premise here.
In particular a borderline criterion does not establish a no-go theorem.

### Correct integer-value lemma — proved

Restrict here to p odd, q even. Let S be an integer formal power series
with S(r)=y0 in Q_2 and
y0 a positive integer. Suppose

    sum_(j=1)^J A_j(X) S(X)^j - B(X) = X^M C(X),
    A_j,B in Z[X], degrees <=d,
    Z=sum_(j=1)^J A_j(r)y0^j-B(r).

Since |r|_2<1, valuation of Z is at least M v2(q). Put N=p^d Z.
Then N is an ordinary integer and has the same two-adic valuation as Z.
If Z is nonzero and H' bounds the heights of **both** the A_j and B,

    2^(M v2(q)) <= |N|
        <= p^d (J+1) H' y0^J/(1-r).                 (HP)

This direct integer proof avoids treating composite p as a single place.
It proves forced vanishing only when the displayed **complete** upper bound
is smaller than the divisor.

For complete content, write

    C_j=p^d A_j(r), C_0=-p^d B(r),
    g=gcd(C_0,...,C_J), P_prim(t)=sum C_j t^j/g.

After division, precision is at least M v2(q)-v2(g); nonzero evaluation
is still required. The integer consumer is

    2^(M v2(q)-v2(g)) <= |P_prim(y0)|
       <= height(P_prim) sum_(j=0)^J y0^j.

A zero value cannot be combined with the precision or height of another
vector. Recording only the height of A does not record H', the expanded
polynomial height or its content, and cannot be used as a primitive-height bound.

### The Siegel inference — unproved as stated; repaired with slack

Let N=J(d+1), E=M-d-1. The order equations have E rows on N
unknowns. If coefficients of S are bounded by c>=1, their entries have
size at most

    B_M=max_(1<=j<=J) c^j binom(M+j-1,j-1).

A direct box pigeonhole bound gives a nonzero integral solution with

    log H <= (E/(N-E)) log(3 N B_M)+O(1),            (SG)

when E<N. Also height(B)<=N B_M H. This pays the missing B term.

At the near-square choice M=(J+1)d-O(1), the denominator N-E is constant
at fixed J. Thus SG gives log H=O(d log d), not o(d). This does not
prove a vector below the exponential HP threshold. It is a failed inference
from the bound, not a proof that actual short vectors cannot exist.
For J=2,M=3d the exponents E/(N-E) at d=14,140,1400 are respectively
9,93,933. They do not remain bounded.

A valid repair takes M=floor(alpha d) for fixed

    log(p)/log(q_2) < alpha < J+1, q_2=2^v2(q).

Then N-E grows linearly in d; H and height(B) are polynomial in d at
fixed J,c. For fixed y0, HP forces that short vector to vanish for
large d. At 243/128 the lower endpoint is log_2(243)/7, about 1.132.
This repaired deduction constructs vanishing relations. It supplies no
nonvanishing relation and no contradiction.

### A complete kernel has a nonzero image — exact finite test

The retained full-digit input p=243,q=128,y0=1000,J=2,d=14,M=42 has
30 unknowns and 27 order equations, so its kernel dimension is at least
three even before computation. Exact integer matrix rank is 27. Appending
the row

    phi(A)=p^d(sum A_j(r)y0^j-B_A(r))

raises rank to 28. Therefore:

- the exact rational kernel has dimension 3;
- its zero-evaluation subkernel has dimension 2;
- its evaluation image is nonzero.

Clearing denominators gives an integral nonzero-image vector, but does not
bound its height. Exact fmpz matrix ranks in the evidence compute the whole
rational kernel dimension and its evaluation image. A subset of short
vectors found by a finite-penalty embedding cannot establish that the whole
kernel has zero image.

### What the integer consumer does not exclude

HP is a consumer under the assumption that the source is an integer. It
cannot also establish that a digit-sensitive construction contradicting
that assumption is unavailable. A binary zero estimate, or a height bound
for an appropriate nonzero image, is precisely a possible missing input.
It has not been produced here, and the consumer does not refute it.

The assertion that contradiction would require the R-th successive
minimum to be small is too strong. That condition is sufficient, since R
independent small vectors cannot all lie in a codimension-one kernel; it
is not necessary for one small vector outside the kernel. For example,
Lambda=<(1,0),(0,L)> with phi(x,y)=x has a nonzero-image vector of length
one and second minimum L. Nor does a relative covolume statement alone
supply the needed short representative without the other geometric costs.
No equivalence from the unrestricted S2 supplier to this particular HP
lattice has been proved.

Likewise ordinary shifts of a power series reduce algebraically to that
series, but derivatives need not. An identity for ordinary shifts
does not justify retiring derivative-based constructions. No derivative
construction is claimed here.

**Exact open HP link:** construct a bounded-height HP image provably nonzero
on the actual restricted tape, or prove a digit-sensitive zero estimate
which the held vanishing relations violate. The near-square count and the
finite LLL rows supply neither. The same integer-value lemma applies at
3/2, where actual growing binary integer orbits exist; any proposed added
estimate must distinguish its own arithmetic hypotheses from that control.

## A coefficientwise repair and its local failure

Let A(X)=sum s_n X^n be the digit series, and let the Hadamard product
be coefficientwise multiplication. The binary restriction is exactly

    A odot A - A = 0.

This is nonlinear in the coefficient window, not an ordinary convolution
power of S. Such an operation is not determined by evaluation at r. For
example h(X)=pX-q has h(r)=0, whereas

    (h odot h-h)(r)=q(p+q),

which is 47488 at p=243,q=128. The zero series has the same value at r
and zero Hadamard defect. This is a formal integer-series counterexample
to the unrestricted single-functional reduction, not a legal binary word
or an original-orbit counterexample. It shows why the proposed prohibition
cannot simply include every nonlinear window functional.

The first source-preserving implementation still fails exactly. On a fixed
finite digit word write the complete prefix as

    q^n y_n=p^n y0+b_n,
    b_(n+1)=p b_n-D s_n q^n.

Then

    p y_n-q y_(n+1)=(p b_n-b_(n+1))/q^n=D s_n.

Substituting into the local binary polynomial

    (p y_n-q y_(n+1))(p y_n-q y_(n+1)-D)=0

cancels the coefficient of y0 identically before it uses s_n(s_n-1)=0.
The resulting relation is identically zero as a polynomial in the original
source. It provides no nonzero certificate and no primitive surplus. This
failure is exact for this local construction, not a ban on Hadamard methods.

A nonlocal Hadamard use would need a sourceful relation controlling values
such as A(r^k) or weighted cross-digit series, together with their height
and content. The identity A odot A=A alone gives no such relation to the
one fixed integer A(r)=p y0/D. The other rational arguments introduce new
values, not known integers. That is the missing input in this repair.

The control with p/q=3/2 and y0=27 satisfies both the integral pole identity
and the binary Hadamard identity on its actual growing orbit. Full-digit
seed four instead has coefficient defect 12 at every index. The new
operation sees the digit restriction, but those observations do not give
an exclusion specific to 243/128.

**Post-mortem:** ordinary polynomial powers are not proved closed off; the
nonvanishing estimate remains open. Coefficientwise operations evade the
claimed reduction, but their first local source lift is identically zero.
A larger degree or another local identity does not repair this cancellation.
A genuinely nonlocal source relation would have to be built, not inferred
from the formal alphabet equation.


### Squared-argument lift and the exact cross-term repair

[[theory/g2_divergence/L4588_squared_argument_prefix_obstruction/_index|The squared-argument calculation]]
makes the additional value eta=(1-r^2)A(r^2), r=q/p, explicit. Replacing
eta by y0^2 omits a cross-digit term. On a legal prefix starting
0^j 1^ell 0 the resulting polynomial has fixed valuation 2aj+a ell+1,
where q=2^a, at every later prefix. For the original p=243,q=128 class,
its complete primitive pullback has valuation 14j+7ell+5.

Paying the cross term from the same source gives exactly L_N(Y)^2,
where L_N is the ordinary linear prefix. The full content is the square
of the linear content, primitive height lies between H1^2 and 2H1^2,
and precision doubles. The consumer also changes to degree two:
2^nu<=H2(1+z0+z0^2). A linear-source ceiling cannot be used for this
quadratic form. Ordinary higher prefix powers likewise retain their
degree-dependent source cost.

The evidence reconstructs seven length-20 original conductor-107 sources
and seven length-40 extensions, each held fixed across its tested prefixes
and replayed as literal shortcut macros. It keeps full coefficients and
content and checks signed positive cycles, the seed-four controls,
the growing denominator-two binary example and the changed quinary map.
The sources change between the 20- and 40-letter fixtures, so these are
finite controls. The rerun command and exact coverage are in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the actual-carrier evidence account]].

Keeping eta independent avoids the false substitution but leaves an
ordinary integer relation to the original seed unproved. A priced nonlocal
relation or a digit-sensitive zero estimate remains a possible repair.
The explicit cross-term completion rules out only this implementation,
not all Hadamard or auxiliary-polynomial constructions.

## What two-prime compactness retains

### What invariance really follows — proved

For P=243,Q=128,D=115, define the future and past coded compact sets

    K_2={D sum_(i>=0) s_i Q^i/P^(i+1): s_i in {0,1}} in Z_2,
    K_3={-D sum_(i>=0) t_i P^i/Q^(i+1): t_i in {0,1}} in Z_3.

Their first letters are the residues modulo Q and P respectively. On the
pair, the map with s determined by the future coordinate is

    Phi(x,z)=((P x-D s)/Q, (P z-D s)/Q).

The future loses s; the past gains s. Bi-infinite binary words therefore
code this one invertible skew action, conjugate to the two-sided shift.
There is no independent action of the two multipliers in this construction.

For a hypothetical infinite integer binary orbit, the two-adic coordinate
lies in K_2. In the three-adic coordinate, replacing the unknown prehistory
by zeros changes the n-th point by (P/Q)^n y0, which tends to zero
three-adically. Hence weak limits of empirical measures are supported on
the coded compact set and are Phi-invariant. The usual telescoping identity
for averages gives precisely this one invariance.

No result requiring two independent multiplication invariances is a
premise here. The one skew invariance proved above does not supply them.

### The independent-invariance inference fails — explicit control

The alternating word has the rational two-cycle

    x0=Q/(P+Q)=128/371,
    x1=P/(P+Q)=243/371,
    F(x0)=x1, F(x1)=x0.

Its future residues modulo Q are 0,1; its past residues modulo P are
1,0. It gives a Phi-invariant two-point measure. But

    P*x1 = 115 mod128,
    Q*x0 = 128 mod243.

Thus multiplying the future coordinate by P leaves its allowed first-digit
set, and multiplying the past coordinate by Q does likewise. Invariance for
Phi does not imply invariance under the independent multiplications.

This control is a positive rational cycle below one, not a divergent
positive integer Collatz orbit. It refutes only the local-invariance
implication. It does not refute L528 or a theorem using an additional
fixed-integer hypothesis.

### Repair by keeping the conductor and finite lifts — still insufficient

The rational cycle has residue 58 modulo115, not107. However the local
compact system also has the separate invariant coordinate in Z/115Z,
because P=Q modulo115. Adjoin the coordinate107 to the two-point coded
measure. This is no longer the diagonal embedding of the rational cycle.
It is nonetheless realized to every finite two-sided depth by a positive
original-class integer: CRT gives

    y=128/371 mod Q^m,
    y=128/371 mod P^m,
    y=107 mod115.

The exact first test reconstructs the past and future for m=1,2,3,4,8,
with positive endpoints in the original class. At depth one the least
center is 3469312 and its past endpoint is 1827457. At depth eight the
center is

    98429532769592945154933567245127114112,

and its past endpoint is

    583384642186430606112305145518087552.

These are refreshed original sources. The nested centers cannot remain
bounded: eventual constancy would give an integer with the infinite periodic
future, whose source must equal 128/371. Keeping the conductor in the local
limit therefore does not recover a fixed integer source.

The positive diagonal is dense in the finite-prime congruence topology.
Weak convergence there discards the source-height requirement. This does
not prohibit a height-dependent estimate: a bound excluding all sources
below X after f(X) steps, or proving a_L tends to infinity, remains a valid
way to settle the binary instance. It is not supplied by the compactness
argument.

### Repair by retaining the real coordinate — exact remaining gap

Without normalization, a divergent orbit escapes every bounded real set,
so a probability limit of its real coordinates is not available. With the
normalization y_n=c(P/Q)^n+e_n, the binary future determines 0<=e_n<=1.
Recording c>0 as a tag on a symbolic invariant measure does not enforce that
c(P/Q)^n+e_n is one coherent sequence of ordinary integers. The latter is
the original arithmetic premise which the compact symbolic system omitted.

The fixed-source repair would need a quantitative diagonal/height statement
that survives these limits, or a new mechanism deriving a genuinely
independent action from this one integer orbit. Positive entropy is another
unproved input if invoking an entropy rigidity theorem. No such mechanism
has survived a first proof here. A rational cycle or an arbitrary causal
process is not substituted for the actual orbit in any claimed conclusion.

**Post-mortem:** the joint local dynamics are explicit and rich enough to
support many invariant measures. The first proposed rigidity application
breaks before any rigidity theorem applies. Conductor bookkeeping and CRT
repair local admissibility but still lose the fixed source. Retaining source
height leaves the nontrivial minimum-growth problem of L4396, not an
emptiness theorem from a residue count. This is a scoped failure of this
invariant-limit construction, not a ban on arithmetic dynamics.

## Evidence and relation to the target

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py
```

The auxiliary module computes the exact 27-by-30 constraint rank, its
evaluation-row rank, integral identities at all four stated parameter sets,
the rational two-cycle and the positive conductor-107 CRT lifts. These finite
lifts are deliberately different sources. The fixed positive source needed
by an infinite original certificate is the missing input, not a conclusion
of those checks. A sourceful nonlocal coefficient relation or a quantitative
diagonal height theorem remains open; neither is ruled out by the local
cancellation or compactness examples.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/binary_exclusion_gap|The binary exclusion account states the remaining fixed-source target and its exact gap price]].
