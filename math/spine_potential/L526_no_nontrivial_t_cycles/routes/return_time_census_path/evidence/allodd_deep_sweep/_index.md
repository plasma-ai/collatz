---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/allodd_deep_sweep
desc: |
  The deep all-odd sweep: every corner-window integer with
  v_2(n+1) >= 44 descends below itself, so no all-odd bar class of
  depth h >= 44 holds a corner-cell cycle minimum (340,978,513
  integers, zero survivors, per-stratum counts equal to the exact
  floor formula at every v). Two independent implementations --
  Python big-int with the jump identity, C odd-Syracuse with no jump
  identity, reversed iteration order, overflow-guarded -- agree
  exhaustively; the reduction is a candidate proof, the exhaustion
  computational evidence.
tags: []
sources: []
created: 2026-07-30T10:10:00Z
updated: 2026-07-30T09:48:33Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/allodd_deep_sweep

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/allodd_deep_sweep/allodd_sweep_independent.c|allodd_sweep_independent.c]]: The independent C leg (shares nothing with main.py): odd-Syracuse
accelerated map only, no jump identity, v ascending / u descending,
12-way sharding, __uint128_t with an explicit pre-step overflow guard
-- a guarded integer is PUNTED, never counted killed, and resolved
out-of-band in big-int arithmetic. Build: cc -O3; usage in header.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/allodd_deep_sweep/main.py|main.py]]: The Python leg: exact stratum enumeration W_v (per-stratum counts
asserted against the floor formula), the all-odd jump identity
T^v(u*2^v - 1) = 3^v*u - 1 (checked on fixtures), and per-integer
descent to below the start. Argument = the sweep floor V (default 50,
~41 s; 44 reproduces the full 340,978,513-integer run); writes
untracked out/allodd_deep_census.json after every stratum.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/allodd_deep_sweep/out/_index|out/]]: Convenience record of the sweep leg's most recent run (zero
evidentiary weight; re-run main.py to regenerate at any floor).

***

The reduction (candidate proof): the all-odd class of depth h
intersected with the window is the explicit finite set
union of W_v over v >= h (empty at v >= 73 by the sub-octave); if
T^j(n) < n for some j >= 1 then n is not the minimum of any T-cycle;
so clearing every stratum v >= h kills class h for cycle minima. This
is a per-integer descent on an explicit finite set, NOT a class-level
word-descent cut -- the r2 fence (pathmerge/mod-9 unsoundness) does
not touch it. The exhaustion (computational evidence): both
implementations exhausted v = 44..74 with zero survivors; the C leg
punted exactly one integer, n = 12992257939453257973759 (v = 47),
whose orbit peaks at 127 bits before descending after 325 odd steps
-- ANY fixed-width re-implementation MUST carry an overflow guard; an
unguarded 128-bit sweep silently wraps on that integer (Python
big-ints are immune). Independent re-verification of the full floor-44
exhaustion by a fresh implementation is the named verify-docket item;
until it rides a pooled pass, consume the h >= 44 kill at this
provenance. Priced against the corner_window door's bar the sweep is
price-negative (the wall holds the window's most expensive integers);
its value is structural -- it closes a named wall's deep end and
sharpens L575's strip to [1,43] x [2,141] at this provenance.
