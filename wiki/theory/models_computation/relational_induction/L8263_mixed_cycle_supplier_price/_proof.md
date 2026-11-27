---
name: theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_proof
desc: "The exact signed carry and its finite ternary reserve determine every inverse cycle supplier."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_proof

***

Use the shortcut 3x+1 map and native E,O words, acting left to right.
The full native cylinder has

    k=(19683Y-54220)/65536=2 modulo 9.

Write k+1=2^s w, s>=2, w odd. Then v3(w)=1. At the complementary
mixed state 4u+1=3^(s-1)w, and therefore

    u+1=3*(3^(s-2)w+1)/4,   v3(u+1)=1.             (1)

The original source n and original head h reach 9u+2 and u, respectively,
with h<n<k. This provenance is supplied by
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]].

## An exact signed carry for a companion odd run

More generally, start at source 3^a u+2 and head u=2^b z-1, z odd.
Put d_0=3^a-2 and follow the ordinary positive 3x-1 shortcut orbit

    d_(i+1)=(3d_i-1)/2 if d_i odd, and d_i/2 if d_i even.

For 0<=i<=b, if k_i counts odd d values before time i, direct induction
gives the actual positive source value

    y_i=3^(a+k_i)*2^(b-i)*z-d_i.                    (2)

For i<b the first term is even, so the source parity equals d_i's
parity. This proves every source guard in (2); no convergence assumption
about the auxiliary 3x-1 orbit is used. The companion follows O^b.

At a=2, d_0=7 and the auxiliary cycle is 7,10,5 with word OEO.
Thus the source follows the length-b prefix of (OEO)^infinity. Write
y_i+c_i=M_i, where c_i cycles through 7,10,5. By (1),

    v3(M_(3q))=3+2q,
    v3(M_(3q+1))=v3(M_(3q+2))=4+2q.               (3)

These formulas include the endpoint i=b. They do not claim that the
cycle word remains native after that endpoint.

## All lengths in the aligned inverse phase

At i=0, y_0=9u+2. The inverse chain aligned with the negative cycle
-7 -> -10 -> -5 -> -7 starts, in reverse order, with O,E,O,O,E.
Its successive positive heads are

    y_0,
    6u+1,
    12u+2,
    8u+1,
    d=(16u+1)/3,
    2d.                                           (4)

The next odd inverse fails. Indeed the three odd inverses have consumed
exactly the valuation 3 of y_0+7 in (3), or equivalently d+5 has
valuation zero. Every value in (4) is a positive integer. The path from
d to y_0 has word OOEO and is native; alternatively native parity follows
directly from each valid integral odd inverse and each even inverse.

At a later endpoint y_i the same inverse chain first retraces the actual
i source steps and then (4). The continuation fails at the same next
odd inverse, by (3). Its minimum is still d: the forward path from d
through y_i is a prefix of (OOE)^infinity; every nonempty prefix of OOE
has multiplier greater than one and positive carry. Thus all these forward
values exceed d, and the extra backward even step gives 2d>d.

## The two other inverse phases add no smaller head

There are precisely three endpoint phases for contiguous cycle words.
For a mismatched phase, (3) and the differences between 5,7,10 give
the following complete restrictions.

* If c_i=7, a chain in the phase with anchor 10 makes one odd inverse
  and then fails its next odd inverse, since v3(y_i+10)=1. The phase
  with anchor 5 makes an even inverse and then fails an odd inverse.
* If c_i=10, the anchor-7 phase makes one odd inverse, possibly followed
  by an even inverse, and then fails: v3(y_i+7)=1. The anchor-5 phase
  makes an even inverse and then fails.
* If c_i=5, both other phases fail their first odd inverse, since
  y_i=1 modulo 3.

Thus a mismatched phase can improve on y_i only by the single odd head
(2y_i-1)/3. For phase 7 its smallest possible value over i is 6u+1;
for phase 10 it is y_0=9u+2. Later values in either phase increase by
one expanding three-letter cycle. Both lower bounds exceed d. Phase 5
adds no improving head. This proves the minimum in the statement over
all three phases and every permitted finite length, including zero.

## The unchanged price

Using 4u+1=3^(s-1)w,

    d=4*3^(s-2)w-1,
    d+1=(3/2)^(s-2)*(k+1).

Therefore d>=k>n, with d=k precisely when s=2. The minimum supplier
can be the unpaid parameter itself, not a new smaller head. The proof
does not reset n at the mixed state or use a projected smaller parameter
as an induction license.

The obstruction is confined to one incoming cycle language and the
displayed odd-run endpoints. Different interleavings, other endpoints,
or a complete source-conditioned relational grammar remain outside it.
The auxiliary use of 3x-1 does not assert its convergence; its disjoint
native cycles are retained. The 3x-1 and 5x+1 m=3 controls remain open.
Verification is author-recorded.
