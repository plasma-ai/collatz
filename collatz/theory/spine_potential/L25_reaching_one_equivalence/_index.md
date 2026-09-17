---
name: theory/spine_potential/L25_reaching_one_equivalence
desc: |
  L25 (map bridges): reaching 1 is equivalent across the charter map
  C, the shortcut map T, and the Syracuse odd-to-odd map Syr; hence a
  windowed-descent certificate for T or Syr proves the charter
  conjecture. Proved; map: C/T/Syr.
tags: []
sources: []
id: L25
statement: |
  With C(n) = n/2 for even n and 3n+1 for odd n; T(n) = n/2 for even
  n and (3n+1)/2 for odd n; Syr(n) = (3n+1)/2^{v(n)} for odd n, where
  v(n) = v2(3n+1); and odd(n) = n / 2^{v2(n)}: for every integer
  n >= 1 the following are equivalent: (i) the C-orbit of n contains
  1; (ii) the T-orbit of n contains 1; (iii) the Syr-orbit of odd(n)
  contains 1. Corollary (certificate transfer): if (W, Phi, m)
  satisfies the hypothesis of L24 for (S, F, t) = (Z_{>=1}, T, 1) or
  (odd Z_{>=1}, Syr, 1), then every C-orbit on Z_{>=1} reaches 1.
  [map: C/T/Syr]
status: proved
tier: 2
lean: Collatz.L25.claim
depends_on: [L24]
created: 2026-07-23T11:43:30Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L25_reaching_one_equivalence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L25_reaching_one_equivalence/_proof|_proof]]: Proof of L25: step-fusing identities between C, T, Syr, four orbit
implications (two inclusions, two strong inductions on the step
count of the assumed reaching orbit), and the certificate-transfer
corollary via L24.

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/_index|evidence/]]: Machine evidence for L25: step-fusing identities and the induction
micro-claim exhaustively to a bound, and a three-way reach-1
witness (each of C, T, and Syr reaches 1) with honest horizons.

***

**Significance.** The equivalences are elementary and folklore in substance;
they are proved here in full because every bridge is load-bearing: any
certificate this area ever produces will be stated for T or Syr, and this
page is the sanctioned crossing to the charter statement. Step counts, cycle
lengths, and stopping-time constants are NOT comparable across the three
maps -- only the reaching-1 predicate transfers, and exactly that transfer is
what is proved. No novelty is claimed.

**How to verify.** [_proof.md](_proof.md) proves the step-fusing identities
(T = C on evens, T = C.C on odds, Syr = T^{v}, odd(n) = T^{v2(n)}(n)) and the
four orbit implications -- two orbit inclusions, two strong inductions on the
step count of the assumed reaching orbit; the inductions never assume
unproved termination. `evidence/main.py` machine-checks the fusing
identities and the induction micro-claims exhaustively to a bound and runs
a three-way reach-1 witness with honest horizons.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); the certificate-transfer corollary composes with
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]], whose schema it
instantiates at (Z_{>=1}, T, 1) and (odd Z_{>=1}, Syr, 1). The claim holds
at tier 2: an independent fresh-context refutation campaign -- re-derivation
of both inductions, identity fuzzing far beyond the evidence bounds,
step-count bookkeeping laws, and a high-valuation corner family -- failed to
refute it, and surfaced only precision repairs absorbed into the proof
page's case split and remark guard. The declaration named in the `lean:`
field exists in the Lean corpus (the statement is the conjunction of the
named parts `equivalenceCT`, `equivalenceTSyr`, `transferT`, `transferSyr`
in the claim folder's `Statement.lean`, with the two transfer arms stated
through L24's schema hypothesis at the two named instantiations), passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide), and renders the whole statement faithfully, confirmed by a
non-author statement audit. No record of that statement audit (revision,
scope, verdict) is retained in this repository; the tier rests on this
card's assertion until a record is filed under `evidence/verify/` or the
tier is revised.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim in the interface stratum: the map bridges fixing
the area's C/T/Syr conventions, and the sanctioned crossing every
certificate takes to the charter statement]].

## Roadmap

Closed -- nothing open; elementary bridges proved in full, with no doors
and nothing outstanding on the card.

- [x] Proved by the self-contained argument in [_proof.md](_proof.md);
  the certificate-transfer corollary composes with
  [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] at its two
  named instantiations.
- [x] Holding at tier 2 -- the kernel declaration `Collatz.L25.claim`
  passes the axiom audit and renders the whole statement faithfully,
  confirmed by a non-author statement audit. No record of that statement
  audit (revision, scope, verdict) is retained in this repository; the
  tier rests on this card's assertion until a record is filed under
  `evidence/verify/` or the tier is revised.
- [x] The campaign's precision repairs are disclosed and absorbed into
  the proof page's case split and remark guard.
