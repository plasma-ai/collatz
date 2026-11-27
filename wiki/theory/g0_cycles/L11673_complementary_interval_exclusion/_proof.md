---
name: theory/g0_cycles/L11673_complementary_interval_exclusion/_proof
desc: "Complementary interval eliminants bound the complete common divisor and conditionally exclude a specified three-block family."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11673_complementary_interval_exclusion/_proof

***

## 3. A compatible three-interval transfer

Let B_0 and B_1 have the same counts (k,a), but possibly different carries
C_0,C_1. Let B_2 have counts (l,b) and carry C_2. Choose coprime s,p>0
and an integer cut 0<c<s. For n=s+p, label a rotation v_j=j*p mod n by

    0 on [0,c), 1 on [c,s), 2 on [s,n).

There are s blocks of counts (k,a), p of counts (l,b), and total counts
K=sk+pl, A=sa+pb. Modulo D=2^A-3^K let

    mu_L=2^a/3^k, mu_H=2^b/3^l,
    Theta=mu_L^x mu_H^(-y), where p*x+s*y=1.

Then Theta^p=mu_L and Theta^(-s)=mu_H. Geometric sums over the three
intervals give

    (Theta-1) C(W) == 3^(K-k) 2^(-b) E(c) (mod D),

    E(c)=Delta_02+(C_0-C_1)(2^b Theta^c-3^l),
    Delta_02=C_2(2^a-3^k)-C_0(2^b-3^l).                   (5)

For example, multiply each interval sum by Theta-1; its contribution
is the endpoint difference Theta^right-Theta^left. Use
Theta^s=3^l/2^b and Theta^n=mu_L/mu_H to simplify the outer endpoints.
This proves (5) without dividing by Theta-1. Therefore the entire
gcd(D,C(W)) divides E(c), including prime powers.

The variable Theta^c is real information, not a fixed block constant.
For B_0=(1,2), B_1=(2,1), B_2=(2,3), s=3,p=7,c=2, the literal word is

    (1,2,2,3,2,3,1,2,2,3,2,3,2,1,2,3,2,3,2,3).

It has D=17588699260015, C=5735576165285, gcd(D,C)=5. Its three pair
deltas are -2,-122,-168. The gcd does not divide even their product.
All native edges close at forcing D/5=3517739852003; the seed is C/5.
This refutes the proposed position-independent pair-delta bound in that
form, not an ordinary-only supplier.

## 4. Repair: complementary eliminants exclude an explicit family

The position term in (5) can be eliminated without discarding it.
For the same fixed blocks (1,2),(2,1),(2,3), their carries are 5,7,7,
and (5) has

    E(c)=-8(13+8 Theta^c),
    Theta^p=8/9, Theta^s=9/32.

Let G=gcd(D,C(W)). Modulo G,

    8 Theta^c=-13,
    52 Theta^(s-c)=-9.

The second equation follows by multiplying the first by Theta^(s-c)
and using Theta^s=9/32; no division by 13 is needed. Raising each
equation to p and clearing the unit 9 yields **both** full divisibilities

    G | R_0 = 9^c (-13)^p - 8^(p+c),
    G | R_1 = 9^(s-c) (-9)^p - 52^p 8^(s-c).              (6)

Neither eliminant vanishes: when p is odd the two terms have opposite
sign, and when p is even their prime supports differ. Also

    |R_0| < 2*9^c*13^p,
    |R_1| < 2*9^(s-c)*52^p,

so

    G <= min(|R_0|,|R_1|) < 2*3^s*26^p.                  (7)

This is uniform in the interval cut c. It repairs the failure of a
single pair-delta constant by using complementary intervals together.

Suppose this word were a nontrivial positive ordinary cycle. All its
odd phases are at least three. Multiplying its literal orbit rows gives

    2^(A/K) <= 10/3 < 2^(7/4).

The latter strict inequality is exact because 10000<81*128. Here
A=3s+5p and K=2(s+p), so 3p<s. Since G=D, the assumed logarithmic
input and exp(Lambda)-1>=Lambda give

    9^(s+p) A^(-13.3) <= D < 2*3^s*26^p,
    3^s (9/26)^p < 2*A^13.3.                             (8)

With p<K/8 and s=K/2-p, the left side exceeds

    (243/26)^(K/8) > 3^(K/4).

Using A<2K and 13.3<14, (8) would force

    3^K < 16*(2K)^56.                                    (9)

The reverse inequality holds exactly at K=1636 and persists: the ratio
3^K/(2K)^56 has successive ratio at least
3*(1-56/(K+1))>1 there and thereafter. Thus this entire compatible
three-interval family cannot be a nontrivial ordinary source under the
stated logarithmic input and retained floor.

Its displayed K is primitive, not merely a presentation length. Exponent
3 appears exactly p times and only at the second position of a two-letter
block. Any period must therefore be even. A repeated two-letter-block
word would have a repeat count dividing both n=s+p and p, contrary to
gcd(s,p)=1. This justifies using the original-period floor in (9).

This is a declared-family exclusion, not a source selector. It does not absorb the incompatible natural antiperiod wrappers
identified in the [[research/g0_cycles/nonaffine_words/rotation_eliminants/transfer_limits|representation limits]]. The calculation
does demonstrate that a position-dependent numerator need not end a route:
two eliminants can together have a usable bound when either alone does not.

## Explicit inputs and verification

Every logarithmic exclusion on this page is conditional on
Lambda=A log 2-K log 3>=A^(-13.3) when Lambda>0, A>=K>=2.
This is the specialization (u_0,u_1,u_2)=(0,A,-K) of
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, display (7) on p. 160]].
Its statement was checked against the print; its proof is not reproduced
or independently verified here. The separate estimate with exponent
7.616 and an unspecified threshold is not used.

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|retained finite source floor]]
supplies minimum at least 330750 and original primitive odd period
K>=1636 for a nontrivial positive ordinary cycle. These are named
inputs, not consequences of a word census.

Ordinary admission uses the whole D|C. Changed forcing d supplies only
D|dC. Positive 3x-1 and negative unit cycles have the opposite conductor
sign; 5x+1 changes the multiplier, carries and logarithmic slope. None
of the exclusions transfers unchanged to those controls. This page
records an author argument, not an independent verification.
