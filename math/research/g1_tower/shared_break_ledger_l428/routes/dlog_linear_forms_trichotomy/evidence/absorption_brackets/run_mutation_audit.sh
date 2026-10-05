#!/bin/sh
set -u

PYTHON="${PYTHON:-python3}"
SCRIPT="$(dirname "$0")/bracket_audit.py"
OUT="$(dirname "$0")/output"
mkdir -p "$OUT"

"$PYTHON" "$SCRIPT" --mode baseline >"$OUT/baseline.json"
base_status=$?
"$PYTHON" "$SCRIPT" --mode mutate-cbit >"$OUT/mutate_cbit.json"
cbit_status=$?
"$PYTHON" "$SCRIPT" --mode mutate-ratio >"$OUT/mutate_ratio.json"
ratio_status=$?

if [ "$base_status" -ne 0 ]; then
    echo "FAIL baseline exited $base_status"
    exit 1
fi
if [ "$cbit_status" -eq 0 ]; then
    echo "FAIL planted C_bit violation did not flip exit status"
    exit 1
fi
if [ "$ratio_status" -eq 0 ]; then
    echo "FAIL planted ratio violation did not flip exit status"
    exit 1
fi

"$PYTHON" - "$OUT" "$SCRIPT" <<'PY'
import hashlib
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
script = pathlib.Path(sys.argv[2])
base = json.loads((root / "baseline.json").read_text())
cbit = json.loads((root / "mutate_cbit.json").read_text())
ratio = json.loads((root / "mutate_ratio.json").read_text())
assert base["failures"] == []
assert cbit["failures"] == ["cbit_upper_below_limit"]
assert ratio["failures"] == ["ratio_upper_below_limit"]
assert base["mu_S_star_symbolic"] == "10 exactly"
names = [
    "baseline.json",
    "mutate_cbit.json",
    "mutate_ratio.json",
]
manifest = {
    name: hashlib.sha256((root / name).read_bytes()).hexdigest()
    for name in names
}
manifest[script.name] = hashlib.sha256(script.read_bytes()).hexdigest()
(root / "SHA256SUMS.json").write_text(
    json.dumps(manifest, indent=2, sort_keys=True) + "\n"
)
assert json.loads((root / "SHA256SUMS.json").read_text()) == manifest
print("PASS baseline; both planted violations flipped the named check and exit status")
print("C_bit interval:", base["intervals"]["C_bit"])
print("ratio interval:", base["intervals"]["ratio"])
print("baseline margins:", base["margins_lower_bounds"])
PY
