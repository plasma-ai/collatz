# Exact moving-bank inputs and witnesses

Source and exit-bank lists with full raw precision witnesses to be recomputed.

The JSON files are exact mathematical inputs to
[the replay](../main.py), not accepted success reports. Source histories,
constraint lattices, weights, full content and prices are recomputed.
The precision file retains claimed witness coordinates so discrepancies
are visible. No per-file checksum, private artifact or binary dependency
is needed to reproduce a result.
