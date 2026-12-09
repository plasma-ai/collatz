---
name: theory/spine_potential/L13634_base2_tilted_h1_floor
desc: |
  Uniform Base-2 exponentially tilted H1 lower bound across all finite b >= 1
  and horizons L > 1: closed-form Legendre transform Phi(q; w) of
  F^(lb)(z; w), lower bound Floor_2^(tilt)(a_0) >= Floor_2(a_0) (strict except
  at a_0 = 2p_0 - 1), and certified 256-bit arb enclosures at 2/5
  (0.55673219..20), 173/400 (0.50000007..08 > 1/2), unique sub-1/2 root
  a_tilt* in (0.43250004, 0.43250005), and 89/200 (0.47666934..35).
tags: []
sources: []
id: L13634
statement: |
  Put alpha = log_2 3, p_0 = 1/alpha, H_2(x) = -x log_2 x - (1 - x) log_2(1 - x),
  and for a_0 in (0, p_0) set q_0 = (p_0 - a_0)/(1 - a_0) in (0, p_0) and
  Floor_2(a_0) = (1 - a_0) H_2(q_0) / (2 - H_2(q_0)). For integer b >= 1,
  k >= 1, and z > 0, let A_(k,b)(z) = sum_(d mod 2^b) (sum_(y mod 2^b)
  z^(a_b(y) + a_b(y + d)))^k and F_(k,b)(z) = (log_2 A_(k,b)(z))/(2 k b),
  where a_b(y) counts odd steps in b iterations of the shortcut map T.
  (a) UNIVERSAL BASE-2 MOMENT LOWER BOUND AND EXACT LEGENDRE TRANSFORM:
  for every b >= 1, k >= 1 (putting w = 1 - 1/k in [0, 1]), and z > 0,
  F_(k,b)(z) >= F^(lb)(z; w) := max(log_2(1 + z) - w/2, (1/2) log_2(1 + z^2)).
  For every q in (0, 1) and w in [0, 1], the Legendre transform
  Phi(q; w) := inf_(z > 0) [F^(lb)(z; w) - q log_2 z] satisfies the reflection
  symmetry Phi(q; w) = Phi(1 - q; w) and Phi(1/2; w) = 1 - w/2; for
  q in (0, 1/2), with z_1 = q/(1 - q), z_2 = sqrt(z_1), and (for w in (0, 1))
  c_w = 2^w - 1 and z_c(w) = c_w / (1 + sqrt(1 - c_w^2)), Phi(q; w) equals:
  H_2(q) - w/2 if w = 0 or z_c(w) <= z_1;
  (1/2) log_2(1 + z_c(w)^2) - q log_2 z_c(w) if w in (0, 1) and
  z_1 < z_c(w) < z_2; and (1/2) H_2(q) if w = 1 or z_c(w) >= z_2.
  (b) UNIVERSAL BASE-2 EXPONENTIALLY TILTED H1 FLOOR: for every a_0 in
  (0, p_0), every horizon L > 1 (g_L = 2(1 - 1/L)), every block length
  b >= 1, every finite tilt menu Z subset (0, infinity), and every nonempty
  order menu K subset Z_(>=1) union {infinity}, define
  S_k(a_0, p_0) := min({((k + 1)/(2 k))(1 - a_0) H_2(q_0)} union
  {(1 - a_0) F_(k,b)(z) - (p_0 - a_0) log_2 z : z in Z}) for integer k >= 1
  (note S_1(a_0, p_0) = (1 - a_0) H_2(q_0) since F_(1,b)(z) = log_2(1 + z)),
  S_infinity(a_0, p_0) := (1/2)(1 - a_0) H_2(q_0), and the height-conditioned
  Base-2 single-point dual rate V_(g_L)(a_0, p_0) := sup_(ell >= 0)
  [inf_(k in K) (S_k(a_0, p_0) + ell (1 - 1/k)) - ell g_L] (with 1/infinity = 0).
  Then L V_(g_L)(a_0, p_0) >= Floor_2^(tilt)(a_0) :=
  inf_(w in [0, 1]) (2 (1 - a_0) Phi(q_0; w) / (2 - w)) >= Floor_2(a_0),
  with equality at a_* = 2 p_0 - 1 (where q_0 = 1/2 and
  Floor_2^(tilt)(a_*) = Floor_2(a_*) = 1 - a_* = 2(1 - p_0)) and strict
  inequality Floor_2^(tilt)(a_0) > Floor_2(a_0) for every
  a_0 in (0, p_0) \ {2 p_0 - 1}.
  Moreover, Floor_2^(tilt)(a_0) is continuous and strictly decreasing on
  (0, p_0).
  (c) CERTIFIED 256-BIT ARB ENCLOSURES AND UNIQUE SUB-1/2 ROOT:
  (1) Floor_2^(tilt)(2/5) in (0.55673219, 0.55673220)
      (vs Floor_2(2/5) in (0.55542130, 0.55542131));
  (2) Floor_2^(tilt)(173/400) in (0.50000007, 0.50000008) > 1/2;
  (3) the unique root a_tilt* in (0, p_0) of Floor_2^(tilt)(a_0) = 1/2
      satisfies a_tilt* in (0.43250004, 0.43250005); in particular, for every
      a_0 in (0, 43250004/10^8], every horizon L > 1, every block length
      b >= 1, every finite tilt menu Z subset (0, infinity), and every nonempty
      order menu K subset Z_(>=1) union {infinity},
      L V_(g_L)(a_0, p_0) >= Floor_2^(tilt)(a_0) > 1/2;
  (4) Floor_2^(tilt)(89/200) in (0.47666934, 0.47666935).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-09T08:21:24Z
---

# theory/spine_potential/L13634_base2_tilted_h1_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13634_base2_tilted_h1_floor/_proof|_proof]]: Proof of L13634: Terras bijection lower bounds on F_(k,b)(z), exact
three-branch Legendre transform Phi(q; w) with reflection symmetry, uniform
Lagrangian lower bound Floor_2^(tilt)(a_0) >= Floor_2(a_0) (strict except at
a_0 = 2p_0 - 1), global strict monotonicity in a_0, and continuous 256-bit
flint.arb dyadic certifications across all w in [0, 1].

[[theory/spine_potential/L13634_base2_tilted_h1_floor/evidence/_index|evidence/]]: Exact Python and continuous 256-bit flint.arb verification for L13634:
direct checks of F_(k,b)(z) >= F^(lb)(z; w) for b <= 4, numerical
cross-checks of Phi(q_0; w), and adaptive dyadic 256-bit arb certifications
over all w in [0, 1] at a_0 in {2/5, 173/400, 43250004/10^8, 43250005/10^8, 89/200}.

***

**For every depth $a_0 \in (0, p_0)$, finite block length $b \ge 1$, finite
tilt menu $\mathcal{Z} \subset (0, \infty)$, nonempty order menu
$\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$, and horizon $L > 1$,
the height-conditioned Base-2 single-point dual rate satisfies
$L V_{g_L}(a_0, p_0) \ge \mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$, staying above
$\mathrm{Floor}_2^{\mathrm{tilt}}(2/5) \in (0.55673219, 0.55673220)$ at
$a_0 = 2/5$ and strictly above $1/2$ for every
$a_0 \in (0, 43250004/10^8]$ (unique root
$a_{\mathrm{tilt}}^* \in (0.43250004, 0.43250005)$).**

## Statement

Put $\alpha = \log_2 3$, $p_0 = 1/\alpha$,
$H_2(x) = -x\log_2 x - (1 - x)\log_2(1 - x)$, and for $a_0 \in (0, p_0)$
put $q_0 = (p_0 - a_0)/(1 - a_0) \in (0, p_0)$ (note $q_0 \in (0, 1/2)$
iff $a_0 \in (2 p_0 - 1, p_0)$) and
$\mathrm{Floor}_2(a_0) := \frac{(1 - a_0) H_2(q_0)}{2 - H_2(q_0)}$. For
integers $b \ge 1$, $k \ge 1$, and real $z > 0$, let
$A_{k,b}(z) = \sum_{d \bmod 2^b} \bigl(\sum_{y \bmod 2^b} z^{a_b(y) + a_b(y+d)}\bigr)^k$
and $F_{k,b}(z) = \frac{\log_2 A_{k,b}(z)}{2 k b}$, where $a_b(y)$ counts
odd steps in $b$ iterations of the shortcut map $T$.

- **(a) Universal Base-2 moment lower bound and exact Legendre transform.**
  For every integer $b \ge 1$, every integer $k \ge 1$ (with
  $w := 1 - 1/k \in [0, 1]$), and every $z > 0$,

  $$
  F_{k,b}(z) \ge F^{\mathrm{lb}}(z; w)
  := \max\!\left(\log_2(1 + z) - \frac{w}{2},\; \frac{1}{2}\log_2(1 + z^2)\right).
  $$

  For every $q \in (0, 1)$ and $w \in [0, 1]$, the Legendre transform
  $\Phi(q; w) := \inf_{z > 0} \bigl[F^{\mathrm{lb}}(z; w) - q \log_2 z\bigr]$
  satisfies the reflection symmetry $\Phi(q; w) = \Phi(1 - q; w)$ and
  $\Phi(1/2; w) = 1 - w/2$. For $q \in (0, 1/2)$, putting
  $z_1 := q/(1 - q)$, $z_2 := \sqrt{z_1}$, and (for $w \in (0, 1)$)
  $c_w := 2^w - 1$ and $z_c(w) := c_w / (1 + \sqrt{1 - c_w^2})$, it has
  the exact closed form

  $$
  \Phi(q; w) = \begin{cases}
  H_2(q) - \dfrac{w}{2}, & w = 0 \text{ or } z_c(w) \le z_1, \\[8pt]
  \dfrac{1}{2}\log_2\bigl(1 + z_c(w)^2\bigr) - q \log_2 z_c(w),
    & w \in (0, 1) \text{ and } z_1 < z_c(w) < z_2, \\[8pt]
  \dfrac{1}{2} H_2(q), & w = 1 \text{ or } z_c(w) \ge z_2.
  \end{cases}
  $$

- **(b) Universal Base-2 exponentially tilted `H1` floor.** For any
  $a_0 \in (0, p_0)$, any horizon $L > 1$ ($g_L = 2(1 - 1/L)$), any
  integer $b \ge 1$, any finite tilt menu $\mathcal{Z} \subset (0, \infty)$,
  and any nonempty order menu $\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$,
  put
  $S_k(a_0, p_0) := \min\bigl(\bigl\{\frac{k+1}{2k}(1 - a_0) H_2(q_0)\bigr\} \cup \bigl\{(1 - a_0) F_{k,b}(z) - (p_0 - a_0)\log_2 z : z \in \mathcal{Z}\bigr\}\bigr)$
  for integer $k \ge 1$ (note $S_1(a_0, p_0) = (1 - a_0) H_2(q_0)$ since
  $F_{1,b}(z) = \log_2(1 + z)$),
  $S_\infty(a_0, p_0) := \frac{1}{2}(1 - a_0) H_2(q_0)$, and
  $V_{g_L}(a_0, p_0) := \sup_{\ell \ge 0}\bigl[\inf_{k \in \mathcal{K}} (S_k(a_0, p_0) + \ell(1 - 1/k)) - \ell g_L\bigr]$
  (with $1/\infty = 0$). Then

  $$
  L\, V_{g_L}(a_0, p_0) \ge \mathrm{Floor}_2^{\mathrm{tilt}}(a_0)
  := \inf_{w \in [0, 1]} \frac{2(1 - a_0)\Phi(q_0; w)}{2 - w}
  \ge \mathrm{Floor}_2(a_0),
  $$

  with equality at $a_* = 2 p_0 - 1 = 2\log_3 2 - 1$ (where $q_0 = 1/2$
  and $\mathrm{Floor}_2^{\mathrm{tilt}}(a_*) = \mathrm{Floor}_2(a_*) = 1 - a_* = 2(1 - p_0)$)
  and strict inequality $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > \mathrm{Floor}_2(a_0)$
  for every $a_0 \in (0, p_0) \setminus \{2 p_0 - 1\}$.
  Moreover, $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$ is continuous and
  strictly decreasing on $(0, p_0)$.

- **(c) Certified 256-bit `flint.arb` enclosures and unique sub-$1/2$ root.**
  1. $\mathrm{Floor}_2^{\mathrm{tilt}}(2/5) \in (0.55673219, 0.55673220)$
     (strictly above the untilted floor $\mathrm{Floor}_2(2/5) \in (0.55542130, 0.55542131)$).
  2. $\mathrm{Floor}_2^{\mathrm{tilt}}(173/400) \in (0.50000007, 0.50000008) > 1/2$
     ($173/400 = 0.4325$).
  3. The unique root $a_{\mathrm{tilt}}^* \in (0, p_0)$ of
     $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) = 1/2$ satisfies
     $a_{\mathrm{tilt}}^* \in (0.43250004, 0.43250005)$; in particular, for
     every $a_0 \in (0, 43250004/10^8]$, every horizon $L > 1$, every block
     length $b \ge 1$, every finite tilt menu $\mathcal{Z} \subset (0, \infty)$,
     and every nonempty order menu
     $\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$,
     $L V_{g_L}(a_0, p_0) \ge \mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > 1/2$.
  4. $\mathrm{Floor}_2^{\mathrm{tilt}}(89/200) \in (0.47666934, 0.47666935)$.

The complete proof is on [the proof page](_proof.md).

## What it says

This claim establishes a self-contained uniform lower bound across all finite
block lengths $b \ge 1$, finite tilt menus $\mathcal{Z} \subset (0, \infty)$,
nonempty order menus $\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$,
and horizons $L > 1$ on the single-point variational functional
$L V_{g_L}(a_0, p_0)$. In the height-conditioned `H1` joint-projection
architecture developed in
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]],
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611 (tier 0)]],
and
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612 (tier 0)]]
(parallel to
[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|L13608 (tier 0)]]
for unconditional occupation; none of those cards are consumed as premises
here), $L V_{g_L}(a_0, p_0)$ is the single-point Base-2 exponentially tilted
dual rate at `H1` depth $a_0$. Because the continuous-$w$ infimum over
$w \in [0, 1]$ relaxes the discrete order grid $w = 1 - 1/k$
($k \in \mathbb{Z}_{\ge 1} \cup \{\infty\}$), $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$
is a uniform lower bound rather than an exact infinite-$b$ limit (for
instance, at $a_0 = 2/5$ restricting the same bound to integer orders
$w = 1 - 1/k$ and $w = 1$ attains its minimum at $k = 15$ near
$0.5567340\dots$, strictly above $\mathrm{Floor}_2^{\mathrm{tilt}}(2/5) < 0.55673220$).
Exponential tilting by $z > 0$ cannot match the naive untilted
flat-difference floor $\mathrm{Floor}_2(a_0)$ (except at the symmetric
point $a_* = 2 p_0 - 1$, where $q_0 = 1/2$) because the diagonal ($d = 0$)
and mean-shift ($L^1 \to L^k$) branches of $A_{k,b}(z)$ cross at
$z_c(w) \in (z_1, z_2)$, creating a strict Legendre penalty
$\Phi(q_0; w) > \max(H_2(q_0) - w/2, \frac{1}{2} H_2(q_0))$ on the active
middle interval. Comparing with
[[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]
shows that `L13633`'s spectral bounds (`0.557` at $a_0 = 2/5$, `0.4328`
sub-$1/2$ threshold, `0.4773` at $a_0 = 89/200$) already sit within
`0.00027`, `0.00030`, and `0.00064` of this uniform Base-2 lower bound.

## What it does not give

- **Applies only to Base-2 exponential-tilt moments.** Base-3 dual
  moments (`L13609`, `L13631`), macroscopic-run joint `L^2` Parseval
  (`L13613`), or non-separated multi-block arguments are not constrained
  by $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$.
- **Not a lower bound on actual Collatz orbits.** It bounds what the
  Base-2 `L13533`-`H1` moment optimization can prove, not what orbits do.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Self-contained
(`depends_on: []`); no external theorem or library card is consumed. No
independent tier-granting review record is filed under the verification
contract, and no Lean declaration covers this claim.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python \
    wiki/theory/spine_potential/L13634_base2_tilted_h1_floor/evidence/main.py
```

Both default and `--quick` runs finish in under three seconds and execute
the complete adaptive dyadic 256-bit `flint.arb` certifications across
all $w \in [0, 1]$ for every enclosure in clause (c).

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Formalize clauses (a)–(c) in Lean
