---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/carry_spectrum_gap_instrument
desc: |
  Open lead: an exact oriented successor instrument for the carry
  spectrum at the literal full modulus, and the class boundary it runs
  into. F1a/F1b give the exact G presentation rho(w) = 3^(K-1) sum_s
  G^(K q_(s+1) - A s) mod Delta with its exact single-site alphabet;
  F1c derives the standard-word phase law from an adjacent-fraction
  floor factorization, on-chain, replacing an outside-surface
  dependency; F2 is the certificate reduction (positivity of every
  oriented upper gap on the certified window implies no corner
  closure); F3 is the half-spectrum theorem -- a unique exponent cut
  answers exact successor/predecessor queries at every target with at
  most 2^floor(A/2) + 2^ceil(A/2) stored states and no Cartesian
  product, which is classical meet-in-the-middle transported to this
  spectrum, still exponential at rate A/2 and far above the census
  ceiling. F4 walls the quotient-blind kernel-phase compression class:
  a query reading only the half list's full-modulus residue/Fourier
  data and the target's characters is Delta-periodic, so it cannot
  answer an integer successor query. Tier 0, author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T21:30:42Z
updated: 2026-07-31T22:45:29Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/carry_spectrum_gap_instrument

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/carry_spectrum_gap_instrument/evidence/_index|evidence/]]: Exact stdlib-only check for the carry-spectrum gap instrument lead.
main.py: the F1-F4 engine — toys 101/431/1967, all 15 reachable
analogue cells, both inhabited twins, both inhabited literal base-5
rigs, exact state counts, and eight registered controls each shown
silent on the literal input and firing on a perturbation in the same
run, with computed trigger values persisted in the report. Exits 0
from this location; output lands in the gitignored output/; expected
terminal line status=pass.

***

**Status: open.** A **lead**, not a claim. **Tier: 0** (author-recorded; every
rung is a candidate proof awaiting adversarial audit). The corner cell is
**not** claimed empty, no corner gap is computed or bounded, no state count
below the census ceiling is claimed, and no oriented corner-scale coupling is
claimed.

Definitions agree with the route page
[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/_index|routes/carry_spectrum_order_gaps]]:
that page's `S(w)` is this page's `rho(w)`, its spectrum `C(A,K)` is this
page's `V(A,K)`, and the one-sided upper-gap convention is the same `g^+`. Its
recorded literals — first-target gaps `1/11` at `431` and `3/5` at `1967`, and
the eleven `(7,11)` twin closure ranks — were re-derived independently here and
agree exactly.

## Rungs

**R1 (F1a) — the exact G presentation.** For `gcd(A,K) = 1`, `N = |2^A-3^K| > 1`,
and `G = 2^u 3^(-v) mod N` with `Ku - Av = 1`: `2^p 3^q = G^(Kp+Aq) (mod N)`,
hence with `z_s = K q_(s+1) - A s` and `beta = 3^(K-1)`,

\[
 \rho(w)\equiv\beta\sum_{s=0}^{K-1}G^{z_s}\pmod N .
\]

**R2 (F1b) — the exact single-site alphabet.** `q` occurs at site `s` iff
`s <= q <= A-K+s`; the alphabet is `{Kq-As}` over those pairs, with convex hull
`[(K-A)(K-1), K(A-K)]`.

**R3 (F1c) — the standard-word phase law, on-chain.** For `sigma = R_1Q_2-R_2Q_1
in {1,-1}`, `R = cR_1+R_2`, `Q = cQ_1+Q_2`, `Q_1 >= Q_2`, the mechanical words
factor as `W(R,Q,R) = W(R_1,Q_1,R_1-1)^c W(R_2,Q_2,R_2)` (`sigma = +1`) and
`W(R,Q,R-1) = W(R_1,Q_1,R_1)^c W(R_2,Q_2,R_2-1)` (`sigma = -1`), proved by
comparing prefix floors on the `1/Q_i` grid. Inducting along
`s_j = s_(j-1)^(a_j) s_(j-2)` gives the exponent-prefix heights
`E_s = floor((s p_j + t_j)/q_j)`, `t_j = p_j-q_j-[j odd]`, hence
`K E_s - A s` sweeps exactly the `K` consecutive integers `[A-2K, A-K-1]`.
This derives the phase from the defining recursion and imports no
outside-subtree statement.

**R4 (F2) — the certificate reduction.** With the corner inputs carried by L2,
L371(i) and L619 (`T = 3^K/Delta` non-integral, `t_0 = floor T`, window
`x in (T, X^*]`): if `g^+(x) > 0` for every integer `x in (t_0, X^*]` then no
corner closure exists. Target by target, `g^+(x) = 0` iff `x Delta` is in the
spectrum.

**R5 (F3) — the half-spectrum theorem.** With `c = floor(A/2)` and
`r = #{i : q_i < c}`, every word splits uniquely as `rho(w) = ell + h` with
`(ell,h) in L_r x H_r`, every such pair concatenates back to an admissible
word, and half sums determine their exponent subsets (least selected exponent
= 2-adic valuation, then induct). Binary search in each sorted `H_r` at each
`ell in L_r` returns the exact global successor and predecessor at any target
without forming a Cartesian product, with

\[
 \sum_r\bigl(|L_r|+|H_r|\bigr)\le 2^{\lfloor A/2\rfloor}+2^{\lceil A/2\rceil},
 \qquad \sum_r|L_r|\le 2^{\lfloor A/2\rfloor},
 \qquad \sum_r|L_r||H_r|=\binom{A}{K}.
\]

**Honesty line.** The split is classical meet-in-the-middle (Horowitz–Sahni
subset-sum shape) and its correctness theorem transports to every odd base;
only the instrument statement — exact oriented successor queries at `x Delta`
under the corner window, with its currency labels and controls — is bespoke.
The bound is still exponential at rate `A/2`, far above the `2^64.44` ceiling:
**this rung moves no price.**

**R6 (F4) — the quotient-blind kernel-phase wall.** Let `H` be one half list
and let a *quotient-blind kernel-phase query* be any deterministic
`Q_H(y) = Psi((mu-hat_H(xi))_xi, (e_N(xi y))_xi, eta)` with `eta` independent of
the integer lifts of `y` and of the members of `H`. Every such query is
`N`-periodic in `y`, hence cannot return the exact integer successor
`min(H cap [y,inf))` or its oriented gap on a domain containing `y` and `y+N`
where the true answers differ. Literal witness: `(A,K) = (7,3)`, `N = 101`,
`c = 3`, `r = 0`, `H_0 = {152,184,232,304}`; at `y = 101` and `y = 202` the
class's entire input tuple is identical while the successors are `152` and
`232` and the gaps `51` and `30`.

**Scope of R6, stated as the class boundary and not as a conclusion.** The wall
is near-definitional — a function of `N`-periodic data is `N`-periodic — and it
excludes only queries that drop the integer lift. It does **not** rule out a
quotient-aware `G` representation, a merge signature carrying lift
information, a bounded-depth deviation representation, or a direct proof of
zero-residue absence that never uses successor order. The wall transports to
base 5 (as a wall should), which is why nothing base-insensitive is smuggled
in. It is distinct from the
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/relative_phase_wall|relative_phase_wall]]
§8 pre-filter, not subsumed by it: §8 kills target-translation-invariant
(phase-blind) summaries, while R6 kills phase-sensitive queries that read
only the `Delta`-quotient of the target (lift-blind); together they say the
demand needs the phase and the integer lift at once.

## Fences and sign

The `+1` is spent twice: at orientation (`Delta > 0` puts every window target
above `3^K`, so the instrument takes a successor, never an absolute distance)
and at the twin duty (the inhabited twins must be *detected*: all three closure
ranks at `(K,A) = (2,3)` and all eleven at `(7,11)`). No residue modulo `2^h`,
`3^m` or a small invertible modulus decides a hit; no magnitude estimate, cone,
nonnegative kernel, target average, interval cover, Baker–Davenport step,
witness search, or fixed divisor of `Delta` is used. Full enumeration appears
only in finite validation and control paths.

## Check

`evidence/main.py` — toys `101 / 431 / 1967`, all 15 reachable analogue cells,
both inhabited twins, both inhabited literal base-5 rigs, exact state counts,
and eight registered controls (translated target, planted hit, structure-blind
same-size, twins, F1 index mutation, displacement tautology, route
reconciliation, F4 Fourier-key collision).

Expected terminal line: `status=pass`.

**Repair record carried by this page.** An earlier form of the evidence file
persisted hard-coded literals (`real_trigger: False, perturbed_trigger: True`)
in five of the eight control report rows, making the aggregate summary line a
tautology for those rows even though the per-control assertions above it were
genuine and fail-fast. The defect was named at verification and repaired: the
filed `evidence/main.py` passes the COMPUTED trigger values into all rows, and
its `report.json` is byte-identical to the pre-repair report — which
simultaneously proves the recorded literals were truthful and removes the
tautology from the persisted record.
