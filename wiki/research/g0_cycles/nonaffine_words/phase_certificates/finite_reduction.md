---
name: research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction
desc: "Complete integer candidate reductions for the native pair and small odd-trinomial counterexamples."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction

***

All indices are zero based. The four literal binary words in the local
`evidence/assets/` directory have (K,A)=(15601,24727), gcd(K,A)=1,
and gcd(D,C_0)=1. Thus each is primitive, positive at native forcing
D and has no equal half. The floor-qualified pair, unit-trinomial and
small-weight words have normalized minima above 330750; the latter
two minimum floors are 488367 and 346801. The literal word, not a
cached result, is the input of each replay.

## Complete phase-pair reduction

For binary words, [[theory/g0_cycles/L11680_binary_phase_difference_valuations/_index|the common-context formulas]] give, for distinct phases,

    v2(C_i-C_j)=R_f+1, v3(C_i-C_j)=p,

where R_f is the exponent sum of the matching future and p is the
length of the matching past. These are also the native valuations,
since g is prime to six. Put M=2^(R_f+1)*3^p and choose lam=22.
A qualifying pair has |C_i-C_j|<MD.

If M<2^lam, the pair lies in the exact sorted-value window of width
2^lam D. If M>=2^lam, it lies in a common-context group. Enumerate
p=0 through P. Here p_0 is the least integer with 3^p_0>=2^lam,
and P=p_0+1. For each p let rho be the least nonnegative integer with
2^rho*3^p>=2^(lam-1). Group by the preceding p letters and the
shortest future prefix whose exponent sum reaches rho. If the true
past length is at most P, use that length; otherwise use P and the
empty future. In either case a pair with M>=2^lam occurs in a group.
Thus the union of the context and distance candidates contains every
qualifying pair. All thresholds are integer comparisons.

The candidates are evaluated with full integers and their exact
context valuations checked. The four scans have no success. The
floor-qualified pair word visits 152354 candidates, 140210 from
contexts. The small-weight word visits 151840, 140248 from contexts.
This proves the refutation of L11681. It is not exhaustive enumeration
of all 3x+1 ordinary source words.

## Complete odd-trinomial reduction

For magnitudes a,b,c in {1,2} with odd total, set

    N=a C_i+b C_j+epsilon*c C_k, epsilon in {-1,1}.

N is odd and nonzero by L11683. If p=v3(N), a strict certificate
requires |N|<3^p D. Writing C_t/D=F_t+theta_t with integer F_t and
0<=theta_t<1 shows the necessary floor condition

    |aF_i+bF_j+epsilon*cF_k| < 3^p+a+b+c.

Build a trie of C_k modulo 3^39, with floor values sorted inside
its nodes. Since c is a unit modulo three, each (i,j,epsilon) determines
the desired residue of C_k. At the first differing ternary digit p,
the valuation is exactly p. Query the entire allowed floor interval in
each such branch. If the residues agree modulo 3^39, emit every phase
in that branch without any floor filter. This covers all valuations
at or above 39. Python integers compute every emitted N and its full
valuation, and test the strict inequality. An interrupted or capped
scan is a failed verification, never a certificate of absence.

All odd-sum sign choices reduce, up to a global sign and permutation,
to magnitude classes (1,1,1), (1,2,2), (2,2,1), each with both signs
for the last term. Equal first weights use i<=j; unequal first weights
use all ordered pairs. Repeated phases are included. The complete
unit-trinomial word scan yields three candidates and zero successes.
For the small-weight word the three classes yield 1,6481,0 candidates,
zero successes, and respectively 0,6475,0 values of core exactly D.

The compiled implementation uses unsigned 64-bit residues and signed
128-bit floors. The driver checks max F_t<2^100 and restricts the
weights to one or two, so every weighted floor sum is below 2^103
in magnitude. The modulus 3^39 is below 2^62; residue products use
128-bit intermediates. The complete pair-index counts are verified.
Comparison with brute force on 60 small words for each class checks
178320,336018,178320 signed combinations, respectively.

The result excludes only the stated coefficient classes. The
successful larger-support and coefficient-four repairs are checked
separately; no absence conclusion about them is inferred from these scans.
