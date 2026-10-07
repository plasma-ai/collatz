---
name: theory/g2_divergence/c1/L36_child_count_identity/_proof
desc: |
  Proof of L36 (child count identity): the floor formula, the
  class-resolved identity with its one-level-up determination and
  non-determination witnesses, full-window equality, the closure
  obstruction by explicit verified witnesses plus the uniform size
  mechanism, and the verbatim sign mirror.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T19:36:44Z
---

# theory/g2_divergence/c1/L36_child_count_identity/_proof

***

**Setup.** C is the charter map on Z_{>=1}. Fix odd u with 3 not dividing
u. By [[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]](1) the odd
children of u are exactly v_t = (2^{eps+2t} u - 1)/3, t = 0, 1, 2, ...,
with eps = eps(u) = 2 if u == 1 (mod 3), 1 if u == 2 (mod 3); by L14(2)
v_{t+1} = sigma(v_t) with sigma(x) = 4x + 1; by L14(3) sigma is a single
3^h-cycle on Z/3^h for every h >= 1. For x in Z_{>=1} define
L = L(u, x) := max{ k >= 0 : 2^k u <= 3x + 1 } (:= -1 if none), and for
h >= 1 write dist_h(c -> a) for the number of sigma-steps from class c to
class a mod 3^h (well defined and < 3^h since sigma is a single cycle).

**(I) T(u, x) := #{ t >= 0 : v_t <= x } = floor((L - eps)/2) + 1 if
L >= eps, else 0.**

*Proof.* v_t <= x iff (2^{eps+2t} u - 1)/3 <= x iff 2^{eps+2t} u <= 3x + 1
(multiply by 3 and add 1; both sides integers, so the equivalence is
exact). The admissible exponents k = eps + 2t are exactly the k >= eps
with k == eps (mod 2), and 2^k u <= 3x + 1 iff k <= L by definition of L.
The count of such k in [eps, L] is floor((L - eps)/2) + 1 when L >= eps,
else 0. QED.

**(II) With q = floor(T/3^h), r = T - q 3^h, c_0 = v_0 mod 3^h: for every
class a mod 3^h, #{ t : v_t <= x, v_t == a (mod 3^h) } = q + B(a), where
B(a) = 1 if dist_h(c_0 -> a) < r, else 0. Moreover c_0 and eps are
determined by u mod 3^{h+1}, and c_0 is not determined by u mod 3^h even
jointly with eps (eps alone is determined by u mod 3).**

*Proof of the identity.* By L14(2), v_t = sigma^t(v_0), and reduction mod
3^h commutes with sigma, so v_t mod 3^h = sigma^t(c_0) in Z/3^h. The index
range [0, T) splits as q blocks of 3^h consecutive indices plus the
remainder [q 3^h, q 3^h + r). Each full block hits every class exactly
once (L14(4)). For the remainder: the order of sigma mod 3^h is exactly
3^h (L14(3)), so sigma^{q 3^h} = id on Z/3^h and the remainder classes are
sigma^{q 3^h + j}(c_0) = sigma^j(c_0) for j = 0, ..., r-1 -- the first r
classes of the cycle out of c_0, independent of q. Class a is among them
iff dist_h(c_0 -> a) < r. Summing: q + B(a).

*Level-up determination.* eps depends only on u mod 3. Suppose
u == u' (mod 3^{h+1}) with common eps. Then y := 2^{eps} u - 1 and
y' := 2^{eps} u' - 1 satisfy y == y' (mod 3^{h+1}), and both are divisible
by 3 (2^{eps} u == 1 (mod 3) by the choice of eps; the valuation may
exceed 1, which does not matter). Writing y = 3 v_0 and y' = 3 v_0', the
congruence 3 v_0 == 3 v_0' (mod 3^{h+1}) divides through to
v_0 == v_0' (mod 3^h). Hence c_0 = v_0 mod 3^h is a function of
u mod 3^{h+1}.

*Non-determination one level down.* That u mod 3^h does NOT suffice holds
for every h >= 1, with a uniform witness: u' = u + 2*3^h has the same
residue mod 3^h and the same eps (h >= 1 keeps u' == u (mod 3), and u'
stays odd), while v_0(u') - v_0(u) = 2^{eps} * 2 * 3^h / 3
= 2^{eps+1} 3^{h-1}, whose 3-adic valuation is exactly h - 1 -- nonzero
mod 3^h, so c_0 changes. Concretely at h = 1: u = 5 and u' = 11 share
eps = 1 and u mod 3, but v_0(5) = 3 == 0 (mod 3) while
v_0(11) = 7 == 1 (mod 3). QED.

**(III) If r = 0, every class mod 3^h receives exactly q = T/3^h
children.**

*Proof.* Immediate from (II): r = 0 makes every B(a) = 0. QED.

**(IV)(a) For every K >= 1 there exist odd u == u' (mod 2*3^K), 3 dividing
neither, and a common cutoff x whose class-count vectors at h = 1 differ:
no function of u mod 2*3^K computes the class-resolved (or total) child
count at a shared cutoff.**

*Proof.* Explicit witnesses (each verified by exact arithmetic in the
evidence; K = 1 spelled out): u = 5, u' = 11, x = 13, so
u == u' (mod 6). Children of 5 that are <= 13: v_0 = 3, v_1 = 13 -- class
vector mod 3 is (1, 1, 0) for classes (0, 1, 2). Children of 11 that are
<= 13: v_0 = 7 only (v_1 = 29 > 13) -- vector (0, 1, 0). The vectors
differ, so no function of u mod 6 gives the count. For K = 2, 3, 4 the
witnesses (u, u', x) = (5, 23, 13), (5, 59, 13), (5, 167, 13) even give
different totals: T = 2 vs T' = 0 (v_0(23) = 15 > 13). The mechanism is
uniform in K: u' = u + 2*3^K M with M large moves v_0(u') past any fixed
cutoff while preserving all residue data mod 2*3^K, so the same
construction refutes every finite modulus. An existential claim with an
explicit verified witness is a complete proof; the K <= 4 witnesses are
machine-verified and the uniform mechanism is the one-line size argument
above. QED.

**(IV)(b) At h = 1 the exact scale datum does not self-propagate: there
exist pairs u == u' (mod 2*3^2) with L(u, x) = L(u', x) but
L(v_0(u), x) != L(v_0(u'), x).**

*Proof.* Explicit witness (first of five in the evidence): u = 101,
u' = 119, x = 805, so u == u' (mod 18), both == 2 (mod 3) (eps = 1), and
v_0(101) = 67, v_0(119) = 79, both == 1 (mod 3): identical residue data
mod 2*3^2. Scales against 3x + 1 = 2416: 2^4 * 101 = 1616 <= 2416 <
3232 = 2^5 * 101, so L(101, 805) = 4; 2^4 * 119 = 1904 <= 2416 <
3808 = 2^5 * 119, so L(119, 805) = 4: the parents' L tie. At the
children: 2^5 * 67 = 2144 <= 2416 < 4288 = 2^6 * 67, so L(67, 805) = 5;
2^4 * 79 = 1264 <= 2416 < 2528 = 2^5 * 79, so L(79, 805) = 4: the
children's L split (5 vs 4). Since (I)-(II) compute counts from
(residues, L), and here all tracked residues and the parent L agree while
the child L differs, no state of the form (residues mod 2*3^{h+1}, own L)
determines the next generation's state. What distinguishes 67 from 79
against the same cutoff is the position of the dyadic boundary inside the
parent window -- the fractional part of log_2((3x+1)/u). QED.

**Remark (drift of the phase; real-log bookkeeping, NOT part of the
integer lemma).** From v_t = (2^{eps+2t} u - 1)/3,

log_2((3x+1)/v_t) = log_2((3x+1)/u) - (eps + 2t) + log_2 3
\- log_2(1 - 2^{-(eps+2t)}/u),

so each odd step shifts the fractional phase by +log_2 3 (mod 1) up to
the explicit perturbation 0 < -log_2(1 - y) <= 2y at
y = 2^{-(eps+2t)}/u <= 1/2. The unperturbed skeleton is the irrational
rotation by log_2 3 mod 1; the perturbation decays geometrically in the
exponent and like 1/u in u. This is why no finite partition of the phase
circle closes the recursion exactly -- and it locates the exact ingredient any
exact cover must consume. Whether every state built from residues plus a
bounded integer summary of this phase fails like (IV)(b)'s tested forms
is an explicit conjecture outside this lemma (see the doors); it is not
claimed here.

**(V) Sign mirror: under Cm(n) = n/2 for even n, 3n-1 for odd n, all of
(I)-(IV) hold verbatim with eps_-(u) = 1 for u == 1 (mod 3), 2 for
u == 2 (mod 3), children w_t = (2^{eps_-+2t} u + 1)/3, rotation
sigma_-(x) = 4x - 1, and L taken against 3x - 1.**

*Proof.* The cousin computation mirrors L14's cousin annotation:
admissible exponents solve 2^k u == -1 (mod 3), giving eps_- as stated;
3 w_{t+1} - 1 = 2^{eps_-+2t+2} u = 4(3 w_t - 1) gives
w_{t+1} = 4 w_t - 1; and 4x - 1 is a single 3^h-cycle mod 3^h (the same
valuation identity with the constant negated, or via the conjugation
sigma_-(-z) == -sigma(z) (mod 3^h), which carries the single cycle
across -- both in L14). All counts then follow by the identical proofs,
with 3x + 1 replaced by 3x - 1 in the definition of L. For the (IV)
conjuncts: (IV)(a)'s size mechanism transfers verbatim (w_0(u') grows
past any fixed cutoff while residue data mod 2*3^K is preserved); for
(IV)(b) the SAME triple (u, u', x) = (101, 119, 805) is a cousin witness:
eps_-(101) = eps_-(119) = 2, w_0(101) = 135 and w_0(119) = 159 agree
mod 3, and against 3x - 1 = 2414: 2^4 * 101 = 1616 <= 2414 < 3232 and
2^4 * 119 = 1904 <= 2414 < 3808, so the parents' cousin scales tie at 4;
at the children 2^4 * 135 = 2160 <= 2414 < 4320 gives 4 while
2^3 * 159 = 1272 <= 2414 < 2544 = 2^4 * 159 gives 3 -- the split. QED.

QED (items (I)-(III) and (V) by full derivation; (IV) existential with
verified witnesses and the uniform size mechanism).
