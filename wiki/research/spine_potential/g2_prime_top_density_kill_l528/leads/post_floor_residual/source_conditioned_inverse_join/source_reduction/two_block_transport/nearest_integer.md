---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/nearest_integer
desc: "The positive two-block escape problem is exactly a nearest-integer 9/8 window problem; CRT uniqueness and real-window pruning do not settle it."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/nearest_integer

***

Let Y be the positive integers whose entire shortcut 3x+1 itinerary is a
concatenation of 110 and 101. Its emptiness remains open here. The exact
coordinate is z=(y+5)/2, with

```text
8z_(n+1)=9z_n+epsilon_n, epsilon_n in {0,1}.
```

The integer branches are respectively z=0 and 7 modulo 8. Their complete
guards force the original parity blocks. This is the 9/8 row of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/ceiling_escape|integer ceiling equivalences]].

## Equivalent nearest-integer and alternating-series forms

Set u_n=(z_n+epsilon_n)/8 and d_n=epsilon_(n+1)-epsilon_n. These are
integers and satisfy 8u_(n+1)=9u_n+d_n. The nonzero d_n alternate in
sign. For theta=9/8 define

```text
E_n=(1/9)*sum_(i>=0) d_(n+i)*(8/9)^i.
```

Alternation implies abs(E_n)<=1/9. The recurrence gives
u_n=xi*theta^n-E_n, with xi>0. Conversely suppose xi>0 and every
nearest-integer distance ||xi*theta^n||<=1/9. Let u_n be the nearest
integer and E_n=xi*theta^n-u_n. Then

d_n=9E_n-8E_(n+1)=8u_(n+1)-9u_n is an integer of absolute value
at most 17/9, so d_n is -1,0 or 1. If d_n=1 then E_(n+1)<=0;
zero digits preserve that sign. Another +1 before a -1 would give error
at most -1/8, outside the interval. The negative case is symmetric.
Thus the nonzero digits alternate. They cannot be eventually zero: the
resulting u sequence would force an integer divisible by every power of
eight, and then xi=0. Choose binary epsilon_n with these successive
differences and put z_n=8u_n-epsilon_n. This recovers the integer ceiling
recurrence and its literal residues.

A positive xi cannot remain in the window at zero: multiplying a value
in (0,1/9] repeatedly by 9/8 eventually enters the gap (1/9,8/9).
Thus u_0>=1, z_0>=7 and y_0=2z_0-5>0. We have proved

```text
Y is nonempty
iff some xi>0 has ||xi*(9/8)^n||<=1/9 for every n>=0.
```

The corresponding 2-adic equation has a minus sign:

```text
sum_(i>=0) d_i*8^i/9^(i+1)=-u_0 in Q_2.
```

It follows by dividing the recurrence by 9^(n+1) and telescoping;
8^n*u_n/9^n tends to zero 2-adically because u_n is an integer.
Conversely an alternating series equal to -u_0 for u_0>0 forces each
finite divisibility relation, the integer recurrence and the real window.
Eventually periodic d give rational real and 2-adic sums with the same
value. Its real absolute value is at most 1/9, so it cannot be the required
nonzero integer. This excludes periodic symbolic candidates only.

The change y_minus=y_plus+12 intertwines the two three-step maps with
their block letters swapped: the minus carries are -5 and -7. Thus Y
is empty exactly when 5 and 7 are the only positive minus sources with this
entire two-block code. The low positive candidates 1,3,9,11 fail the code
by direct replay; even sources fail its first bit. The cycle sources 5 and
7 correspond to the zero nearest-integer solution and are retained.

## Why two congruences and a unique window do not suffice

Every finite epsilon word of length N has the source residue

```text
z0=-sum_(i=0)^(N-1) epsilon_i*8^i*9^(-i-1) modulo 8^N.
```

At an intermediate time n with K=N-n remaining digits, the whole past
fixes z_n modulo 9^n and the future fixes z_n modulo 8^K. For every
nonzero word its least positive source satisfies both full congruences and
0<z_n<9^n*8^K. Indeed z0<=8^N-1 and the past carry is at most
9^n-8^n. The all-zero word has its least positive source at the boundary.
The evidence exhausts all words through N=8 and every nontrivial split.
A unique CRT representative is therefore not necessarily absent.

This does not settle a fixed-source-height problem: the positive realizer
can change with N. A bound excluding the least positive representative for
one fixed source at some depth remains unknown.

## The real window has no missing symbolic digits

For epsilon_0=0 the exact real error is

```text
E_0=(1/81)*sum_(j>=0) epsilon_(j+1)*(8/9)^j.
```

The binary series fills [0,9], because the two IFS images [0,8] and
[1,9] overlap and cover it. For epsilon_0=1 the error range is shifted
by -1/9. Hence the real alternating-tail set is the full interval
[-1/9,1/9], not a Cantor set. Every binary epsilon sequence is allowed
on this real side; the same integer across all depths is an additional
arithmetic condition.

For general p/q, the assertion that q<=3 imposes no residue restriction
is false: at 4/3, u_0=1 forces d_0=d_1=-1, violating alternation.
The q=2 comparison remains valid since +1 and -1 coincide modulo two.

Dubickas, *Powers of a rational number modulo 1 cannot lie in a small
interval*, Acta Arith. 137 (2009), Theorem 1, has an excluded torus-arc
length 1/p when 1<q<p<q^2. The exact theorem statement was read in
extracted text from the [publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/82938);
no page-image proof audit or imported proof is claimed. The window here has
total length 2/9, whereas that theorem's length is 1/9 at this base.
This is a scope comparison, not an exclusion of the present window.

## A valid complexity consumer without its supplier

If an actual positive ceiling sequence has P(m) distinct length-m factors,
two among its first P(m)+1 factors coincide, at i<j<=P(m). Subtracting
the two length-m recurrences gives

```text
8^m*(z_(j+m)-z_(i+m))=9^m*(z_j-z_i).
```

The positive orbit strictly increases. Hence z_j-z_i is a nonzero multiple
of 8^m. Since z_j<(z0+1)*(9/8)^j, it follows that

```text
P(m) >= [m*log(8)-log(z0+1)]/log(9/8),
liminf P(m)/m >= log(8)/log(9/8).
```

A strictly smaller linear upper bound on the complexity of an actual
uncovered integer word would exclude it. No such upper bound is supplied.
The high-complexity trigger-avoiding word on [the symbolic page](symbolic_limits.md)
shows why one forbidden finite trigger alone is insufficient.

## Directed problem inventory and standing

Collatz implies no divergent orbit, which implies Y empty, which is equivalent
to the stated nearest-integer window exclusion. No converse implication to
no-divergence or Collatz is proved here. No strict-weakness or K designation
is warranted by these directions alone.

The base-9/8 normality or equidistribution conjecture in Andrieu--Eliahou--
Vivion, arXiv:2510.11723v2, Conjectures 1.2/1.6, would imply this escape,
as re-derived on the linked ceiling page. The other two base instances
similarly price the GE and eleven-step targets. These are conditional
implications, not preprint theorems adopted as premises. No implication with
Mahler's original 3/2 half-window problem is established in either direction.
The term Z-number does not supply one.

All equivalences and elementary bounds on this page are author-recorded.
The fixed-integer incidence of the alternating 2-adic series, or a stronger
arithmetic complexity/coverage theorem, remains the open input.
