---
name: theory/models_computation/L15058_periodic_sets_for_three_transpositions/_proof
desc: |
  Pairing consecutive integers gives two affine maps.
  Their two composites force period 29 on labels.
  Fourteen words connect the required labels.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15058_periodic_sets_for_three_transpositions/_proof

***

For [[theory/models_computation/L15058_periodic_sets_for_three_transpositions/_index|L15058]]
## Affine maps

Use label $y=k+1$ on the pair $\{2k,2k+1\}$.
The first swap connects the pair. The other two give
precisely the edges
$$
               y\sim D(y)=2y,\qquad y\sim F(y)=31y-29.
$$
They lift in either direction because the first swap
allows a choice of the required member of each pair.
Both maps are doubling modulo 29, so both preserve
divisibility by 29 in both directions. The corresponding
set contains 56 and misses zero.

## Exhaustion of periodic obstructions

If the invariant set is periodic, its indicator $h$
on labels has a least period $r>0$. If $p=2$ or $31$
divides $r$, the map of slope $p$ takes inputs differing
by $r/p$ to outputs differing by $r$, contradicting
minimality. The two compositions give
$$
            h(62y-58)=h(y)=h(62y-29).
$$
The first argument visits every residue modulo $r$,
so 29 is a period. Since $2^{14}\equiv-1$ and
$2^4\not\equiv1$ modulo 29, the order of two is 28.
Therefore all nonzero residues have the same value.
This gives the two sets in the claim.

## Reaching the initial segment

Here are the words. Apply the letters in order, using
`d` for $y/2$ and `f` for $(y+29)/31$ only when integral.
A following integer is the number of repetitions. Each
row starts from a label already reached from one.
The first takes one to 64 and back down to three.
Direct substitution gives the other endpoints.

~~~text
   1    3 D6f
   1   19 DFD5fD4f
  19   21 D2FD5fD2fDf
   3   23 DFD5fD3fD4FD5fD3f2d3
  19   17 D2FDFD5F2d8Fd8Fd10fdfd
   3   25 D3F2D5fD4fDFD5fD6f2d5Fd5fd
   3   15 D16FD5fD3fD6fD5f2d8f
  15    9 DFD5fD6fDfDf
   1    5 D5F2D5fD14fD2FD5fDfDfD3fD5f2d8Fd5fd
  17    7 FD4FD5fD5F2d6Fd5fD5F2d12FdFd3FdFd5fd2Fd2Fd5fd5Fd4Fd5fd4Fd5f2
   7   11 FD5fD3F2d3FD3F2d9Fd5f2D3F2d3Fd4Fd4Fd5f3dFd5fDFD5fD2f2d2
  11   13 D2F2d2Fd5fD3F2d7FdFd4F2d3FdFdFd5fd8FdFdFd8Fd2Fd14Fd5f2DF2d2Fd4Fd5f2d6
   7 9143 DFD5F2d7F2dFd2Fd4Fd5f2d4Fd5fDFD4F2d4Fd3FdFd5fd7Fd5fD3F2d10f
9143   27 D4F2d4FdFd5fd3Fd4Fd5f2d2FD3F2d3Fd3Fd5F2d9Fd4Fd5f2d5fd2
~~~

This reaches the odd labels through 27. Doubling supplies
the other labels through 28, hence the integers from zero
through 55. The invariant set shows that 56 cannot follow.
