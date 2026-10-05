---
name: theory/wall/foundations/L29_divergence_dichotomy/_proof
desc: |
  Proof of L29 (divergence dichotomy): (i) by integer pigeonhole,
  (ii) by compactness of Z_2 and continuity of C, (iii) by the
  subsequence characterization of omega-limit sets with a
  compactness pull-back for the reverse inclusion, (iv) by the
  most-recent-odd valuation decomposition and the exact congruence
  bridge v_2(3u + 1) >= j iff u == -1/3 (mod 2^j).
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-09-18T04:15:00Z
---

# theory/wall/foundations/L29_divergence_dichotomy/_proof

[[theory/wall/foundations/L29_divergence_dichotomy/_index|..]]

***

Notation as on the claim page: C is the charter map on Z_2, n_0 in Z+
with orbit n_k = C^k(n_0), K the 2-adic orbit closure, Lambda the
omega-limit set.

**(i) Dichotomy.** A bounded orbit takes finitely many values in Z+,
so n_i = n_j for some i < j; since n_{k+1} is a function of n_k alone,
the orbit is eventually periodic with period dividing j - i.
Conversely an eventually periodic orbit takes finitely many values and
is bounded. Now suppose the orbit is unbounded but
liminf n_k =: L < infinity. Then n_k <= L + 1 for infinitely many k;
there are only finitely many positive integers <= L + 1, so some value
recurs, forcing eventual periodicity and boundedness — a
contradiction. Hence an unbounded orbit has liminf n_k = infinity,
i.e. n_k -> infinity. Distinctness is the same pigeonhole: any
repeated value forces eventual periodicity, hence boundedness. QED (i).

**(ii) Working object.** Z_2 is compact, so the closed subset K is
compact. Writing O = {n_k : k >= 0}, we have C(O) subset of O, and C
is continuous, so C(K) = C(cl O) subset of cl(C(O)) subset of
cl O = K. K contains O, which is unbounded in Z+ by (i). QED (ii).

**(iii) Invariant core.** By (i) the n_k are pairwise distinct, so a
point y is an accumulation point of the *set* O iff y = lim_j n_{k_j}
along some index sequence k_j -> infinity — which is exactly
membership in Lambda. (This is where divergence enters: for an
eventually periodic orbit the finite set O has no accumulation points
at all, while Lambda is the cycle.) K = O union Lambda is the standard
decomposition of a closure into the set and its accumulation points.
Lambda is the intersection of a decreasing chain of nonempty compact
sets cl{n_k : k >= m}, hence nonempty and compact.

Forward inclusion C(Lambda) subset of Lambda: if y = lim_j n_{k_j}
with k_j -> infinity, continuity gives C(y) = lim_j n_{k_j + 1}, and
k_j + 1 -> infinity.

Reverse inclusion Lambda subset of C(Lambda): let y = lim_j n_{k_j}
with k_j -> infinity; discard any k_j = 0. The predecessors
n_{k_j - 1} live in the compact metrizable space Z_2, so a subsequence
converges to some z; every tail {n_{k_j - 1} : k_j - 1 >= m} lies in
{n_k : k >= m}, so z belongs to every cl{n_k : k >= m}, i.e.
z in Lambda. Continuity gives C(z) = lim n_{k_j} = y along the
sub-subsequence, and subsequential limits of a convergent sequence
agree, so C(z) = y and y in C(Lambda). QED (iii).

**(iv) Degenerate-point criterion.** Nothing in this clause's
argument uses divergence — it is valid for any positive orbit, with
Lambda as in (iii) (for an eventually periodic orbit that is its
cycle). Membership of 0 first reduces to a valuation statement. If 0 in Lambda
then some subsequence n_{k_j} -> 0 in Z_2, i.e. v_2(n_{k_j}) -> infinity, so
sup_k v_2(n_k) = infinity. Conversely if sup_k v_2(n_k) = infinity,
choose for each j an index k_j with v_2(n_{k_j}) >= j; the escape of
indices is forced — for any finite K_0 the quantity
max_{k <= K_0} v_2(n_k) is finite, so witnesses of valuation >= j
eventually have index > K_0 — hence k_j -> infinity after passing to a
subsequence, and n_{k_j} -> 0 gives 0 in Lambda.

Next the valuation bookkeeping. Any positive orbit has infinitely
many odd terms: were n_k, n_{k+1}, ... all even, then n_{k+i} = n_k / 2^i
in Z+ for every i, forcing 2^i | n_k for every i — impossible for a
positive integer. Every orbit term m with v_2(m) >= 1 is either one of
the finitely many initial halvings of n_0 preceding the first odd
term, or lies in the halving run of its most recent odd predecessor u:
m = (3u + 1)/2^i with 0 <= i < v_2(3u + 1), so that
v_2(m) = v_2(3u + 1) - i <= v_2(3u + 1). Conversely each odd u is
immediately followed by 3u + 1, realizing the value v_2(3u + 1) on the
orbit. The initial run contributes at most the finite v_2(n_0). Hence
sup_k v_2(n_k) = infinity iff v_2(3u + 1) is unbounded over the odd
orbit terms u.

Finally the congruence bridge. 3 is a unit in Z_2, so 3x + 1 = 0 has
the unique solution x = -1/3 in Z_2, and for odd u,
v_2(3u + 1) >= j iff 3u + 1 == 0 (mod 2^j) iff
u == -1/3 (mod 2^j). So v_2(3u + 1) unbounded over odd orbit terms iff
for every j some odd orbit term is congruent to -1/3 mod 2^j, iff the
odd orbit terms accumulate 2-adically at -1/3. When this holds, -1/3
is an accumulation point of the orbit — and a fixed odd term u cannot
be within 2^{-j} of -1/3 for every j (as -1/3 is not a positive
integer), so the approach uses infinitely many distinct odd terms, and
infinitely many distinct values occupy infinitely many distinct
indices, so along a subsequence the index tends to infinity (no appeal
to (i) is needed here; the orbit is then not eventually periodic, hence
divergent by (i)); hence -1/3 in Lambda. Note -1/3 is odd (mod 2:
-1/3 == (-1)(3^{-1}) == 1), so C(-1/3) = 3(-1/3) + 1 = 0, consistent
with C(Lambda) = Lambda. QED (iv).
