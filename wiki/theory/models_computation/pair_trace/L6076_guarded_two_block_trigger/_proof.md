---
name: theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/_proof
desc: "Proof with full integer guards and the exact scope of the construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/_proof

***

Write a chronological word u of length N, odd count O and carry C_u as

```text
T_u(n)=(3^O*n+C_u)/2^N.
```

The recurrence for the carry is C -> C on an even symbol at index j, and
C -> 3C+2^j on an odd symbol. For an integer endpoint x the full identity
2^N*x-C_u=3^O*n forces every parity of u: reducing modulo two gives the
first parity, and induction strips each branch. If x>0 and n is integral,
then n>0, since nonpositive integers are forward invariant.

## The trigger and its normalization

Use these exact chronological words:

```text
w=110110110110110101101110101110110101101110110101101110110101110101101110
v=1111111111101110010101101101111011110111011010101101010100100101110
```

In block digits 0=110 and 1=101, w is 000001101001100110010110.
The exact carries and counts are

```text
|w|=72, O(w)=48, C_w=420309420915721704443077;
|v|=67, O(v)=45, C_v=3625475379405807296339.
```

The least source of w modulo 2^72 is
2346656054608019259387. The carry identity for v gives
m=(27n+103)/32 for every source n in that entire cylinder. At its least
source m=1979991046075516250111 and the common endpoint is
39637839900799537004254. The full equation is
2^67*x-C_v=3^45*m>0. The resulting gain is 32/27.

Moreover m+1=27(n+5)/32. Three inverse odd steps give b=(n+1)/4,
with complete word 111v, length 70 and odd count 48. Equivalently

```text
C_w-4*C_(111v)=3^48.
```

The original cylinder gives n=3 modulo 4; hence b is integral and positive.
The guard forces all 70 incoming parities. Both m and b are below n on
this positive cylinder, whose least source exceeds 21.

## Every pure-110 prehistory

After k preceding 110 blocks, write x for the trigger entrance. Then
x+5=(9/8)^k(n+5). The raw donor obeys m+1=27(x+5)/32, so prepending
3+2k odd symbols gives

```text
b_k+1=(2/3)^(3+2k)*(m+1)=(n+5)/2^(k+2).
```

The general carry identity, with U=(110)^k w and V=1^(3+2k)v, is

```text
2^(k+2)*C_V-C_U=(2^(k+2)-5)*3^(48+2k).
```

It follows either from the preceding affine calculation or by induction in k.
Reducing 3^O*n+C_U=2^|U|*x modulo 2^(k+2) proves the required
integrality of b_k. The full endpoint guard then proves positivity and every
incoming parity. Its displayed value is strictly below n: for k=0 this uses
n>1; for k>=1 the inequality is immediate for every positive n.
The lengths are 72+3k and 70+2k, giving gain 2^(k+2).

Every trigger prefix has clock at least 9/8. A 110 block has minimum relative
prefix clock 9/8, while a 101 block has minimum 3/4. The initial five 110
blocks of the trigger pay this possible loss; thereafter the block-boundary
clock grows by 9/8. Prepending 110 blocks preserves admissibility. Any further
two-block continuation has geometric clock growth and summable inverse clocks.

## Mixed prefixes and controls

For an arbitrary s-block prefix followed by r copies of 110 and then w,
the same incoming head has exact original gain 4*2^r*(8/9)^s. Its local
improvement pays the original source only when this exceeds one. A general
mixed-prefix supplier is not inferred.

On the native 3x-1 and 5x+1 realizers of w, the source is 1 modulo 4;
(n+1)/4 is not integral, and the raw donor guard also fails. These are actual
control-map cylinders, not substituted plus-map words. The periodic
no-shortening controls remain valid at their narrower scope; w is a mixed
word and supplies a concrete counterexample to a language-wide no-head claim.
