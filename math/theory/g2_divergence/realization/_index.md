---
name: theory/g2_divergence/realization
desc: |
  Realization barriers: windowed-subtree, shunt-ray, and level-2/3
  density barriers, and the joint involution tying one negation
  symmetry across three formalisms.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113_level3_density_barrier/]]: L113 (level-3 density barrier + model projection): steering
rigidity at k = 3 (3 lifts per available class, sharing their
residue mod 9), exhaustive 19683-schedule sweep both signs with
exact Perron certificates (clean bound 863/1000), the R1-exact
witness M*_3(-1) at root size 350478, the barrier 3881/10000 <=
gamma*_3 <= 1 + log2(863/1000) < 7875/10000 (+1 by L16
transport), Lemma P projection making model-barriers monotone,
and the rising-freedom stratification. Proved; map: T_eps
shortcut.

[[theory/g2_divergence/realization/L131_joint_involution_statement/_index|L131_joint_involution_statement/]]: L131 (joint involution statement): one negation involution, three
formalisms -- L16's backward class negation, the forward state
transport phi(A, u) = (A, A - u), and the chain-constant form
c -> -c proved here. Count identity at every depth; mod-2^j
deviations obey a one-point boundary law whose cells are window
congruences on chain data; the 12-cell table (l <= 22, j <= 8,
all Delta = +1) derived in all three formalisms; L106's
trichotomy predicts the m = 5 sign flip. Proved; map: Terras.

[[theory/g2_divergence/realization/L87_full_window_subtree/_index|L87_full_window_subtree/]]: L87 (windowed full-window subtree): W_h keeps children t = 1..3^h
of every unit -- a stationary exact subsystem of Anc(1) with full
windows (zero boundary), exact type counts, strict expansion,
and an exact counting recursion; the pairing obstruction (level-j
window maps need u mod 3^(j+1) -- the 3-adic tower survives full
windows); certified bracket theta(W_1) in [3/20, 2/5]: stationary
fixed-window exactness is sub-density. Proved; map: charter
C(n) = n/2, 3n+1.

[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88_shunt_ray_realization/]]: L88 (shunt-ray realization): an explicit synthetic level-1 element
model of the congruence-counting axioms (i)-(vii), both signs, with
total count Theta((log x)^2) -- level-1 congruence counting
certifies no growth, no density, no co-completeness, and
gamma-model_1 = gamma*_1 = 0. Home of the element-model spec
(Definition R1) and the realization gap ledger; the class-blind
local cap (viii) kills the witness, so the enriched question
stays open. Proved; map: T_eps (3n+-1) shortcut.

[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89_level2_density_barrier/]]: L89 (level-2 density barrier): steering rigidity (level-2 models
steer lifts, never prune -- pruned subtrees like the windowed W_h
are non-models), the explicit stationary witness M* (schedule
sigma* = {1->4, 4->0, 7->2}, root size 907, exact Perron
certificate rho <= 191/250), and the barrier 283/1000 <= gamma*_2
<= log2(191/125) < 0.6118: level-2 congruence counting cannot
certify positive density. Both signs via L16 certificate transfer.
Proved; map: T_eps (3n+-1) shortcut.

***

The realization family collects the barriers on realizing
favorable congruence data as actual orbits: the windowed-subtree
and shunt-ray barriers, the level-2/3 density barriers, and the
joint involution -- one negation symmetry, three formalisms.
