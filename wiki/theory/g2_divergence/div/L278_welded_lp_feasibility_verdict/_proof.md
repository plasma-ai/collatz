---
name: theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_proof
desc: |
  Proof of L278 (certificate argument): the registered family is
  finite and deterministic, feasibility of each of the 28 LPs is
  exhibited by an exact-rational occupation point checked against
  every serialized row, the twin gate is mechanical, and the
  pricing clauses are exact margin computations at the ghost. The
  heavy steps are machine-checked; this page fixes the logic.
tags: []
sources: []
created: 2026-07-24T06:23:58Z
updated: 2026-10-19T19:53:44Z
---

# theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_proof

***

The claim quantifies over a FINITE, explicitly serialized family of
linear programs, so the proof is a certificate argument: exhibit,
check, and account. Each step below names the evidence leg that
machine-checks it; the legs run in this order under
`evidence/main.py`, and every arithmetic comparison is exact
rational.

## Step 1: the family of record is well-defined

The occupation-cell tables (cells (K, D, s) with caps K <= 34,
D <= 42 and explicit aggregate tails, per-cell existence floors,
edge/transition data, and the R2/R5/R6 coefficient inputs) are
rebuilt deterministically by `lp5_build.py`, which certifies its
own construction with 21 internal checks (including the exact
certification of every enclosure its float hunter proposes). The
c=+1 grid per V is variants {A, B} x (types {P, D} x open windows
{16, 64, 256} + the type-P closed stratum), 2 x 7 = 14 systems, so
the 28 c=+1 systems are the two copies at V in {2^32, 2^40}.
`lp5_assemble.py` serializes the V = 2^32 copy, together with the
14 c=-1 systems whose 8 type-P members are the controls, as
explicit row lists over the occupation variables; `lp5_verify.py`
re-assembles the V = 2^40 copy in memory with the same assembler.
Rows R1-R7 are as registered: renewal conservation, the
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]]
identity row, slack floors
([[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]]
(iii)), ghost anchors, corridor demand, the
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] wedge row
(c=+1 side only), anti-collision stratum counts; rows are omitted
exactly where they cannot bind, and the omissions are part of the
registered definition. Determinism makes "the 28 registered LPs" a
mathematical object: two runs serialize identical bytes from
identical tables (the twin gate stamps the tables hash).

## Step 2: twin control (wall discipline), before any c=+1 read

`lp5_twin_control.py` verifies that the explicit (5, 7) occupation
point -- the real basin-avoiding witness at c = -1, per L271(iv) --
satisfies every row of all 8 serialized c=-1 type-P systems, and
writes the PASS stamp that the solve stage mechanically requires.
This orders the epistemics: had the identical assembly been
infeasible on the sign where basin-avoidance provably occurs, the
row set would have been convicted of overreach and no c=+1 verdict
could have been read. It passed 9/9.

## Step 3: feasibility, clause (a)

For each of the 28 registered c=+1 LPs there is a committed
exact-rational point (`evidence/assets/lp5_certs.json` for
V = 2^32, `lp5_certs_v40.json` for V = 2^40; the two files hold the
same 14 points, so one point set is checked feasible against both
row families). `lp5_verify.py`
re-checks every V = 2^32 point against every row of its serialized
LP with its own evaluation path (JSON -> Fraction -> row-by-row),
never calling the solver or the LP class; the V = 2^40 points are
checked by the assembler's own row check on the in-memory
re-assembly (a declared shared-assembly scope). It also spot
re-derives the R2/R6 coefficients of the spiral cell and the R7 row
bound from the theorem statements. A feasible point checked against every row IS
the feasibility proof; the float LP solver that originally hunted
the points carries no evidentiary weight.

## Step 4: the pricing account, clauses (b) and (d)

`lp5_price.py` computes, at the surviving open-window ghost -- the
constant-itinerary spiral occupying the single cell
(K, D, s) = (1, 2, 0), the S*-type schedule of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s shape --
the exact margin or slack of every assembled row family: R2 margin
0.1699... per block (exact rational; strictly positive), R6 slack,
R7 non-binding, R5 vacuous at every registered window. What
remains binding at the ghost is exactly the cell-existence floors
(carrying the ghost-class minima framing of
[[theory/models_computation/L108_denominator_realization/_index|L108]])
and the elementary V-floor of L271(iii). For the closed stratum,
the drift-balanced two-cell mix at L_hi attains the R2.closure
margin exactly 2(L_hi - L_lo) = 1/10594047737 (a control
computation; no claim rides on it). This is clause (b)'s content:
the welded system adds NO pricing pressure at the ghost beyond
inputs the corpus already owned.

## Step 5: the verdict

(a) + (b) + (c) + (d) instantiate the pre-registered outcome 3
(DEATH, S*-ghost-no-new-pricing): the family is feasible
everywhere on the registered grid, the survivor is the known S*
schedule, and its pricing is elementary. The outcome grid was fixed
before any solve; reading the verdict off the executed legs is
mechanical. QED (certificate sense; scope exactly the registered
family).
