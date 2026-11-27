---
name: theory/g0_cycles/L1138_quartet_local_minima/_proof
desc: >-
  Exact coverage of the normalized-transport and phase-exchange domains,
  their rejecting minima, and a nonmonotone escape with explicit scope.
tags: []
sources: []
created: 2026-10-24T21:38:00Z
updated: 2026-10-24T21:38:00Z
---

# theory/g0_cycles/L1138_quartet_local_minima/_proof

***

## Reconstruction and norm computation

Apply the five disjoint swaps in the statement to the canonical asset.
Direct summation gives $A=485$, $K=306$, $m=110$, and
$D=2^{485}-3^{306}>0$. Since $\gcd(A,K)=1$, the word cannot be
a proper repetition: its repeat count would divide both totals.
The exact numerator construction is

$$
\rho_i=\sum_{j=0}^{K-1}3^{K-1-j}
  2^{e_i+\cdots+e_{i+j-1}}.
$$

It satisfies $2^{e_i}\rho_{i+1}=3\rho_i+D$. All numerators and
$D$ are prime to six. If $p_6(n)$ removes factors two and three
from a nonzero integer's absolute value, then

$$
H(n/D)=p_6(n)/D.                                    \tag{1}
$$

The same formula holds after clearing a smooth denominator: for
$L=2^a3^b$, $H(n/(LD))=p_6(n)/D$. Cancellation of a common factor
with $D$ does not change either equality. All comparisons in the
evidence use integers or exact fractions.

## First quartet

For $I=(156,157,169,170)$ and $R=\sum_{i\in I}x_i$, the full
valuations are $(v_2(R),v_3(R))=(4,6)$ and the predecessor exponents
are $(2,1,4,1)$. Direct evaluation gives

$$
19912<R<19913,\qquad 1.707214<H(R)<1.707215.
$$

For an unweighted one-phase move there are $4(306-1)=1220$
choices. For each slot $i$ and new phase $j$, evaluate
$p_6(\sum_{t\in I}\rho_t-\rho_i+\rho_j)$.
The minimum belongs to $(142,156,157,169)$ and satisfies

$$
8.9405<H_{\mathrm{one}}<8.9406.
$$

This covers every allowed one-phase replacement, including repeated
entries in the resulting quartet. The minimum is strictly greater
than $H(R)$.

For normalized transport, construct all 49 weighted terms for each
of the four slots as defined on the claim page. Clear their common
smooth denominator $L$. Enumerating the two pairs of component lists
visits all $49^4-1=5{,}764{,}800$ nonidentity displacement vectors.
By (1), the least $p_6$ of a resulting cleared numerator gives the
least norm on the entire domain. It satisfies

$$
8.978916<H_{\mathrm{transport}}<8.978917
$$

and occurs at displacements $(-16,-15,-18,-15)$, with phases
$(140,142,151,155)$ and weights

$$
\left(\frac{43046721}{2147483648},
\frac{14348907}{134217728},
\frac{387420489}{2147483648},
\frac{14348907}{16777216}\right).
$$

Its literal additive change is $B=-4269753/524288$, with
$(v_2(B),v_3(B))=(-19,6)$. The three-adic valuation matches that
of $R$, but the extra cancellation is insufficient. Thus valuation
resonance alone does not supply a small-norm repair.

The quartet also illustrates
[[theory/g0_cycles/L1137_quartet_forcing_barrier/_index|the general one-step forcing obstruction]]:
$E=4$ and $3^6>2^5$. This explains the one-step subdomain
structurally; the finite enumeration establishes the entire stated
radius without using that theorem as a premise.

## Complete two-phase neighborhood

For any retained pair $(a,b)$ define

$$
B(a,b)=\min_{0\le c\le d<K}
 p_6(\rho_a+\rho_b+\rho_c+\rho_d).                 \tag{2}
$$

The least norm among changes of at most two entries of a quartet is
$\min B(a,b)/D$, over its retained two-entry submultisets. Every such
neighbor retains a pair; conversely every completion in (2) changes
at most two entries. This is exact, including the identity and every
repeated-phase completion, with no cutoff on height or valuations.

Take $J=(12,61,84,303)$ and $R_J=\sum_{i\in J}x_i$.
The full valuations are $(21,2)$, and

$$
883132749.259336<R_J<883132749.259337,
\qquad 46.790056<H(R_J)<46.790057.
$$

There are $306\cdot307/2=46971$ phase pairs with repetition.
For each of the six retained pairs, the complete minimum in (2)
is attained uniquely at $J$. The six tables contain 281826 raw
completions. Deduplicating the resulting multisets and removing $J$
leaves exactly 279380 neighbors. The minimum of their norms is at

$$
(12,22,84,250),\qquad
270.958285<H_{\mathrm{two}}<270.958286.
$$

In particular every nonidentity neighbor strictly raises the norm,
by more than a factor 5.79 even at the least first move. The exact
checker constructs this full set, checks agreement of duplicate
constructions, and verifies the six minima and the minimum after
removing the identity. This establishes all finite quantifiers of
the two-phase assertion.

## Certificates and the scope of the escape bound

For $Q=(151,159,169,170)$ the numerator's full smooth divisor is
$2^{11}3^8=13436928$ and

$$
0.00262698<H\left(\sum_{i\in Q}x_i\right)<0.00262699.
$$

Replacing 156 and 157 by 151 and 159 takes $I$ to $Q$. Its ordinary
positive sum is larger than $R$, so a strict real-height rule would
also discard this successful move. From $J$ there is a legal path

$$
(12,61,84,303)\longrightarrow(12,84,169,170)
\longrightarrow(151,159,169,170),
$$

changing two entries at each step. The middle norm satisfies

$$
4047657.576652<H_{\mathrm{middle}}<4047657.576653.
$$

It is the least of the 36 bridges formed by keeping two original
entries and adding two entries of this particular $Q$. This is not
an optimum over all paths or all certificates. Complete pair tables
at the least first neighbor $(12,22,84,250)$ find no direct $Q$
neighbor. Thus the least-first-step lower bound and the displayed
two-step upper bound do not determine an optimal escape barrier.

## Consequence and failed-attempt analysis

On a word with no weighted-pair or unit-offset certificate, the proposed
strict two-phase rank would force a positive four-sum by descent on
the finite set of quartet multisets. The all-weight argument in
[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation|the same word's pair and affine refutation]]
places $Z$ in that domain conditional on its explicit published
logarithm premises. The local minima then refute that sufficient rank,
and the bounded normalized-transport repair, on the intended domain.
The finite data alone do not establish the all-weight premise.

The one-phase trap's two-phase escape motivates the stronger rule but
does not generalize: a different quartet in the same word blocks
every two-phase decrease. The result rules out precisely these strict
ranks. It does not refute the existence of $Q$, integer-only descent,
larger move classes, or a different nonmonotone invariant.

The graph of quartets under at-most-two-entry replacement is connected.
Thus an unspecified nonmonotone path to some certificate is equivalent
to the existence of a certificate on that word. Connectivity does not
prove the missing supplier. A repaired approach needs a constructed
selection rule and a proof of termination using additional structure;
no such uniform rule or optimal barrier is furnished here.

The finite statement is source-free. Its conditional consequences keep
Bugeaud–Laurent and Matveev only through the existing argument; their
proofs are not reconstructed or newly warranted by this computation.

## Integrality and controls

On a single integer orbit, unweighted quartet sums are integers and
normalized sums belong to $\mathbb Z[1/6]$. A nonzero sum therefore
has norm at least one. A rational word does not have this closure,
so the displayed counterexample is not an integer-cycle example.

The evidence reconstructs the positive trivial $3x+1$ cycle, its
negative cycles through $-1,-5,-17$, the positive $3x-1$ cycles
through 5 and 17, and the positive $5x+1$ cycles through 13 and 17.
For each it checks the literal recurrence, exact branch valuations,
and every independently shifted quartet in $[-2,2]^4$, using four
successive cyclic phases. The 5000 choices keep every nonzero norm
at least one, with primes two and five for the multiplier-five cases.
These checks accept every control; no cycle exclusion is asserted.
