---
name: theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof
desc: |
  Proof of L40 (root-uniform predecessor pressure): inverse-step
  algebra, ray/branch-node structure, odd-parent uniqueness, the
  mod-9 fertility window, and an embedded binary subtree with
  fixed-depth injectivity; the theorem follows in three steps from
  the two integer certificates 2^14 <= 3^9 and 22^9 <= 2^80.
tags: []
sources: []
created: 2026-07-23T20:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof

[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|..]]

***

Work with the charter map C on Z+: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+,

    Pred(m) = { n in Z+ : C^k(n) = m for some k >= 0 },
    P_m(x)  = #( Pred(m) cap [1, x] ).

A *branch node* is an integer z == 4 (mod 6). An odd integer w is
*fertile* if 3 does not divide w, *sterile* if 3 | w. Every congruence
below is a one-line check; the only load-bearing numerical
inequalities in the entire argument are

    2^14 = 16384 <= 19683 = 3^9,                       (Cert-1)
    22^9 = 1207269217792 <= 2^80.                      (Cert-2)

## Lemma A (inverse step)

*For z in Z+, the set of C-preimages of z in Z+ is {2z} if
z != 4 (mod 6), and {2z, (z-1)/3} if z == 4 (mod 6); in the latter
case (z-1)/3 is odd.*

Proof. An even preimage n satisfies n/2 = z, so n = 2z; and 2z is
always a preimage. An odd preimage n satisfies 3n + 1 = z, so
n = (z - 1)/3, which must be a positive integer AND odd. n odd makes
3n odd, so z = 3n + 1 is even; integrality needs z == 1 (mod 3); and
oddness of (z - 1)/3 means z - 1 == 3 (mod 6). Together these say
exactly z == 4 (mod 6), which also forces z >= 4 so n >= 1.
Conversely, if z !== 4 (mod 6) there is no odd preimage: for
z !== 1 (mod 3) the candidate (z - 1)/3 is not an integer, and for
z == 1 (mod 6) it is a nonnegative EVEN integer (zero exactly at
z = 1), hence not an odd preimage. QED

## Lemma B (rays and their branch nodes)

*For q in Z+ define the ray R(q) = {2^k q : k >= 0} subset Pred(q).*

*(i) If 3 does not divide q, the exponents k with
2^k q == 4 (mod 6) form the arithmetic progression
{k0, k0 + 2, k0 + 4, ...} with k0 = 0 if q == 4 (mod 6), k0 = 1 if
q == 2 (mod 6), k0 = 2 if q == 1 (mod 6), k0 = 1 if q == 5 (mod 6).
In particular k0 <= 2 always.*

*(ii) If 3 | q, no element of R(q) is a branch node, Pred(q) = R(q),
and for x >= q, P_q(x) = floor(log2(x/q)) + 1.*

Proof. (i) 2^k q == 4 (mod 6) iff 2^k q is even and == 1 (mod 3).
Since 2 == -1 (mod 3), 2^k q == (-1)^k q (mod 3): for q == 1 (mod 3)
the second condition holds iff k is even, for q == 2 (mod 3) iff k is
odd. Evenness of 2^k q requires k >= 1 unless q is even. Reading the
four classes of q mod 6 off these two conditions gives the table, and
once one exponent qualifies, exactly every second one does.

(ii) If 3 | q then 3 | 2^k q, so 2^k q == 0 !== 1 (mod 3): no branch
nodes on the ray. R(q) subset Pred(q) always. Conversely, by Lemma A
the preimages of any 2^k q are 2^{k+1} q (in R(q)) plus an odd
preimage only at branch nodes, of which there are none; so R(q) is
closed under taking preimages, and Pred(q) -- the union of iterated
preimages of q -- equals R(q). The count of {k : 2^k q <= x} is
floor(log2(x/q)) + 1. QED

## Lemma C (odd-parent uniqueness)

*Every odd u in Z+ satisfies 3u + 1 == 4 (mod 6). Writing
3u + 1 = 2^{e(u)} w(u) with w(u) odd, e(u) = v_2(3u + 1) >= 1, the
pair (w(u), e(u)) is the UNIQUE pair (w, e) with w odd and
u = (2^e w - 1)/3. We call w(u) the odd parent of u and e(u) its
exponent.*

Proof. u odd gives 3u == 3 (mod 6), so 3u + 1 == 4 (mod 6) -- in
particular even, so e(u) >= 1. If u = (2^e w - 1)/3 with w odd, then
2^e w = 3u + 1, and oddness of w forces e = v_2(3u + 1) and
w = (3u + 1)/2^e. QED

## Lemma D (the mod-9 window)

*Let z == 4 (mod 6). Then 4z == 4 (mod 6), and the three odd numbers
(z - 1)/3, (4z - 1)/3, (16z - 1)/3 realize the three residue classes
mod 3 exactly once each. In particular exactly two of them are
fertile, and among those two, one is == 1 and one is == 2 (mod 3).*

Proof. z = 6t + 4 gives 4z = 24t + 16 == 4 (mod 6), and then also
16z == 4 (mod 6). Since z == 1 (mod 3), z mod 9 lies in {1, 4, 7}.
For any y == 1 (mod 3), write y = 9s + r with r in {1, 4, 7}: then
(y - 1)/3 = 3s + (r - 1)/3, so (y - 1)/3 mod 3 is 0, 1, 2 according
as r = 1, 4, 7. Multiplication by 4 permutes {1, 4, 7} mod 9 in a
3-cycle (4 * 1 = 4, 4 * 4 = 16 == 7, 4 * 7 = 28 == 1 mod 9), so
z, 4z, 16z realize the residues 1, 4, 7 (mod 9) once each, and their
odd children (y - 1)/3 realize 0, 1, 2 (mod 3) once each. Exactly one
child is sterile; the other two are fertile, one in each nonzero
class mod 3. QED

The window is available at every branch node of every backward tree
-- it makes no reference to any root. This self-similarity is what
makes the theorem root-uniform.

## Lemma E (embedded binary subtree)

*Let r be fertile odd. For every integer d >= 0, Pred(r) contains at
least 2^d pairwise distinct integers, each of size <= r (64/3)^d.*

Proof. **Designated children.** Let w be fertile odd. By Lemma B(i)
with q = w odd, k0(w) in {1, 2}, so the three smallest branch nodes
on R(w) are z_i = 2^{k0 + 2i} w for i = 0, 1, 2, with exponents
k0 + 2i <= 6 and z_1 = 4 z_0, z_2 = 4 z_1. By Lemma A each z_i has an
odd preimage u_i = (z_i - 1)/3, and u_0 < u_1 < u_2. By Lemma D
(applied to z = z_0) exactly two of u_0, u_1, u_2 are fertile; call
them d_1(w) < d_2(w), the *designated children* of w. Each designated
child u = d_j(w) satisfies:

- u is fertile odd;
- u in Pred(w): C(u) = 3u + 1 = z_i = 2^{k_i} w with k_i = k0 + 2i,
  and C^{k_i}(z_i) = w by halving, so C^{k_i + 1}(u) = w;
- 3u + 1 = 2^{k_i} w with k_i <= 6, so u < (2^6/3) w = (64/3) w;
- by Lemma C, u determines its odd parent and exponent:
  w(u) = w, e(u) = k_i.

**The tree.** Define a value map V on binary words sigma in {1, 2}^d,
d >= 0: V(empty) = r, and V(sigma j) = d_j(V(sigma)) for j = 1, 2.
Designated children are fertile odd, so V is defined on all of
{1, 2}^d for every d. By induction each V(sigma) lies in Pred(r)
(transitivity: C^a(n) = v and C^b(v) = r give C^{a+b}(n) = r) and
V(sigma) <= r (64/3)^{|sigma|} (each step multiplies the size bound
by 64/3; base V(empty) = r).

**Injectivity at fixed depth.** For each d, V is injective on
{1, 2}^d, by induction on d; d = 0 is trivial. Let sigma j and
sigma' j' be words of length d + 1 with u := V(sigma j) =
V(sigma' j'). By construction u is a designated child of V(sigma), so
3u + 1 = 2^e V(sigma) with e = e(u); likewise
3u + 1 = 2^{e'} V(sigma'). By Lemma C, V(sigma) = w(u) = V(sigma')
and e = e(u) = e'. By the induction hypothesis sigma = sigma'. The
two designated children of w(u) sit at DISTINCT exponents (they are
odd children of distinct branch nodes z_i = 2^{k_i} w(u) with
distinct k_i, and Lemma C attaches a unique exponent to each child),
so e(u) determines j: j = j'. QED

The 2^d words of length d thus carry 2^d distinct values in Pred(r),
each <= r (64/3)^d. Distinctness is claimed at a fixed depth only;
that is all the theorem needs, and it is robust against value
recurrences ACROSS depths (e.g. for r = 1 the designated child of 1
at exponent 2 is 1 itself -- the trivial cycle's self-loop -- so the
value 1 recurs at every depth along the all-1s path; level counts are
unaffected).

## Theorem

*For every m in Z+ with 3 not dividing m and every real x >= m:
P_m(x) >= (1/4)(x/m)^(9/40).*

Proof.

**Step 1: a fertile seed r < 22m.** By Lemma B(i) (3 does not divide
m), the three smallest branch nodes on R(m) are z_i = 2^{k0 + 2i} m,
i = 0, 1, 2, with k0 + 4 <= 6, so z_i <= 64m, and z_1 = 4 z_0,
z_2 = 16 z_0. By Lemma D at least one odd child u_i = (z_i - 1)/3 is
fertile; fix such an r = u_i. Then r is fertile odd, r in Pred(m)
(C^{k_i + 1}(r) = m as in Lemma E), and

    r <= (64m - 1)/3 < (64/3) m < 22m.

**Step 2: the range m <= x <= 22m is trivial.** m in Pred(m) and
m <= x give P_m(x) >= 1. Meanwhile (x/m)^(9/40) <= 22^(9/40) < 4,
where 22^(9/40) < 4 is equivalent (raise to the 40th power, both
sides positive) to 22^9 < 4^40 = 2^80 -- true by (Cert-2). Hence
(1/4)(x/m)^(9/40) < 1 <= P_m(x).

**Step 3: the range x > 22m via the tree.** Then x > 22m > r. Let
d >= 0 be the LARGEST integer with r (64/3)^d <= x (it exists: d = 0
qualifies since r < x, and the powers are unbounded). By maximality,

    x < r (64/3)^{d+1}.                                  (*)

By Lemma E and Pred(r) subset Pred(m) (transitivity again), Pred(m)
contains 2^d distinct integers of size <= r (64/3)^d <= x, so

    P_m(x) >= 2^d.

Raise (*) to the power 9/40:

    (x/r)^(9/40) < ((64/3)^(9/40))^{d+1} <= 2^{d+1},

where the last inequality is (64/3)^(9/40) <= 2, equivalent (40th
power) to (64/3)^9 <= 2^40, i.e. 2^54 <= 3^9 * 2^40, i.e.
2^14 <= 3^9 -- true by (Cert-1). Hence 2^d > (1/2)(x/r)^(9/40).
Finally r < (64/3) m gives x/r > (3/64)(x/m), so

    (x/r)^(9/40) > (3/64)^(9/40) (x/m)^(9/40) >= (1/2)(x/m)^(9/40),

where (3/64)^(9/40) >= 1/2 is again exactly (64/3)^(9/40) <= 2, i.e.
(Cert-1). Chaining:

    P_m(x) >= 2^d > (1/2) * (1/2) * (x/m)^(9/40)
            = (1/4)(x/m)^(9/40).

Steps 2 and 3 cover all x >= m. QED

## Remarks

1. **Map discipline.** Everything above is native to the charter map
   C; no shortcut-map (T) or Syracuse statement is used or implied.
   For the specific root m = 1 the sets {n : C-orbit reaches 1} and
   {n : T-orbit reaches 1} coincide (the T-orbit is the subsequence
   of the C-orbit skipping the values 3u + 1 after odd u; 1 is odd,
   so membership agrees), so literature counts for "reaches 1"
   compare directly. For general m the C-set can be strictly larger
   (example: 1 in Pred_C(4) via C(1) = 4, but the T-orbit of 1 is
   1, 2, 1, ... and never visits 4), which is why this page proves
   the C-statement directly rather than bridging from T.
2. **Sharpness of the split.** The constant 1/4 decomposes as one
   factor 1/2 for the depth truncation (*) and one factor 1/2 for
   the seed dilation r < (64/3) m, both priced by the single
   certificate (Cert-1); Step 2's trivial range is matched to the
   same constant by (Cert-2). The exponent 9/40 is a
   small-denominator rational under the true cap of this window
   accounting, theta < 1/log2(64/3) = 0.22649...; the evidence
   certifies that 29/128 = 0.22656... already fails the tree-rate
   certificate (64/3)^theta <= 2.
3. **Where the slack is.** The window accounting wastes: (a) the
   case analysis on exponents -- the designated pair's exponents
   vary with w mod 9, and this proof charges every pair the worst
   case e <= 6; (b) sterile children's rays and all even nodes are
   never counted; (c) only one level d is counted, not the union
   over levels. Recovering (a) by tracking residue classes
   (states mod 3^k, min-over-lifts, exact-rational Perron
   certificates) is exactly the ladder of L52 / L148 / L149.
