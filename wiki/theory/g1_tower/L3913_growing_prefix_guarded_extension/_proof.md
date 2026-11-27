---
name: theory/g1_tower/L3913_growing_prefix_guarded_extension/_proof
desc: A finite-state padding choice transports the bank; compatible exponent congruences give full ordinary extensions.
tags: []
sources: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3913_growing_prefix_guarded_extension/_proof

***

## Transport across the whole prefix

For w=1^E0 1^F0, the head a=100 1^E00 1^(F-1)0 satisfies
F_a(8Y-2)=F_w(Y), by L3910. Starting from (j,b)=(3,-2),
prepend p in reverse order using L3904's identities

```text
PE:    (j,b) -> (j-1,b+2^(j-1));
PO(a): (j,b) -> (j+a,[2^(a+1)*(b-1)+2]/3).
```

The first rule leaves the incoming word unchanged; the second prepends
1 0^a to it. Prepending the last zero of p first gives (2,2).

Before each subsequent odd step, maintain j>=1 and an integer b>=2
with b unequal to 1 modulo 3. Exactly one parity of a makes PO(a)
integral. Let r in {0,1} be the number of original zeros between this
odd and the next odd in the reverse reading. At the leftmost odd put
r=0. Choose a from {0,1,2,3,4,5} so that j+a>=r+1 and,
when another odd remains,

```text
z = b' + 2^(j+a)*(1-2^(-r)) != 1 mod3.
```

Among the three choices of the allowed parity, increasing a by two
sends z to 4z-2; their residues modulo 3 are distinct. At most one
choice violates j+a>=r+1, and at most one gives the forbidden
residue. Hence a choice exists. An integral PO from b>=2 again
has b'>=2. The lower bound on j keeps the following PE integral
and leaves j>=1. This proves the induction through every odd of p.

Each operation is an affine identity. Its word keeps the same odd
count as the enlarged original, and its length difference is the
current j. Thus the final integers j,b and the word a_(E,F) have
the claimed properties. The choices only read p, so j,b do not
depend on E,F. In particular, for p=1^D0, always taking a=1 gives

```text
j=D+2,  b=2,
a_(E,F)=(10)^D 100 1^E00 1^(F-1)0.
```

## The entire ordinary conductor

Put h=|p| and s=s(p), and write

```text
2^h F_p(Y)=3^s Y+C.
```

Fix K with 3^K>2^(j+K), fix F>=3, and set q=13. Seek

```text
Y=n+1=(2^(h+E)*q-C)/3^s,
U=u+1=2^K*(2^j Y+b)/3^K.
```

Both Y integrality and the remaining divisibility by 3^K follow
from the single congruence

```text
2^E*q = (C-3^s*b*2^(-j))*2^(-h) mod3^(s+K).    (1)
```

All negative powers of two denote modular inverses. Indeed multiplying
(1) by 2^(h+j) and rearranging gives divisibility of
2^j(2^(h+E)q-C)+3^s b by 3^(s+K). Reducing first modulo
3^s gives Y integral; division by 3^s then gives
3^K dividing 2^jY+b.

Since p ends in 10, C=2^(h-1) modulo 3. The right side of
(1) is therefore 2 modulo 3. Powers of two generate all units
modulo 3^(s+K), so (1) fixes an odd exponent class E_0 modulo
2*3^(s+K-1). This generation follows inductively from
v3(2^(2*3^r)-1)=r+1.

Independently require

```text
13*3^E+1 = 2^(F+1) mod2^(F+2).                  (2)
```

For E=2r+1, equation (2) asks for a power of 9 in the subgroup
1 modulo 8. Its right side, after division by 39, belongs to that
subgroup. The identity v2(9^(2^r)-1)=r+3 shows that powers of
9 fill it, so (2) fixes an odd class E modulo 2^F. The two
exponent moduli have gcd 2 and the parity requirements agree.
The Chinese remainder theorem gives arbitrarily large E satisfying
both (1) and (2).

## Positivity, literal words and original descent

Choose E in this progression large enough that Y>=2 and Y>2^K b.
Since 3^K-2^(j+K) is a positive integer,

```text
Y-U = [(3^K-2^(j+K))*Y-2^K b]/3^K > 0.
```

The positive integer B=2^jY+b is divisible by 3^K, so
U>=2^K>=2. Thus 0<u<n and the full price is
2^(j+K)/3^K<1; the positive offset has not been omitted.

The original prefix has F_p(Y)=2^E*13. The next E odd steps
end at 3^E*13, and the following even step ends at
(3^E*13+1)/2. Equation (2) makes the latter have exactly depth F.
The final F odds and one even therefore give the required tail.

To justify every earlier parity, an intermediate state computed forward
from an integral source lies in Z[1/2], while the same state computed
backward from the integral endpoint lies in Z[1/3]. Their equality
makes it an integer. The branch F_1 then forces its input even in
shifted coordinates, and F_0 forces its input odd. Starting at a
shifted value at least 2, these literal branches preserve positive
ordinary values. This proves the whole word p, the transported head,
and the prepended pure K-odd stem, not only their final affine equality.
The complete incoming odd denominator is 3^(s+E+F+K).

At the start of the final depth-F run, t=h+E+1 and

```text
n < 2^(h+E)*13/3^s < 2^(h+E+1),
```

because s>=2 and 13<2*3^s. Thus its original source-cell
parameter is already zero there.

Once n and p are fixed, the actual value F_p(n+1)=2^E q fixes
E and q. Substitution reduces (1) to the guard
3^K dividing 2^j(n+1)+b. The exponent choice in this proof changes
n; it cannot be made on a fixed hypothetical H1 source.
