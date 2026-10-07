---
name: research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/parameter_domain_boundaries
desc: |
  Two finite-parameter boundary corrections from the successor
  groundwork: the JUMP_X1 constancy classes C(eps, v) omit exactly
  0 and 1, so they partition Z \ {0,1} (still covering the whole
  admissible domain t >= 2), and the JUMP_X endpoint-4 formula
  requires odd t >= 3 (at t = 1 the x-1 form vanishes at the
  endpoint, so its read nu2(0) is undefined).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T13:05:08Z
updated: 2026-10-07T21:14:18Z
---

# research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/parameter_domain_boundaries

[[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/_index|..]]

***

**Where it points.** The
[[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes/_index|read-vector
lead]] advertises the classes `C(eps, v)` as partitioning Z, and L301's
displayed JUMP_X row restricts to odd t but admits t = 1, where the
endpoint read leaves the read domain. Both are off by a finite boundary.
The successor row L558 states the corrected domains; this card records
the two boundary facts on their own so the corrections stay visible
beside the lead they sharpen.

**The observation.** For

\[
C(\epsilon,v)=\{t\in\mathbb Z:t\equiv \epsilon+2^v\pmod{2^{v+1}}\},
\qquad \epsilon\in\{0,1\},\quad v\ge1,
\]

the union is \(\mathbb Z\setminus\{0,1\}\), not all of \(\mathbb Z\).
Indeed, for every \(t\notin\{0,1\}\), put \(\epsilon=t\bmod2\) and
\(v=\nu_2(t-\epsilon)\); conversely no displayed class contains 0 or 1.
This does not affect JUMP_X1, whose admissible domain is \(t\ge2\), but a
successor must say the classes partition the admissible parameters (or
\(\mathbb Z\setminus\{0,1\}\)), not \(\mathbb Z\).

Separately, JUMP_X with
\(z=(2^{t+1}-1)/3\), \(x_0=2z\), has the advertised length-\(t\) word
\(01 0^{t-2}\), endpoint 4, and increment vector \((1,0,0,0,0)\) only for
odd \(t\ge3\). At \(t=1\), the start is 2 and the one-step endpoint is 1;
the form \(x-1\) vanishes there, so its read \(\nu_2(0)\) is undefined and
the window lies outside the MARF read domain.

**What it rests on.** The two displayed arguments are self-contained and
two lines each. Machine corroboration lives in L558's evidence leg: the
signed class-partition window check (0 and 1 are exactly the omitted
integers) and the excluded JUMP_X \(t=1\) check are named checks there.

**What would upgrade it.** Nothing further is owed: both corrections are
absorbed into L558's statement and evidence. The card stands as an
author-recorded observation, tier 0 by construction.

Related pages: [[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]] —
the refuted row whose successor groundwork these boundaries sharpen;
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]] — the
successor row stating the corrected domains.
