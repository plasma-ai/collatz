---
name: theory/g1_tower/L3900_odd_capped_run_source_minimum/_proof
desc: Bounding each normalized even carry gives the exact minimum and its unique equality case without a length restriction.
tags: []
sources: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T16:10:00Z
---

# theory/g1_tower/L3900_odd_capped_run_source_minimum/_proof

***

In y=x+1 coordinates the two branches are 3y/2 and (y+1)/2.
A chronological word of length p+e has row

```text
A_w(Y)=(3^p Y+C_w)/2^(p+e).
```

Its kth even letter, counting from zero, has k previous even letters
and some a previous odd letters. Its contribution to C_w/3^p is
2^k(2/3)^a, at most 2^k. Hence

```text
0<=C_w/3^p<=sum_(k=0..e-1)2^k=2^e-1.
```

At the specified endpoint the shifted value is 3^d m. Solving for
the shifted source gives

```text
u+1=2^(p+e)3^(d-p)m-C_w/3^p
   >=2^e(2^p 3^(d-p)m-1)+1.
```

Since p<=d, the quantity B=2^p 3^(d-p)m is at least 2^d m>=2.
Therefore 2^e(B-1)+1>=B>=2^d m. If p<d the second inequality is
strict. If e>0 the first inequality is strict because B>=2. Equality
thus requires p=d and e=0, which is exactly the word 1^d. Conversely
that word sends 2^d m-1 to 3^d m-1 and attains equality.

This uses the positive carry and the actual positive source. With the
native signed coordinate y=x-1 the even offset changes sign; with the
native quinary coordinate y=3x+1 the multiplier and source lattice
change. No descent of those maps' cycles follows from the stated ternary
minimum. The conclusion does not restrict words with more than d odd
steps, or replace the whole original prefix by its final run.
