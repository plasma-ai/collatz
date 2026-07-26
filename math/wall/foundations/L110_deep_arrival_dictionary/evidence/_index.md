---
name: wall/foundations/L110_deep_arrival_dictionary/evidence
desc: |
  Machine evidence for L110: the depth-value lock at all 294 arrival
  events of the 27-orbit at the -5-cycle phases with the pinned
  witnesses (94 at -10 depth 3; 15099's value 57334 at -10 depth
  13), exact transport on 171 prefixes and 41 deep segments, the
  segment certificate and unconditional ceiling, the wedge-price
  certificates, the saturated increment with the 2^50 + 1
  one-sidedness witness, and the 5x+1 cousin contrast (density band,
  depth records 3 -> 16, richer-inventory 6-record sweep).
tags: []
sources: []
created: 2026-07-23T20:55:27Z
updated: 2026-07-24T00:03:17Z
---

# wall/foundations/L110_deep_arrival_dictionary/evidence

[[wall/foundations/L110_deep_arrival_dictionary/_index|..]]

[[wall/foundations/L110_deep_arrival_dictionary/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~0.3 s): the depth-value lock,
cap, and floor at all 294 arrival events of the 27-orbit at the five -5-cycle
phases with the pinned witnesses 94 and 15099, exact transport on 171 prefixes
and all 41 deep segments, the segment certificate and unconditional ceiling,
the wedge-price integer certificates, the saturated increment with the 2^50 + 1
one-sidedness witness, and the 5x+1 cousin contrast (full mode adds the
richer-inventory sweep: exactly 6 depth records to 16).

[[wall/foundations/L110_deep_arrival_dictionary/evidence/verify/_index|verify/]]:
Independent second verification route for L110: an own-design rational-germ
sweep (21020 arrivals at denominators q > 1, checking lock, floor, and ceiling
where the main suite's q = 1 checks are definitional) plus the BP^k BM^k
supersession family realizing v_2(x_k - 1) = 2k + 1 -> infinity, certifying that
clause (iv)'s deferral to L155 is forced. Shares no code with main.py; same law
(deterministic, exact arithmetic, exit 0).

***

`main.py` (exact integer/Fraction arithmetic on the shared tools
harness, deterministic, exit 0 = green; `--quick` ~0.1 s, full
~0.3 s) checks, in order: the depth-value lock, cap, and value floor
at all 294 arrival events of the 27-orbit at the five -5-cycle
phases; the pinned lock witnesses (value 94 at -10 at depth 3 with
its floor tight, and 15099 -- entry depth v_2(n + 5) = 8, offset-11
value 57334 at -10 at depth 13); the exact transport identity with
its rho bounds and saturated rho form on 171 prefixes (27-orbit full,
15099 to step 60) and all 41 deep segments; the segment certificate
(iii)(a) on every deep segment; the unconditional ceiling (iii)(b) at
all 294 arrivals; the wedge-price integer certificates 3^8 = 6561 <
8192 = 2^13 and 5^16 = 152587890625 > 34359738368 = 2^35 with
literals spelled out; the 5x+1 cousin contrast (orbit of 7 to 12000
odd steps holds odd-density in [3/10, 9/25] at every 2000-step
checkpoint while depth records at -1 rise through the record values
3, 9, 12, 16, each inside the m = 5 ceiling); the saturated increment
(iii)(c) on all deep segments with the 15099 jump 8 -> 13 over
(a, e) = (5, 6) at saturation s = 59; and the one-sidedness witness
v_2(n + 5) = 1 at n = 2^50 + 1. Full mode adds the richer-inventory
cousin sweep (all expanding 5x+1 cycle phases of period <= 6,
including -1/3): exactly 6 depth records to 16.

Two honest limits of this dataset, found by the verification
campaign and stated so no reader over-consumes the green run. The
ceiling checks are SLACK-INSENSITIVE on the committed orbits:
mutants of (iii)(b) with 3^{a(t)} in place of 3^{a(t) + 1}, and of
the increment form without its factor 2, also pass every committed
event — the constants are pinned by the proof's algebra, not by
this dataset. And the lock checks at integer germs (q = 1) are
definitional — there the lock restates v_2 — so their content is
the event census (294) and the pinned witnesses; the
non-definitional exercise of the lock and ceiling at q > 1 germs is
the second route below.

`verify/main.py` is an independently authored recompute from
the verification campaign (adopted per the anatomy's second-route
provision; same law: deterministic, exact arithmetic, exit 0 =
green, `--quick` supported): a rational-germ sweep of 21020
arrivals at denominators q > 1 checking the lock (i), floor (i)(b),
and ceiling (iii)(b) where they are not definitional, plus the
BP^k BM^k supersession family realizing v_2(x_k - 1) = 2k + 1.
