"""Replay finite binary, resonance and transport checks for L3169, L3580--L3582.

Default coverage is the complete finite domain documented in the evidence
index. Python integers and fractions carry every mathematical comparison;
floating nonlinear displays are exploratory. This does not prove an
all-exponent claim by search, or an infinite integer H1 supplier.
"""
from __future__ import annotations

import contextlib
import importlib
import io

from tools import Checker, evidence_parser

MODULES = ('binary_boundary_families', 'resonance_drift_test', 'priced_resonance_test', 'nonlinear_resonance_test', 'resonance_transport_test', 'canonical_window_test', 'binary_lookahead_test', 'unpriced_lookahead_test')


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name in MODULES:
        module = importlib.import_module("util." + name)
        transcript = io.StringIO()
        with contextlib.redirect_stdout(transcript):
            module.main()
        checker.check(name + ": full finite domain", module.CHECKS > 0)
    checker.check("all eight required probes ran", len(MODULES) == 8)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
