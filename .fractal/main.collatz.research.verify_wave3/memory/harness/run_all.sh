#!/bin/sh
set -eu

PYTHON=${1:-python3}
HARNESS=.fractal/main.collatz.research.verify_wave3/memory/harness

"$PYTHON" "$HARNESS/lot_a/verify_transport.py"
"$PYTHON" "$HARNESS/lot_b/verify_drift.py"
"$PYTHON" "$HARNESS/lot_c/verify_floor.py"
"$PYTHON" "$HARNESS/lot_d/verify_endpoint.py" --max-word-length 17

expect_rejection() {
    label=$1
    shift
    if "$@"; then
        echo "FAIL $label: content mutation survived"
        exit 1
    fi
    echo "PASS $label: content mutation was rejected"
}

expect_rejection lot_a_mutation \
    "$PYTHON" "$HARNESS/lot_a/verify_transport.py" \
    --mutate-drop-negative-multiplier
expect_rejection lot_b_mutation \
    "$PYTHON" "$HARNESS/lot_b/verify_drift.py" \
    --mutate-turn-power
expect_rejection lot_c_mutation \
    "$PYTHON" "$HARNESS/lot_c/verify_floor.py" \
    --mutate-omit-negative-sheet
expect_rejection lot_d_mutation \
    "$PYTHON" "$HARNESS/lot_d/verify_endpoint.py" \
    --max-word-length 8 --mutate-drop-letter

echo "VERIFY_WAVE3_HARNESS_PASS"
