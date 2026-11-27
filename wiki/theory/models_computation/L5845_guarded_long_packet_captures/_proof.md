---
name: theory/models_computation/L5845_guarded_long_packet_captures/_proof
desc: "Exact arbitrary-run productions, infinite exponent guards and three full-head packet certificates."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5845_guarded_long_packet_captures/_proof

***

Use the literal S letters o(x)=(3x+1)/2 on odd x, u(x)=3x/4 on
x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4. Inverse letters are
P(y)=4y+2, U(y)=4y/3 on 3|y and V(y)=(2y-1)/3 on y=2 mod3.
Words act left to right. The coordinates v=-(x+1) are used only for
the algebraic head calculations. A dyadic head is accepted on an
actual original only after every integer guard has transferred.

At x+3=2w3^K, gcd(w,6)=1, the canonical original is

    n+3=w2^(1+3 floor(K/2))3^(K mod2).

The forward packet (ou)^floor(K/2) sends n to x. Keep n unchanged
through the rest of the certificate. The general compiler and its
guard-transfer proof are
[[theory/models_computation/L5844_long_odd_head_normal_form/_index|L5844's residual production]].
Canonical normalization and comparison use
[[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840's exact packet identity]].

## Two short tails, arbitrary odd-run length

Both g=uoppu and g=poppu send v=0 to -257/512. The head
H0=PVUVVU sends this through

    -129/128, -43/64, -9/16, -3/8, -1/4, 0.

Its counts are (5,9). The following rows retain all literal guards:

| g | Tail-input guard | (a_g,b_g) | e | J | Conditions | Shifted multiplier |
| --- | --- | --- | --- | --- | --- | --- |
| uoppu | 236 mod512 | (3,9) | 2 | PV | t>=2, K>=1 | 2/3 |
| poppu | 198 mod512 | (2,9) | 3 | P | t>=3, K>=0 | 1/2 |

Here the full forward word is f=o^t g and the inverse is
G=H0 V^(t-e) J. All conditions include that f is the actual literal
word from x. Direct composition gives

    Gf(x)+3 = 2(x+3)/3       for uoppu,
    Gf(x)+3 = (x+3)/2        for poppu.

After the remaining UV reserve the canonical shifted ratio is 3/4
for uoppu at even K, 2/3 at odd K, and 1/2 for poppu at either parity.
The weight decreases are -1 and -2. These are real nonnegative
integer owners strictly below n, for every permitted t and K.
The certificate asserts a common future; convergence of its smaller
owner is a separate induction hypothesis.

## Infinite guards on the powers-of-two exponent family

Take K=2^h with h>=1 and w=1. Define

    B_h=(3^(2^h)-1)/2^(h+2),
    B_1=1,  B_(h+1)=B_h(1+2^(h+1)B_h).

The recurrence proves that B_h is odd and that the complete initial
odd run has length t=h+3. Its peak is 3^(h+3)B_h-1. It also proves
stabilization modulo 2^b only for h>=b-1. In particular B_h=61 mod512
for h>=8. Since 3 has order 128 modulo 512, the two tail guards are
exactly h=41 mod128 and h=42 mod128 respectively on this range.
The representatives 41,42 already exceed 8. Thus the original

    n_h=2^(1+3*2^(h-1))-3

has shifted owner ratio 3/4 or 1/2 on those entire progressions.
No large-h integer has been replaced by a 2-adic limit beyond its
proved precision. Algebraically productive length-four tails uppu
and pppu have incompatible literal guards on this family and supply
no such coverage.

## Full heads that retain more than a zero intermediate

The exact word pairs (f,H) are retained as the h=12,35,48 records in
`wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/assets/full_cycle_512_1_128.json`.
Each record gives t, the complete tail g with f=o^t g, H and both
count pairs. No search is needed to recover a claimed word.

| h | t | (a_F,b_F) | (a_H,b_H) | (beta,epsilon) | Even-K canonical shifted ratio |
| --- | --- | --- | --- | --- | --- |
| 12 | 15 | (159,317) | (170,316) | (11,-1) | 3/524288 |
| 35 | 38 | (166,309) | (175,309) | (9,0) | 3/32768 |
| 48 | 51 | (293,542) | (299,542) | (6,0) | 1/512 |

Exact rational composition of every letter gives

    Hf(x)+3=2^epsilon 3^(-beta)(x+3),
    beta=a_H-a_F,  epsilon=b_H-b_F.

For every literal guard with K>=beta the reserve-transfer argument
of L5844 applies to the full head as well: its endpoint fixes the
same center, and its total ternary count is a_F+beta. Remaining UV
pairs give exactly the displayed canonical ratios at even K.

To verify the unbounded exponent guards, compute the forward
cylinder residue r modulo 2^b_F by integer composition. It satisfies
r+3=2 mod4. For w=1 its condition is

    2*3^K-3 = r  (mod 2^b_F).

The order of 3 modulo 2^(b_F-1) is 2^(b_F-3), as follows from
nu_2(3^(2^j)-1)=j+2. Exact modular exponentiation checks the base
K=2^h. Thus the entire three classes are

    K=2^12 mod2^314,   K=2^35 mod2^306,   K=2^48 mod2^539.

Their least nonnegative representatives satisfy the reserve condition.
They contain arbitrarily many initial packets. The enormous h=48
original is certified by this identity and congruence, not by an
unreported literal materialization.

At the precise h=12 and h=48 prefixes, the complete decoder finds no
factorization through a zero head with e>=1 and 0<=s<=t-e. Negative
e exceeds the available non-V budget; e=0 only cancels. These two
full heads therefore use a larger language at those prefixes.
The h=35 head has the residual e=17,s=1 factorization in L5844.
The fixed-tail eventual theorem is consistent with these finite-t
exceptions.

## Evidence and scope

`verify_compiler.py` composes the short tails for all symbolic t and
checks 1250 literal CRT certificates with t through 32 and admissible
K through 20, including both parities. `verify_repairs.py` composes
the three retained full words, tests 63 literal CRT inputs, checks
every forward and inverse guard, checks the unchanged original and
independently replays the common future. It also checks each modular
base and excludes the specified zero factorizations by
[[theory/models_computation/L5843_affine_count_decoder/_index|L5843's exhaustive count query]].

The literal plus-section identity UV(6)=5 identifies physical values
20 and 17. Native completed 3x-1 trajectories instead have cycle
minima 5 and 17, and native completed 5x+1 trajectories have minima
13 and 17. Thus this literal identity does not transfer to the
controls; none is assigned an unknown terminal basin.

These productions do not cover every K or every h. A delayed stem
from a different original must compare the actual endpoint against
that earlier registered original. Replacing it by the canonical n
would silently change the theorem.
