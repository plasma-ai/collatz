---
name: theory/g0_cycles/L722_clipped_terminal_tail_partitions/_proof
desc: |
  Author proof of L722, with explicit definitions and premise scope.
tags: []
sources: []
created: 2026-09-13T08:08:00Z
updated: 2026-10-07T20:17:28Z
---

# theory/g0_cycles/L722_clipped_terminal_tail_partitions/_proof

***

## Fixed finite domain and certificate predicates

Use the odd-to-odd map y -> (3y+1)/2^v_2(3y+1), with positive odd starts.
Depth n counts these blocks. Fix

```text
K = 205632218873398596256,
A = 325919355854421968365,
T' = (3^K-2^K)/(2^A-3^K),
F = floor(T') = 11235001691093021257301,
L = 29011581747131165980072808501269610111161669093394525101938491647637658277256620110758902783844548796872479540790769335314617324410151608212791,
T220 = floor(T' 2^220)
     = 18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185.
```

L is the certified lower numerator at scale 2^400. These numerical facts
and the finite PINCH and word-test soundness consume
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 sections 3--5 and 7, at its author-recorded tier 0]].
Here F is an integer; the rational quantity called F in crossing arguments
is T' here. No Haar law is used.

For h in {50,54,55}, let U_h=F+2^h. For each z>=1 define

```text
theta_z=ceil(L(3^z(2^90+1)+2^z 2^90)/(2^400 3^z(2^90+1))),
X_h={x odd : F<x<=U_h and x>=theta_(v_2(x+1))}.
```

The fixed PINCH part consists of the complementary exact-z classes below
theta_z. A support C(a,m;l,u) contains **all** integers l<x<=u with
x=a mod 2^m, with canonical odd 0<a<2^m, F<=l<u<=U_h and nonzero
occupancy. Orbit supports must be subsets of X_h. Occupancy is exactly
floor((u-a)/2^m)-floor((l-a)/2^m); intersections are checked in the finer
congruence class on the intersected interval.

For a positive valuation word w=(a_1,...,a_n), put c_0=R_0=W_0=0 and

```text
c_j=c_(j-1)+a_j,
R_j=3R_(j-1)+2^c_(j-1),
W_j=3W_(j-1)+2^c_j-2^j,
Q=2^100,
Q_w=Q W_n+(2^(c_n-n)-1)(Q-1)2^(n+1).
```

DIP requires (2^c_n-3^n)x_min>R_n and 1<=n<=3000, n<K.
BUDGET requires Q_w T220>3^(n+1)Q(x_max2^220-T220) and
1<=n<=3000, n<=K-172. These are strict tests at the actual extreme
support members. Their pointwise forms use the same x for both extremes.
An exact word additionally requires m>=c_n+1 and canonical-residue word
agreement. The affine identity proves forcing on the entire support.
Finite containment, occupancy and pairwise disjointness, together with
the sum of occupancies, prove complete coverage. Advertised totals alone
do not prove it. All orbit-object counts below exclude the fixed PINCH part.

## The terminal-tail grammar and soundness

Use the constants, odd map, safe PINCH complement X and legal depth bounds
defined above.
Write `F=floor(T')`, `U=F+2^h`, `Q=2^100`, and
`T220=floor(T' 2^220)`. A nonempty support is the full finite set

    C(a,m;l,u) = {x : l<x<=u, x==a mod 2^m},

with `F<=l<u<=U`, contained in X. A terminal-tail object supplies an
exact word `p=(a_1,...,a_(n-1))` and an integer `e>=1`. It forces p
and `a_n>=e`. If `c=sum p`, the congruence required for this tail is

    3^n a + R_n == 0 mod 2^(c+e),    m>=c+e,

in addition to the exact earlier word. Here the affine recurrence is
`R_j=3R_(j-1)+2^c_(j-1)`. Evaluating the earlier word at the canonical
residue checks its forcing; `m>=c+e>=c+1` suffices for that earlier word.
Unlike an exact last letter, the tail needs no extra bit asserting that
the final quotient is odd.

For the synthetic word `(p,e)` put `c_n=c+e` and
`W_j=3W_(j-1)+2^c_j-2^j`. Use the same two strict inequalities:

    DIP:     (2^(c+e)-3^n) x_min > R_n,
    BUDGET:  Q_(p,e) T220 > 3^(n+1) Q (x_max 2^220-T220),

where direct expansion gives

    Q_(p,e) = 3 Q W_(n-1) + (3Q-2)(2^(c+e)-2^n).

R_n is independent of e, and both left sides increase with e at positive
x. Thus the test at e implies the original DIP or BUDGET test at each
member's actual last letter. The depth guards defined above (1<=n<=3000 with n<K for DIP,
n<=K-172 for BUDGET) still apply. BUDGET is weakest at x_max; a possible DIP inequality
has positive coefficient and is weakest at x_min. This derives a sound
finite certificate without a Haar premise or an assumed later continuation.

## Necessary resolution and a matching lower witness

Let `n_*(x)` be the first legal pointwise firing depth. At that depth,
with the actual earlier word, let `e_*(x)` be the least positive integer
for which one of the two synthetic tests fires at x. Choose DIP if both
fire at that least e. Set

    b_tail(x)=c_(n_*(x)-1)(x)+e_*(x).

The actual last valuation is an admissible e, so e_* exists. A legal tail
containing x cannot stop before n_*: monotonicity in its last valuation
would contradict the definition of first pointwise firing. At n_* its
minimum letter is at least e_*. At a later depth its necessary exponent
is at least `c_(n_*)(x)+1>b_tail(x)`.

For two members of any tail, subtract the congruences
`3^n x+R_n==0 mod 2^(c+e)`. Since 3 is odd, their difference is divisible
by `2^(c+e)`. Hence every object is a clique for the necessary relation

    x == y mod 2^max(b_tail(x),b_tail(y)).

For this relation, the maximum-threshold greedy rule is justified directly: choose a remaining x with maximal b_tail,
remove its closed neighborhood, and repeat. At a maximum threshold m, the closed neighborhood is exactly the remaining
residue class modulo 2^m. Each pair in it agrees modulo the larger of its
two thresholds, so this is a clique. Every later representative lies outside
each earlier removed class. Thus the representatives form an incompatible
set I with one representative per removed clique.
Any complete tail family needs at least `|I|` objects and at least
`sum_(x in I) n_*(x)` stored valuation parameters (exact-prefix letters
plus one threshold per object). It also needs at least
`sum_(x in I) (n_*(x)-1)` exact-prefix letters. Extra objects cannot
lower either sum, since their contributions are nonnegative.

## Why clipping attains these bounds

The following argument applies at h50, h54 and h55 when every candidate has
a legal pointwise certificate. Only the h50 tail witness is retained here.

First consider h<=54. For a nonsingleton tail `m<=h-1<=53`. If its
minimum-letter word passes DIP, then `3^n<2^m<=2^53`, so n<=33.
Positive prefix letters give

    R_n <= 2^(m-n)(3^n-2^n)
         < 2^20 3^33 < F.

The positive integer `2^m-3^n` therefore proves DIP at every x above F
sharing that earlier word, including synthetic terminal words at this
minimum exponent. A prior exact-word DIP has an even smaller cumulative
valuation and satisfies the same bound.

At h55 the cumulative valuation could instead be 54, allowing n=34.
The PINCH restriction supplies the extra information missing from that
coarse estimate. Its cutoffs are nonincreasing with z, and exactly

    theta_31 = 11235040752160831571958
             > U_55 = 11235037719890040221269.

Consequently every candidate in these slices has `z>=32`. Put `t=z-1`:
the first t>=31 letters are ones. A synthetic DIP word cannot end before
the first non-one letter, so `k=n-t` lies in 1..3. If C is its total
valuation, C<=54, splitting the affine sum after those initial ones gives

    R_n <= 3^k(3^t-2^t) + 2^(C-k)(3^k-2^k)
         < 3^34 + 27*2^51
         = 77475776669168265 < F.

Thus DIP is uniform above F in this case too. The same argument applies
to a prior exact-word DIP. This uses the actual finite PINCH geometry,
not an assumption that an arbitrary shallow word begins with many ones.

Take a greedy representative x with `m=b_tail(x)<h`, first depth n,
and least terminal letter e. Every remaining neighbor y has the same
earlier word p and actual last letter at least e. It cannot have first
firing depth later than n: that would give
`b_tail(y)>=c_n(y)+1>=m+1`, contrary to the greedy maximum.

If x's minimum-letter test is DIP, the uniform bound already certifies
its whole in-slice tail class. Otherwise consider any neighbor y. An
earlier first DIP for y would also be an earlier DIP for x, contradicting
n. A first DIP at depth n with y's least terminal letter f also cannot
occur: `b_tail(y)<=m` gives `f<=e`, and uniform DIP would make x fire
at f. This contradicts either the minimality of e or the DIP tie rule.

Thus y first fires BUDGET. If that happens at depth n, its least letter
is at most e, so terminal monotonicity certifies it at e. If it happens
earlier, all of that earlier word is shared with x. The normalized BUDGET bound is nondecreasing under every appended
positive letter. To prove that here, put theta=1-2^-100 and
A_n=W_n+2theta(2^c_n-2^n). For an appended letter a>=1,

```text
A_(n+1)-3A_n
 = ((1+2theta)2^a-6theta)2^c_n-2(1-theta)2^n
 >= 2(1-theta)(2^c_n-2^n) >= 0.
```

The normalized test uses A_n/3^(n+1), so it is nondecreasing. Appending the rest of p and then the synthetic
letter e therefore certifies y too. In particular it certifies the largest
member u of the greedy group.

The first `z-1` letters for `z=v_2(x+1)` are ones and cannot fire either
test. At depth z a synthetic terminal e=1 cannot fire either. Therefore
`m>=z+1`, and the tail fixes z. Start with the support

    C(x mod 2^m,m; max(F,theta_z-1),u),

where theta_z is the exact safe keep cutoff. It is a certified subset of X.
When it overlaps an earlier finer support, raise that older lower clip to
u. All intersecting classes have the same initial PINCH lower endpoint,
so this removes only an initial interval. No old representative is removed:
that would put two incompatible representatives in a valid common tail.
An earlier singleton cannot overlap for the same reason.

For `m>=h`, use the representative's singleton interval `(x-1,x]`.
Each trimming operation preserves the old union together with the new
support, keeps every earlier representative, and introduces no overlap.
Induction therefore gives disjoint complete coverage,
one object per representative, with precisely its first-depth prefix and
one terminal parameter. All three lower bounds are attained.

The h55 soundness link is therefore available, but no h54 or h55 tail
construction is supplied by the h50 executable. Larger finite objects,
their exact lower witnesses and their consumer remain separate work.

## Retained h50 equality

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/_index|retained h50 family and incompatible basis]]
are checked together. Every actual support member is replayed, and every
basis threshold is recomputed. The values 96,4420 and 4516 are respectively
the matching object, exact-prefix-letter and total-parameter minima.
The tail generator and checker share a threshold helper; this is author
evidence, not an independently constructed contract consumer.
