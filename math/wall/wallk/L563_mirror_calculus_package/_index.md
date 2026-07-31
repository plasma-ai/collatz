---
name: wall/wallk/L563_mirror_calculus_package
desc: |
  L563 (mirror-calculus package): the orbit-order affine fold and
  follower class; the slack/end-deficiency identity with error
  window [0, log2(1+tau)+1] on prefix-subcritical words; the
  end-class injection and its excess-pattern repair; LD/LD-X tails
  at general c_0; the departure kernel (4/7,1/7,1/7,1/7),
  irreducibly conditional on 2-adic uniformity; a rational Gibbs
  certificate for theta* <= 0.3592. SBC is a lead, not asserted.
  Proved, tier 0; map: M_{3,c}, both signs, Syracuse block form.
tags: []
sources: []
id: L563
statement: |
  Work in the charter family M_{3,c} (odd step x -> 3x + c, even step
  x -> x/2); c = +1 is the Collatz side and c = -1 changes the affine
  carry's sign. In Syracuse block form on odd x, an ORBIT-order
  exponent word w = (a_1, ..., a_tau), a_i >= 1, lists successive exact
  valuations; A_i = sum_{h<=i} a_h, A = A_tau, and the carry is
  c_w = c sum_{i=1..tau} 3^(tau-i) 2^(A_{i-1}), so the composite
  transfer is Phi_w(x) = (3^tau x + c_w)/2^A. rep_m(u) is the least
  positive representative of a nonzero class modulo m. Then:

  (a) FOLLOWER CLASS. A positive odd x realises w with exact valuations
      and odd endpoint iff 3^tau x + c_w == 2^A (mod 2^(A+1)). That
      congruence has the single odd solution class
      r_w = rep_{2^(A+1)}(3^(-tau)(2^A - c_w)), the representative is
      itself the least positive exact follower, and the endpoint is
      x_end = (3^tau r_w + c_w)/2^A. Both signs.

  (b) SLACK / END-DEFICIENCY (SI), at c = +1. With
      delta_2 = A + 1 - log_2 r_w,
      delta_3 = tau log_2 3 + 1 - log_2(x_end + 1) and
      Q_w = c_w + 2^A - 3^tau, the exact integer identity
      2^A (x_end + 1) = 3^tau (r_w + 1) + Q_w holds, with
      Q_w = sum_i 3^(tau-i) (2^(a_i) - 2) 2^(A_{i-1}) >= 0. Hence
      delta_2 = delta_3 + eps_w, where
      eps_w = log_2(1 + Q_w/(3^tau (r_w+1))) + log_2(1 + 1/r_w),
      a SUM of two logarithms. If every prefix satisfies
      A_i <= i log_2 3 + 2, then on every exponent alphabet
      0 <= eps_w <= log_2(1 + tau) + 1. The enabling step
      Q_w <= 2 tau 3^tau is TIGHT: equality at tau = 1, a_1 = 3.

  (c) END-CLASS INJECTION (EP), at c = +1 (the displayed peel is
      sign-sensitive: on c = -1 it returns the wrong letter already at
      the one-letter word (1)). Every integer follower has
      x_end == gamma_w := c_w 2^(-A) (mod 3^tau), and gamma_w is a
      unit. On the alphabet {1,2}, gamma_w determines w at fixed tau,
      by the forced backward step that peels the LAST letter:
      a_tau = 2 if gamma_w == 1 (mod 3) and a_tau = 1 if
      gamma_w == 2 (mod 3), then gamma_{w''} = (2^(a_tau) gamma_w - 1)/3
      modulo 3^(tau-1). Injectivity fails on wider alphabets, the
      smallest collision being gamma_{(1)} = gamma_{(3)} = 2 modulo 3;
      it is repaired by adjoining the excess pattern
      e_i = (a_i - bar(a_i))/2, bar(a) = 1 for a odd and 2 for a even:
      w -> (gamma_w, (e_i)) is injective.

  (d) SLACK TAIL (LD). For binary words satisfying the c_0 = 2 prefix
      condition, #{w : delta_2(w) >= T} <= 1 + 2 (1 + tau) 3^tau 2^(-T).

  (e) DEPARTURE KERNEL (NK). Let an entry satisfy v_2(x + 1) = 2, i.e.
      x == 3 (mod 8); put e = v_2(x + 5), k = floor((e-1)/3) and, for
      k >= 1, q = (x + 5)/2^(3k+1), with departure classes L (q odd),
      X (q == 2 mod 8), x (q == 6 mod 8), S (q == 4 mod 8). CONDITIONAL
      ON the entry being 2-adically uniform on exactly the stratum
      x == 3 (mod 8), P(k >= j) = 4 * 2^(-3j) for every integer
      j >= 1 and, at every fixed k, the class law is
      (4/7, 1/7, 1/7, 1/7). The uniformity hypothesis is load-bearing
      and the law does NOT survive the displayed modulo-32
      refinements: on x == 11 (mod 32) the class is L with
      probability 1, and on x == 27 (mod 32) it is (0, 1/3, 1/3, 1/3)
      at k = 1. (No stronger irreducibility is asserted: proper
      2-adic refinements preserving the kernel exist — e.g. refining
      by the normalized odd part mod 8 halves every (k, class)
      cylinder.)

  (f) WEAK DUALITY (Gibbs). On the B = 2 block alphabet consisting of
      G with (tau, A) = (2, 3), D1(a) with (tau, A) = (1, a) for
      a >= 2, and D2(a) with (tau, A) = (2, 1 + a) for a >= 3, put
      H(p) = -sum p_b log_2 p_b, Abar(p) = sum p_b A_b and
      drift(p) = sum p_b (tau_b log_2 3 - A_b). Then
      sup { H(p)/Abar(p) : Abar(p) < infinity, drift(p) >= 0 }
      <= 449/1250 = 0.3592, certified by the rational witness
      lambda = 1997017/500000.

  (g) SLACK TAILS AT GENERAL c_0 (LD / LD-X), at c = +1. Prefix
      drift-subcriticality at c_0 (A_i <= i log_2 3 + c_0 for every i)
      gives, letterwise from (b)'s carry telescope,
      Q_w/3^tau <= tau 2^(c_0) on every exponent alphabet, and
      Q_w/3^tau <= tau 2^(c_0-1) on the binary alphabet {1,2}; hence
      eps_w <= eps_X(tau, c_0) = log_2(1 + tau 2^(c_0-1)) + 1 on every
      alphabet and eps_w <= eps(tau, c_0) = log_2(1 + tau 2^(c_0-2)) + 1
      on {1,2}. Consequently, for every real T: the binary tail
      #{w in {1,2}^tau : w subcritical(c_0), delta_2(w) >= T}
      <= 1 + 2^(tau log_2 3 + eps(tau,c_0) - T), and, on any exponent
      alphabet at fixed total excess E = sum e_i, the excess-weighted
      tail #{w : |w| = tau, sum e_i = E, w subcritical(c_0),
      delta_2(w) >= T} <= (1 + 2^(tau log_2 3 + eps_X(tau,c_0) - T))
      binom(tau+E-1, tau-1). The binary-strength bound FAILS on wider
      alphabets: for every c_0 >= 3 the word (c_0 + 1) is subcritical
      with Q_w/3 = (2^(c_0+1) - 2)/3 > 2^(c_0-1), so the one-bit
      enlargement in eps_X is load-bearing. Clause (d) is the c_0 = 2
      instance of the binary tail.

  Criterion SBC is deliberately ABSENT from this statement; it is
  recorded as a lead with its missing definitions named.
  [map: M_{3,c}; c = +1 the filed side, c = -1 the signed mirror; odd
  Syracuse block form; words in orbit order]
status: proved
tier: 0
depends_on: []
created: 2026-07-27T12:31:08Z
updated: 2026-07-31T08:33:57Z
---

# wall/wallk/L563_mirror_calculus_package

[[wall/wallk/_index|..]]

[[wall/wallk/L563_mirror_calculus_package/_proof|_proof]]:
Proof for L563: the follower congruence both directions (prefix
integrality, no even intermediate); the shifted SI identity, its
telescope and tight Q_w bound; the end-class unit and forced
backward reconstruction with excess-pattern repair; the LD tail
from the injection; the departure kernel with its irreducibility;
the Gibbs weak-duality lemma with rational certificate; and the
general-c_0 tails from letterwise carry bounds, with the
wider-alphabet failure of the binary-strength form.

[[wall/wallk/L563_mirror_calculus_package/evidence/_index|evidence/]]:
Machine evidence for L563: the follower class brute-forced over
every odd residue, both signs; the SI identity, Q_w >= 0, the
telescope, tight bound and exact epsilon window to tau = 7 over
letters 1..6; the LD tail at every threshold to tau = 16; the
general-c_0 letterwise enablers, epsilon windows and both tails
with the wider-alphabet witness family; exact departure class
counts plus the mod-32 refinement failures; and the rational Gibbs
certificate with its integer log2(3) audit.

[[wall/wallk/L563_mirror_calculus_package/leads/_index|leads/]]:
Leads of L563: the two source-package components that could not be
reconstructed as theorems, each filed with its missing definitions
named — the SBC criterion (no recoverable definition, fabrication
risk flagged on unsourced candidate constants) and the departure
chain behind clause (e)'s kernel (filed as a self-contained 2-adic
lemma until the chain exists on paper).

[[wall/wallk/L563_mirror_calculus_package/routes/_index|routes/]]: The claim's route folder: researched, actionable approaches on
the mirror-calculus package's ground — currently the published
re-base of the package's classical clauses onto their
theorem-level homes. Tier-0 by construction; one directory per
idea.

***

One affine identity, read two ways. `Phi_w(x) = (3^tau x + c_w)/2^A` reduced
modulo `2^(A+1)` says who *enters* an exponent word; reduced modulo `3^tau` it
says who *exits* it. Clauses (a)–(d) and (g) are that pair of readings and the
quantitative bridge between them; (e) and (f) are the two statistical laws the
lane's floors ride on, each stated with exactly the hypothesis it needs and no
less.

**The sign-site.** The `+1` enters through every summand of the carry `c_w`.
It is priced as `2^A - c_w` in the follower congruence, as `gamma_w` in the end
class, as `Q_w >= 0` in SI, and as the `-1` numerator correction in the backward
walk. The signed mirror replaces `c_w` by `-c_w`. No clause is sign-blind.

**Status, honestly.** Every clause of the statement carries a complete proof
in [[wall/wallk/L563_mirror_calculus_package/_proof|_proof]] and exhaustive
finite evidence; (f) additionally carries an exact rational certificate. The
standing is tier-0 author-recorded reconstruction throughout: (a) is classical
parity-vector territory (Terras; the shared tools package ships `class_word`,
the Terras bijection) and is cited, never claimed as new. One component of the
intended source package — the SBC refutation — is not here and is deliberately
outside the statement; it is recorded as a lead with its missing definitions
named, and the roadmap carries it.

**Two neighbours, cited not re-proved.** L545's counting law
`N_tau(Y) <= 2 Y^(log_3 2)` is a strictly sharper *aggregate* statement than
(d) and is the right cite for any Archimedean count; (d) is a different,
slack-indexed tail. L564 carries the exit leg's census certificates on the
binary alphabet and shares (c)'s conventions verbatim.

**Registry provenance.** The source-registry label `L339` is provenance only and
is not a claim id. L563 is a fresh filing by reconstruction; nothing here
imports a grade.

## Roadmap

- [x] Independent fresh-context adversarial verification ran
  (verify pool, lot 4): refuted-as-stated — the sign-sensitive
  telescope/peel of (b)/(c) fail on the mirror c = -1 (witness: the
  one-letter word (1), Q_w = -2), (e)'s irreducibility sentence was
  refuted by a proper kernel-preserving 2-adic refinement, and the
  departure formula needed j >= 1; repaired in place — (b), (c)'s
  peel, and (g) are scoped to c = +1, (e) claims only the displayed
  modulo-32 refinement failures with j >= 1 quantified. Clauses (a),
  (d), (f) and the plus-side content survived the independent
  attacks. The REPAIRED statement's independent re-verification has
  not run; the row stays tier 0.
- [x] LD-X at general `c_0`: filed as clause (g). The letterwise carry bound
  proves `Q_w/3^tau <= tau 2^(c_0)` on every alphabet and `tau 2^(c_0-1)` on
  the binary one; the binary-strength bound is refuted on wider alphabets by
  the witness family `(c_0 + 1)`.
- [ ] Criterion SBC: recover the definitions of the criterion, the ledger, `D`
  and `kappa`, then either file the refutation with exact integer certificates
  or record it refuted-as-unreconstructable
  ([[wall/wallk/L563_mirror_calculus_package/leads/sbc_criterion_reconstruction/_index|sbc_criterion_reconstruction]]).
- [ ] Name the departure chain that clause (e)'s classes belong to — (e) is
  filed as the self-contained 2-adic lemma, the class names kept as labels
  ([[wall/wallk/L563_mirror_calculus_package/leads/nk_departure_chain_naming/_index|nk_departure_chain_naming]]).
- [ ] Confirm or replace the `B = 2` block alphabet of clause (f) against a
  definition rather than against its saddle value.
