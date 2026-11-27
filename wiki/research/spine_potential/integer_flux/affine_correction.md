---
name: research/spine_potential/integer_flux/affine_correction
desc: |
  Real-distance covariance gives the ordinary killed occupation sum, and rational inverse words invalidate the constant-source shortcut.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:20:00Z
---

# research/spine_potential/integer_flux/affine_correction

***

This is an author-recorded analysis of the critical pole attempt, not a
solution or independent review. It tests the natural repair of dividing
each pole term by its own real distance, rather than dividing the completed
3-adic potential by n^s. All rearrangements below are nonnegative.

Take s=3/2, c=59/20, a0=2^(-s), b0=(3/2)^s/c. For a word omega with
length ell and o ones, write its affine map as

\[
F_\omega(x)=A_\omega x+B_\omega,
\qquad A_\omega=3^o/2^\ell,
\qquad \rho_\omega=F_\omega(-1).
\]

Its critical word weight is A_omega^s c^(-o). Define the real-distance
variant, allowing infinity, by

\[
\widetilde W(n)=\sum_\omega A_\omega^s c^{-o}
\frac{c^{v_3(n-\rho_\omega)}}{|n-\rho_\omega|^s}.
\tag{1}
\]

No positive integer is a pole, so every individual term is finite. This
fact does not imply that their sum is finite.

## Exact cancellation on a legal integer path

Suppose omega is the actual parity word from m>0 to T^ell(m)=n. Then

\[
n-\rho_\omega=A_\omega(m+1)>0,
\quad v_3(n-\rho_\omega)=o+v_3(m+1).
\]

Consequently its term in (1) is exactly

\[
\kappa(m):=\frac{c^{v_3(m+1)}}{(m+1)^s}.
\tag{2}
\]

Both the real affine defect and the discount have disappeared. This is
an identity, not an estimate. The positive source kappa is summable:
using its valuation layers and summing over multiples of 3^r shows

\[
\sum_{m\ge1}\kappa(m)
\le \zeta(s)\sum_{r\ge0}(c/3^s)^r<\infty.
\tag{3}
\]

The bound may overcount but is sufficient; here c<3^s.

The legal-word subseries of (1) is thus precisely the ordinary, unweighted
integer Green sum. The illegitimate inverse words are additional positive
terms. Their first ungated contribution is no longer the constant
b/(1-a-b) used for the original 3-adic kernel: the new real denominator
depends on every remaining pole. Reusing that old source would be false.

## What the correctly killed integer Green sum actually supplies

Let F={1,2}, X=N_{>0}\F, and let P_F be the actual inverse operator on X.
Discard the nongated rational words and every integer path which enters F.
The resulting repaired potential is

\[
W_F=\sum_{j\ge0}P_F^j\kappa.
\tag{4}
\]

It obeys W_F=kappa+P_FW_F in extended values, and therefore has the
desired strict drift wherever it is finite. Its exact strength is easy to
identify, and must not be replaced by a boundedness claim:

1. W_F is finite at every point of X if and only if there is no positive
   cycle outside F. A cycle makes a positive source term recur infinitely
   often. Without a cycle, each starting integer can visit a specified
   target at most once, so W_F(n)<=sum_m kappa(m), uniformly in n.
2. Physical summability is equivalent to convergence of every start
   together with finiteness of the fixed-source mean hitting time below.
   No implication from qualitative convergence to that mean bound is proved.

Writing \(\tau_F(m)\) for the first hitting time, infinity if there is no hit,

\[
\sum_{n\in X}W_F(n)=\sum_{m\in X}\kappa(m)\tau_F(m).
\tag{5}
\]

For this particular map, the first assertion is exactly L526, not the full
conjecture. This states an equivalence of formulations, not strict logical
weakness of L526 versus C. The second is another sufficient full-C supplier
with an additional quantitative requirement. If the source were allowed to
depend on the unknown hitting times, existence of some positive summable
Green potential would again be equivalent to C, as in the original flux
consumer. Choosing such a source is not an explicit construction.

There is an elementary control against using boundedness in place of mass:
for the map D(n)=2n and any positive summable source, the graph is acyclic,
so its Green sum is bounded by the source mass and has strict positive
drift. Every orbit diverges and its total Green mass is infinite. This is
a control on that inference, not a claim about the Collatz map. For 3x-1
and 5x+1, their known positive countercycles instead make (4) infinite on
the cycle whenever F excludes it. Both controls agree with (4)-(5).

## A separate obstruction in the unrestricted rational-word sum

The real-distance repair also makes the noninteger part expensive. For
each integer A>=2, start

\[
x_A=-1+3^{-A}.
\]

Apply the parity map on Z[1/3], choosing parity by the numerator in lowest
terms. It reaches a positive integer n_A in a finite word omega_A with
exactly A odd letters. This is unconditional:

- while the denominator is 3^d with d>0, an odd step removes exactly one
  factor of 3; the numerator is a 3-adic unit and remains so until d=0;
- between odd steps only finitely many even halvings are possible, since
  a nonzero integer numerator has finite 2-adic valuation;
- if A is even, the initial numerator is divisible by 8, so two initial
  halvings place the value in (-1/4,0); the next odd step makes it positive;
- if A is odd and at least 3, its first two steps are even then odd and give
  -1/4+3^(1-A)/4 in (-1/4,0). A subsequent odd step again makes it positive
  while a ternary denominator remains. Positivity is then preserved.

If ell_A is the length, the exact affine relation is

\[
n_A-\rho_{\omega_A}=2^{-\ell_A}.
\]

The associated individual term of (1) at n_A is therefore

\[
(3^s/c)^A.
\tag{6}
\]

The words omega_A are distinct because they have distinct odd counts.
Summing these nonnegative terms proves that the unrestricted total
sum_n Wtilde(n) is infinite. This raw total includes the known cycle, so
its divergence alone is not a disproof of a correctly killed construction.
The useful warning is more precise: rational entrances supply substantial
terms not represented by the legal integer source (2), and the earlier
constant ungated-source formula cannot be retained. For example A=42 has
first integer 412, outside the original finite checked interval [1,100].
The last letter of every first-entrance word is an ungated odd inverse
when read backwards from n_A. Hence the A=42 term belongs to the new
ungated source at 412, and exceeds 63. The old critical constant
b0/(1-a0-b0) is less than 63, since a0<a and b0<b. This is a concrete
failure of retaining that old source, outside [1,100]. No assertion that
n_A is unbounded, or that infinitely many n_A avoid a specified finite
good set, is being made.

## Exact checks and the failure point

The exact checks in `evidence/main.py` verify the legal-path cancellation for
64 positive starting integers and lengths 0 through 12 (832 instances),
and the rational-entrance identity for every A=2 through 64. Squaring the
identities eliminates the s=3/2 radicals; all calculations are rational.
These are checks on the displayed proofs, not evidence for an infinite
convergence bound.

The repair pays the affine defect only by returning to the ordinary
integer Green problem, whose missing mass is exactly (5); keeping all
formal words also leaves an uncontrolled, nonconstant rational source.
Neither issue is resolved by the nested-resonance algebra. No new bound
on C, L526, L527, or L528 follows. The failed move is replacing a physical
mass theorem by a pointwise Green construction or by exact covariance of
the kernel. A credible further attempt would need an estimate on the
fixed-source occupation sum itself, with actual integer entrances and a
verified good absorbing set retained; no such estimate is supplied here.
