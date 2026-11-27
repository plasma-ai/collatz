---
name: theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_proof
title: "Proof of the shadow-return counterexample"
desc: "Exact quotient division produces deep compatible apices, and a drift supermartingale gives a positive local probability."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# Proof of the shadow-return counterexample

***

## Reciprocity controls the bottom, not the depth

For odd ordinary u, q=3^K and e>=1, choose m in the congruence class
u q^(-1) modulo 2^e minimizing |u/q-m| in the ordinary real sense.
Then

    centered(u 2^(-e) mod q)/q = (u/q-m)/2^e.

If q>=2|u|, m is odd and nonzero, so the absolute value is strictly greater
than 2^(-e-1). The strictness follows because an odd q cannot equal 2|u|.
If a new apex lies e height units above an old top, its raw depth d is
therefore less than e+1. Its bottom lies above height 6 relative to the old
top. This allows d=e+O(1); it gives no sublinear depth bound.

## An explicit maximal return

Fix an even n>=64, E=7, ell=n/2-3, k=n-4 and q=3^k. Set Q=floor(q/2^ell).
Choose the least 1<=m<=4 such that v=Q-m is odd and prime to three, and put
u=q-2^ell v. The gaps between units modulo six are at most four, so this
choice exists. Division with remainder gives

    q=u+2^ell v,
    2^ell<=u<5*2^ell<2^(n/2),
    u,v positive odd units modulo three, and q>2u.              (1)

The last inequality follows from 3^(n-4)>10*2^(n/2-3).
At the old top use conductor n and phase u/3^n. It is black, and its
vertical successor is white because u is odd. Two paired columns later,
at conductor k and relative height ell, (1) gives centered residue -v.
Its raw depth is

    d=log_2(q/v)=ell-log_2(1-u/q),       ell<d<ell+1.             (2)

This is a vertical top since v is odd. One paired column to its left,
the residue w modulo 9q has the form a q-v, where a=2^(-ell) mod 9 is a
unit: multiplying by 2^ell gives 2^ell(w+v)=q modulo 9q, hence
w+v=q 2^(-ell) modulo 9q.
Its distance to an integer is at least (q-v)/(9q)>1/18>2^(-7).
Thus it is also left maximal, hence a maximal apex of its black triangle.
Its vertical triangle depth is d-7, and its bottom has relative height
7+log_2(1-u/q), between 6 and 7. It remains inside the old shadow q>2u.

Take the actual frequency xi=4u mod 3^n and first pair sum three.
The first marked point is the old top at height three. The new apex is at
paired column three and height 3+ell. Both belong to one frequency field.

## A feasible central word

After the first pair, choose pair sums 3,5,3,5,... . At the pth subsequent
pair the relative height is e_p=4p-1 for odd p and e_p=4p for even p.
For p>=2 and e_p<=ell the centered phase is exactly

    -(1-u/q) 9^(p-2) 2^(-e_p).                                (3)

Its magnitude is below 2^(-7) at p=2 and p=3; advancing two columns
multiplies it by 81/256<1. Every such point is black. The p=1 point is
white by reciprocity, since e_1=3 and its conductor remains in the shadow.
Only odd p are marked. There is exactly one subsequent white mark and
ell/8+O(1) subsequent marked points before the top.

Every block of at least two subsequent pairs has mean height per letter
at least 7/4>log_2(3). The height discrepancy from four per pair is bounded.
The initial segment completes to a positive n-composition of 2n: after
the last p with e_p<=ell the unused height 2n-3-e_p is at least the number
n-2(1+p) of unused letters.

Writing sigma=log_2(3), 2p<=(ell+1)/2 gives

    log_2(3^(n-2p)/(2u))
      > sigma(n-ell/2-1/2)-n/2-1 > 0.

The entire displayed segment lies in the old shadow, not only its apex.

## A constant-probability local event

After the old top, force the next two pair sums to be three and five,
with probability 1/32. Subsequent pairs have law P(b=a)=(a-1)2^(-a).
Writing B_p for relative height after p such pairs, set

    Z_p=B_p-2 sigma(p-2)-7,       Z_2=1.

For lambda=log(4/3), the pair generating function gives

    E exp(-lambda(b-2 sigma))=(4/3)^(2 sigma)(3/5)^2<1.

Here sigma<8/5 follows from 3^5<2^8, and the fifth power of the resulting
upper bound is 2^32/(3^6 5^10)<1. Thus exp(-lambda Z_p) is a nonnegative
supermartingale. Its probability of ever exceeding one is at most 3/4,
so Z_p stays nonnegative with probability at least 1/4.

On that event every point from p=2 until the first crossing of ell is
black by (3), with B_p in place of e_p. If B_p<=ell, then
2p<=ell/sigma+4, so

    log_2(3^(n-2p)/(2u))>(sigma-1)n+2-4sigma>0.

This entire local segment also stays in the shadow. The initial marked
pair reaches the old top with probability 1/4. Consequently its probability
is at least 1/512, less an exponentially small exception for exhausting the
available word before crossing ell. The exception is exponentially small
by Chernoff: the remaining pairs have mean four and exponential moments,
whereas ell=n/2-3. The crossing takes at least c n pairs, for some c>0,
outside another exponential exception. A binomial Chernoff bound for the
marks among those first c n pairs also ensures linearly many marked pairs.
There is still only one white mark below the top; the crossing adds at
most one. Intersecting with |A_n-2n|<=delta n for any fixed delta>0 loses
only exponential probability. Some height fiber in that window therefore
has positive conditional probability. This is not a probability lower
bound specifically on A_n=2n; the deterministic word already lies there.

## Embedding after a long spent triangle

For even n>=128 use global conductor N=2n, top T=2n+3 and
xi=2^(T-1)u mod 3^N. Take an n-letter prefix of height 2n whose first
pair sums to three, then another pair of sum three. At paired column
j0=n/2+1 and height T the conductor is n and the phase is u/3^n.

Every point in the n-letter prefix is black: its height B_j satisfies
2j<=B_j<T, and its unwrapped phase is at most
u 2^(n+3)/3^(n+2)<=2^(-7). The latter follows from u<2^(n/2), the
integer base case 2^202<3^130, and the ratio 9/8 upon increasing n by two.
The first marked entry at height three therefore has top T, spending 2n
height units before the restart. The prefix has exact iid probability

    2 binom(2n-4,n-3) 2^(-2n)=Theta(n^(-1/2)).                 (4)

The following marked pair and the local event cost constants. A central
full-word completion exists. The two spent depths total about (5/2)n,
below sigma N=2 sigma n. No global budget is violated.

## Scope and checks

The construction refutes a uniform positive white fraction for each
top-to-top excursion and a restriction of all dangerous returns to beyond
the shadow. It is not the quotient-core family of L1179 and refutes none
of that family's possible exponential coefficient bounds. The new core v
in (1) must be retained in any cumulative argument.

The evidence checks every even n from 64 through 512 and n=800,1600,4000
by modular inverses, including both maximal-top directions and completion
feasibility. At n=200,400,800,1600,4000 the marked counts are respectively
12,25,50,100,250, always with one white. The infinite proof uses no finite
table as a premise. Negation conjugates phases. The positive-drift estimate
uses log_2(3)<2 and is not valid for base five at the original letter law.
