---
name: theory/g1_tower/L3880_two_run_inverse_minimum/_proof
desc: The source of an initial parity word 1^d0 1^e0 with d>=3 and e>=2 is the least positive source of that endpoint at the same clock.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# theory/g1_tower/L3880_two_run_inverse_minimum/_proof

***

Write n=2^d m-1 with m odd. After the first d odd steps and the
next even step, the original source reaches

```text
a=(3^d m-1)/2=2^e M-1,
M=(3^d m+1)/2^(e+1).
```

Here M is odd and not divisible by three. Its endpoint is
`z=(3^e M-1)/2`, which is one modulo three.

## Three companion sources

At clock d the states and odd counts of the three smaller neighbors are

| Source | State | Odd count | Initial word |
| --- | --- | --- | --- |
| n-1 | 3^(d-1)m-1 | d-1 | 0 1^(d-1) |
| n-2 | 3^(d-2)m-1 | d-2 | 100 1^(d-3) |
| n-3 | 3^(d-2)m-1 | d-2 | 00 1^(d-2) |

These are actual parity words: their intermediate odd runs end at the
displayed even states, since m is odd. The next even step gives
`(a-1)/3` for n-1 and `(a-4)/9` for n-2 and n-3. Because
e>=2, a is three modulo four. The first new state is two modulo four
and its next word is 01; the other is three modulo four and its next
word is 11. Both paths reach `(a+1)/4=2^(e-2)M`. Another e-2
even steps reach M. Thus all three companions have exactly d odd steps
at clock d+1+e, and exactly d+1 odd steps at clock t, since M is odd.

## A bound covering every word

For any length-t word with p odd and k even letters, its affine row in
x-coordinates has the form

```text
2^t z=3^p u+c,       f=c/3^p,       0<=f<2^k.
```

To prove the last inequality, the jth odd letter contributes
`2^E*(2/3)^(j-1)/3` to f, where E is its number of preceding even
letters. Since E<=k, summing gives at most
`2^k*(1-(2/3)^p)<2^k` when p>0. For p=0 the carry is zero.
The original word has s=d+e odds and two evens. Let f_0 be its
normalized carry.

If a competitor has p=s-r<s, where r>=1, it has r+2 evens and

```text
u=3^r(n+f_0)-f > 3^r n-2^(r+2)>n.
```

For the final inequality, n>=7 and
`7*(3^r-1)>4*2^r` for r>=1. The latter holds at r=1 and
persists on increasing r: if its difference is A_r, then
`A_(r+1)=3A_r+14+4*2^r>0`.

If p=s, then u=n+f_0-f. Both carries belong to [0,4), so a smaller
integer u must be one of n-1,n-2,n-3. The companion computation gives
each only d+1<s odds at clock t. None can be a competitor with p=s.

If p>s, the word has at most one even letter. Since z is one modulo
three, its last inverse step cannot be odd: `(2z-1)/3` is not an
integer. The only remaining word is therefore `1^(s+1)0`. After
undoing its final even step, the y=x+1 coordinate is
`2z+1=3^e M`, with ternary valuation exactly e. Undoing s+1 odd
steps would require divisibility by `3^(s+1)`, impossible because
s+1=d+e+1>e. This exhausts every odd count and proves the claim.

All sources in the argument are positive integers. In particular the
last inverse-step test and the integer choices n-j cannot be replaced by
rational or 2-adic sources. The conclusion is restricted to the given
clock and endpoint; it does not obstruct an auxiliary polynomial which
is not itself an actual parity-word substitution.
