---
name: theory/g0_cycles/L719_bounded_start_position_threshold
desc: |
  L719 (bounded-start position threshold, tier 0): the crossing
  guard 6 j_nu + 150 <= K-r implies H_nu for positive first-order
  corner-band integers below 2^75, uniformly through depth 85.
  Full-profile cylinder bounds and a Haar tail estimate are
  conditional on L620(C); exclusion uses L620(B)'s provisional rule.
tags: []
sources: []
id: L719
statement: |
  Map convention: the shortcut map T(x) = x/2 for even x and
  (3x+1)/2 for odd x. Fix K = 205632218873398596256 odd steps,
  A = 325919355854421968365 halvings, Delta = 2^A - 3^K > 0,
  N = 3^K - 2^K, F = N/Delta, q = 2/3, and
  b_r = floor(F(1+q^r)). Let 1 <= r <= 200 and let x be a positive
  odd integer in (b_{r+1},b_r] with x == -1 mod 2^{r+1} and x < 2^75.
  Along its odd orbit y_0=x, y_j=(3y_{j-1}+1)/2^{a_j},
  a_j=v_2(3y_{j-1}+1), put c_j=sum_{i<=j} a_i. Its crossings
  j_1<j_2<... are the indices with a_{j_i}>1; put delta_i=a_{j_i}-1,
  D_nu=sum_{i<=nu} delta_i=c_{j_nu}-j_nu, D_0=0, and E_nu=j_nu-r.
  Define H_nu by (3/2)^{K-r} >= (2^{D_nu}-1)3^{E_nu}.
  (A) For every nu >= 1, 6j_nu+150 <= K-r implies H_nu and j_nu<K,
  including equality in the position guard. No cycle hypothesis is needed.
  (B) j_nu <= U_nu := 125((8/5)^nu-1). In particular every
  1 <= nu <= 85 satisfies the guard, since
  ceil(U_85)=27996809277222552507 and
  6 ceil(U_85)+150=167980855663335315192 < K-200.
  (C) Put alpha_nu=sum_{i<=nu} 2^{D_{i-1}}(2^{delta_i}-1)q^{E_i},
  beta_nu=2^{D_nu}-1, G(j)=2^j 3^{K-j}-2^K, and
  P_nu=sum_{i<=nu} 2^{D_{i-1}}(2^{delta_i}-1)G(j_i).
  At every crossing covered by (A), P_nu>Nq^r iff alpha_nu>1.
  Assuming L620(B)'s provisional conditional certificate, namely that
  alpha_nu>1 together with H_nu excludes x as a cycle minimum at
  this cell, alpha_nu>1 therefore suffices on this finite domain.
  (D) Assume L620(C)'s provisional law on the Haar phase
  v=(x+1)/2^{r+1}: g=v_2(v), the delta_i and the inter-crossing
  runs h_i=j_{i+1}-j_i are independent, with
  Pr(g=k)=2^{-(k+1)} for k>=0 and Pr(delta=k)=Pr(h=k)=2^{-k}
  for k>=1. For nu>=1 and an integer ell>=0, a phase residue
  cylinder modulo 2^ell fixing the full profile g, delta_1,...,delta_nu,
  h_1,...,h_{nu-1} satisfies
  E_nu+D_nu <= ell, hence j_nu <= r+ell. For a positive integer
  member satisfying the finite-domain hypotheses, r=20 and ell<=644
  give j_nu<=664 and the guard, even if nu>85. No such complete
  cylinder family or uniform modulus bound is asserted to exist.
  (E) Under the same Haar law, define sigma_nu=Pr(alpha_nu<=1) and
  tau_nu=Pr(alpha_nu<=1 or H_nu fails). For 1<=r<=200 and
  1<=nu<=85, with t=floor((K-r)/8),
  0 <= tau_nu-sigma_nu <= Pr(H_nu fails)
  <= 2*3^nu*(2/3)^t
  < 2^{1+2nu-floor(t/2)} < 2^{-10^18}.
  This is a Haar probability bound, not a finite-band count.
  No complete band exclusion, larger L369 slice or m=92 closure
  follows from these statements alone. [map: shortcut T]
status: proved
tier: 0
depends_on: [L369, L620]
created: 2026-09-12T00:43:02Z
updated: 2026-09-12T00:50:34Z
---

# theory/g0_cycles/L719_bounded_start_position_threshold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L719_bounded_start_position_threshold/_proof|_proof]]: Proof of L719: positive-orbit growth bounds imply the position
threshold including its equality case; the ones-run recurrence
gives depth 85. The firing consequence uses L620(B), while the
full-profile cylinder and Haar tail consequences assume L620(C).

***

**Significance.** The finite size of a positive starting integer supplies a
position bound absent from unrestricted Haar profiles. Under the displayed
guard, L620's threshold event H_nu is automatic. The depth-85 result is a
consequence of the position form; it does not limit the latter to depth 85.
L369's certified first band edge is
`b_1=18725002818488368762169<2^75`, so the starting-size bound covers all the
bands in the statement.

**Standing.** Proved, tier 0, author-recorded. The actual-orbit position and
depth arguments and the algebraic comparison in (C) are given in
[_proof.md](_proof.md). The exclusion consequence assumes L620(B)'s
conditional certificate. The cylinder and Haar consequences assume L620(C)'s
phase law; they do not certify that provisional premise. L620's repaired
whole statement remains without an independent audit. No independent
whole-statement verification or Lean warrant is asserted for L719.

**Dependency roles.**
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 supplies the certified
corner cell and band bounds, with its ones-run identity reproduced in the
proof]].
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620 supplies
the provisional certificate (B) and Haar phase law (C), used only under the
explicit hypotheses of the corresponding consequences]].

**Finite scope.** A cylinder must fix every component of the stated profile.
A measured average description cost does not establish that property or a
uniform upper bound on ell. The example at `r=20`, `ell<=644` is an
implication for an actual such cylinder, not its construction. Neither the
threshold bound nor the small Haar tail supplies finite endpoint counts or
an empty residual. Those obligations remain in
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|the corner programme's
finite-cylinder and coverage analysis]].

**Provenance.** This claim retains the bounded-start supplement and its
conditional consequences from
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|the corner programme's
position-threshold calculation]], as recorded at source revision
`8d714493ec1b39b6ef10576bd7e7ed0a4fa5709e`, in the section
"A bounded-start supplement". The proof and all exact constants needed here
are retained locally; no private replay record is a premise.

**How to verify.** Read [_proof.md](_proof.md), including the use of positivity,
the proper-prefix implication, and the equality case. The numerical depth and
Haar bounds reduce to the exact integer inequalities displayed there. They
require no candidate enumeration or orbit scan. The proof is the evidence;
no finite sample is substituted for its universal implications.

## Roadmap

The stated finite-domain implications and conditional consequences are
proved at tier 0. Independent whole-statement verification remains open.
Applications beyond the guard need a justified position bound; full-band
applications also need finite cylinder counts and sound coverage of their
residual. These are application obligations, not conclusions of this claim.
