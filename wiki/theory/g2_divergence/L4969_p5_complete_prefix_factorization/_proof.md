---
name: theory/g2_divergence/L4969_p5_complete_prefix_factorization/_proof
title: "Unique inverse ownership and the two-digit past pin"
desc: |
  Ordinary first-crossing pasts have only terminal twins; their exact
  prefix phases factor the selected count without resetting intervals.
tags: []
sources: []
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T19:53:23Z
---

# Unique inverse ownership and the two-digit past pin

***

This proves [[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|the complete-prefix identity]].
All variables below are ordinary integers unless explicitly rational.

## Canonical ownership

If both g_2(z) and g_3(z) are integral, then 27 divides 2z-1 and

```text
g_2(z)=(3/2)g_3(z),           3 divides g_2(z).
```

An integer divisible by three has no further inverse of either allowed
depth, since 2g_2(z)-1 is nonzero modulo three. Hence every nonterminal
choice must take three when it is available. If a terminal two crosses
K_b, replacing it by three still first crosses K_b. Its oldest endpoint
changes from a positive multiple of twelve to a positive multiple of
eight, so the positivity guard survives. Conversely, such a terminal
two is the only possible alternative to the greedy word.

Thus each p has one greedy owner and at most two raw complete words.
Equivalently, in full word generation discard exactly a terminal two
whose actual oldest endpoint is divisible by three. This discards a
duplicate representation, never the integer. A complete future word is
already unique because its next depth is v2 of the current anchor.

## Resolved bands and prefix phases

If ell>=K_b-3, then

```text
16*3^ell >=16*3^(K_b-3) >(32/27)2^b >2^b.
```

Both a and p lie in I_b. A difference divisible by this modulus must
therefore be zero. This proves the resolved-band assertion.

Suppose ell<=K_b-4. Stop a greedy past at its first cost K>=ell.
Then ell<=K<=ell+2 and K_b-K>=2. For its transported endpoint v,

```text
3^K v=2^J p-C,       J=sum_(prefix)(d+1).
```

At least one further inverse block exists, so 9 divides 2v-1 and
v=5 mod9. If K=ell, at least four odd steps remain. A next depth-two
block must then continue. Its endpoint 4(2v-1)/9 is 2 modulo three,
which forces v=23 mod27. A next greedy depth-three block instead
forces v=14 mod27. These are c_2 and c_3.

When K>ell, knowing v=5 mod9 suffices modulo 3^(ell+3), since
ell+3-K<=2. Both c_2 and c_3 are 5 modulo nine. Consequently every
member of the class (pi,r,d) satisfies

```text
p=r mod16,
p=(C+c_d*3^K)*2^(-J) mod3^(ell+3).
```

The difference c_2-c_3 is nine. The two phases agree modulo
3^(ell+2), and also modulo 3^(ell+3) if K>ell. This argument does
not impose the stronger third-digit pin in near-terminal cases where
only two digits are justified.

## Literal factorization

For a fixed p in class (pi,r,d), selection at refinement h is precisely
the conjunction a=r mod16 and a=p mod3^(ell+h). Chinese remaindering
is exact because the moduli are coprime. The number of such a is the
displayed A_b coefficient. It is constant on the class for 0<=h<=3.
Multiplying by the actual number W of past integers and summing all
disjoint classes proves the formula.

For a=16t+4, its initial depth is two and f_2(a)=18t+5 is odd.
It cannot have the required complete future with terminal anchor in D.
Thus A_b(4,u;s)=0. The remaining rows are 8 and 12, each with two
next-depth columns. All current and terminal guards remain inside F_b
and W; no density or free assignment of weights is used.

## Exact transported-tail weights

Fix a prefix (J,K,C) as above. The transformation
p=(3^K v+C)/2^J gives the exact integer interval

```text
L=ceil((2^J*2^b-C)/3^K),
U=ceil((2^J*2^(b+1)-C)/3^K)-1.
```

The original current residue r becomes

```text
v=beta_r mod M,    M=2^(J+4),
beta_r=(2^J r-C)*3^(-K) mod M.
```

Count precisely the v in this interval and residue class whose complete
canonical tail first crosses odd cost K_b-K, starts with d and has
oldest endpoint at least four. This gives W_(pi,r,d), with no interval
reset and no change of current state. The congruence makes the recovered
p integral and congruent to r modulo sixteen.

For a particular tail, write its cylinder as

```text
0<=R<3^k,          3^k H=2^j R-C_tail.
```

Combine v=R mod3^k with v=beta_r mod M. At first crossing,
k>=K_b-K, and its period satisfies

```text
M*3^k /(2^J*2^b/3^K) =16*3^(k+K)/2^b >32.
```

The integer interval has at most one candidate per current row and
tail word. Check the actual endpoint
H+2^j(v-R)/3^k, including the terminal-twin rule there. Applying that
rule to H alone would be wrong. The same literal reconstruction
verifies the prescribed prefix and complete guards. This expression
is an exact counting problem, not a uniform balance theorem for W.

## Controls and scope

For base q and sign s the corresponding maps are

```text
z=(q-2)x+s,
f_d(z)=(q^d z+s2^d)/2^(d+1),
g_d(z)=2^d(2z-s)/q^d.
```

The terminal-twin argument still holds, but the phase and current
supports change. For 3x-1 the two-digit phase is 4 mod9 and the
third-digit phases are 4,13 mod27. Its positive fixed anchor z=4
survives; current residue four must be retained. For 5x+1 the phases
are 13 mod25 and 63,88 mod125, and the ordinary lattice is z=1 mod3.
The quinary examples 28->88 and 280->2188 skip dyadic bands, so the
ternary no-skip occupancy implication is unavailable. This identity
alone excludes neither system and supplies no unrestricted-H2 bridge.
