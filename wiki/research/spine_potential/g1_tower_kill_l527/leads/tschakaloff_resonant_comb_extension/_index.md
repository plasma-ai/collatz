---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension
desc: |
  The specialized 2-adic Tschakaloff lemma of
  tschakaloff_ramp_seed_irrationality applies verbatim to a strictly
  larger non-AP DIV*-and-H1 family -- the resonant combs (one AP deep
  track, constant fillers, periodic gaps), whose seed collapses to one
  Tschakaloff value; includes the deep/shallow witness shape. A companion
  rigidity dichotomy locates the collapse boundary: one value iff
  eventually a resonant comb; finite form iff quasi-linear depths +
  periodic gaps; otherwise impossible. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T22:22:46Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/evidence/_index|evidence/]]: Exact 2-adic probe (all arithmetic mod 2^2048, integers only): the
schedule-free node identity (N) on five schedule families; three
resonant-comb instances (schedule R, a p=3 comb, the deep/shallow
witness shape) collapsed end-to-end against the raw per-one series with
q-difference merge and a coefficient-mutation control; two resistance
exhibits (ratio-of-ratios escape; Mersenne prime-support escape); the
non-resonant two-slope exact finite form. main.py exits 0 with ALL
CHECKS PASSED.

***

## The statement (two legs, tier 0)

Notation as on [[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]:
word w = prod_i 1^{d_i} 0^{g_i}; nu(w) = -sum_{k: w_k=1} 2^k 3^{-O_{k+1}}
in Z_2; T_q(z) = sum_j z^j q^{-j(j-1)/2}.

**The schedule-free node identity.** For EVERY block schedule, telescoping
each 1-run gives, with w_i = sum_{t<=i} d_t, G_i = sum_{t<i} g_t,
u_i = w_i + G_i:

    nu(w) = -1 - sum_i (2^{g_i} - 1) * 2^{u_i} 3^{-w_i}.            (N)

The regrouping half of any collapse never breaks; the whole question is
whether the node sequence is a q-ladder. The +1 sites are the ramp card's
own: the telescope boundary -1 and one Mersenne carry 2^{g_i} - 1 per
zero-run (the same carry object as THEOREM U's hop term; L379, tier 1
read live, fenced to the hop identity). Published footprint of (N):
Rozier's one-term-per-anchor-exit series -- citation ground, no novelty.

**Leg A (comb extension -- candidate).** Fix period p >= 1, deep position
e* in {0..p-1}, a, b >= 1, filler depths delta_e >= 1 (delta_{e*} = b),
periodic gaps g_e >= 1. The word with d_{pj+e} = delta_e + 2aj[e = e*]
lies in DIV*-and-H1 (positional criteria of L577, tier 0 read live), and
one application of the q-difference relation T(z_pre) = 1 + z_pre
T(z_post) collapses (N) to

    nu = -(1 + S_pre) - [z_pre S_pre + S_post] * T_{(3/2)^{2a}}(z_post),
    S_pre = sum_{e<e*} C_e,  S_post = sum_{e>=e*} C_e,
    z_pre = 2^{S_g + Sd} 3^{-Sd},  z_post = z_pre (2/3)^{2a},      (COMB)

with C_e = (2^{g_e} - 1) 2^{P_e + Gamma_e} 3^{-P_e} the per-track
constants (S_g, Sd the per-period gap and depth sums). Here
q = 3^{2a}/2^{2a} is the specialized lemma's exact stated shape and
v_2(z_post) > 0, so the lemma applies VERBATIM: nu(w) is irrational for
every comb word and every eventual shift-agreement (tail transport
unchanged) -- conditional on the shared specialized lemma and this
candidate extension's bookkeeping, with zero new analytic input. The
ramp page records the base derivation's survived independent cycles;
those do not establish an independent warrant for this extension.
p = 1 reproduces the ramp card's boxed collapse; the family strictly contains it and is
not eventually-AP for p >= 2. The standard deep/shallow H1 witness shape
(deep 2k+3 / shallow 1, gaps 1) is the deep-first instance:
nu = -1 - (8/27 + 32/81) T_{9/4}(2^8/3^6).

**Leg B (ladder rigidity dichotomy -- candidate classification).** Over
block schedules with d_i -> infinity in DIV*-and-H1, structured collapse
(finite AP-partition of block indices, termwise rational-parameter
ladders, merges only by the q-difference relation; run-splits void by
zero Mersenne weight): (i) to ONE Tschakaloff value iff eventually a
resonant comb; (ii) to a finite Q-linear form in values of one
T_{(3/2)^{2s}} iff eventually quasi-linear depths + eventually periodic
gaps; (iii) otherwise impossible, along exactly two axes -- exponent
stationarity (the ratio-of-ratios identity n_{i+1} n_{i-1}/n_i^2
constant fails: geometric rays give escaping exponents 3,5,7,11,16,24,
36,54; Fibonacci depths fail self-similarly and produce an exact
two-variable Mahler system H(x,y) = x^{F_4} y^{F_5} + 2 H(y, xy), the
2-adic Hecke-Mahler genre) and Mersenne unit/support (2^g - 1 is a power
of 3 iff g in {1,2}; Bang/Zsigmondy primitive divisors kill termwise
identification AND every finite-AP-partition fallback for unbounded
non-constant gap schedules). Value-level coincidences outside structured
regrouping are not excluded -- and are useless to the approximant
machine, which needs the structure.

## What this gives L527

The integrality address's inhabited family widens before the family is
even recorded as a claim: the quasi-linear stratum's missing input is
named (2-adic linear independence of same-q Tschakaloff values in
distinct Q^Z-cosets -- a load-bearing dependency rather than a novelty
question; the ramp lead's retrieval census records the
Amou/Matala-aho/Vaananen window as negative coverage at the pair (3, 2),
so that print does not supply it), the geometric
stratum's missing input is the 2-adic Hecke-Mahler program, and effort
on making Tschakaloff algebra cross stratum 3 is fenced off with the two
failure axes exhibited. Ghost/twin:
leg A quantifies over integer realizations (ghost-immune) and transports
verbatim to the twin (nu^- = -nu, linear in (N)); its conclusion is
divergence-side. Leg B is supply-class classification, ghost-admitting
by design. Kernel note: the identity legs are finitary and
machine-checkable; the irrationality lemma bottoms out in the integer
certificate 3^89 < 2^144, as on the ramp card.

## What would sharpen this

(1) The evidence battery at scale: the (p, a, b, delta, g) grid with
p <= 3, entries <= 3, per-track ladder exactness + the z_pre/z_post
resonance + (COMB) against the raw series mod 2^4096, coefficient
mutations, positional DIV*/H1 checks on 20k-letter prefixes. (2) The one
non-machine leg of A: finite quadratic score bookkeeping that deep comb
anchors are eventually pd with clearance -> infinity for ALL parameters;
plus leg B's resonance converse (partial-slope-sum divisibility iff one
slope track). Independent review of the extension remains outstanding.
G1 sketches may use leg A's irrationality provisionally with its
dependencies and candidate standing explicit; reuse does not itself
trigger review. Commission review when pivotal uncertainty plainly
threatens substantial wasted downstream effort. Odd per-period exponent
sums (q = 3^e/2^e, e odd) are excluded as stated -- the e-uniform
extension requires its own argument and disclosed standing, never an
assumed enlargement of this statement.

## Scope note on leg B's boundary

Leg B's dichotomy fence concerns its own structured-collapse regrouping
notion (finite AP-partitions of the block index set). The Mersenne WEIGHT
term-split at arithmetic gap schedules is a different move that crosses
that boundary legally — two theta ladders at the same modulus
3^c/2^{c+h} — and the growing-gap corridor result
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the ramp lead's growing-gap two-value extension]])
is the witness that the "crossing stratum 3 is fenced off" practical
fence was too wide. Leg B's "(iii) impossible" verdict about
its own collapse notion is NOT contradicted.
