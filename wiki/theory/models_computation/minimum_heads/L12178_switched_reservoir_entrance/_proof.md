---
name: theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_proof
desc: "Complete switched-reservoir proof with native admission and original prices."
tags: []
sources: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_proof

***

Use T(x)=x/2 on even integers and (3x+1)/2 on odd integers. For a
prescribed bit word V let N(V), O(V), C(V) satisfy

```text
T_V(x)=(3^O(V) x+C(V))/2^N(V).
```

The same formula defines a formal branch composition on rational inputs;
there is no claim that its bits are those inputs' native parities.

## General entrance

Put z=x+5 and lambda=9/8. The A and B maps send z to lambda*z and
lambda*z+1/4 respectively. An actual B source is 1 modulo8, so its
z is6 modulo8. An actual prefix A^M B therefore gives

```text
v2(n+5)=3M+1.
```

Starting formally at -5, the first B follows the correct odd branch to
-7, then the incorrect even branch to -7/2. Every subsequent formal
branch doubles the reduced denominator. Thus T_W(-5) has reduced
denominator 2^(N-1). A word H of length N-1 from -1 to this value
must start0: otherwise its initial native odd step at -1 would leave
too few steps to acquire that denominator.

Take ell=2M+O-j and a=M-O+j+1, under the stated nonnegative and
positive hypotheses. Since a+ell=3M+1, the source congruence makes
b=(n+5)/2^a-1 integral. The coefficient of n in
T_(1^ell H)(b) equals that in T_(A^M W)(n): both have total odd count
2M+O and the head has a fewer steps. The constant terms also agree,
by evaluating at n=-5. At that value b=-1, its initial ell odd
branches fix -1, and the assumed endpoint identity applies. Hence

```text
T_(1^ell H)(b)=T_(A^M W)(n).
```

The head endpoint is an integer. Any incorrect prescribed parity at an
integer creates a dyadic denominator, whose exponent increases at every
remaining branch. Endpoint integrality therefore forces every parity
of the complete head. Also n+5>=2^(3M+1) implies b>=0. If b=0, the
forced native head stays0, contrary to the positive source endpoint.
Thus b>0. Its actual common future transfers divergence. If the source
has finite positive completion, shifting either orbit to that common
endpoint yields

```text
L(b)/L(n)=(3^(2M+O)/2^(3M+N))
          /(3^(2M+O)/2^(ell+N-1))=2^(-a)<1.
```

This price is against the original source. Nothing is assumed about
its future word after the finite prefix.

## Explicit all-depth family

Take the following exact words, also retained as evidence inputs:

```text
W=BAABBBABBAAAABBAABABAABB
H=01111111101110001101111011110111000111110011011100001110001110110101101
```

Their lengths and counts are |W|=24, |H|=71 and O(H)=46. Direct
integer carry arithmetic verifies T_H(-1)=T_W(-5). The general
construction gives ell=2M+2 and a=M-1 for every M>=3. At M=3 the
81-bit, 54-odd source has a 79-bit, 54-odd head from (n+1)/4, at
original price1/4. At larger M the price is2^(1-M). This identity
continues to hold after appending any actual future to both paths.

For an infinite Z9 source, block endpoints increase by a factor greater
than lambda. The bounded block lengths force divergence, and the
normalized additive increments form a geometric series, so completion
is finite and positive. Thus the strict price excludes such a source
from a global minimum. Finite cylinder realizers are used only to check
the stated finite identities, never to assert an infinite realization.

## Native controls

Negation transports the identity to 3x-1, with reference+5, reservoir+1
and donor (n-5)/2^a+1. Its constants and parity conditions must be
transported too. The native cycles1 and5,7,10 lack the switched prefix;
their completions are zero. The retained 17-cycle is also replayed with
its native carry and zero completion.

For 5x+1 the A reference is -7/17 and the odd fixed reservoir is -1/3.
The displayed H fails the corresponding formal endpoint equality.
Its three retained positive control cycles have infinite completion.
Neither control supplies the finite positive completion required by the
strict-price minimum argument.

## Verification record

Author-recorded, with exact carry equality, native controls and complete
positive histories at M=3,4,8,20,32,64,128, four lifts each. These
finite checks supplement the all-M coefficient argument above.
