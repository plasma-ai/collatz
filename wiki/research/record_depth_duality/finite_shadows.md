---
name: research/record_depth_duality/finite_shadows
desc: |
  Finite suffix-minimum shadows repair the analytic selection step in
  FAST, while a symbolic record-rate example and the varying terminal
  source leave the arithmetic exclusion open.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# research/record_depth_duality/finite_shadows

***

The [[research/record_depth_duality/fast|coefficient-three FAST gap]]
concerns one positive integer orbit. Global exponential pure growth
does not supply a bounded infinite real shadow, by L7966. A valid
finite replacement is
[[theory/models_computation/L7970_finite_shadow_good_times/_index|L7970]]:
if S_N=log2(P_N)>=rN and 0<u<r<alpha=log2(3)-1, then at
least (r-u)N/(alpha-u) suffix minima j<N have

    P_(j+ell)/P_j>=2^(u ell), 0<=ell<=N-j,
    epsilon_j^(N)<=1/[3(1-2^(-u))],
    x_j+epsilon_j^(N)=theta_N P_j.

Here theta_N=x_0+(1/3)sum_(h<N)b_h/P_h. The cutoff N is
essential. Even good finite times can receive a large extra correction
from the tail after N, and theta_N varies between terminal records.
The argument gives no fixed source parameter to which an infinite
fractional-part exclusion may be applied.

## Record growth cannot silently be replaced by every-time growth

Consider the infinite symbolic parity word

    product_(j>=1) 1^(4^j) 0^floor(alpha 4^j).

At the end of its jth block the pure height S_n is the sum of j
strict fractional parts. Thus 0<S_n<j and n>=4^j, so
liminf S_n/n=0. Nevertheless every strict pure record has height/time
greater than 1/8.

To verify the record assertion, the first block is immediate. In
block j>=2 the previous maximum is at least alpha 4^(j-1).
After the intervening even run, fewer than 4^(j-1) new odd steps
suffice to exceed it. The elapsed time up to the first new record
is less than (1+4 log2(3)/3)4^(j-1), and its height is at least
alpha 4^(j-1). The ratio increases during the remaining odd run:
the preceding trough has a smaller height/time than the odd slope
alpha. Finally

    alpha/(1+4 log2(3)/3)>1/8.

This is a counterexample only to a symbolic implication between pure
record rate and every-time pure rate. Each finite parity prefix is
native for an ordinary positive input, by the standard one-bit
residue lifting induction. That input varies with the length. No
common positive integer realizing the infinite word is asserted.

The [[research/record_depth_duality/evidence/_index|exact finite checks]]
generate five blocks, 2160 bits and 1029 pure records. They test the
record inequality as 3^(8K_n)>=2^(9n). At terminal times 50,1047,1561
with u=1/16 they find respectively 19,510,1024 good nonterminal
times, and check each shadow is below 8 and satisfies its affine
identity. Native positive inputs for the first 60 bits are constructed
separately for 3x+1, 3x-1 and 5x+1. These tests preserve the
distinction between a family of finite words and one integer orbit.

**Post-mortem.** Suffix minima repair the analytic selection step:
record-time growth supplies many bounded finite shadows without an
every-time hypothesis. The missing input is a fixed-original-integer
arithmetic estimate across terminal records. The coefficient-three
distinction remains the odd-density threshold 1/log2(3)>1/2;
for five that inequality reverses. The generic selection lemma and
symbolic counterexample provide no coefficient-three exclusion by
themselves. The separate FAST gap remains open.
