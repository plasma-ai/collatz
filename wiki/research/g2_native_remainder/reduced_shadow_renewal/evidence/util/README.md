# Evidence helpers

Exact native arithmetic, coupled clocks, finite window witnesses and bounded-history strategy games used by the evidence entry point.

The evidence entry point calls every helper group. `core.py` provides
ordinary and odd-denominator native steps; `coupling.py` checks the
actual reduced pair; `windows.py` reconstructs the finite witness and
local prices; `recodings.py` solves only the declared finite games.
