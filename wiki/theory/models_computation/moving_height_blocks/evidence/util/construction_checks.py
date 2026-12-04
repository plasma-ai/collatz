"""Exact checks for floor windows, power crossings and discrete carry support."""
from pathlib import Path
from . import (floor_windows, floor_bellman, floor_queries, log_bounds,
               power_crossing_guard, carry_support, native_floor_support,
               crossing_scan, crossing_panel)


def phases(quick=False):
    (Path(__file__).resolve().parents[1]/'output'/'construction').mkdir(parents=True,exist_ok=True)
    return [
        ('internal-floor carry/source windows',lambda: floor_windows.self_test(10 if quick else 12)),
        ('floor minimum-source operator and deep valleys',floor_bellman.main),
        ('exact model entropy threshold',log_bounds.main),
        ('uniform power-crossing sign constants',power_crossing_guard.main),
        ('native first-power-crossing scan',lambda: crossing_scan.main(quick)),
        ('fixed-original power-sign controls',crossing_panel.main),
        ('small-carry counterplay and discrete support',carry_support.main),
        ('native exponential small-carry prefix family',native_floor_support.main),
        ('complete fixed-floor inverse queries',lambda: floor_queries.checks(quick)),
    ]
