---
name: theory/g1_tower/L602_quasi_affine_reach_package/derivation/derivation
title: The q-ladder reach boundary, candidate proofs
desc: |
  The self-contained candidate proofs behind the reach boundary: the
  collapse classification (Theorem C) with its telescope from L601's
  series, positivity repair, unsplit (Bang) track, and three
  non-collapse witnesses; the reach cell (Lemmas A-C, Theorem R) with
  both R.1 directions and R.2; the divergence-rate-ceiling corollary
  with the exact rho-window table; and the no-cancellation theorem.
  Candidate proofs throughout; irrationality conditional on
  Vaananen-Wallisser 1989.
tags: []
sources: []
created: 2026-07-31T12:05:00Z
updated: 2026-10-07T22:40:35Z
---

# The q-ladder reach boundary, candidate proofs

***

Everything on this page is tier 0 (author-recorded); each statement
carries its own rung label. Every irrationality statement is conditional
on the published Vaananen-Wallisser theorem (Manuscripta Math. 65 (1989)
199-212, hypotheses checked at page level; the proof pp. 201-212 is NOT
audited), imported verbatim and never re-proved. The coverage notes
of the machine checks below were narrowed on 2026-10-07 to what the
drivers compute (Lemma A at every anchor of each 400-block window but
the last; Lemmas B-C at late anchors only), and Lemma C carries a note
on the clearance's floor at 0. Section 3's 3-adic proofs of Result 1
and the no-cancellation theorem are marked refuted in place; the
theorem stands on the 2-adic proof carried by L603.

## Setting and notation

A **block schedule** presents a parity word as
`w = 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} ...` with runs `d_i >= 1` and gaps
`g_i >= 1`. Write `W_i = sum_{r<=i} d_r` (cumulative run length),
`G_i = sum_{r<i} g_r` (cumulative gap length), and let
`R_i = W_{i-1} + G_i` be the tape position at which block `i`'s run
starts — the anchor of block `i`, with depth `d_i` and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] score
`B_i = 3 d_i - 2 R_i`.

An **eventually quasi-affine schedule** of period `K`: after a finite
prefix, `d_{Kn+s} = a_s n + b_s >= 1` and `g_{Kn+s} = c_s n + e_s >= 1`
for all `n >= 0`, `0 <= s < K`, with `a_s, c_s >= 0`. Write

```
A = sum a_s   C = sum c_s   M = A + C   B = sum b_s   E = sum e_s
lambda = log_2 3
alpha_s = sum_{r<s} (a_r + c_r)      beta_s = sum_{r<s} (b_r + e_r)
psi_s = 3 a_s - 2 alpha_s            p_s = alpha_s + a_s
L_s = M + psi_s - 2(B+E)             kappa_s = 3 b_s - 2 beta_s
```

Assume `A > 0` (otherwise depths are eventually bounded and H1 fails
outright). Throughout, `T_q(z) = sum_{n>=0} z^n q^{-binom(n,2)}`; this is
VW's `f_q` reparametrized, `T_q(z) = f_q(qz)`, and VW's functional
equation `f(qx) = x f(x) + 1` is exactly the merge law
`T_q(z) = 1 + z T_q(z/q)`.

## 1. The collapse classification (Theorem C)

> **THEOREM C (candidate proof, tier 0).** Under the normalized
> named-move grammar — universal block telescope; optional termwise
> Mersenne split; finite residue partition; termwise recognition as
> `C z^n q^{-binom(n,2)}` at one modulus; q-difference aggregation only —
> a positive block schedule collapses after a finite prefix onto a finite
> rational combination of Tschakaloff values **iff** it is eventually
> affine on each residue class of some finite period, with
> `q = 3^A/2^{A+C}` and the closed collapse
> `nu(w) = -1 - sum_s X_s {2^{e_s} T_q(2^{c_s} z_s) - T_q(z_s)}`.
> The negative face is SYNTACTIC — about the named moves — never a
> transcendence claim.

### The telescope, from L601's series

[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s card gives
`nu(w) = lim(-C_N 3^{-O_N})` with `C_N = 3^{O_N} S_N`,
`S_N = sum_{k<N} omega_k 2^k 3^{-O_{k+1}}`, so
`nu(w) = -sum_{k: omega_k=1} 2^k 3^{-O_{k+1}}`. Block `i` has its 1s at
times `W_{i-1} + G_i + j`, `j < d_i`, with `O = W_{i-1} + j + 1`, so its
contribution to `-nu` is

```
2^{W_{i-1}+G_i} 3^{-W_{i-1}-1} * 3 (1 - (2/3)^{d_i})  =  Y_i - X_i,
Y_i = 2^{W_{i-1}+G_i} 3^{-W_{i-1}},    X_i = 2^{W_i+G_i} 3^{-W_i}.
```

Since `Y_{i+1} = 2^{g_i} X_i` and `Y_0 = 1`, the sum telescopes
(2-adically `X_i -> 0`) to the **telescope identity**

```
-nu = 1 + sum_i (2^{g_i} - 1) X_i.                                (1)
```

### The one-period quotient and the collapse

On a quasi-affine schedule, for fixed residue `s`,

```
W_{K(n+1)+s} - W_{Kn+s} = A n + B_s,     B_s = B + sum_{r<=s} a_r,
G_{K(n+1)+s} - G_{Kn+s} = C n + F_s,     F_s = E + sum_{r<s} c_r,
```

so `X_{K(n+1)+s}/X_{Kn+s} = z_s q^{-n}` with `q = 3^A/2^{A+C}` and
`z_s = 2^{B_s+F_s} 3^{-B_s}`; iterating,
`X_{Kn+s} = X_s z_s^n q^{-binom(n,2)}` (`X_s` the value at `n = 0`).
Substituting into (1) with `g_{Kn+s} = c_s n + e_s` and summing each
residue's `q`-ladder gives the closed collapse of Theorem C: the
Mersenne split `(2^{g_i} - 1) X_i = 2^{g_i} X_i - X_i` sends residue `s`
to the **upper point** `2^{c_s} z_s` with weight `2^{e_s} X_s` and the
**lower point** `z_s` with weight `-X_s`.

*Rung: proved (exact algebra; the identity is machine-checked three ways
— per-one, per-node, and collapsed 2-adic sums — at 768- and 1024-bit
precision, `evidence/qreach_check.py`).*

### The negative direction

A recognized term `C z^n q^{-binom(n,2)}` has both `v_2` and `v_3`
quadratic in `n`. On a **split** class, `v_3(X_i) = -W_i` and
`v_2(X_i) = W_i + G_i`, so `W` and `G` are quadratic quasi-polynomials
along the class, and adjacent differences (with the `n-1` wrap shift)
make `d, g` affine on each residue — quasi-affinity.

**The positivity repair of the common-quadratic-coefficient step.** The
step "all residues share one quadratic coefficient because the modulus
`q` is common" is not automatic after a *common refinement*: refining an
already-recognized class of period `K_s` to period `K = lcm` replaces its
modulus by `q^{(K/K_s)^2}`, so different original classes can carry
different effective moduli. No hypothesis is needed to close this:
**positivity forces it.** If `mu_s` is the quadratic coefficient of
`W_{Kn+s}`, then `d_{Kn+s}` has quadratic coefficient
`mu_s - mu_{s-1}` (with the wrap shift at `s = 0`), which must be
`>= 0` because `d > 0`; summing around the residue cycle telescopes to 0,
so every `mu_s - mu_{s-1} = 0` and all `mu_s` agree. The same
argument runs on `g` and `G`. The conclusion therefore survives even if
the common-modulus claim is struck.

**The unsplit track (the classification's highest-risk joint).** If a
class is recognized without the Mersenne split, write
`Z_i = (2^{g_i}-1) X_i = C z^n q^{-binom(n,2)}`. (a) The prime support of
`2^{g_i}-1` is forced into the finite set `supp(C) u supp(z) u supp(q)`;
**Bang's theorem** (`2^n - 1` has a primitive prime divisor for every
`n > 6`, sharp at `n = 6`; the Bang/Zsigmondy theorem, imported) then
bounds `g_i` on the class. (b) For `p not in {2,3}`, `v_p(Z_i)` is a
bounded quadratic polynomial, hence constant, so the outside-3 part `m`
of `2^{g_i}-1` is fixed and `2^{g_i}-1 = 3^{h_i} m` — the finite state
`h_i` determines `g_i`. (c) `v_3(Z_i) = h_i - W_i` and
`v_2(Z_i) = W_i + G_i`. (d) Across consecutive unsplit classes,
`G_{i+1} - G_i = g_i` turns a polynomial into a bounded quantity, so the
polynomial is constant and `h_{i+1}` is a deterministic function of
`h_i`. (e) At a split-to-unsplit boundary both streams of the split class
are recognized, so `g_i = v_2(2^{g_i} X_i) - v_2(X_i)` is polynomial and
the first unsplit `h` is constant. (f) All-unsplit: the one-period
composite is a self-map of a finite set, its orbit eventually periodic,
and refining by that period makes every `h` constant. **This paragraph
remains the classification's highest-risk joint; the split-only theorem —
which the three witnesses below and the chain-link-4 residue need — is
safe regardless.**

**Scope: any finite termwise monomial decomposition.** The grammar's
two-way Mersenne split may be enlarged to ANY finite termwise monomial
decomposition without enlarging the class. Suppose
`(2^{g_i}-1) X_i = sum_{j<=J} eps_j 2^{u_{i,j}} X_i` with each stream
`i -> 2^{u_{i,j}} X_i` a ladder. Then `v_3` of each stream is `-W_i`, so
`W` is quadratic; and because `2^{g_i}-1` is odd, some `u_{i,j} = 0` — by
pigeonhole a fixed `j` achieves it on a subprogression, whose `v_2` is
`W_i + G_i`, so `G` is quadratic too, hence `d, g` affine. This closes
the most obvious "add a move" objection to the negative face, and it
does not need Bang at all. *(Rung: candidate proof, tier 0.)*

### The three non-collapse witnesses (syntactic only)

Each fails the affine-residue test at every period `K`; none of this is
a transcendence claim.

- **Quadratic run growth** `d_i = (i+1)^2`: on `i = Kn+s` the second
  difference in `n` is `2K^2 != 0`, never affine. The `K = 3` trace:
  second differences `2 * 3^2 = 18` at every `n`.
- **Quadratic gap growth**: the same computation on `g`.
- **The `floor(c (3/2)^i)` ray**: `d_{Kn+s}/n -> infinity` against an
  affine track's `O(n)`. The `K = 3, c = 1` trace: `floor((3/2)^i)` at
  `i = 0, 3, ..., 21` is `1, 3, 11, 38, 129, 437, 1477, 4987`, second
  differences `6, 19, 64, 217, 732, 2470` — growing, never constant.

Each trace exhibits residue `s = 0` failing, and quasi-affinity of
period `K` requires *every* residue to be affine; the "eventually"
quantifier, which a finite trace cannot see, is covered by the analytic
argument (a quadratic or super-polynomial track can never become affine
in `n` on a tail).

## 2. The reach cell: Lemmas A-C and Theorem R

For the eventually quasi-affine schedule fixed above,
`R_{Kn+s} = M n(n-1)/2 + n(B+E) + alpha_s n + beta_s` (sum the period
totals `M m + B + E` over `m < n`, plus the partial period `alpha_s n +
beta_s`).

### Lemma A — the score normal form

> `B_{Kn+s} = -M n^2 + L_s n + kappa_s`, exactly, for every `n >= 0`.

*Proof.* Substitute `R_{Kn+s}` above into `B_i = 3 d_i - 2 R_i`. ∎

*Rung: proved (elementary exact algebra; machine-confirmed at every
anchor of each 400-block window but the last, on 407 schedules).* The
quadratic coefficient `-M` is **residue-independent** — the structural
fact everything below rests on.

### Lemma B — the eventually-pd residues

> For all sufficiently large `n`, the anchor `(n,s)` is pd iff
> **(i)** `(L_s - L_{s'}, kappa_s - kappa_{s'}) >= (0,0)`
> lexicographically for every `s' > s`, and
> **(ii)** `(2M + L_s - L_{s'}, M - L_{s'} + kappa_s - kappa_{s'}) >=
> (0,0)` lexicographically for every `s'`.
> The set is never empty (the last argmax of `L` always qualifies), and
> in the generic case (distinct `L_s`, no `2M + L_s = L_{s'}`) it depends
> only on the **slopes** `(a, c)`, never on the intercepts.

*Proof.* By L577(A)/(B), pd at an anchor is a record against later
anchors only. With `rho = K(n+j)+s'`, Lemma A gives
`B_i - B_rho = n(2Mj + L_s - L_{s'}) + (M j^2 - j L_{s'} + kappa_s -
kappa_{s'})`, linear in `n`; its eventual sign is the lexicographic sign
of (slope, constant). Condition (i) is `j = 0` (later residues of the
same period), condition (ii) is `j = 1`. The `j`-difference of the
expression is `2Mn + M(2j+1) - L_{s'}`, positive once
`2Mn >= max_{s'} L_{s'}`, so `j >= 2` is implied by `j = 1`. Genericity:
`L_s - L_{s'} = psi_s - psi_{s'}` depends on `(a, c)` alone. ∎

*Rung: candidate proof, tier 0.* The eventual threshold is
schedule-dependent and can sit late (e.g. `a = (1,2), c = (0,0)`: residue
0's crossover is at `n = 29`), so any finite check must compute the exact
per-schedule crossover bound rather than a fixed cut.

### Lemma C — the clearance in closed form

> For a pd anchor `(n,s)` with even exit `e = R_{Kn+s} + d_{Kn+s}`,
> L577(B)'s clearance is `Q = max(0, max_rho [2e + B_rho])`, and for
> `rho = K(n+j)+s'`
> ```
> 2e + B_rho = sigma(s,s',j) n + tau(s,s',j),
> sigma(s,s',j) = 2 p_s + psi_{s'} - 2 M j,
> tau(s,s',j) = 2(beta_s + b_s) - M j^2 + j L_{s'} + kappa_{s'}.
> ```
> Hence eventually `Q = max(0, sigma*(s) n + tau*(s))` with
> `sigma*(s) = 2 p_s + max( max_{s'>s} psi_{s'}, max_{s'} psi_{s'} - 2M )`,
> which depends only on the **slopes**.

*Proof.* `2e = M n^2 - M n + 2n(B+E) + 2 n p_s + 2(beta_s + b_s)`; add
Lemma A at `n+j`. The `n^2` terms cancel identically, and
`-M + 2(B+E) + L_{s'} = psi_{s'}`. `sigma` is strictly decreasing in `j`,
so the maximum is at `j = 0` (same period, later residue) or `j = 1`. ∎

*Rung: candidate proof, tier 0 (machine-confirmed as an exact value, not
merely a slope, at every late pd anchor — past the asymptotic start and
inside the first three fifths of the window — of each of the 407
schedules whose window clears that start; sanity anchors:
`sigma*(1) = 3` for both exhibited families, and `sigma* = (4, 10, 1)` on
the period-three wall instance's pd residues).*

*Defect recorded on the
[[theory/g1_tower/L602_quasi_affine_reach_package/_index|L602]] card:*
L577(B)'s clearance is floored at 0, so the eventual identity as first
displayed, `Q = sigma*(s) n + tau*(s)`, failed when `sigma*(s) < 0`
(period one, `(a,c,b,e) = (1,2,1,1)`: every anchor is pd with
`Q_i = max(0, 4 - i)` against `sigma*(0) = -1`); on 2026-10-07 the
display was corrected to `Q = max(0, sigma*(s) n + tau*(s))`. R.2 below
uses only that `Q` is eventually bounded or floored at 0 when
`sigma*(s) <= 0`.

### Theorem R — the exact reach cell

> Let a schedule be eventually quasi-affine with `A > 0`. Then
>
> **R.1 (DIV\*, closed).** `DIV*(w) <=> 3^A > 2^{A+C} <=> C/A < lambda-1
> <=> gamma > 0`.
>
> **R.2 (H1, closed).** `H1(w) <=> sigma*(s) > 0` for every
> eventually-pd residue `s`.
>
> **R.3 (VW reach).** The named theta mechanism concludes irrationality
> iff `gamma < Gamma(ell,0)`, i.e. `C/A > theta_ell`, with `ell` the
> orbit count of the `ell`-minimal presentation.
>
> R.1 and R.2 are decidable finite integer computations in the slope
> data `(a_s, c_s)` alone. The reach cell is their intersection with
> R.3.

*Proof of R.1.* Over `n` periods there are `A n(n-1)/2 + nB` ones in
`M n(n-1)/2 + n(B+E)` steps, so with `P_N = 3^{O_N} 2^{-N}`, `log_2 P` at
every residue-`s` block start is `(lambda A - M) n^2/2 + O(n)`. If
`lambda A > M`, all block starts tend to `+infinity`; `P` rises on 1s and
falls on 0s, so its minimum on a block interval is an endpoint, giving
`P_N -> infinity` at all times, and `P_N (1 + S_N) >= P_N` (L601's series,
`S_N >= 0`) gives DIV\*. If `lambda A < M`, put `u = P_N S_N + 1`; across
one block `u <- 3^d 2^{-d-g} u + (1 - 2^{-g})`, because `x -> (3x+1)/2`
fixes `-1`. The forward products `prod_{r>t} theta_r` of the per-block
multipliers `theta_r = 3^{d_r} 2^{-d_r-g_r}` are
`2^{-c(i^2-t^2)+O(i)}` with `c = (M - lambda A)/2 > 0`, super-exponentially
small, so the driving terms (each `< 1`) cannot accumulate and
`y_N = u - 1` stays bounded while `P_N -> 0`; hence the orbit value
`x_N = n P_N + y_N` is bounded and DIV\* fails. `lambda A = M` is
impossible (`lambda` irrational, `A > 0`). ∎

*Proof of R.2.* Lemma C gives `Q = max(0, sigma*(s) n + tau*(s))` along
each pd residue. If `sigma*(s) > 0` on all of them, `Q -> infinity` along pd
anchors; if `sigma*(s) <= 0` for one, `Q` is eventually bounded (or
floored at 0) along that subsequence. Apply
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E) (read live,
tier 1): H1 in its tending form holds **iff** `Q -> infinity` along pd
anchors. ∎

*Rung: candidate proof, tier 0.* R.3 is the exact restatement of the VW
hypothesis for the collapse's `ell` points (the chart identity
`gamma = (lambda - 1 - t)/lambda`, `t = C/A`, so `gamma < Gamma_ell <=>
t > theta_ell = lambda(1 - Gamma_ell) - 1`), conditional on VW 1989 as
everywhere on this page; the `ell`-minimality requirement is what makes a
FAIL verdict honest (R2 below: refinement can only raise `ell`).

### Corollary — the threshold is a divergence-rate ceiling

Let `rho = A/M` be the asymptotic 1-density of the tape and
`rate = lambda rho - 1` its asymptotic `log_2` growth per step. Then

```
gamma = 1 - M/(lambda A) = 1 - 1/(lambda rho) = rate/(1 + rate),
```

so the VW hypothesis `gamma < Gamma(ell,0)` is **exactly**

```
rate  <  Gamma(ell,0) / (1 - Gamma(ell,0))     (a divergence-rate ceiling)
rho   <  1 / (lambda (1 - Gamma(ell,0)))       (a 1-density ceiling)
```

and DIV\* is exactly `rho > 1/lambda = log_3 2`. The reach cell in
density coordinates is the interval

```
log_3 2  <  rho  <  1 / (lambda (1 - Gamma(ell,0))),
width ~ Gamma(ell,0)/lambda ~ 1/(2 lambda ell).
```

Computed exactly (`evidence/reach_cell.py`, rational enclosures):

| ell | reachable rho-window | width |
| ---: | --- | ---: |
| 1 | (0.630929754, 1.020865786) | 0.389936 (vacuous: rho <= 1) |
| 2 | (0.630929754, 0.808079942) | 0.177150 |
| 3 | (0.630929754, 0.744787603) | 0.113858 |
| 4 | (0.630929754, 0.714706006) | 0.083776 |
| 6 | (0.630929754, 0.685694171) | 0.054764 |
| 12 | (0.630929754, 0.657765938) | 0.026836 |
| 50 | (0.630929754, 0.637270597) | 0.006341 |

The left endpoint is the sharp DIV\* density floor `log_3 2`; the cell is
nonempty for every `ell` (rationals `C/A` approximate `lambda - 1` from
below to within `1/A^2`, and `A` may be taken much larger than `ell`), so
this is a shrinking sliver, never an empty one. Since `ell <= 2K` with
generic equality, the reach shrinks as the word's minimal quasi-affine
period grows.

## 3. The no-cancellation theorem

`Gamma(ell,0)` is strictly decreasing in `ell`, so every point that
cancels widens the mechanism's reach. The aggregation must therefore be
carried out, not assumed.

**The orbit aggregation identity.** Inside one `q^Z` orbit take the base
point `z*` (minimal `q`-level) and write each point as `z* q^k`,
`k >= 0`. Iterating `T_q(w) = 1 + w T_q(w/q)` gives
`T_q(z* q^k) = z*^k q^{k(k+1)/2} T_q(z*) + (rational constant)`, and the
constants only move the affine `-1`, which VW absorbs into `h_0 f(0)`.
So the orbit's aggregated coefficient is
`sum_i c_i z*^{k_i} q^{k_i(k_i+1)/2}` with `c_i = +X_s` (lower points) or
`-X_s 2^{e_s}` (upper points) — all `(2,3)`-units. An orbit is deleted
exactly when this vanishes.

**The 3-adic proofs below are refuted.** Result 1's proof and Step 2 of
the theorem's proof rest on a coinciding face pair (`c_s = 0`) combining
to `X_s (1 - 2^{e_s})` with the same `v_3 = -W_s`; that is false at
`e_s = 2`, where `v_3(1 - 4) = v_3(-3) = 1`, and Step 3 consumes Step 2's
valuation. Both proofs are kept below as the refuted record. Result 1
and the theorem stand, at candidate-proof rung, on the 2-adic
three-step proof carried by
[[theory/g1_tower/L603_collapse_no_cancellation/_index|L603]]: in face
order the coefficients' 2-adic valuations are strictly increasing, a
coinciding pair's factor `1 - 2^{e_s}` is odd, and across two levels the
two partial sums have unequal 2-adic valuations.

> **Result 1 (candidate proof, on L603's 2-adic step 2).** No
> cancellation can occur at a single `q`-level.

*Refuted proof (the 3-adic argument).* The terms landing on one point
have coefficients `+- 2^{u_s} 3^{-W_s}`, and `W_s = sum_{r<=s} b_r` is
**strictly increasing in `s`** (every `b_r >= 1`), so the 3-adic valuations `-W_s`
are pairwise distinct across residues. The only way two terms share a
valuation is when both members of one residue's own pair land on the same
point, i.e. `c_s = 0`; they then combine to `X_s (1 - 2^{e_s})`, which is
nonzero **because `e_s = g_s` at `n = 0` is `>= 1` by positivity of the
gaps**. A sum of `(2,3)`-units with pairwise distinct 3-adic valuations
is nonzero. ∎

> **NO-CANCELLATION THEOREM (candidate proof, tier 0).** For every
> positive eventually quasi-affine schedule, the aggregated coefficient
> of every `q^Z` orbit of the collapse is **nonzero**. Hence `ell` equals
> the naive orbit count, unconditionally, and the mechanism's reach
> cannot be widened by coefficient cancellation at all.

*Refuted proof (the 3-adic argument; Step 2 fails as stated above).*
Signs first: `z_s` and `q` are positive rationals, so transport
preserves sign; lower points carry `+X_s` and upper points
`-X_s 2^{e_s}`, so two same-type terms can never cancel each other.

**Step 1 — every orbit spans at most two consecutive levels.** A point of
residue `s` has 3-adic coordinate `-B_s` (multiplying by `2^{c_s}` does
not move it), and `B_s = B + Sa(s)` with `Sa(s) = sum_{r<=s} a_r` in
`[0, A]`. Two points of the same orbit have level difference
`(B_{s'} - B_s)/A` in `[-1, 1]`, and it is an integer, so it lies in
`{-1, 0, 1}`.

**Step 2 — inside one level the 3-adic valuations are pairwise
distinct.** The coefficient of a residue-`s` term has `v_3 = -W_s` with
`W_s = sum_{r<=s} b_r` strictly increasing (every `b_r >= 1`). The one
exception is a residue with `c_s = 0`, whose two points coincide; they
combine to `X_s (1 - 2^{e_s})`, nonzero because `e_s >= 1`, with the same
`v_3 = -W_s`. So each level's partial sum is nonzero and has
`v_3 = -max_{level} W_s`.

**Step 3 — the two-level case.** Write the orbit as level `k` (group `L`,
the base) and level `k+1` (group `H`); the total is
`Sigma_L + (z* q) Sigma_H`. Both partial sums are nonzero by Step 2, so
vanishing forces `v_3(Sigma_L) = v_3(z* q) + v_3(Sigma_H)`. Now
`B_H = B_L - A`, i.e. `Sa_L - Sa_H = A`, which with `Sa in [0, A]` forces
`Sa_L = A` and `Sa_H = 0`; hence `B_L = B + A` and
`v_3(z* q) = -B_L + A = -B`. The valuation equation becomes
`-max_L W = -B - max_H W`, i.e. `max_H W - max_L W = -B`. But
`max_H W >= b_0 >= 1` and `max_L W <= sum_r b_r = B`, so
`max_H W - max_L W >= 1 - B > -B`. Contradiction. ∎

**The obstruction is intercept positivity, not 3-adic bookkeeping.** The
3-adic half of the two-term cancellation condition,
`2A(W_{s'} - W_s) = D(B_s + B_{s'} - A)` with `D = B_{s'} - B_s`, **is
satisfiable on its own** (the wide sweep records 1450 `(a, b)` data
meeting it), so the theorem is not killed by that equation alone; it is
the interaction with positivity of the depth intercepts (`b_r >= 1`,
Step 3) — the Collatz side pinning the theta side — that closes it.

**Consequences.** `ell` is exactly the orbit count — it cannot be talked
down — so the `O(1/ell)` density window above is the real reach,
`Gamma(ell,0)` cannot be raised from inside the mechanism, and the only
remaining lever on the threshold is a strictly stronger Hermite-Pade
input than VW's printed `Gamma`. Combined with R2 (an `m`-section changes
`q` to `q^{m^2}`, leaves `gamma` invariant, and refines rather than
coarsens point orbits, so regrouping can only raise `ell`), **both
directions of the point-count lever are shut.** The `ell`-minimality
caveat is thereby narrower than it looks: cancellation cannot lower
`ell` for a *given* presentation; only choosing a coarser
(minimal-period) presentation can, and that is a finite, decidable
question of the schedule's minimal quasi-affine period.

## Verification state

Recorded without asserting any tier. Four independent implementations
stand behind the statements above: the collapse/family battery and the
exact threshold chart (`evidence/qreach_check.py`,
`evidence/threshold_chart.py`); a from-first-principles verification of
Lemmas A-C and Theorem R on 407 schedules (Lemma A at every anchor of
each 400-block window but the last, Lemmas B-C at the late anchors of
each schedule whose window clears its asymptotic start), with R.2
checked against the raw H1 definition and L577(A) re-verified against
all-times records, plus the negative-direction carry recursion and the
no-cancellation structural sweep over 2,958,876 schedules
(`evidence/reach_cell.py`, `evidence/div_negative.py`,
`evidence/no_cancellation_proof.py`); an independent census
implementation producing the `(3246, 219, 3027, 1464)` census, its per-K
split, the exact rho-window enclosures, the lex-tie closure (380
schedules, 14,391 anchors, 0 mismatches), and the presentation-doubling
probe (`evidence/resolve_reach_verify.py`); and a fourth independent
adversarial audit re-implementing Lemmas A-C, Theorem R, and the
no-cancellation aggregation on fresh `K = 4` ground — 260 schedules,
145,600 anchors, complete brute-force pd/clearance with exact
quadratic-envelope horizons, 0 mismatches, 0 vanishing orbits
(`evidence/audit_k4_reach.py`). `evidence/main.py` re-runs all seven
drivers and asserts each all-green closing line; exit 0 = green.
