---
name: theory/g1_tower/L3902_original_source_head_cells/_proof
desc: The exact inverse update, full source price and affine reparametrization prove the source-cell transport.
tags: []
sources: []
created: 2026-10-27T17:20:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3902_original_source_head_cells/_proof

***

For a chronological word w, write

```text
A_w(Y)=(3^s Y+C_w)/2^t.
```

The inverse letters are B_0(y)=2y-1 and B_1(y)=2y/3. A word has
one ordinary parity class modulo 2^t: in the unshifted affine numerator
the coefficient of the source is the odd number 3^s, so its required
divisibility by 2^t determines that class. This condition supplies every
prescribed parity, since a first incorrect forward letter creates a
binary denominator which subsequent letters cannot remove. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Its positive
members are precisely n0+2^t R with R>=0.

Put y0=A_w(n0+1), an integer at least two. Before any inverse letter,
the endpoint is 3^s R+y0. The initial state is therefore
(a,b,r,k,p,e)=(3^s,y0,0,0,0,0). Interpret a later state as

```text
R=r+3^k q,    current shifted value=a*q+b,    q>=0.
```

## Exact updates

An inverse even letter always gives

```text
(a,b,r,k,p,e) -> (2a,2b-1,r,k,p,e+1).
```

For an inverse odd letter with p<s, the coefficient a is divisible by
three. The guard is empty unless 3 divides b. If it does, the update is

```text
(a,b,r,0,p,e) -> (2a/3,2b/3,r,0,p+1,e).
```

For p>=s, a is a ternary unit. There is exactly one h in {0,1,2}
with a*h+b=0 modulo three. Substitute q=h+3q' to obtain

```text
a'=2a,             b'=2(a*h+b)/3,
r'=r+3^k*h,        k'=k+1,       p'=p+1,       e'=e.
```

Induction proves k=max(p-s,0), the stated value of a and the exact
guard, including all earlier inverse divisions. No ternary digit is
chosen independently of the source: h restricts its parameter R.
At q=0 the current value is b. Legal inverse steps from an ordinary
shifted endpoint at least two stay at least two, so b>=2 and all q>=0
give positive ordinary sources. These statements concern the whole word,
not merely its terminal rational value.

## Original payment

On a guard cell let B=n0+1+2^t*r and M=2^t*3^k. The original and
donor are Y=B+M*q and Y'=b+a*q. Hence

```text
lambda=a/M=2^(p+e-t)*3^(s-p),
Y'-Y=b-B+(a-M)*q.
```

This gives both the coefficient and the surviving affine offset.
If a<M, numerical descent holds exactly for integers

```text
q>=max(0, floor((b-B)/(M-a))+1).
```

If a=M it holds precisely when b<B. If a>M it holds on the possibly
empty finite range 0<=q<=(B-b-1)//(a-M). Thus a cell with a strict
clock gain need not descend its smallest positive realizer.

## Transport to a later endpoint

Let w'=wz with length(z)=ell. The least positive realizer of w' lies
in that of w, so n0'=n0+2^t*j for one 0<=j<2^ell. The two source
parameters satisfy

```text
R=j+2^ell R'.
```

Consequently the old guard is exactly
R'=2^(-ell)(r-j) modulo 3^k. The inverse exists because two is a
ternary unit. If v was an incoming head into the old endpoint, vz
reaches the new endpoint from the same donor. Its length and odd count
increase by the same amounts as those of the original, so p-s and
lambda are unchanged. Conversely, an integral inverse of vz first
undoes z to the old ordinary endpoint and then satisfies the full old
guard for v. Thus this is equality of guards, not only an inclusion.

For a fixed positive n with 2^t>n, its binary cylinder has least
positive realizer n itself. All further actual prefixes have that same
least realizer; hence j=0 and R=R'=0. Multiplication of a residue by
2^(-ell) cannot change whether it is zero modulo 3^k. The donor has
also remained unchanged. Repeatedly appending a common suffix therefore
supplies neither a new occupied guard nor an improvement in price.
Changing the head remains permitted.

## Complete finite clock-gain search

Fix K>=0 and cap the competing odd count at P=s+K. A strict clock
gain using p<=P odd and e even inverse letters obeys

```text
2^(p+e-t)*3^(s-p)<1.
```

For a fixed e this price decreases as p increases. A necessary condition
is therefore 2^(P+e)<2^t*3^K. It bounds e and hence every possible
length. Enumerating the exact states above within this bound is complete;
there is no separate intermediate-height or inverse-excursion cutoff.
One may stop a path at its first strict gain and take the union of its
source cells. Every longer gaining head has such a prefix, and its guard
is contained in that prefix's guard. The resulting finite union is
exactly the strict-gain set at the specified odd-count cap.

This search does not cover arbitrarily many excess odd steps in one
finite run. It also does not count numerical descents whose clock slope
is at least one. The separate affine inequality above retains those
possibilities. Neither this enumeration nor its common-suffix transport
is an occurrence theorem for a fixed H1 integer.
