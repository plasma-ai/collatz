---
name: theory/wall/value_floors/L317_band_window_floor/_proof
desc: |
  Proof of L317 (band window floor): Lemma W2 from the INTO-1
  margin identity plus the blind bar; the floor by composing W2's
  in-band germ cap d <= B with L316's premium and its monotonicity;
  the twin failure on the diagonal witness; the finite per-width
  population by the band-exit argument at the root loop.
tags: []
sources: []
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:13:38Z
---

# theory/wall/value_floors/L317_band_window_floor/_proof

[[theory/wall/value_floors/L317_band_window_floor/_index|..]]

***

Notation as on the claim page and
[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]]: sign
c, chain quantity rho, letter sums E_j, blind bar
bar_3(k) = 3^k - 2^k, germ d = v_2(v_0 + c). The INTO-1 margin
identity is the any-root identity at v_r = 1:
2^E - 3^r v_0 = c rho.

**(i) Lemma W2.** Let a +1 INTO-1 chain have profile (r, E). The
margin identity reads 3^r v_0 = 2^E - rho, and rho >= bar_3(r) by
the slack decomposition (L316, Lemma S), so
3^r v_0 <= 2^E - bar_3(r) = 2^E - 3^r + 2^r; adding 3^r gives

    3^r (v_0 + 1) <= 2^E + 2^r.

Since 2^d divides v_0 + 1 and v_0 + 1 >= 1, we have
2^d <= v_0 + 1, so the display also caps the germ:
2^d <= (2^E + 2^r)/3^r. Nonemptiness: v_0 >= 1 in the first display
gives 2 * 3^r <= 2^E + 2^r, i.e. 2^E >= 2 * 3^r - 2^r. TWIN
FAILURE: on 3n-1 the pole v_0 = 1 is a fixed point of the chain map
(3 * 1 - 1 = 2^1, full extraction back to 1), so the diagonal chain
with word 1^r exists for every r, with E = r and rho = bar_3(r)
(all-ones word). It violates both displays at every r >= 2:
3^r (1 + 1) = 2 * 3^r > 2^r + 2^r = 2^{r+1} (the cap), and its cell
Cell_-(r, r) is nonempty with 2^r < 2 * 3^r - 2^r (the nonemptiness
bound). The orientation is the entire content: at c = +1 the margin
is +rho > 0, an upper bound on 3^r v_0; at c = -1 it is -rho < 0
and bounds nothing -- and the minus pole carries infinite germ at
zero cost, while on the plus side germ depth >= r costs
v_0 >= 2^r - 1 (v_0 + 1 must be divisible by 2^r), which the cap
forbids in any band of width B <= r - 1. QED (i).

**(ii) The floor.** Let r >= B + 1 >= 2 and let a +1 INTO-1 chain
be in-band: 2^E <= 2^B 3^r. W2 gives
3^r (v_0 + 1) <= 2^B 3^r + 2^r, so
v_0 + 1 <= 2^B + (2/3)^r < 2^B + 1, and in integers
v_0 + 1 <= 2^B. Hence 2^d <= v_0 + 1 <= 2^B, so
d <= B <= r - 1: the chain is in the premium regime of L316(i),
which yields rho >= bar_3(r) + 2^d bar_3(r - d). The premium
2^d bar_3(r - d) is strictly decreasing in d (L316(ii)), so its
minimum over 1 <= d <= B is at d = B:

    rho >= bar_3(r) + 2^B bar_3(r - B),

and 2^B bar_3(r - B) = 2^B 3^{r-B} - 2^r = 3^r (2/3)^B - 2^r. QED
(ii).

**(iii) Sharpness at B = 1.** The +1 root loop 1 -> 1 -> 1 (each
step 3 * 1 + 1 = 2^2) gives at r = 2 the word (2, 2), E = 4,
profile in-band since 2^4 = 16 <= 2 * 3^2 = 18, and
rho = 3 * 1 + 2^2 = 7 = bar_3(2) + 2^1 bar_3(1) = 5 + 2. The floor
at (B, r) = (1, 2) is attained exactly. QED (iii).

**(iv) One-sidedness.** The minus diagonal of (i) has profile
(r, r), which is in-band at every width: 2^r <= 2^B 3^r for every
B >= 0. Its rho is bar_3(r) exactly -- below the (B, r) floor by
the full premium 2^B bar_3(r - B) at every r >= B + 1. So the
floor's statement, quantified verbatim over 3n-1 chains, is false
at every eligible (B, r): the failure is total, not marginal, and
is witnessed by the same chain at every width. QED (iv).

**(v) Finite population.** Fix B. In-band forces v_0 + 1 <= 2^B
(as in (ii)), so only finitely many roots are eligible. Fix such a
v_0 and let r_0 be the first time its +1 chain reaches 1 (every
eligible root in the checked range does; for the population claim
the enumeration verifies arrival chain by chain -- eligibility is
decided by exhaustion, not assumed). For r >= r_0 the chain
extends only through the root loop 1 -> 1, each further step
adding exactly 2 to E while r grows by 1: E(r) = E(r_0) + 2(r -
r_0). The band condition 2^{E(r)} <= 2^B 3^r pits 4^r against
3^r -- explicitly, 2^{E(r_0) - 2 r_0} (4/3)^r <= 2^B in real
terms -- and since 4/3 > 1 it fails for all r past an explicit
crossing; each root therefore contributes finitely many in-band
(B, r) cells, and the per-B population is finite. The complete
counts over r >= B + 1 (the floor's range), certified by
enumeration over all v_0 + 1 <= 2^B with a band-exit certificate
per root: 1, 2, 5, 13, 28 chains for
B = 1, ..., 5, with last populated r = 2, 4, 7, 9, 12. QED (v).

**Why the floor does not collide with bar attainment.** A +1 cell
whose minimum sits AT the bar carries a chain with rho = bar_3(r),
so its E solves 2^E == bar_3(r) == -2^r (mod 3^r), i.e.
2^{E-r} == -1 (mod 3^r); since ord(2 mod 3^r) = 2 * 3^{r-1} and
2^{3^{r-1}} == -1 (the unique square root of 1 besides 1 is -1 and
the half-order power realizes it), the minimal such E is
r + 3^{r-1}. Every band allows only
2^E <= 2^B 3^r < 2^{B + 2r} <= 2^{3r - 1} <= 2^{r + 3^{r-1}}
(using 3^r < 4^r, B <= r - 1, and 3^{r-1} >= 2r - 1 for r >= 2):
bar-attaining cells sit exponentially outside every band, and the
floor's above-bar content never contradicts the bar's
attainability. The band hypothesis is load-bearing: the floor's
proof does not hold cell-wise without it, because W2's cap needs
the band to convert profile data into value data.
