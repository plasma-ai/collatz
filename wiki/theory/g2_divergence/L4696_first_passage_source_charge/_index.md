---
name: theory/g2_divergence/L4696_first_passage_source_charge
title: First-passage margins and the original source completion rate
desc: All-step slope records give an exact deposit margin, expose the geometric completion-rate input, and supply a conditional complete-depth envelope.
tags: []
sources: []
id: L4696
statement: |
  Use the positive shortcut map T, d(z)=v2(z+1), D(z)=sup_{s>=0}(3d(T^s z)-2s), and H2 for cofinal pd clocks of bounded depth. Fix two positive orbits x_t,y_t and a0>0; let P_z(t)=3^O_z(t)/2^t, with O_z(t) the odd count before t. Put Z_t=x_t+1, a_t=a0 P_y(t)/P_x(t), and let t_(j+1) be the first t>t_j with a_t<a_(t_j). Write a_j=a_(t_j), ell_j=t_(j+1)-t_j, H_j=P_x(t_(j+1))/P_x(t_j), G_j=P_y(t_(j+1))/P_y(t_j), and local even deposits E_j,A_j for input and source. Every completed group has a_(j+1)=a_j/3, G_j=H_j/3, final input odd/source even, A_j<=sum_{s=t_j}^{t_(j+1)-1}P_x(t_j)/P_x(s), and V_j-V_(j+1)/G_j=a_j^2(2Z_(t_j)/3-E_j/3) for V_j=a_j^2 Z_(t_j). On a whole input concatenation W_r=(110)^r0,r>=6, the group source deposit is at most 21536607/7153, G_j>=1/12, and the margin is at least V_j/2. More generally, assuming L6000 for an actual divergent input, this half-margin holds at all sufficiently late completed groups and A_j<=Z_(t_j)R_j/(1-R_j), where R_j=sum_{s>=t_j}1/(x_s+1)<=1/3. For infinitely many records of a divergent input, sup_j A_j/V_j<infinity is equivalent to a source completion tail L_y(infinity)-L_y(t_j)<=C 3^(-j) for some finite C, where L_y(t)=(y_t+1)/P_y(t). This rate implies source divergence; finitely many records already imply source divergence. For infinitely many records, D(y_(t_i))<=sup_{j>=i}[3(ell_j-1)-2(t_j-t_i)]. Cofinal boundedness of this last supremum implies H2. Neither the rate nor that cofinal bound is asserted for an arbitrary paid source.
status: proved
tier: 0
depends_on: [L6000, L4506]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:51:40Z
---

# First-passage margins and the original source completion rate

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4696_first_passage_source_charge/_proof|_proof]]: Exact pre-step deposits separate a proved input charge from the unproved rate and complete-future output obligations.

***

The [proof](_proof.md) is author-recorded, tier 0. Its conclusions are
conditional estimates and consumers, not a selection theorem for a paid
source. In particular a positive margin does not supply its unpaid cost.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the reciprocal bound only for the already divergent input, at its author-recorded standing]].
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts a cofinal bound for the complete depth envelope to H2]].
The first-passage identities and W-language constants are proved directly.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter keeps source divergence and complete output-depth transfer separate]].

## How to verify

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

The finite checks retain the same paid original through each whole word,
verify every completed group, and report unfinished suffixes. They check
input words outside W as well. The proof, rather than a finite maximum,
supplies the all-phase constants, rate equivalence and full envelope.

## Roadmap

[[research/g2_original_source_carry/adaptive_original_charge/_index|The remaining supplier needs an original-conditioned completion rate and cofinal full-D coverage]].
[[theory/g2_divergence/L4697_guarded_reset_word_programming/_index|Arbitrarily deep actual record spikes prevent replacing the cofinal requirement by a uniform bound at every record]].
