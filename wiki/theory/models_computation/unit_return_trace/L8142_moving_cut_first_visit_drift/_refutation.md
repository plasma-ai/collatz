---
name: theory/models_computation/unit_return_trace/L8142_moving_cut_first_visit_drift/_refutation
title: "Moving-cut first-visit drift \u2014 refutation"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Moving-cut first-visit drift — refutation

***

Positivity gives (3^k/2^A)^s<= (y/n)^s, so the definition is finite
without any cycle assumption. Cut original sources at B=200001. Exact first-hit
enumeration and integer-root interval bounds give

    g_diag,B(1079) >= 0.004683171989985784...,
    g_diag,B(1619) <= 0.003699981555168075... .

These are displays of retained rational endpoints, not floating certificates.
The omitted positive sources contribute at most

    B^(1-s)/(2(s-1)) <= 6/(7 floor(B^(7/12)))
                      =0.0006934812760055479... .

For each finite path the term is z^s with z=3^(k+1)/(2^A(3y+1)) in (0,1).
The exact comparisons 2^19<3^12 and 2^46>3^29 give
z^(46/29)<=z^s<=z^(19/12). Integer roots give rational enclosing endpoints
on a 2^-80 grid. The final rational comparison is

    lower(1079)-upper(1619)-tail_upper > 1/4000.

Thus g_diag(1079)-g_diag(1619)>1/4000. The code regenerates all finite path
profiles and checks the retained profile data before the arithmetic comparison.
This refutes the statement for the infinite sum, not merely its truncation.
