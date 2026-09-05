#!/bin/sh
set -u

PYTHON="${PYTHON:-python3}"
failed=0

run_pass() {
    echo "=== EXPECT PASS: $* ==="
    if "$PYTHON" "$@"; then
        :
    else
        echo "UNEXPECTED_EXIT=nonzero"
        failed=1
    fi
}

run_fail() {
    echo "=== EXPECT FAIL: $* ==="
    "$PYTHON" "$@"
    rc=$?
    if [ "$rc" -eq 1 ]; then
        echo "EXPECTED_CONTROL_EXIT=1"
    else
        echo "UNEXPECTED_CONTROL_EXIT=$rc"
        failed=1
    fi
}

run_pass collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py
run_pass collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py
run_pass collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py
run_pass collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py

run_fail collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py --control nonstrict-descent
run_fail collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py --control include-horizon
run_fail collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py --control decrement-A
run_fail collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py --control lower-floor

if [ "$failed" -eq 0 ]; then
    echo "SUITE=PASS"
    exit 0
fi
echo "SUITE=FAIL"
exit 1
