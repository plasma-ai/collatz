---
name: theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_proof
title: "Boundedness from the complete adaptive-cell residual budget \u2014 proof"
desc: "Contracting arithmetic cells and the paid low-endpoint contribution leave an explicit nonnegative residual sufficient for boundedness."
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Boundedness from the complete adaptive-cell residual budget — proof

***

Use the complete stops and capped quarter-power potential of [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|L5442]].
The initial block has \(k\) steps. For every later stage apply this fixed
algorithm to the current live integer mass function \(m\), with \(r=493/500\).

1. For \(b=4,3,2,1\), in that order, scan the remaining positive support
   \(a>B\) in increasing order.
2. For \(M=1,3,9,\ldots\), while the cell with
   \(W=a+M(2^b-1)\) satisfies
   \(r^{4b}W\le a\) and \(3^b(W+1)<2^b(H+1)\), take
   \(w=\min_{0\le j<2^b}m(a+Mj)\). If \(w>0\), subtract it at
   every point and retain that cell and common weight. Continue the scan with
   the remaining masses. Failure of either condition ends this spacing scan,
   since both become harder as \(M\) increases.
3. Advance every retained cell by \(b\) ordinary steps. Advance each residual
   packet at \(v\) by \(\max(1,\lfloor\log_2v\rfloor)\) steps.
   Stop, cap and kill as defined. Add equal image masses. Newly produced
   images are used only at the next stage.

The scans are finite and every original mass unit is assigned exactly once
per stage. Splitting integer mass can be realized by choosing that many of
the original sources at the same value. It creates neither sources nor paths.
Every surviving source advances at least one step, and the no-repeat property
before its terminal stop gives complete absorption in at most \(H\) stages.

Each extracted cell has nonpositive aggregate potential change by [[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|L5443]].
The elementary inequality \(2r^{16}>1\) shows its step count is no greater
than its points' own-length bound: since \(W\ge a+2^b-1\) and \(b\le4\),
admissibility implies \(a>2^b-1\), hence \(a\ge2^b\).
All cells start above \(B\); lower endpoints belong only to the residual.
Each source still visits a low block-start value at most once, so the proof
of [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|the complete low-positive bound]] gives a total at most
\(2R^{27/20}\) for those low residuals.

After the first block, sum all subsequent potential changes. Discard the
nonpositive cell changes and the nonpositive residual changes. The remaining
terms are the low cost just bounded and exactly \(D_{\rm hi}\). Since
\(Q_1\le R^{5/4}\) and \(Q_{\rm final}=R^{3/4}N(R,R^3)\), this proves
the displayed inequality. Both known terms are \(o(R^{45/32})\), and are
\(O(R^{11/8})\). Apply [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the complete-climber criterion]] with
\(\kappa=3\) and \(\beta=5/8\) for the two consequences.

The result is a proved implication. It does not estimate the positive charge
on the actual residual arrays after their complete future regeneration.
