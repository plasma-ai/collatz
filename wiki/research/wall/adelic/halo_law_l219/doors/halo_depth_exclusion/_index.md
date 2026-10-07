---
name: research/wall/adelic/halo_law_l219/doors/halo_depth_exclusion
desc: |
  Walled door: decide cycle existence from halo data — the
  word-computable 2-adic residues r_s(V) = x_d(V) mod 2^s and the
  window-distance functional they determine — truncated at any
  fixed depth. The wall is depth blindness, proved here: for every
  s, explicit window pairs have IDENTICAL depth-s halo packages and
  opposite truth (one window holds the word's fixed point, the other
  does not), so no functional of depth-s halo data decides; the
  decisive depth is exactly the rigidity threshold, and reaching it
  re-poses the original problem.
tags: []
sources: []
status: walled
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T21:04:40Z
---

# research/wall/adelic/halo_law_l219/doors/halo_depth_exclusion

[[research/wall/adelic/halo_law_l219/doors/_index|..]]

***

**The approach.** The halo law makes the 2-adic neighborhood of
every candidate word fully computable: the depth-s halo residue
r_s(V) = x_d(V) mod 2^s is word-computable (at s <= A with no
division by Delta at all, via r_A = -d C(V) 3^{-k} mod 2^A of Lemma
R), and for a window integer set S the distance functional

    ell_max(V) = max_{n in S} ell(W(n), V^infinity)
               = max_{n in S} v2(Delta(V) n - d C(V))

is the exact 2-adic distance from the window to the candidate fixed
point. The door is: compute halos to some feasible depth and decide
cycle existence — exclude words whose halo stays far from the
window, and win.

**What the halo data does give (the window-distance formula).** For
the window S = [1, 2^b - 1] the functional is closed-form in the
bits of x = x_d(V). Write r_b = x mod 2^b. If r_b = 0 then
ell_max(V) = b - 1 (best achievable: n = 2^{b-1}). If r_b != 0 then
ell_max(V) = b + t, where t is the length of the zero-run of the
bits of x starting at bit b (achieved by n = r_b; t is infinite iff
x = r_b is itself a window integer — a cycle element). Two floors
follow. Every word has ell_max >= b - 1: agreement to depth
about the window's bit size is unconditional and decision-free (for
a general window (X_0, x_max), every word reaches agreement
floor(log2(x_max - X_0)) with some window integer, because an
interval that long meets every residue class). And beyond the
window's bit size the functional is exactly "count leading zeros of
x above bit b" — halo depth beyond b interrogates one new bit of
x_d(V) per letter.

**The wall (Proposition O: depth blindness).** No functional of
depth-s halo data decides cycle presence, for any fixed s. Witness,
twin d = -1: let V be the 11-letter word of the realized cycle
element 17 (so x_{-1}(V) = 17 exactly). For every s >= 7 the window
sets {17} and {17 + 2^s} have IDENTICAL depth-s halo packages —
17 + 2^s == 17 (mod 2^s), so every depth-s residue comparison,
truncated agreement, and distance value coincides — yet 17 is the
cycle element x_{-1}(V) and 17 + 2^s is not x_{-1}(V) (its agreement
with V^infinity is exactly s, finite, by the halo law). Twin d = +1:
the 2-letter word V = (1, 0) of the cycle element 1 gives the same
package identity for {1} versus {1 + 2^s}. The blindness is sharp:
at depth ell* = log2(|Delta(V)| x_max) + O(1) the package does
contain the answer — that is exactly the rigidity threshold of
[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]] — but
certifying agreement to that depth for a window integer is the
original integrality problem, not a shortcut to it. The circularity
is quantitative at the wedge corner (exponents (K, A) = (q', p'),
window (2^71 - 1, 2^99.80)): the decision-free floor gives ~99
letters, the rigidity threshold adds ~27 more past one period, and
the period is A = p' ~ 3.26e20 letters — the two jaws of the pincer
cover a fraction ~4e-19 of the word; the entire middle of the word
receives ZERO 2-adic constraint from window data, because Delta(V)
is a 2-adic unit and the integrality obligation lives at its odd
primes.

**Failed forcing attempts recorded on the wall.**

- *High-bit pinning by word statistics.* At (A, k) = (24, 15), the
  3600 words sharing one fixed run multiset (one-runs 5, 4, 3, 2, 1;
  zero-runs 3, 2, 2, 1, 1, in all orders, each word opening with a
  one-run) produce 3600 DISTINCT
  residues mod 2^24 whose top-6-bit classes hit all 64 values
  near-uniformly (maximum class load 72 against uniform expectation
  56.25): no run-multiset invariant pins high bits of the halo.
- *Low-bit statistical bias.* Any claim that candidate residues
  avoid or favor low-bit patterns is refuted at once by Lemma R's
  bijection: per length-A word space the residues mod 2^A are
  EXACTLY the full residue space, once each.

**Dictionary note.** The virtual fixed point of the all-ones word is
x_d(1^A) = -d for every A (and in the limit, the word 1^infinity):
the classical climb potential v2(y + d) is the halo law read at that
fixed point — the halo frame contains the elementary 2-adic
observables as special cases.

**What survives the wall.** The halo computes everything 2-adic and decides
nothing by itself; the residual lever is growth-type input about the bits of
x_d(V) ABOVE the window — the g(A) zero-run target on L221's open
[[research/wall/adelic/deep_agreement_rigidity_l221/doors/wild_places_obstruction/_index|wild-places
frontier door]], which states exactly what a decisive bit-growth statement must
supply and what it must consume (non-halo input and the sign of Delta).
