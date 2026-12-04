# Exact moving-bank arithmetic

Integer prefix reconstruction, saturated kernels, complete content, convex prices and positive controls.

These helpers are local to [the evidence entry point](../main.py).
They reconstruct ordinary positive prefixes and retain the original raw
coefficient dictionary throughout. Every obligation raises explicitly;
optimization mode cannot remove it. Inputs are the adjacent assets and
the explicit small control families in the helpers. No temporary or
external data is required.
