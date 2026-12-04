---
name: research/moving_height_block_potential/source_carry_phase/prefix_guards
desc: |
  Persistent primitive resonances, quantitative prefix repair and a native carry-truncation counterexample repaired by an integer interval.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:40:00Z
---

# research/moving_height_block_potential/source_carry_phase/prefix_guards

***

## Characters require the source phase

For uniform forced-odd words of length h with k ones, put P=3^k,
N=binom(h-1,k-1), p=(k-1)/(h-1), and q=C/P. The exact identities are

    mu_hat(2^h)/N=E exp(2*pi*i*q),
    mu_hat(2^(h-1))/N=E exp(pi*i*(q-1)).

[[theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_index|L11480]]
proves their real parts exceed 1/5 and 3/5 whenever p>=19/20,k>=17.
The family h=20j,k=19j+1,j>=4 satisfies the original count-level core
guards. Both characters are primitive modulo P. A bounded bank in the
carry frequency b=a*2^-h mod P misses the second: its centered b has
magnitude (P-1)/2. Deleting only low ternary conductors or only bounded
carry frequencies cannot make the remaining character supremum small.

The fixed-count measure here has not been conditioned on later native
first-tail guards. The result does not refute OH or HIGH. Under 3x-1 it
is reflected, preserving these real parts.

An exact adjacent-pair factorization helps diagnose this obstruction.
Pair proper positions (1,2),(3,4),... and fix each pair's occupancy. If
a pair beginning at p has one one, with j preceding ones, averaging its
two orientations has absolute factor

    abs(cos(pi*[a*2^(p-h) mod 3^(j+1)]/3^(j+1))).

The complete fixed-count character is bounded by summing products of
these factors over the occupancies with their multiplicities. This finite
dynamic program uses no future-bit independence and preserves the large
resonances; it has not supplied the needed signed continuation norm.

## A quantitative repair for phases

The same claim proves a prefix approximation Phi_(h,k,m)(d,l) to
mu_hat(l*2^(h-d))/N, retaining the actual source residue modulo 2^m.
For p>=19/20 its error is at most
(110/21)|l/2^d|(11/15)^(m-1); for p>=3/4 it is less than
88 sqrt(|l/2^d|)(483/500)^(m-1), for nonzero l.
Every fixed density region p>=p0>log_3 2 admits a fractional-moment
version, but the rate is not uniform as p0 approaches log_3 2.

Exact finite tests reconstruct completion multiplicities and rational
carry means for all count classes through height 12. Square-root tails
are bounded by integer radical enclosures. Floating prefix-character
comparisons are diagnostics checked against the proved allowances.
Examples at h=80,100,200,1000 use m=16. No truncated character is
substituted for a native integer endpoint in the proof.

## Exact failure of unscaled carry substitution

For m>=24 set

    h=3m, k=2m, P=9^m,
    x=2^(h+1)-5, s=2^h-5.

These are actual positive originals of height h. Their first h shortcut
bits are (110)^m: the negative cycle -5,-7,-10,-5 specifies the same
residues, while the positive original remains x. Exact affine iteration
gives

    r=T^h(s)=P-5, z=T^h(x)=2P-5,
    q=5[1-(8/9)^m],
    B(x)=(3P-7)/4, t=2m+1, A=3m+3.

For the first tail, 9^m=1 mod 8 gives v2(3z+1)=3. Since 3*9^9>8^10,
the homogeneous first multiplier exceeds one for m>=9. Therefore every
m>=24 source belongs to A_h of L11479: h>=71, 100k<99h, the lower
count guard holds, (1+epsilon)3^t>=2^A, H>=h, and B(x)>=x.

Truncate q before its last six bits, while retaining the original s and
total k. The provisional residue is

    r_tilde=P(s+q_(h-6))/2^h=P-5-85/64.

Although q-q_(h-6) tends to zero exponentially, ceil(r_tilde)=P-6
has the wrong parity. The provisional state 2P-6 has valuation 2 and
odd endpoint (P-3)/2, with t_tilde=2m,A_tilde=h+2. The true first-block
homogeneous weight squared is larger by exactly 3/2:

    [3^t/2^A]/[3^t_tilde/2^A_tilde]=3/2,
    B(x)=(3/2)[(P-3)/2]+1/2.

The provisional path is not another native path of x. It is the invalid
replacement being tested. This proves that unscaled carry convergence,
even with directed rounding, does not force native block-factor error
to tend to zero. It does not refute a potential retaining exact guards.

## A guarded unbounded first-transfer class

Omitting only the last three bits gives r_tilde=P-5-5/8. The exact
prefix state is odd and the three remaining bits contain two ones, so
the only candidate words are 110 and 101. Their contributions to the
final residue are 5/8 and 7/8. Hence

    [r_tilde,r_tilde+7/8]

contains exactly one integer, P-5. This recovers the exact native state
and first tail for every source of this family. The complete first-block
carry is replayed at m=3,9,24,25,50,100,1000 in the evidence.

The general valid rule is to enclose P(s+q)/2^h and select an integer only
when the interval proves uniqueness. Carry uncertainty is multiplied by
P/2^h; a small unscaled norm is not a bound on that endpoint uncertainty.
This repair certifies an unbounded first-transfer class, but provides no
population-wide interval-width bound, no payment for the remaining
sources, and no control of the next fifteen boundaries.

The remaining bridge is to control the matching discontinuous continuation
factor, or to pay rigorously the cells where the endpoint guard is
unresolved. Neither the prefix character theorem nor the tested one-period
guard supplies that global native estimate.
