---
name: theory/g1_tower/L3597_positive_group_clock_span
desc: Positive ordered carry groups pay their clock spans, even when the original source joins tolls; a diffuse bounded partition needs a large common outside factor.
tags: []
sources: []
id: L3597
statement: |
  Put out(z)=z/(2^v2(z) 3^v3(z)) for positive integers z.
  Let m>=1, t_0=3^p_0 C_0 and t_i=2^b_i 3^p_i C_i for 1<=i<=m,
  with C_i positive and coprime to six, 0=b_1<...<b_m<N,
  p_0>...>p_m>=0, v2(sum_(i<j)t_i)=b_j for 1<=j<=m,
  and v2(Z)=N for Z=sum_(i=0..m)t_i. For any partition into R>=2
  nonempty groups with positive sums G, let g=gcd(G), g*=out(g),
  H=Z/g, W=out(Z/g) product_G out(G/g), and Phi=log2(H/W).
  Let D_k be the sum of the k largest internal gaps b_(i+1)-b_i,
  with D_0=0 and missing gaps counted as zero. Then
  Phi<=N-b_m+D_(R-2)+R log2(g*).
  If t_0 is a singleton group and r=R-1, then
  Phi<=N-b_m+D_(r-1)+r log2(C_0).
  If G_0 is the source group and p_s=v3(G_0), then exactly
  H/W=(Z/G_0)3^(p_s-p_m)/[out(Z/g) product_(G not source)out(G/g)]
     <=(Z/t_0)3^(p_s-p_m).
  If the source group contains t_m, let I be the gcd of out(G) over
  the other groups and B=Z/2^N. Then
  H/W <= (Z/t_0)(g*)^R/[out(B) product_(G not source)out(G)]
      <= (Z/t_0)(g*)^2/[out(B) I] <= Z/t_0.
  Consequently, if h_N=max(N-b_m,max internal gaps)=o(N), taking an empty
  internal maximum as zero, fixed R
  and Phi>=delta N-O(1), delta>0, require
  log2(g*)>=delta N/R-(1-1/R)h_N-O(1). A bounded singleton C_0 cannot
  retain such a linear Phi at fixed R on that mesh. For R=2 the
  general bound is Phi<=N-b_m+2 log2(g*), with no internal-gap term.
status: proved
tier: 0
lean: Collatz.L3597.claim
depends_on: []
created: 2026-10-27T10:20:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g1_tower/L3597_positive_group_clock_span

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3597_positive_group_clock_span/_proof|_proof]]: Exact prefix valuations identify the common dyadic factor; positivity and interval coverage pay every remaining group span.

[[theory/g1_tower/L3597_positive_group_clock_span/evidence/_index|evidence/]]: Exact exhaustive partitions of fifteen finite integer reset chains retain source absorption, clock spans and full primitive gcd costs.

***

**Standing.** Author-recorded proof, tier 0. The
[complete argument](_proof.md) is elementary and conditional on the exact
ordered integer and prefix-valuation hypotheses. It has not received an
independent whole-statement review. The declaration named in the `lean:`
field, `Collatz.L3597.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. It does not prove L527
or assert that every H1 normalized clock mesh is diffuse.

**Scope.** The groups may be nonconsecutive and the source may join tolls.
The common outside factor remains in the first bound. For example, an actual
finite chain from seed 31 has source outside part one and a two-group common
outside divisor five; it refutes dropping that factor when the source joins
tolls. The proof and evidence retain the exact original integer and every
prefix in these finite controls.

A source group containing the final toll has gain at most Z/t_0,
regardless of the common gcd or the number of groups. When Z/t_0 is the
complete real carry ratio on a divergent positive integer prefix, its
logarithm is sublinear in the clock. Such a group cannot preserve a
positive linear Phi. A source group ending earlier pays its exact remaining
phase p_s-p_m and all the displayed primitive outside factors.

The [[research/spine_potential/g1_tower_kill_l527/linear_loss_strength/_index|actual-chain loss argument needs a uniform arithmetic supplier beyond fixed dimension]].
This result constrains a proposed bounded-dimensional positive grouping of
an ordered carry row; it does not furnish that supplier. In particular,
[[theory/g1_tower/L1461_odd_carry_root_lattice/_index|the original-bank gcd lattice distinguishes large common content from a cheap nonzero-valued dual form]].
That lattice result is context for the remaining repair, not a premise of
the span inequalities.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3597_positive_group_clock_span/evidence/main.py`.
The [[theory/g1_tower/L3597_positive_group_clock_span/evidence/_index|finite evidence reconstructs all partitions of fifteen actual integer-chain fixtures]],
including source absorption, full primitive content and sign controls. It
does not turn finite checks into an infinite H1 statement.

## Roadmap

The stated bounds are complete at author standing. On a diffuse mesh,
useful fixed-size compression with an earlier-ending source group needs a
large actual common outside gcd and a linear remaining source phase.
[[theory/g1_tower/L3598_short_reset_phase_mass/_index|The short-reset selector]]
supplies cofinal sublinear terminal gaps for the two-group test, without
assuming a diffuse internal mesh. Growing-support arithmetic and the
coefficient cost of a nonzero value direction remain open alternatives.
