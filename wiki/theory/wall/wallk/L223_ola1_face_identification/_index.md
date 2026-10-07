---
name: theory/wall/wallk/L223_ola1_face_identification
desc: |
  L223 (face identification): on INTO-1 odd chains at q = 3, both
  signs, the per-step annotation v_2(v_t + 1) is exactly the 2-adic
  read of the sign-indexed object c rho_t against 3^m, via the
  suffix identity 3^m v_t + c rho_t = 2^(S_t). Certificate: a
  finite transfer table plus a letter window; uniform in depth.
  Skeptic caveat in-claim: all
  table cells sign-differ by elementary 2-adic force; real sign
  content, if any, lives in the >= 2 branch. Proved; map: charter
  M_{3,c}, Syracuse block form.
tags: []
sources: []
id: L223
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin -- the minus-sign member of the family pair), in
  Syracuse block form on odd v: v -> (3v + c)/2^e with
  e = v_2(3v + c) >= 1. For an INTO-1 odd chain
  v_0 -> ... -> v_r = 1 with word (e_0, ..., e_{r-1}) in orbit
  order, write at step t: m = r - t (remaining odd steps), suffix
  word (e_t, ..., e_{r-1}), suffix rho_t (the rho of the suffix
  word), S_t = e_t + ... + e_{r-1}. Then: (I) IDENTIFICATION: at
  every step of every realized chain, both signs, the suffix margin
  identity 3^m v_t + c rho_t = 2^(S_t) holds with rho_t odd, and
  hence v_2(v_t + 1) = v_2(2^(S_t) + D_t) with
  D_t = 3^m - c rho_t even: the per-step annotation is a pure
  2-adic read of the SIGN-INDEXED object c rho_t against 3^m, exact
  at every step. (II) CERTIFICATE: fix k >= 3 and define the finite
  transfer table T_k(a, u) = v_2((3^a - u) mod 2^k) for a in
  Z/2^(k-2), u odd in Z/2^k, with the LOUD flag value k meaning
  v_2 >= k (escalate k). With d = T_k(m mod 2^(k-2),
  c rho_t mod 2^k): if d < k and S_t != d then
  v_2(v_t + 1) = min(S_t, d); if d < k and S_t = d then
  v_2(v_t + 1) > d, exact value by the same read at larger k; if
  d = k then v_2(D_t) >= k, escalate. The index pair is computable
  from the letter window alone: rho mod 2^k is determined by the
  initial letters with cumulative exponent prefix < k (at most k
  letters) plus m mod 2^(k-2) -- a word-level fact, valid for free
  words. (III) UNIFORMITY, STRUCTURAL: neither the table nor the
  window reads r or t; one finite object serves all depths. The
  periodicities are exact: ord_{2^k}(3) = 2^(k-2) for k >= 3 and
  ord_{3^j}(2) = 2*3^(j-1). (IV) SIGN AT EXACTLY ONE POINT: c
  enters the annotation only as the index sign c rho_t; under the
  census caps 5289/5370 realized steps read a different table value
  when the index sign is flipped at fixed word data. (V) SKEPTIC
  CAVEAT, PART OF THE CLAIM: for odd x, y exactly one of
  v_2(x - y), v_2(x + y) equals 1, so 100 percent of table cells
  sign-differ by elementary 2-adic force (8192/8192 at k = 8); the
  cell-level sign-asymmetry is a forced one-bit skeleton (the same
  bookkeeping genre as the class congruence
  [[theory/wall/wallk/L186_realized_class_congruence/_index|L186]]); genuine
  sign content, if any, lives in the value distribution of the
  >= 2 branch -- which sign receives the deep valuation, and how
  deep. Any consumer of this face must read the >= 2 branch [map:
  charter family M_{3,c}, Syracuse block form; the shared tools
  package fixes the definitions].
status: proved
tier: 0
depends_on: [L185, L186]
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T21:01:36Z
---

# theory/wall/wallk/L223_ola1_face_identification

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L223_ola1_face_identification/_proof|_proof]]: Proof of L223 (face identification): the suffix margin identity by
downward induction, the annotation formula with the parity lemma,
the two exact periodicities (the 2-power tower for ord_{2^k}(3),
LTE for ord_{3^j}(2)), the word-level window lemma, the face
theorem via the ultrametric trichotomy, the sign-at-one-point
reading, and the forced one-bit-skeleton remark that is part of
the claim.

[[theory/wall/wallk/L223_ola1_face_identification/evidence/_index|evidence/]]: Machine evidence for L223: exact P2/P3 periodicities, the suffix
margin identity and annotation formula at every census step (1073
chains, 5370 steps at full caps), the face theorem through the
k = 8 transfer table with exact escalations and the loud tie
fence, the window lemma on realized suffixes and on free words
with index wrap, depth uniformity on the freshly regenerated
table, the sign-at-the-index counts (8192/8192 cells, 5289/5370
steps), and the table artifact written to output/.

***

**Significance.** This page closes the gap between two descriptions
of the same object. The per-step annotation v_2(v_t + 1) looks like
value data -- a 2-adic property of the orbit value at each step. The
identification says it is not new data at all: it is exactly the
2-adic residue face of c rho_t read against 3^m, computable from a
finite table and a bounded letter window, with no error term and no
depth parameter. For the wall program this cuts both ways. It gives
the builder side a certified, finite, depth-uniform certificate
object for the annotation ladder; and it disciplines the skeptic
side, because the sign enters the whole mechanism at exactly one
point (the index sign c rho_t), and the visible cell-level
sign-asymmetry of the table is a forced one-bit skeleton, not
discovered content. The mod-3^r face of the same identity at t = 0
is the class congruence
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186]], and the
attainment frame it reads against is
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]]. The suffix margin
identity is, in the backward-tree formalism, the tower identity (i)
of L176 at root 1 (cited corroboratively; nothing on this page
depends on it), and the residue-face coordinates it feeds
are the solenoid coordinates of
[[theory/wall/foundations/L211_solenoid_grade_blindness/_index|L211]].

**Conventions.** Charter family M_{q,c} at q = 3: odd step
x -> 3x + c, even step x -> x/2; c = +1 is the Collatz map, c = -1
the 3n-1 cousin, the minus-sign member of the +/- family pair, and
the pair convention is part of the statement. Syracuse block form on
odds: v -> (3v + c)/2^e, e = v_2(3v + c) (full extraction; e >= 1 on
odds by parity). Words in orbit order; suffix data (m, rho_t, S_t)
as in the statement. The shared tools package fixes these
definitions.

**Scope.** The theorem is proved for every realized INTO-1 odd chain
at both signs, uniformly in depth; the machine census is capped at
r <= 8, E <= 20 both signs (1073 chains: 475 at c = +1, 598 at
c = -1; 5370 steps). The tie case S_t = d is impossible at every
realized step t < r, both signs, so case 2 of the theorem is
vacuous: by Lemma 1 with m >= 1, c = +1 gives v_t < 2^(S_t)/3^m,
so v_t + 1 < 2^(S_t); c = -1 gives rho_t <= 2^(S_t - m)(3^m - 2^m),
since every letter is >= 1, so v_t <= 2^(S_t - m) and
v_t + 1 <= 2^(S_t); either way v_2(v_t + 1) <= S_t, while a tie
forces v_2(v_t + 1) > S_t. The census's zero tie steps are
therefore a consequence, not a fence. The flag path occurs exactly
once in-caps and escalates exactly. Two fences are loud. FROM-1 and
any-root analogs of the identification are not asserted, and no
other q is claimed. And the caveat (V) is part of the claim: a
consumer who reads only the one-bit skeleton (which sign differs)
has consumed bookkeeping; the >= 2 branch's value distribution is
where any genuine sign content lives. The class-shift question of
L186's door is untouched by this page.

**Area frame.** [[theory/wall/_index|The wall chapter's discipline against
mistaking bookkeeping for sign content is enforced here on the
annotation ladder: the per-step valuation is identified as a pure
2-adic read of the one-port object c rho_t, the sign enters at
exactly one point, and the in-claim caveat prices the visible
cell-level asymmetry as a forced one-bit skeleton — a consumer who
reads only the skeleton has consumed bookkeeping, and genuine sign
content lives in the >= 2 branch]].

**Standing.** Proved. Evidence green in both modes
(`evidence/main.py`): the identity and annotation formula at every
census step, the face theorem through the k = 8 table with exact
escalations, the window lemma on realized suffixes and free words
(including index wrap), depth uniformity on the freshly
regenerated table, and the sign-at-the-index counts; the k = 8
table artifact regenerates into `evidence/output/` with a semantics
header. The grade is the author's (tier 0). On 2026-10-07 the
proof's Lemma 2 range was corrected from every step t to every step
t < r, since the anchor t = r of Lemma 1 has rho_r = 0 (proof,
Lemmas 1 and 2).

## Roadmap

- [x] Proved: the identification (I), the finite-table certificate
  (II), structural depth uniformity (III), sign at exactly one
  point (IV), and the skeptic caveat (V) as part of the claim (see
  [_proof.md](_proof.md)). Tier 0 (author-recorded).
- [x] Evidence green in both modes: every census step (1073 chains,
  5370 steps), the k = 8 table with exact escalations, the window
  lemma on realized suffixes and free words, and the
  sign-at-the-index counts.
- [ ]
  [[research/wall/wallk/ola1_face_identification_l223/doors/tie_case_and_analogs/_index|tie_case_and_analogs]]
  (open): the tie case is proved but unexercised (zero in-caps occurrences);
  FROM-1/any-root and other-q analogs are unbuilt; the >= 2-branch consumer
  obligation stands.

**Next:** 1. Exercise the tie branch: construct realized tie steps
backward from 1 through the constraint
c rho_t == 3^m - 2^(S_t) mod 2^(S_t + 1) (witnesses will be large),
or prove a scarcity theorem for ties on realized chains. 2. Build
the mechanical-looking analogs the door names: the segment form of
the margin identity for FROM-1/any-root, and the q-analog of the
order lemma for other q. 3. Chase the caveat's real target: the
value distribution of the >= 2 branch -- which sign receives the
deep valuation, and how deep -- the one place genuine sign content
could live on this face.

## Research

Approaches and exploratory work concerning L223 are collected in
[[research/wall/wallk/ola1_face_identification_l223/_index|its research collection]].
