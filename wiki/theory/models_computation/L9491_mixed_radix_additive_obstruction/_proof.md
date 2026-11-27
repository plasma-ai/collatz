---
name: theory/models_computation/L9491_mixed_radix_additive_obstruction/_proof
title: "Proof: finite additive readouts in mixed and split radices"
desc: "Common component means and exact AP-window estimates contradict a literal long odd chain; periodic centres also exclude binary-plus-ternary sums."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:09:53Z
---

# Proof: finite additive readouts in mixed and split radices

Standing: author argument, not independently examined. This is a
certificate-class obstruction, not a proof or refutation of convergence.
The target map is the halted shortcut T. In formulas for cylinders only, its
unhalted extension is used at 1; the positive integer families used for
inequalities are chosen large enough that no intervening source is 1.

Let an additive base-b readout have finitely many states, deterministic digit
transitions, fixed nonnegative real transition weights, and fixed nonnegative
real terminal weights. It reads the canonical finite numeral, low digit first.
Write h for its value. All constants below may depend on the fixed readout.

The payment requirement is

    h(n)-h(Tn) >= 1 if n is odd,
    h(n)-h(Tn) >= 0 if n is even,                 (P)

for every ordinary n>1 coprime to 3. Rational strict payment reduces to this
form by scaling. The proofs below establish:

1. No such base-six readout satisfies (P). The same proof works for each
   fixed radix 2^a 3^b with a,b positive.
2. No sum h2+h3 of two such readouts, respectively in base two and base three,
   satisfies (P). This includes every proposed bounded-residue split, without
   assuming its separate inequalities.

These statements do not cover arbitrary nonlinear register outputs, arbitrary
radices, sums also containing a mixed-radix term, or lexicographic tuples.

## 1. Uniform block estimate

In a closed irreducible component C, let P be the state transition matrix
under uniform digits, g(q) the mean transition weight, and mu_C the stationary
mean. The finite Poisson equation

    (I-P)f = g-mu_C

has a solution, even when the chain is periodic: the kernel of I-P is the
constants, and its range consists of the stationary-mean-zero vectors.
The variables

    w(q,d)-mu_C+f(next(q,d))-f(q)

are bounded martingale differences. Their sum over ell digits has second
moment O(ell). Thus, uniformly over q in C,

    E |W_q(U_ell)-mu_C ell| = O(sqrt(ell)).       (1)

If all closed components of a finite accessible graph have the same mean mu,
the same Poisson equation is solvable on the entire graph: solve on each
closed component, then invert I-P on the transient states. Equation (1)
therefore holds for every state of that graph. For

    A_ell(w)=min_q W_q(w),   B_ell(w)=max_q W_q(w),

finiteness of the state set gives E A_ell, E B_ell = mu ell+O(sqrt(ell)).
Any actual readout path is bracketed by these block extrema, whatever its
incoming state's correlation with the word. No independence of state and
word, synchronizing property, or conditional digit distribution is assumed.

## 2. One-window AP bounds, including non-coprime moduli

Let z be uniform on N consecutive integers and x=M z+c, with M positive.
At radix b, consider the ell-digit window beginning at position i. Set

    B=b^(i+ell),  D=gcd(M,B).

Its total variation distance from a uniform ell-digit word is at most

    min(1, D/b^i+B/(D N), 4 M/b^i+4 B/(M N)).    (2)

For the first bound, z modulo B/D is uniform to error at most B/(D N).
The values x modulo B then range uniformly over one residue class modulo D.
Each window value corresponds to an interval of b^i residues; its count in
that class differs from b^i/D by at most one. Summing these count errors
gives total variation at most D/b^i.

For the second bound, couple z to a uniform real point in its N-cell
interval. Their affine images differ by less than M. A window boundary
occurs every b^i units, so the chance that this changes the window is at
most M/b^i+2/N. The real image's window differs from uniform by at most
B/(M N). If M<=B these terms are bounded by the displayed expression;
if M>B that expression already exceeds one. This proves (2), including
cut cells and arbitrary offsets c.

For fixed M and a fixed component C entered by a low prefix, (1),(2), with
increasing block length and discarded end windows, imply

    E h(M z+c) = mu_C log_b Y+o(log Y)           (3)

when z ranges over [Y,2Y) and that prefix is fixed. Removing the prefix
leaves another AP with fixed modulus. Canonical top digits and terminal
weights contribute only the discarded boundary. This fact also holds for
finite sums of readouts in different radices, one term at a time.

We will need a sharper version when log M=O(R). Put

    H=ceil(R^(5/4)), Y=6^H,
    ell=ceil(R^(2/3)), w=ceil(10 log_6(R+1)).

For coprime AP moduli in radix two or three, the first bound has D=1.
Use it when b^(i+ell)<=N b^(-w), and the second bound above that cutoff.
Since log N dominates log M, the two regimes overlap. Discard O(ell+w)
top and bottom digits. All remaining windows have error O(R^-10), with
constants adjusted for the radix. Applying (1) and block extrema gives
the sharper estimate

    E h(x) = mu log_b(size of x)+o(R),           (4)

uniformly over the incoming state, whenever the readout's closed means
are common. A fixed power of the radix in M may first be removed, at O(1)
cost. The error is bounded by

    O(H/sqrt(ell)+ell+w+H R^-10)=o(R).

For base six, the same estimate holds for M=3*2^R and M=3^(R+1), even
though they are not coprime to six. Indeed,

    D/6^i <= 3*2^ell/3^i       for M=3*2^R,
    D/6^i <= 3^ell/2^i         for M=3^(R+1).

Discard i<4 ell+ceil(10 log_2(R+1))+O(1). These terms are O(R^-10).
Below i+ell<=H-w, the other term B/(D Y) is <=6^-w. Above that cutoff,
M/6^i is exponentially small since H dominates R+ell+w; the second bound
works up to the discarded top windows i+ell>log_6(MY)-w. Thus (4) holds
for both endpoint APs. It is an averaged finite-word estimate, not a claim
that an individual sequence such as 4^j has normal digits.

## 3. Literal cylinder steering

Any two unit cylinders in Z_2 x Z_3 communicate by a fixed finite
shortcut block followed by even steps, on an infinite AP of ordinary
positive integers. Here is an explicit construction for cylinders modulo
6^b and 6^d. Let their residues be a and v, neither divisible by three.
The first b shortcut parities are fixed by a modulo 2^b. Let r be their
odd count, z_a their unhalted endpoint at a, and e=b+r. For
n=a+6^b t the endpoint after b steps is

    z_a+3^e t.

Choose k with 2^k v=z_a modulo 3^min(e,d). Such a k exists because two
generates the units modulo every power of three. The elementary induction
v3(4^(3^j)-1)=j+1 proves that its order is 2*3^(s-1) modulo 3^s.
The congruence

    z_a+3^e t = 2^k v modulo 2^k 6^d

is soluble: the gcd of its coefficient and modulus is precisely
3^min(e,d). On this AP, the next k steps are halvings and the endpoint
lies in the target cylinder. Increasing the AP parameter makes all sources
positive, greater than one and units. Both endpoints are fixed affine
functions of that one parameter. No independently chosen endpoints occur.

If a base-six h is weakly decreasing on unit edges, choose the first
cylinder to enter any closed component C and the second to enter any D.
The fixed block gives h(source)>=h(target). Apply (3) and divide by
log_6 Y to get mu_C>=mu_D. Interchanging C,D shows all unit-accessible
closed components have a common mean mu>=0. The same argument works with
a bounded negative allowance per step, since the block's allowance is fixed.

For a sum h2+h3, every pair (C2,C3) of accessible closed components can
be selected by a cylinder: their binary and ternary low prefixes are
compatible by CRT. Ternary prefixes must have a unit low digit; binary
prefixes have no further restriction. Steering between two such cylinders
and using (3) shows

    mu_2(C2)/log 2 + mu_3(C3)/log 3

is the same for every pair. Hold one component fixed and vary the other.
Each radix separately therefore has a common closed mean mu_2, mu_3.
This conclusion uses only weak monotonicity of the SUM. No per-radix
monotonicity or bounded loss is assumed.

## 4. Base-six contradiction

For ordinary z in [Y,2Y), let

    n_j=3^(j+1) 2^(R-j) z-1, 0<=j<=R.

For j<R these are odd units greater than one, and T(n_j)=n_(j+1).
Consequently (P) would give h(n_0)-h(n_R)>=R for every z.

Their AP coefficients are exactly the two non-coprime moduli treated in
section 2. Common means from section 3 and (4) give

    E[h(n_0)-h(n_R)]
       = mu [log_6(3*2^R Y)-log_6(3^(R+1)Y)]+o(R)
       = -mu R log_6(3/2)+o(R) <= o(R).

This contradicts the lower bound R, including when mu=0. No inference
that a zero-mean readout is bounded is needed.

For a fixed mixed radix B=2^a 3^b, consume a times the source-prefix length
in the steering construction. The remaining coefficient is still a power
of three. The two window estimates become respectively

    D/B^i <= 3*2^(a ell)/3^(b i),
    D/B^i <= 3^(b ell)/2^(a i).

Discard a fixed multiple of ell low digits, depending on a,b. Everything
else is identical. Thus every fixed mixed radix with both primes present
is excluded, one readout at a time.

## 5. Periodic centres: the correct finite-state statement

For base two and reduced denominator 3^e, all pure centre periods have
length 2*3^(e-1). Their remainder orbit fills the units modulo 3^e.
For base three and an odd numerator over 2^e (e>=3), a period has length
2^(e-2). Its remainder orbit is one coset of the subgroup whose residues
are 1 or 3 modulo 8. Indeed v2(3^(2^j)-1)=j+2 for j>=1, by squaring,
so its order and that subgroup's size agree.

Represent remainders in (-denominator,0). An ell-digit block is the
remainder times denominator^(-1) modulo radix^ell. In the binary case the
orbit is all integers except multiples of three in that interval; in the
ternary case it is two residue classes modulo eight. Since those moduli
are coprime to the radix, each block count differs from the uniform count
by at most two. Thus the cyclic block distribution tends to uniform as
the denominator exponent grows.

Apply (1) to sliding blocks, bracketing costs by A_ell and B_ell, and
average partitions over all ell offsets. This gives limiting loop means
within

    O(ell^(-1/2))+O(radix^ell/period)

of the relevant common mean, uniformly over initial state. A reduced rational
outside the representative interval has only a finite preperiod: the digit
recurrence sends its numerator r to (r-digit*denominator)/radix, shrinking
the distance to that interval until it enters. First choose
ell, then the denominator exponent, then let the repeated-word length
grow. This resolves finite-state memory without assuming state/input
independence. With multiple unequal closed means, the unrestricted
"one uniform mean for every DFA" version is false: a DFA remembering
the first ternary digit can choose different constant-cost sinks when
reading -1/2^e for odd and even e. Section 3 supplies the equality needed
here from the actual payment assumption.

## 6. Binary/ternary sum: averaged rigidity, not an O(k) pointwise claim

Let alpha be the eventual per-bit weight on the binary initial-one path,
and beta the eventual per-digit weight on the ternary initial-two path.
Their readout states may be transient in the full graph. Periodicity of
the repeated-letter path still gives costs alpha R+O(1), beta R+O(1).

We prove alpha<=mu_2 and beta>=mu_3 under weak unit monotonicity of
h2+h3, using wide AP averages to cancel the other radix.

Fix e, put A=4^e, D=3^e, C=2A-D, and set

    x=(A 2^R y-C)/D,   z=2^R y-1.

Choose y in the single congruence A 2^R y-C=2D modulo 3D, uniformly in
[Y,2Y). This makes x a positive integer unit. Exactly e odd-part branches
of valuation two, hence 2e shortcut steps, take x to z. All intermediate
integers are units and exceed one for large Y.

The low R binary digits of x are the centre -C/D=1-2(4/3)^e, with reduced
denominator 3^e. Choose e large enough that their mean cost is at most
mu_2+eps by section 5. The low R digits of z are ones. The remaining
binary heads are APs with fixed moduli, after removing a fixed low power
of two. Formula (4) gives

    E[h2(x)-h2(z)] <= (mu_2+eps-alpha)R+o(R).

In base three, both endpoint AP coefficients are a fixed power of three
times a number coprime to three of logarithm O(R). Removing those fixed
prefixes, (4) applies. The endpoint sizes differ by a fixed factor A/D,
so their ternary expected costs differ by o(R). Weak monotonicity over
the literal 2e-step block implies alpha<=mu_2+eps. Let eps decrease.

For the other direction fix e and choose y=3^(-K) modulo 2^e in [Y,2Y),
now with H,K in place of H,R. Put x=3^K y-1 and z=x/2^e. There are e
literal unit halving steps. In base three the source has K twos and the
target the K-digit prefix of -1/2^e. Section 5 and (4) give

    E[h3(x)-h3(z)] <= (beta-mu_3+eps)K+o(K).

Binary x has e extra low zeros relative to z; both binary heads lie in
APs of odd modulus 3^K. Their means agree, even though their incoming
states can differ. Formula (4) makes their expected difference o(K).
Weak monotonicity therefore gives beta>=mu_3-eps, hence beta>=mu_3.

The cross-radix cancellation is an averaged statement. An
individual other-radix difference need not be O(e); only its AP mean is
o(R) with e fixed. Correlation is retained because both endpoints are
functions of the same AP parameter, and expectations can be subtracted.

## 7. Binary/ternary sum contradiction

Take the R-step odd chain beginning at x=2^R 3^R z-1 and ending at
y=3^(2R) z-1, with z uniform in [Y,2Y). The binary source has R ones
and a head 3^R z-1, while the binary target is a coprime AP with
coefficient 3^(2R). In ternary, the source has R twos and head 2^R z-1,
and the target has 2R twos and head z-1. Formula (4), applied after these
literal prefixes, yields

    E[(h2+h3)(x)-(h2+h3)(y)]
       = R[alpha-mu_2 log_2 3+mu_3 log_3 2-beta]+o(R)
       <= R[mu_2(1-log_2 3)+mu_3(log_3 2-1)]+o(R)
       <= o(R).

Every intervening source is an ordinary odd unit, so (P) requires the
difference to be at least R. Contradiction. This proves the sum obstruction
and a fortiori excludes the modular split S2/S3 for every fixed modulus.

## 8. Controls, evidence and unresolved scope

Every inequality above is applied to one ordinary positive integer's
actual finite trajectory. The averaging chooses which ordinary integer;
it never replaces that integer's trajectory with a typical abstract path.
The 2-/3-adic language is used only to specify finite prefixes and periods.
Finite closure is not an orbit convergence argument.

Native 3n-1 cycles through 5 and 17 and 5n+1 cycles through 13 and 17
defeat (P) directly: all readout differences telescope to zero, whereas
each cycle has an odd edge and a positive required margin. The proof's
specific cylinder and odd-run formulas are for 3n+1; no claim that they
unchanged prove a theorem about another map is made.

The [executable calibration](evidence/_index.md) checks 784 literal cylinder
transfers, 1560 exact AP-window bounds, 240 odd chains, 150 backward-centre
blocks, 200 halving-centre blocks, periodic block counts and native cycles.
The asymptotic argument, particularly sections 2, 3 and 6, is analytic.
These finite tests do not confer independent verification.

The convergence conjecture remains open. Nonlinear register ranks are
outside these theorems. The natural-tuple implication from (P) to
convergence is still valid; its antecedent has been excluded in the two
specified additive classes at author standing.
