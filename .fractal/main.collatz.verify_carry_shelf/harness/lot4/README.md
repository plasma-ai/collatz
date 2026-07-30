# Lot 4 independent leg

Run from the repository root:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot4/verify_lot4.py
```

All verdict decisions are exact integers.  This leg is structurally disjoint
from both frozen drivers: it selects the one-letter band with direct
log-free twentieth-power comparisons for the half-open windows, rather than a
rational `log_2` enclosure or midpoint greedy, and it computes clearances from
global score order.

The refuting input is an infinite Family-N member with `G_n=0`,
`L_{2k}=1`, and `L_{2k+1}=2k+2`.  After `2M` blocks it has exactly `2M`
deep/pd anchors among `M^2+4M` anchors, so its selected density is
`2/(M+4) -> 0`, although `G_{2k}+L_{2k}=1` forever.  This falsifies the
page's “exactly when `G_n+L_n -> infinity`” sentence.  The exact repair is
to use the Cesàro condition
`(1/N) sum_{n<N}(G_n+L_n) -> infinity`, or weaken “exactly when” to the
sufficient “whenever.”

Other red-capable inputs are `Delta_0=3` (block-zero window unreachable),
`Delta_0=4` (forced `L_0=1`, then `Delta_1=3` and block-one unreachable),
and an upward-rounded cone depth, which makes the claimed `Q<=5` fail.

