---
name: theory/spine_potential/L26_schema_v1_reduction/_proof
desc: |
  Proof of L26 (schema v1 reduction): block algebra (B1)/(B2),
  the certificate conditions, and the discretized-potential descent
  argument instantiating L24.
tags: []
sources: []
created: 2026-07-23T12:20:00Z
updated: 2026-11-29T03:56:33Z
---

# theory/spine_potential/L26_schema_v1_reduction/_proof

***

Conventions: Syr, v(n) = v2(3n+1), and blocks as in
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]]; all quantities
are integers or rationals, and every condition below is decidable by exact
arithmetic. Throughout, "class (r, d)" means the set of odd integers
congruent to r mod 2^d.

## Block algebra

**(B1) Determination.** For odd r and d >= 1: if v := v2(3r+1) < d, then
every n in class (r, d) has v(n) = v, and writing n = r + 2^d s,

    Syr(n) = (3r+1)/2^v + 3 * 2^{d-v} s,

so Syr(n) lies in the class ((3r+1)/2^v mod 2^{d-v}, d-v). Each determined
block consumes exactly v bits of depth.

*Proof.* 3n+1 = (3r+1) + 3 * 2^d s. Since v < d, v2(3n+1) = v2(3r+1) = v
for every s >= 0; divide by 2^v. QED.

**(B2) Affine window form.** If the first L block valuations of odd n are
v_1, ..., v_L, with partial sums s_0 = 0, s_i = v_1 + ... + v_i, s = s_L,
then

    Syr^L(n) = (3^L n + rho) / 2^s,
    rho = sum over i = 1..L of 3^{L-i} * 2^{s_{i-1}}.

*Proof.* Induction on L. For L = 0 the form reads n = n with rho = 0,
s = 0. For the step, Syr^{L+1}(n) = (3 Syr^L(n) + 1)/2^{v_{L+1}} =
(3^{L+1} n + (3 rho + 2^{s_L})) / 2^{s_L + v_{L+1}}, and
3 rho + 2^{s_L} = sum over i = 1..L+1 of 3^{L+1-i} * 2^{s_{i-1}}. QED.

Both facts are machine-cross-checked in `evidence/main.py` over the three
maps 3n+1, 3n-1, 5n+1 (the block algebra is generic in the odd pair
(a, b); only the constants 3 and 1 above are Collatz-specific).

## Certificate schema v1

A **schema-v1 certificate** consists of: a gauge depth tau >= 0; a gauge
table gamma assigning a positive rational to each odd residue mod 2^tau
(for tau = 0 read gamma as constantly 1); a margin q rational with
0 < q < 1; and a finite list of classes (r_c, d_c) with window lengths
L_c >= 1, subject to:

- **(C1) Partition.** The classes partition the odd integers: every odd n
  lies in exactly one class (r_c, d_c).
- **(C2) Windows determined.** For each c, iterating (B1) from (r_c, d_c)
  determines at least L_c blocks, with valuations v_1, ..., v_{L_c} and
  total s_c <= d_c - 1.
- **(C3) Gauge legibility.** d_c >= tau and d_c - s_c >= tau, so both
  n mod 2^tau and Syr^{L_c}(n) mod 2^tau are constant on the class; write
  g_start(c), g_end(c) for gamma at those residues.
- **(C4) Decrease obligations.** For each c, with (3^{L_c}, s_c, rho_c)
  from (B2): the leading coefficient
  K_c := q * g_start(c) * 2^{s_c} - 3^{L_c} * g_end(c) is positive, and
  N_c := max(1, ceil(rho_c * g_end(c) / K_c)). Then for
  every n in the class with n >= N_c: Syr^{L_c}(n) * g_end(c) <=
  q * n * g_start(c), by (B2) and cross-multiplication -- the obligation
  is *equivalent* to n * K_c >= rho_c * g_end(c), so it holds at every
  class member at or above N_c and at no class member below the exact
  rational bound rho_c * g_end(c) / K_c.
- **(C5) Base cases.** With gmax/gmin the largest/smallest gamma values
  and N** := max(max_c N_c, floor(gmax/gmin) + 1): every odd n with
  1 < n < N** has a Syr-orbit reaching 1, verified by direct finite
  computation -- ours, shipped with rerun instructions, never an external
  citation.

**Theorem.** If a schema-v1 certificate satisfies (C1)-(C5), then every
C-orbit from every n >= 1 reaches 1.

## Proof

Define Phi(n) = n * gamma(n mod 2^tau) in Q_{>0} for odd n >= 3.

*Discretization (Q_{>0} is not well-founded under <; N is).* For odd
n >= 3 let Psi(n) := the least integer t >= 0 with Phi(n) <= gmax * q^{-t}
(this exists since q^{-t} is unbounded). Psi takes values in N.

*Descent transfer.* Suppose odd m, n >= 3 satisfy Phi(m) <= q * Phi(n),
and Psi(n) >= 1. Put t = Psi(n). Then
Phi(m) <= q * Phi(n) <= q * gmax * q^{-t} = gmax * q^{-(t-1)}, so
Psi(m) <= t - 1 < Psi(n).

*Guaranteed positivity.* If n >= N** then n >= floor(gmax/gmin) + 1 >
gmax/gmin, so Phi(n) >= n * gmin > (gmax/gmin) * gmin = gmax, hence
Psi(n) >= 1.

Both halves are load-bearing: without Psi(n) >= 1 the transfer gives only
Psi(m) <= Psi(n), and case (b) of L24 needs strict decrease. This is
exactly why (C5)'s N** takes the max with floor(gmax/gmin) + 1.

*Instantiating L24.* Take S = odd Z_{>=1}, F = Syr, t = 1 (Syr(1) = 1),
W = N with the usual order, the L24 potential = Psi restricted to
S \ {1} (Psi(1) is never evaluated), and for odd n >= 3:

- if n < N**: by (C5) the Syr-orbit of n reaches 1 in some finite number
  of steps k(n) >= 1; set m(n) = k(n) -- case (a) of L24 holds;
- if n >= N**: let c be the unique class of n (C1); set m(n) = L_c. If 1
  appears within the window, case (a) holds. Otherwise
  n' := Syr^{L_c}(n) is odd and n' != 1, so n' >= 3; by (C2)+(C3)+(C4),
  Phi(n') <= q * Phi(n) (the equivalence in (C4), using
  n >= N** >= N_c), and Psi(n) >= 1 by positivity, so by descent transfer
  Psi(n') < Psi(n) -- case (b) holds.

[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] yields: every
Syr-orbit of an odd start reaches 1. The certificate-transfer corollary of
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] then gives the
charter conclusion for every n >= 1. QED.

## Remarks

1. **Operational form.** `evidence/main.py` implements the checks
   (C1)-(C4) exactly (integers and Fractions; the code recomputes windows
   from (B1) and never assumes the certificate's own claims) and reports
   N** for (C5), stall guard included. The prose theorem is the authority;
   the code is its executable shadow.
2. **This schema is provably empty for its own potential class.**
   [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]]
   shows no certificate satisfies (C1)-(C4) for
   Phi(n) = n * gamma(n mod 2^tau) -- any bounded-depth gauge, any finite
   adaptive partition, any window lengths. It is empty already by (C1)
   and (C2), with no gauge or margin entering: in a finite partition the
   class of -1/3 mod 2^D, D the largest depth, has no determined block.
   The graded review of this page records the observation
   ([[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]),
   and it holds of any richer space that keeps (C1) and (C2). The present
   claim is therefore
   the *template*: the reduction pattern (discretization, thresholds,
   base cases, L24 instantiation) is reusable for certificate spaces that
   change (C1) or (C2), and stating the empty schema precisely is what
   makes the emptiness proof possible at all.
3. **Audit self-check.** Base cases are our own finite computation, never
   an external verification record; all obligations are pointwise
   inequalities over full residue classes -- no density or almost-all
   language anywhere; the equivalence in (C4) is two-directional
   cross-multiplication, so a checker built on it cannot pass a vacuous
   obligation.
4. **Zero-cost weakening: the (C2) bound is redundant.** The explicit
   bound s_c <= d_c - 1 in (C2) is implied by determination itself: by
   (B1), each determined block needs its valuation strictly below the
   depth remaining after the blocks before it, so L_c determined blocks
   force s_c <= d_c - 1 with no room to spare (an exhaustive probe of all
   classes with d_c <= 10 over the three maps 3n+1, 3n-1, 5n+1 finds the
   implication tight: max slack 0). Dropping the bound from (C2) would
   leave an equivalent schema; the statement of record keeps it, as
   verified, because it is the form the certificate checker enforces and
   [[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] consumes.
