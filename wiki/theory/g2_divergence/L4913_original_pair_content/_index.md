---
name: theory/g2_divergence/L4913_original_pair_content
title: Exact content of a pair of original orbit rows
desc: Complete primitive content and divergent-orbit nonvanishing for dyadically weighted pairs of actual prefix rows.
tags: []
sources: []
id: L4913
statement: |
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Fix an odd
  positive integer n, and integers 1<=N_i<N_j. Write
  2^N_l*T^N_l(n)=3^s_l*n+C_l, where s_l counts the odd steps
  before N_l. Suppose O=s_j-s_i>0, and let C be the deposit of
  the actual intervening word, so C_j=3^O*C_i+2^N_i*C.
  For any integer d set d_+=max(d,0), d_-=max(-d,0),
  Delta=2^d_+-2^d_-*3^O, A=3^s_i*Delta,
  B=Delta*C_i-2^(N_i+d_-)*C, and E=A*n+B.
  Then Delta is nonzero and coprime to 3. With v3(0)=infinity,
  rho=min(s_i,v3(B))=min(s_i,v3(E)),
  gcd(A,B)=3^rho*gcd(Delta,2^(N_i+d_-)*C).
  If E is nonzero, the primitive row (A/g,B/g), g=gcd(A,B),
  has quality 2^v2(E/g)/((abs(A)+abs(B))/g)
  =2^v2(E)*3^rho*oddpart(gcd(Delta,C))/(abs(A)+abs(B)).
  If the orbit of n diverges, E is nonzero for every such pair
  and every d. Here oddpart is the positive odd part.
status: proved
tier: 0
lean: Collatz.L4913.claim
depends_on: []
created: 2026-10-28T01:05:00Z
updated: 2026-12-04T04:10:01Z
---

# Exact content of a pair of original orbit rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4913_original_pair_content/_proof|_proof]]: Primewise content accounting and the dyadic-state repetition argument for two actual original prefixes.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and self-contained. The declaration named in the `lean:`
field, `Collatz.L4913.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent examination is asserted, so the tier stays as recorded.

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content/_index|terminal-phase construction]]
uses actual continuations of rational clearing endpoints to select these
pairs without changing the original integer. The lemma accounts for all
content, including factors not explained by a literal common suffix.
It supplies no cofinal selection or lower bound on the resulting quality.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|unrestricted weight construction]]
uses the same formula without a terminal selector. It gives complete finite
weight cutoffs and joint content phases, while the source-specific unbounded
quality rate remains open.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content/evidence/_index|finite exact checks]]
reproduce original-prefix witnesses, full future-depth labels, terminal
balancing and control-map boundaries. They do not replace the proof for
all parameters.

## Roadmap

The stated pair calculation is complete at author standing. Its use toward
L528 still requires a useful quality rate on one original orbit, together
with the coverage hypotheses of the selected construction. No strictly
weaker keystone or solution of L528 is claimed.

The [proof](_proof.md) uses divergence only to exclude a repeated state.
Its section "Nonvanishing on a divergent positive orbit" ends each case
in a repeated state or in a contradiction with $O>0$. So $E$ is nonzero
whenever no state of the orbit of $n$ repeats, that is, whenever the
orbit is not eventually periodic. For an orbit of positive integers
that is the hypothesis of the statement in other words: an orbit that
repeats no state takes each value at most once, so it leaves every
finite set for good.
[[theory/models_computation/pair_trace/L6054_original_pair_content/_index|L6054 (tier 0) states the same content formula in another normalisation]]:
it weights the two rows by $2^{K_j}$ and $2^{K_i}$ with
$K_l=N_l-1+k_l$, keeps the factor $2^{\min(K_i,K_j)}$ in the content,
and states the nonvanishing for an orbit that is not eventually
periodic.
