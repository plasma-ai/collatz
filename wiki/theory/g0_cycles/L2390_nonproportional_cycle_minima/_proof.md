---
name: theory/g0_cycles/L2390_nonproportional_cycle_minima/_proof
desc: "A minimum bound for cycles with unequal exponent slopes and its whole-target averaging consequence. Proof and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2390_nonproportional_cycle_minima/_proof

***

Multiplication of the literal cycle rows gives, for the plus map,

      ```text
      delta_X=A*ln(2)-K*ln(m)=sum_i ln(1+1/(m*x_i)),
      0<delta_X<K/(m*X),
      0<delta_Y<k/(m*Y).
      ```

      Therefore (a*K-A*k)*ln(2)=K*delta_Y-k*delta_X. Both terms on the
      right are positive, so the absolute difference is at most the larger
      one. Bounding that term proves the assertion. There is no factor
      two: the common sign is essential.

      For the minus map both deltas are negative. Their absolute values
      are bounded by K*(-ln(1-1/(m*X))) and the analogous target
      expression. The same argument proves the stated bound. One may
      further bound -ln(1-1/(m*Z)) by 1/(m*Z-1), for Z=min(X,Y).
      Negation conjugates negative 3x+1 cycles to positive 3x-1 cycles.

      If gcd(K,A)=1 and 0<k<K, equality a*K=A*k would force K to divide
      k. Thus abs(a*K-A*k)>=1. If Y>=X and the strict size hypothesis
      holds, the proved inequality gives ln(2)<ln(2), a contradiction.
      Every nonnegative mass-one average of source phases is at least X,
      which proves the whole-target consequence.

      ## A single target value need not be below the source minimum

      The qualifier 'whole target' cannot be removed. Use word41 from
      `wiki/research/g0_cycles/primitive_parity_bridge/evidence/assets/witnesses.json`.
      Its counts are (41,65) and its minimum and maximum are

      ```text
      X=163501538409219679187/420491770248316829,
      Z=1774347281370148593565/420491770248316829.
      ```

      The target (1^18,13) has counts (19,31). Phase 13 is
      y=416854949659/985222181, and

      ```text
      y=(1-p)*X+p*Z,
      p=373650880276295338040554328/41764235687750836389722511011,
      0<p<1.
      ```

      Yet X>779/(3*ln(2)): the lower bound ln(2)>56/81 already verifies
      it. That bound follows by integrating the positive geometric series
      for 2/(1-t^2) from 0 to 1/3 and retaining its first two terms.
      Both cycles are rational; the theorem allows them. Their exact rows
      and the displayed average are checked by the retained evidence.
