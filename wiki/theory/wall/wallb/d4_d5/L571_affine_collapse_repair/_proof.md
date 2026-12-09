---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof
desc: |
  Proof of L571: the affine collapse identity and label transport by
  induction, the corrected self-contained exclusion sub-ledger
  (scaling lemma, five killer layers, disjointness, deep-tail costs
  inside their scope), AP-tail survival and the natural-density-zero
  corollary, twin transport of every price, and the s4/s4b BAR
  verdict at q = 3 off an upper-natural-density-zero exceptional set,
  citing L167 (author-recorded, tier 0) for the Farkas closure only.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|..]]

***

Throughout, the map convention is the statement's: shortcut
`T_{q,c}(n) = n/2` for `n` even, `(q n + c)/2` for `n` odd, with `q` odd and
`c = +-1`; committed instance `(q, c) = (3, +1)`, twin `(3, -1)`; family axis
`q in {3, 5, 9}`. Syracuse aggregation is
`Syr_{q,c}(n) = (q n + c)/2^a` with `a = v_2(q n + c)`. Along an orbit
`n_0, n_1, ...` of odd terms, `a_i` is the `i`-th valuation and
`A_k = a_0 + ... + a_(k-1)` with `A_0 = 0`. Density unqualified is natural
density. `v_2` is the 2-adic valuation; `inv_M(u)` is the inverse of `u` mod `M`.

## 1. The affine collapse identity and label transport

**Lemma 1 (affine identity).** Fix `q` odd `>= 3` and `c = +-1`. For every odd
`n_0` (either sign) and every `i >= 0`,

    n_i 2^(A_i) = q^i n_0 + C_i,      C_i = c sum_(j<i) q^(i-1-j) 2^(A_j),

an identity between integers.

*Proof.* Induction on `i`. At `i = 0` both sides are `n_0` and `C_0` is the
empty sum. Assume the identity at `i`. The aggregation step is
`n_(i+1) 2^(a_i) = q n_i + c`. Multiply by `2^(A_i)`:

    n_(i+1) 2^(A_(i+1)) = q (n_i 2^(A_i)) + c 2^(A_i)
                        = q (q^i n_0 + C_i) + c 2^(A_i)
                        = q^(i+1) n_0 + (q C_i + c 2^(A_i)),

and `q C_i + c 2^(A_i) = c sum_(j<i) q^(i-j) 2^(A_j) + c 2^(A_i) = C_(i+1)`,
which is the identity at `i + 1`. Every term is an integer at every step. QED

**Lemma 2 (label transport).** Let `M` be odd `>= 3`. Then `2` is a unit mod
`M`, and for every `i`,

    n_i mod M = (q^i (n_0 mod M) + C_i) inv_M(2^(A_i)) mod M.

Hence at every finite depth `k` the joint sequence
`((n_i mod M)_(i<=k), (a_i mod 2)_(i<k))` is a pointwise function of
`(n_0 mod M, exact word, c)`: the residue coordinate is word data plus one
initial label.

*Proof.* `M` odd makes `2` invertible mod `M`; reduce Lemma 1 mod `M` and
multiply by `inv_M(2^(A_i))`. The word `(a_0, ..., a_(k-1))` determines every
`A_j` and hence every `C_i`, so the right-hand side is a function of the initial
label, the word, and `c`. QED

**Corollary 3 (exceptional-set shape).** For every predicate `Phi` on joint
sequences at finite depth `k`,

    E_c(Phi) = {n_0 odd : Phi holds along the orbit of n_0}
             = {n_0 odd : Psi_c(n_0 mod M, exact word)}

for the substituted predicate `Psi_c` — exact set equality, not an
approximation. So any exceptional set built from joint value-residue statistics
is an (initial-label class) x (word data) set.

**Fence.** Every statement above is at finite depth with explicit windows. No
density claim about infinite-horizon statistics is made here: an increasing
union of finite-depth sets does not inherit per-depth density bounds.

## 2. The corrected exclusion sub-ledger, self-contained

Fix a template `(K, m)` with `K` in `{1, ..., 12}` and `m` in `{0, 2, 4}`, and
put `t_min = K + m + 6`. The killer families are L167's. This section proves,
from the definitions alone, exactly the price rows the verdict of Section 4
consumes. Nothing here is imported.

**Lemma 4 (scaling).** Let `S = {y : y == a mod 2^s}` and `k >= 0`. Then

    2^k S = {x : x == 2^k a mod 2^(k+s)},   d(2^k S) = 2^-(k+s).

*Proof.* If `x = 2^k y` with `y == a mod 2^s` then `x == 2^k a mod 2^(k+s)`.
Conversely, if `x == 2^k a mod 2^(k+s)` then `2^k | x` (both `2^k a` and
`2^(k+s)` are divisible by `2^k`), and `y = x/2^k` satisfies `y == a mod 2^s`.
A residue class mod `2^(k+s)` has density `2^-(k+s)`. QED

*This lemma is the whole content of the repair.* Scaling a class by `2^k`
multiplies its modulus by `2^k` and divides its density by `2^k`; a price stated
for the parameter `y` is not a price for the member `x = 2^k y`.

**Lemma 5 (the five layers, their classes, and their prices).**

1. **CLIMB.** `{x : v_2(x + 1) = t} = {x == 2^t - 1 mod 2^(t+1)}`, density
   `2^-(t+1)`. The union over `t >= T` is `{x == -1 mod 2^T}`, density `2^-T`.
2. **DESC.** `{x : v_2(x) = t} = {x == 2^t mod 2^(t+1)}`, density `2^-(t+1)`.
   The union over `t >= T` is `{x == 0 mod 2^T}`, density `2^-T`.
3. **JUMP_X1.** The depth-`t` layer is `2^K {y : v_2(y + 1) = t}`; the union
   over `t >= T` is `{2^K y : y == -1 mod 2^T} = {x == -2^K mod 2^(K+T)}`,
   density `2^-(K+T)`.
4. **JUMP_X.** The depth-`t` layer is `2^(K-1) {z : v_2(3z + 1) = t + 1}
   = {2^(K-1) z : z == z_t mod 2^(t+2)}` with `z_t = (2^(t+1) r_t - 1)/3`,
   `r_t = 1` for `t` odd and `5` for `t` even; density `2^-(K+t+1)`. The union
   over `t >= T` is `{2^(K-1) z : z == -inv(3) mod 2^(T+1)}`, density
   `2^-(K+T)`.
5. **EVEN3X1 (compound, `K = 1`).** The depth-`t` layer is
   `2 {z : v_2(3z + 1) = t + 1}`, which is **one class mod `2^(t+3)`**, of
   density **`2^-(t+3)`**; the union over `t >= T` is
   `{x == -2 inv(3) mod 2^(T+2)}`, of density **`2^-(T+2)`**.

*Proof.* (1) `v_2(x+1) = t` iff `x + 1 == 2^t mod 2^(t+1)` iff
`x == 2^t - 1 mod 2^(t+1)`. For the union, `v_2(x+1) >= T` iff `2^T | x + 1`
iff `x == -1 mod 2^T`, and the layers with `t >= T` partition that class by the
exact value of `v_2(x+1)`. (2) Identical with `x` in place of `x + 1`.

(3) By (1) the parameter set is `{y == -1 mod 2^T}`; apply Lemma 4 with
`k = K`, `a = -1`, `s = T`.

(4) `v_2(3z + 1) = t + 1` iff `3z + 1 == 2^(t+1) mod 2^(t+2)` iff
`z == inv(3)(2^(t+1) - 1) mod 2^(t+2)` — one class, since `3` is a unit mod
every 2-power. The stated representative is that class: `3 z_t + 1 =
2^(t+1) r_t` with `r_t` odd, so `v_2(3 z_t + 1) = t + 1`; integrality of `z_t`
holds because `2^(t+1) == 1 mod 3` for `t` odd (take `r_t = 1`) and
`2^(t+1) == 2 mod 3` for `t` even (take `r_t = 5`, since `2 * 5 == 1 mod 3`).
Apply Lemma 4 with `k = K - 1`, `s = t + 2`: density
`2^-((K-1)+(t+2)) = 2^-(K+t+1)`. For the union, `v_2(3z + 1) >= T + 1` iff
`2^(T+1) | 3z + 1` iff `z == -inv(3) mod 2^(T+1)`; Lemma 4 gives density
`2^-((K-1)+(T+1)) = 2^-(K+T)`.

(5) The parameter set at depth `t` is the same one class mod `2^(t+2)` as in
(4). Apply Lemma 4 with `k = 1`, `s = t + 2`: the **member** set `{2z : ...}` is
one class mod `2^(t+3)` of density `2^-(t+3)`. For the union, the parameter set
is `{z == -inv(3) mod 2^(T+1)}` and Lemma 4 with `k = 1` gives one class mod
`2^(T+2)`, density `2^-(T+2)`; the residue is `-2 inv(3) mod 2^(T+2)`. QED

**Remark (why the row is stated here and not imported).** The corresponding row
of the exclusion ledger L204 (tier 0, refuted as stated) prices this compound
family at "one residue class mod `2^(t+2)` per depth, union density
`2^-(t_min+1)`" — the parameter prices, one factor of two off the member prices
proved above. L204's own JUMP_X1
and JUMP_X rows apply the Lemma 4 factor; its compound row does not. At
`K = 1, m = 0` (so `T = t_min = 7`) the union is `x == 170 mod 512` of density
`1/512`, not `1/256`. The present row is therefore proved here rather than
cited, and this claim declares no dependency on L204.

**Lemma 6 (disjointness and exact totals).** For every template, the four
standard unions at depth `>= T` (`T >= t_min`) are pairwise disjoint, and

    d(CLIMB_(>=T) u DESC_(>=T) u JUMP_X1_(>=T) u JUMP_X_(>=T))
        = 2^(1-T) + 2^(1-(K+T))        for every T >= t_min,

which at `T = t_min` is `d_total(K, m) = 2^-(K+m+6) (2 + 2^(1-K))`. Every such
total is strictly positive for every finite `T`, and tends to `0` as `T` grows.
At `K = 1` the compound family is disjoint from all four, and the five-family
total at depth `>= T` is `3 * 2^-T + 2^-(T+2)`; at `T = 7` it is `13/512`.

*Proof.* Disjointness: `CLIMB_(>=T)` members are `== -1 mod 2^T` hence odd;
`DESC_(>=T)` members are `== 0 mod 2^T` hence even; `JUMP_X1_(>=T)` members are
divisible by exactly `2^K` times an odd-climb parameter, so `v_2` equals `K` on
them, while `DESC_(>=T)` members have `v_2 >= T > K`; `JUMP_X_(>=T)` members
have `v_2` equal to `K - 1`. So the four are separated by `v_2` except for the
pair (CLIMB, JUMP_X) at `K = 1`, where both are odd: there a CLIMB member has
`x == -1 mod 2^T`, whence `3x + 1 == -2 mod 2^T` and `v_2(3x + 1) = 1 < T + 1`
for `T >= 2`, while a JUMP_X member has `v_2(3x + 1) >= T + 1`. Likewise the
`K = 1` compound family consists of members with `v_2 = 1` exactly (`x = 2z`
with `z` odd, since `2 | 3z + 1` forces `z` odd), which separates it from CLIMB
and JUMP_X (`v_2 = 0`) and from DESC (`v_2 >= T > 1`). Against JUMP_X1 at
`K = 1` both member sets have `v_2 = 1`, so compare the parameters `x/2`: a
JUMP_X1 parameter satisfies `y == -1 mod 2^T`, whence `3y + 1 == -2 mod 2^T` and
`v_2(3y + 1) = 1`, while a compound parameter satisfies
`v_2(3z + 1) >= T + 1 >= 3`; the two conditions are incompatible for `T >= 2`,
so no member lies in both. Adding the
densities of Lemma 5: `2^-T + 2^-T + 2^-(K+T) + 2^-(K+T) = 2^(1-T) +
2^(1-(K+T))`; at `T = t_min` factor out `2^-t_min`. Adding the compound density
`2^-(T+2)` at `K = 1` gives `2 * 2^-T + 2 * 2^-(1+T) + 2^-(T+2) = 3 * 2^-T +
2^-(T+2)`. QED

**Scope note.** The deep-tail formula is stated for `T >= t_min` only, matching
the template's own depth floor; nothing above asserts it below `t_min`.

**Lemma 7 (twin transport of every price).** Conjugation `x -> -x` carries the
`v_2(x + 1)`-layers to the `v_2(x - 1)`-layers and the compound family
`{2z : v_2(3z + 1) = t + 1}` to `{2z : v_2(3z - 1) = t + 1}`, in each case
bijectively and with the residues negated and the moduli — hence the densities
and every total in Lemma 6 — unchanged. In particular the corrected compound row
transports verbatim to the twin `(3, -1)`.

*Proof.* `v_2(-x + 1) = v_2(x - 1)` and `v_2(-x) = v_2(x)`, so negation is a
bijection between the CLIMB and the twin-CLIMB layers and preserves DESC. For
the compound family, `z -> -z` gives `3(-z) - 1 = -(3z + 1)`, and `v_2` is
invariant under negation, so `v_2(3(-z) - 1) = v_2(3z + 1)`: negation is a
bijection from `{z : v_2(3z + 1) = t + 1}` onto `{z : v_2(3z - 1) = t + 1}`.
Explicitly the twin parameter class is `z == inv(3)(2^(t+1) + 1) mod 2^(t+2)`,
which equals `-inv(3)(2^(t+1) - 1) mod 2^(t+2)` because
`(2^(t+1) + 1) + (2^(t+1) - 1) = 2^(t+2) == 0`. Negation maps a class mod `2^s`
onto a class mod `2^s`, so all moduli and densities are preserved, and Lemma 4
then preserves the member prices. QED

*This is what "sign content: NONE" means for these budgets: not that the `+1`
is unread, but that the prices are equal after the sign-sensitive relabeling.
The `+1` sign-site is exactly the pair of carry conditions `v_2(x + 1) = t` and
`3z + 1 = 2^(t+1) w`; the twin engages them as `v_2(x - 1)` and `3z - 1`, and
Lemma 7 computes that the ledger is blind to the difference.*

**Lemma 8 (family-uniform anchor price sheet).** For every `q` in `{3, 5, 9}`
and `c = +-1` and every window `s >= 1`, the all-ones parity class mod `2^s` is
the single class `x == -c inv(q - 2) mod 2^s`, and the word-to-class map
`x mod 2^s -> (parity word of length s)` is a bijection onto `{0,1}^s` for
each of the six `(q, c)`. Hence the AP price sheet above is
family-uniform.

*Proof.* Two halves.

**(a) The word of length `s` is a well-defined bijection on `Z/2^s`.** Write
`x' = T_{q,c}(x)`, so `x' = (q x + c)/2` for odd `x` and `x' = x/2` for even `x`.
First, *well-defined*: if `x == y mod 2^s` then `x` and `y` have the same parity,
and in either branch `x' == y' mod 2^(s-1)` (odd branch:
`q x + c - (q y + c) = q(x - y)` is divisible by `2^s`, so the halves agree mod
`2^(s-1)`; even branch likewise). By induction on `s` the length-`s` word
therefore depends only on `x mod 2^s`. Second, *injective*: suppose `x` and `y`
have the same length-`s` word. They share the first parity, and their images
`x', y'` share the length-`(s-1)` word, so `x' == y' mod 2^(s-1)` by induction.
On the odd branch `x = (2 x' - c) inv_(2^s)(q)` — legitimate since `q` is odd —
so `2 x' == 2 y' mod 2^s` gives `x == y mod 2^s`; on the even branch `x = 2 x'`
gives the same. There are `2^s` words and `2^s` classes, so a well-defined
injection is a bijection. The construction used only that `q` is odd and `c` is
an integer, so the argument runs verbatim for each of the six `(q, c)`; the six
bijections are not the same map — their all-ones anchors already differ by (b).
(In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Concretely, anchor equality across instances reduces to `3 == +-1`, `7 == +-1`,
or `7 == +-3 mod 2^s`, all false for `s >= 4`, so the six anchors are pairwise
distinct for every `s >= 4` (at `s = 2, 3` the unit group is too small to hold
six values and some anchors coincide; still, every one of the 15 pairs of maps
differs by depth `s <= 4` — e.g. `word(1)` at `s = 2` is `(1, 0)` under
`(3, +1)` and `(1, 1)` under `(5, +1)`).

**(b) The all-ones class is `x == -c inv(q - 2) mod 2^s`.** Since `q` is odd,
`q - 2` is odd, so `xi = -c inv_(2^s)(q - 2)` exists mod `2^s`, and it is odd
(a unit times `+-1`). It satisfies `(q - 2) xi == -c`, i.e. `q xi + c == 2 xi`
mod `2^s`: `xi` is the fixed point of the odd branch. Fix an integer
representative `xi`, so `q xi + c = 2 xi + 2^s m` for some integer `m`, and take
any `x = xi + 2^s k`. Then
`q x + c = (q xi + c) + q 2^s k = 2 xi + 2^s (m + q k)`, so
`x' = xi + 2^(s-1)(m + q k) == xi mod 2^(s-1)`. Iterating, the `j`-th iterate is
`== xi mod 2^(s-j)`. The length-`s` word reads the parities of the iterates
`j = 0, ..., s - 1`, and `s - j >= 1` for each of those, so each is congruent to
the odd number `xi` modulo at least `2` and hence odd: the word is all ones. By (a)
the all-ones word belongs to exactly one class mod `2^s`, and `xi` lies in it, so
that class is `xi`. QED

Both halves are additionally verified exhaustively through `s = 13` for all six
`(q, c)` in this claim's evidence.

**Caveat kept loud.** Lemma 8 supplies *prices* for all six `(q, c)`; it does
not supply a MARF kill at `q = 5, 9`. The verdict in Section 4 is therefore
stated at the committed `q = 3` and its twin.

## 3. The initial label cannot eat, and the exceptional set survives

**Lemma 9 (CRT non-eating).** Every layer of Lemma 5 is an arithmetic
progression `base + step * w` whose `step` is a power of two. For odd `M`,
`gcd(step, M) = 1`, so over any `M` consecutive values of `w` the members meet
every residue class mod `M` exactly once: every layer meets every initial-label
class in exact `1/M` shares. Cutting by the initial label removes a fixed `1/M`
proportion of every layer at every depth and can never remove a family; all
eating power lies in the word coordinate.

*Proof.* `w -> (base + step * w) mod M` is a bijection on `Z/M` when
`gcd(step, M) = 1`. QED

**Lemma 10 (AP-tail survival).** Let `E` be any set of positive integers
containing no AP-tail `{x : x == a mod M, x >= x*}`. Then for every arithmetic
progression `A` the set `A \ E` is unbounded.

*Proof.* Contrapositive. If `A \ E` were bounded, say `A \ E` is contained in
`[0, x*)`, then every member of `A` at least `x*` lies in `E`, so `E` contains
the AP-tail `A n [x*, oo)` — contradicting the hypothesis. QED

**Lemma 11 (natural density zero implies no AP-tail).** An AP-tail
`{x == a mod M, x >= x*}` has natural density `1/M > 0`. Hence every `E` of
upper natural density `0` contains no AP-tail.

*Proof.* Counting: `|{x <= N : x == a mod M, x >= x*}| = N/M + O(1)`, so the
density is `1/M`. A set of upper natural density `0` cannot contain a set of
positive lower density. QED

**Only natural density is claimed.** The logarithmic and Banach variants of
Lemma 11 are true but are not stated here, because nothing in this claim's
verdict consumes them.

## 4. The verdict: no s4 or s4b statement supports a decrease

**Theorem 12 (BAR-FAIL for s4 and s4b, at `q = 3` and its twin).** Fix the
committed instance `(3, +1)` or its twin `(3, -1)`, a template `(K, m)` with
`K` in `{1, ..., 12}` and `m` in `{0, 2, 4}`, and let `E` be any set of upper
natural density `0`. Then there is no MARF `R` over the template drawn from the
witnessed closure inventory (the four standard unions of Lemma 5 and the `K = 1`
compound fifth family, the classes on which L167's Farkas closure is
instantiated here), no `delta > 0` and no `n_0` with

    R(T^K x) - R(x) <= -delta   for all x >= n_0 with x not in E.

Consequently, within that inventory, no statement of shape s4 (the orbit-value
joint reader) or s4b (its general residue-alphabet extension) supports a
decrease. MARF readers outside the inventory (the window-tuned residue classes
admitted by L167's arbitrary-finite-`U` quantifier) are not excluded here.

*Proof.* Let `Phi` be the joint value-residue predicate the candidate reads, at
finite depth `k` with odd modulus `M`. By Corollary 3 its exceptional set is an
(initial-label class) x (word data) set. By Lemma 9 the initial-label coordinate
removes exactly a `1/M` share of every killer layer at every depth and so cannot
remove a family; all eating power is word-side. Word-side eating is priced by the
sub-ledger of Lemma 5 and Lemma 6, proved here rather than imported, and by
Lemma 7 those prices are identical for `(3, +1)` and `(3, -1)`, so the
candidate's sign content buys nothing.

Now let `E` have upper natural density `0`. By Lemma 11 `E` contains no AP-tail,
so by Lemma 10 every killer layer of Lemma 5 — each an AP — retains realizations
above every threshold, in particular above `n_0`. Every inequality of L167's
system (C1)–(C4) is therefore witnessed off `E` at arbitrarily large arguments,
and L167's Farkas combination — cited at tier 0 (author-recorded), not re-proved
here, including its `K = 1` compound closure through the fifth family — closes
on those witnesses to contradict the assumed decrease. Hence no such
`(R, delta, n_0)` exists. QED

**What is imported and what is proved here.** Imported: L167's certificate
system and Farkas closure (tier 0, author-recorded), including the `K = 1`
compound closure that uses the fifth family — L167 states that family by its
parameter congruence `z == -inv(3) mod 2^(t+1)` and asserts no density for it,
so nothing imported here carries the defective price. Proved here: the affine
identity and transport (Lemmas 1–3), the entire corrected price sheet
(Lemmas 4–8), non-eating and survival (Lemmas 9–11), and the verdict
(Theorem 12).

## 5. Fences

- Finite depth only: every collapse statement has explicit windows; no
  infinite-horizon density claim is inherited from per-depth bounds.
- The deep-tail total is stated for `T >= t_min` only.
- The exceptional-set quantifier is **upper natural density `0`**, stated
  explicitly; "small" is never used as a quantifier.
- The verdict is stated at `q = 3` and its twin. Lemma 8's price sheet is
  family-uniform, but no `q = 5, 9` decrease kill is claimed.
- The verdict is stated on the witnessed closure inventory of Theorem 12 only;
  MARF readers outside it are not excluded.
- No dependency on the exclusion ledger L204 (tier 0, refuted as stated): every
  row this verdict consumes is proved in Section 2, and one of L204's rows (the
  `K = 1` compound price) is false as displayed.
