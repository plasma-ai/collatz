---
name: theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_proof
desc: |
  An integral paired-carry invariant and its application to all native M0/M1 concatenations.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_proof

***

## General guard

Compare any native companion reverse path with the given reference,
up to its length l<=T. At equal depths write m=2^delta n+d. If
the next reference and companion valuations are a and b, the exact
update is

\[
\delta'=\delta+b-a,\qquad
d'=\frac{2^b d+2^{\delta'}-1}{3}.
\]

At depth l let C_l and E_l be the reference and companion forward
suffix carries. Then Q_l=C_l/3^l and

\[
d_l=(2^{\delta_l}C_l-E_l)/3^l<2^{\delta_l}Q_l
\quad(l\ge1),
\]

since E_l>0. If delta>=0, d is integral; if delta>=1, d is odd
because m,n are odd. These are native integer constraints.

The following invariant holds: delta never becomes negative; the
only states at delta=0 are (0,0) and (0,2); all states at delta>=1
have d>0.

1. At (0,0), the paths are at the same integer. Its given a in {1,2}
   is its least positive native inverse valuation. Every other one is
   b=a+2q, q>=1, giving (delta',d')=(2q,(4^q-1)/3).
   Choosing q=0 preserves identity.
2. At delta>=2, a<=2 and b>=1 give delta'>=1; the update keeps d'>0.
3. At delta=1, the only way to reach zero is a=2,b=1. The guard
   gives 0<d<2Q_l<=9. Also d is odd and d'=2d/3 must be integral.
   Therefore d=3, and the new state is (0,2).
4. At (0,2), m=n+2. If a=2 then n=1 modulo 3, so m=0 modulo 3
   and has no native inverse. If a=1 then n=2 modulo 3 and m=1
   modulo 3; b is even and at least 2. Hence delta'>=1 and d'>0.

Every nonidentity state has m_l>n_l. Once paths differ they cannot
return to identity. Thus the reference is the unique same-depth
minimum. Taking the minimum over depths proves the envelope formula.
Raw loops at 1 do not change an at-most-depth minimum: they can be
removed, and 1 is the smallest positive source. The conclusion therefore
also holds for the absorbing convention.

The guard is sufficient. Its failure is not asserted to force a merger.

## The binary expanding language

The forward words M0=(1,2,1,1,2) and M1=(1,1,2,1,2) have carries
287 and 251, length five and total valuation seven. At a reverse
letter boundary the map on Q is

\[
Q\longmapsto (128Q+C_i)/243.
\]

The interval 0<=Q<=K=287/115 is invariant and contains the initial
zero. Before a valuation 2 inside either reversed letter, the upper
bounds obtained by starting at K are

| Reverse word | Bounds before valuation 2 |
| --- | --- |
| (2,1,1,2,1) | 287/115, 251/115 |
| (2,1,2,1,1) | 287/115, 319/115 |

Every bound is below 3, hence below 9/2. This proves the guard for
arbitrarily many letters.

Every nonempty forward prefix of a letter has coefficient at least
9/8, and every complete letter has coefficient 243/128>1. The
positive carry therefore puts every nonempty forward prefix of a
concatenation strictly above its original x. The minimum of the
reference reverse path is consequently x, reached only at depth 5k.
The general lemma gives m_(5k)(y)=x with the stated uniqueness.

If an actual boundary at original depth T_j lies inside a known native
prefix, append its actual remaining tail to any proposed smaller
incoming source of depth at most T_j. It would reach the full prefix's
endpoint within 5k edges, a contradiction. The original prefix itself
attains x in the boundary's inverse tree, proving equality there.

## Counterexample guard and exact scope

The [[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_index|native unguarded counterexample]]
has maximal guarded suffix carry 104605/19683>9/2. Its smaller
18-edge source 8685625343 is found by the independent full numeric
query. Thus it lies outside the present hypothesis; no global greedy
pruning is reinstated.

Positive 3x+1 carry is used in d<2^delta Q. For 3x-1 that inequality
does not have the required sign. For 5x+1 both the inverse congruence
and the transfer change. The theorem supplies no control convergence.

No positive integer realizing sixteen actual boundaries in this language
has been constructed here. A large lift realizing a finite word also
changes its height and block schedule. Infinite positive-integer escape
remains open; the theorem excludes an original-depth merger as a way
to pay a source while it remains in the language, not the language's
eventual escape or any later-boundary consumer.
