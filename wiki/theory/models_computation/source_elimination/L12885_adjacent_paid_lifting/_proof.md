---
name: theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/_proof
title: "Adjacent paid lifting and its inherited price: proof"
desc: "An adjacent construction isolates a C-equivalent lifting statement and the exact failure of repricing an expanded source."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Adjacent paid lifting and its inherited price: proof

***

Use native E(x)=x/2 and O(x)=(3x+1)/2. Write n=2^a*w-1,
a=v2(n+1)>=1 and w odd. Repeatedly using O(x)+1=3(x+1)/2 shows

```text
O^a(n)=3^a*w-1,
O^(a-1)(E(n-1))=3^(a-1)*w-1.
```

All the stated O letters are native and both endpoints are even.
Their following E letters give (3b+1,b). The number b is positive:
b=0 would force a=1,w=1,n=1, excluded here. If b is odd, E on
3b+1 and O on b give the same (3b+1)/2. If b is even, O/E
give (9z+2,z), z=b/2>0.

Assume H9 and induct strongly on n. The base n=1 is immediate; an
even n decreases. For an odd n>1, n-1 converges by induction, so every
endpoint on its finite path converges. In the odd-b case the merger
proves Conv(n). In the even-b case Conv(z) and H9 prove Conv(n).
No estimate z<n is used. Conversely C immediately implies H9.
Thus this is an equivalent target form, not a strictly weaker keystone.

For the inherited-price assertion, the even-b entrance satisfies

```text
n=2^a*(4z+1)/3^(a-1)-1,
q=6z+1, O(q)=9z+2.
```

Always q<9z+2. But q<n is equivalent to
6z+2 < (2^a/3^(a-1))*(4z+1). At a=1 the right side is 8z+2,
so the inequality holds. At a>=2 its coefficient is at most 4/3,
and (4/3)*(4z+1)<6z+2 for z>=1, so it fails. In fact q=3b+1
is precisely the preceding source endpoint; reusing it after expansion
does not pay the unchanged original price. When a=1, source OE already
gives (3n+1)/4<n, independently of the head.

**Controls.** H9 itself fails for both control maps, with genuinely
terminating z. For 3x-1, z=2 reaches 1 by E while 20 reaches the
disjoint 5-cycle by EE. For 5x+1, z=30 reaches 1 by EOEOEEEEOEEE,
while 272 reaches the disjoint 17-cycle by EEEE. Its cycle word is
OOEEOEE. Thus native valuation and a terminating paid path alone cannot
supply the missing implication. The identities above use the exact +1
constant and multiplier 3; the open constructor must preserve these
specific arithmetic constraints.

[Valuation and overlap clauses](valuation_overlap.md) give successful
local guards and an all-word lower bound for one uniform merger language.
They do not prove H9 or pay the inherited original after an expansion.
