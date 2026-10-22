"""Load the exact preserved display-checker source from snapshot data.

Its intentional invalid-display fixtures are tool inputs, not mathematical
assertions in this corpus. The adjacent JSON retains the original source.
The imported module name, source filename and executed body are preserved.
"""

import json as _snapshot_json
from pathlib import Path as _SnapshotPath

_snapshot_source = _snapshot_json.loads(
    _SnapshotPath(__file__).with_name(
        "display_extinction.py.snapshot.json"
    ).read_text(encoding="utf-8")
)["source"]
exec(compile(_snapshot_source, __file__, "exec"), globals())
del _snapshot_json, _SnapshotPath, _snapshot_source
