---
name: research/g0_cycles/nonaffine_words/phase_admission/limits
desc: "Exact limits of coarse defect coefficients, untwisted factors, natural two-modulus combinations and norm elimination."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_admission/limits

***

## Coefficients and genuine height

The homogeneous block matrices and their concatenation rule are

\[
M(B)=\begin{pmatrix}3^k&C(B)\\0&2^a\end{pmatrix},
\qquad M(BB')=M(B')M(B),
\qquad M((2)^u)=\begin{pmatrix}3^u&4^u-3^u\\0&4^u\end{pmatrix}.
\]

For a base paired loop of length k_0, this gives the exact inserted-defect identity

\[
c(u,0,w)=4^u c(0,0,w)+5\,3^{k_0}(4^u-3^u).
\]

For w=8, k_0=16 and c(0,0,8)=6960201179; the u=4 coefficient is
1819477382699. The defect changes counts by (4,8), while the wrapper
retains (6,11). It is not represented by the unaltered base relation.

For the w=7/8 base with 35 loops of type 7 and 22 of type 8, alter loop
28 by (u,v) while retaining its w. Keep the original inverse-rotation
translation. The exact native half comparisons are:

| Defect (u,v) | Half counts (t,R) | H bits | Block numerator bits | Four-term numerator bits | Rigorous four-term exponent |
| --- | --- | --- | --- | --- | --- |
| (100,71) | (1054,1672) | 1672 | 1345 | 1322 | 1355 |
| (1000,710) | (2593,4111) | 4111 | 4840 | 2835 | 3289 |
| (10000,7095) | (17978,28496) | 28496 | 32960 | 12955 | 17144 |

The latter two old numerators actually exceed H. The
[[theory/g0_cycles/L11676_paired_loop_four_monomials/_index|four-monomial identity]] repairs them with odd numerators,
full-H congruence and complete strict size bounds. These examples are
construction tests; their ordinary minimum floor is not asserted.
Expanding all runs of 1 and 2 into geometric endpoints also repairs
the coefficient cost, but adds more support.

For any labeled block expression F=sum c_j[p_j] and permutation pi,
([X]-1)F=sum(c_j[p_j+X]-c_pi(j)[p_pi(j)]). Matching labels and full
group positions cancel. For a mechanical two-type base, the inverse
rotation has one exceptional count factor and two label-change sites;
wrappers and defects give the remaining exceptional endpoints.
An unbounded defect shifts all subsequent positions by its complete
count pair. An unspecified constant-width seam cannot absorb this cost.
The four-term expression makes its internal offsets explicit but still
owes the real height and gap estimate.

If support lies in c circular arcs of total width below K, a complementary
gap has length at least (K-sum W_i)/c. This geometric fact requires the
actual widths, not widths borrowed from another loop family. For a fixed
window, a nonzero residue from all terms below exponent threshold b proves
nonvanishing modulo 2^b; a single endpoint suffices only when its valuation
is smaller than the next exponent gap. The raw-binomial theorem replaces
this endpoint obligation for that precise class, not for arbitrary Q.

## No free source height from a partition

The one-block partition gives a full clock gap K but coefficient C(W).
On an ordinary source C(W)=D*x_0, so that coefficient already costs at
least D. Partition choice alone pays nothing.

For a positive unit-forcing source let q_i=2^P_i/3^i and
Lambda=A log 2-K log 3. The recurrence gives
q_i*x_i=x_0+sum_(j<i)2^P_j/3^(j+1). Hence
h_i=P_i-(A/K)i equals log_2(x_0/x_i)+epsilon_i, where the
oscillation of epsilon_i is at most Lambda/log 2. The height range
differs from log_2(max x/min x) by at most that amount; an unconditional
lower bound by the latter logarithm would have the wrong direction.

## Torsion and the missing factor twist

The scalar coordinate A*k-K*a loses torsion when gcd(K,A)>1.
Retaining pairs in Z^2/Z(K,A) repairs this exactly. A separate
cyclotomic fold must retain its own twist: if K=g*k and A=g*a,
only the first factor has 2^a/3^k=1. Other factors impose their
cyclotomic relation rather than equality to one.

The native 3x+7 cycle 5,11 has word (1,3), counts (2,4), D=7 and
C=5. Its short-period unit 4/3 is -1 modulo 7. Untwisted folding
gives residue 6 in place of 5; retaining the sign gives 5. The
L11675 G=5 control has counts (20,44). Folding at its first factor
2^11-3^5=1805 leaves every one of the five clocks occupied, so this
fold does not create a raw gap: the twenty original clocks cover all
five residue clocks, and their coefficients are positive. These are exact scope limits, not a
theorem against every twisted module or additional coordinate.

## Natural use of both half factors

For actual halves let F_H=C(U)+C(V), F_E=C(V)-C(U), with D=HE.
On an ordinary source F_H/H=x_0+x_t and F_E/E=x_0-x_t. In the
paired-loop language F_E=2E, so the natural combination is

\[
EA F_H+HB F_E=E(AF_H+2HB).
\]

Its strict comparison with HE is exactly the comparison of
AF_H+2HB with H. Multiplication by E alone gives no gain. Choosing
B to cancel the whole expression may give zero and does not supply
a nonzero small remainder. General actual halves still owe both
admissions; even-even total counts alone do not create a half cut.

## Norm elimination retains a source quotient and can be much too large

Let alpha^K=1/2 and beta=m*alpha^A-1. The polynomial 2X^K-1 is
irreducible by the Eisenstein criterion for its reciprocal X^K-2.
If gcd(K,A)=1, in O=Z[1/(2m)][alpha] the quotient by beta is
Z[1/(2m)]/(2^A-m^K): the two power relations and Bezout recover
alpha as a unit power of 2 and m. Thus full admission is beta|Phi,
where Phi=sum_i 2^P_i alpha^(Ai). Reducing exponents modulo K
gives a nonzero polynomial of degree less than K, so its norm is nonzero.
This algebraic elimination does not require a small-seam grammar.

For an actual native cycle put Gamma=sum_i X_i 2^P_i alpha^(Ai).
The source equations give beta*Gamma=-d*alpha^A*Phi, including the
cyclic endpoint. Taking norms yields

\[
|N(Phi)|=|D|\,|N(Gamma)|/|d|^K
\]

at coprime counts. At count gcd g>1, the factor is instead
|2^(A/g)-m^(K/g)|^g; it omits other factors of D. This is checked
on the native (1,3) word, where that factor is 1 although D=7.
Norms may have dyadic denominators, so nonzero does not imply magnitude
at least one before unit normalization.

For the weighted rotated halves in [[theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_index|the isolated-defect example]],
form Phi from their two prefix sums with weights 1 and 4. A 160-bit Arb
DFT over all embeddings certifies that its norm is already larger than H.
The exact norm valuations are v2=-25900 and v3=2; stripping all 2 and 3
units gives a positive integer still larger than H. The 2-valuation is
the unique minimum of K*v2(c_i)-i in the reduced polynomial; these
values have distinct residues modulo K. Modulo 3 the only common
factor with 2X^K-1 is X+1, a simple root, and Hensel evaluation gives
valuation 2. The replay checks both facts and the certified comparison.
The weighted-half example is a norm-size test, not an assertion that
each separate half already forms a closed native cycle.

The norm quotient, factor twists and phase quotients remain compatible
with the literal 3x-1 cycles through 5 and 17, the 5x+1 cycles through
13 and 17, and L11675's native G=5 source. A new size or source theorem
must use the missing positive 3x+1 arithmetic; these algebraic identities
alone do not distinguish the conjecture from those controls.
