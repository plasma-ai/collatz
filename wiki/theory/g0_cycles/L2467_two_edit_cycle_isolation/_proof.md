---
name: theory/g0_cycles/L2467_two_edit_cycle_isolation/_proof
desc: "Integer common-window spacing, an all-phase ceiling, and exact finite and infinite two-edit comparisons."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2467_two_edit_cycle_isolation/_proof

***

For accelerated odd rows qx+b=2^e x_next, with q,b odd and q>0, two odd integer
paths sharing L consecutive exponents and D divisions satisfy

    y'-y = 2^(D+1) Q,   z'-z = 2 q^L Q,   Q an integer.       (1)

Indeed subtraction gives 2^D(z'-z)=q^L(y'-y), and both terminal values are
odd. This proves the two assertions with the same Q. On distinct periodic
orbits Q cannot vanish. For equal-length exponent presentations that differ
somewhere, it also cannot vanish in any aligned shared window, even if the
two presentations would describe different phases of the same cycle: equality
of one aligned vertex forces equality of all subsequent exponents, hence the
entire two periodic strings. This is the extra observation needed for a
single-transfer target.

For positive endpoints and Q nonzero, (1) forces

    max(y,y') >= 2^(D+1)+1,   max(z,z') >= 2 q^L+1.          (2)

For a positive 3x+1 cycle with K odd rows, A divisions and Delta=2^A-3^K,
every phase has x=N/Delta, with

    N = sum_(j=0)^(K-1) 3^(K-1-j) 2^a_j,
    a_j=sum_(i<j)e_i <= A-K+j.

Thus

    x <= M(K,A) = 2^(A-K)(3^K-2^K)/(2^A-3^K).              (3)

For fixed K this decreases strictly with A. It is enough to use
A_*(K)=floor(K log_2 3)+1. Let Lambda_*=A_* ln2-K ln3, in (0,ln2).
Since 1-exp(-Lambda_*)>Lambda_*/2,

    M(K,A_*) < 2 (3/2)^K / Lambda_*.                       (4)

All these statements are proved, not extrapolations from the finite search.
Integrality enters exactly at Q in (1). A rational source supplies Q in its
denominator lattice instead. Positivity and closedness enter (3).

## Exact finite and infinite comparisons

**Claim.** Two positive integer 3x+1 periodic orbits with different point sets
cannot have traversals whose cyclic exponent words are related by at most two
site edits, where a site edit is a substitution, insertion, or deletion of one
odd row. In addition, two different equal-length exponent strings differing
in at most two substitutions cannot both represent positive integer cycles,
even when their point sets are the same.

Choose the cyclic alignment supplied by the edits and put n=min(K,K'). Then
abs(K-K')<=2. The matching rows form at most two windows, and their total is
at least n-2. One window has

    L >= ceil((n-2)/2) = floor((n-1)/2).

By (2), one orbit has a vertex at least 2*3^L+1. By (3), both maxima are below
the larger of M(n,A_*(n)) and M(n+j,A_*(n+j)), j in {0,1,2}.

The exact infinite and finite comparisons are as follows.

1. **n<128.** Direct integer/Fraction comparison checks all three j values.
   Failures have n<=29 and n+j<=31. The checker retains every failed pair.
   For every K<=40, the exact inequality

       (3*387+1)^K 3^K < 2^A_*(K) (3*387)^K

   and the cycle product show that its minimum is below 387. Every positive
   integer below 387 reaches 1, checked by exact iteration. Both cycles in
   the exceptional pairs therefore have the trivial point set.

2. **128<=n<90000.** Rational logarithm series certify the continued fraction
   of alpha=log_2 3 through denominator 111202, and one successor digit:

       1,1,1,2,2,3,1,5,2,23,2,2,1; successor 1.

   This covers every reduced denominator <=100002; every needed successor
   digit is at most 23. For any reduced p/q above alpha in that range,
   Legendre's criterion or the convergent error formula gives
   p/q-alpha>1/(25q^2), using the weaker bound in the nonconvergent case.
   For A_*(k)/k=g p/(g q), it follows that

       Lambda_* > g^2 ln2/(25k) > 1/(64k).

   Hence M(k,A_*)<128k(3/2)^k. The exact power inequality
   3^500<2^793 gives (2/sqrt3)^n>2^(207n/1000). Since
   128*(27/8)<2^9, it suffices that

       (207/1000)n > 9+log_2(n+2).

   At n=128 its left side exceeds 26 and the right side is below 17.
   Its difference increases thereafter, using ln2>1/2. This proves the
   needed strict comparison throughout the stated middle range.

3. **n>=90000.** For k=n,n+1,n+2, the pair A_*(k),k lies in the L2921 sector:
   alpha<793/500 implies A_*<8k/5 here, while A_*>alpha k>3k/2.
   Substituting u=2k-A_*, c=2A_*-3k in L2921 gives, since 0<u<k,

       Lambda_* > 2^(-18433) k^(-14/3).

   Therefore M(k,A_*)<2^18434 k^5(3/2)^k. It suffices that

       (207/1000)n > 18436+5 log_2(n+2).

   At n=90000, the left side is 18630 and the right side is below 18521,
   since 90002<2^17. The difference is strictly increasing, again using
   ln2>1/2. This completes the infinite range with an explicit overlap.

The factor 27/8 in the two comparisons comes from comparing
2*3^((n-2)/2) to (3/2)^(n+2); it is not an unspecified O(1).
The [evidence](evidence/_index.md) regenerates the entire finite certificate,
including 17,590 phasewise height-transfer tests and the native controls.
No cached finite-search output is a premise.

### Consequences and scope repairs

* A nonzero L2465 single transfer changes two exponents at equal K,A. If its
  full-Delta guard held, it would give a different same-length literal word.
  Even a cyclic-rotation target has nonzero Q in every aligned common window.
  Thus the ordinary full-Delta guard cannot hold for a single transfer.
* A one-exponent change, or one row insertion/deletion, cannot produce an
  ordinary target from a nontrivial ordinary source. For an insertion or
  deletion with the same point set, both lengths would be multiples of the
  same primitive odd period p and differ by one, forcing p=1. The small
  cycle check already excludes nontrivial p<=40.
* More generally, if the presented lengths are unequal, **any two site edits**
  from a nontrivial ordinary source cannot produce an ordinary target. A
  same-point-set exception would require its primitive period p to divide
  K-K', whose absolute value is one or two. That is excluded by the same
  small-cycle check. This conclusion includes insertions and deletions, not only substitutions.
* The analogous statement for **all** two-edit targets is false without the
  distinct-point-set qualification. Deleting the first exponent and inserting
  it at the end rotates any word. It preserves the cycle and its rank.
  Also (2) -> (2,2) is a one-insertion trivial-cycle presentation.
* The result does not rule out operations with more edited rows. No
  probability model for the conductor guard is assumed.

The multiplier-five control has the ordinary cycles
(17,43,27), word (1,3,3), and (13,33,83), word (1,1,5).
Their shared first row has Q=1, with differences 4 and 10. The large-range
comparison relies on sqrt3>3/2, which reverses at multiplier five.
The 3x-1 cycles through 1,5,17 keep their exact shared-window identities.
The positive-numerator ceiling and L2921's positive logarithm sector are the
sign-specific exclusion inputs. No conclusion about open continuations,
the H19 nesting, or the normalized alias is made.
