---
name: theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_proof
desc: "A closed smaller-source pool and positive-cycle attenuation exclude every incoming length at each exactly checked endpoint."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_proof

***

For any odd multiplier a>=3, a chronological head of length M,
odd count P and carry C>=0 satisfies

\[
 x_t=(a^P y+C)/2^M,\qquad
 \gamma y=L_t-C/(2^M A_t)\leq L_t.
\]

Thus a strict-gain source is a positive integer below L_t. At source
seven for the five-map, the exact checker verifies all 20000
prefixes, strict noncontraction, monotone completion, nonrepetition,
the minimum clock, the terminal counts and the stated rational
completion bracket. It also verifies avoidance of the full closed
forward-orbit union from sources 1 through 6:

\[
 U=\{1,2,3,4,5,6,8,13,26,33,52,83,104,208\}.
\]

The same union is derived by completing those six trajectories to
their cycles. Since L_t<8 throughout the checked interval, every
possible strict-gain source is at most seven. Sources 1 through 6
never reach a checked endpoint. Source seven reaches it first along
its actual prefix. If it ever returns, that return is a positive
plus-map cycle. Writing the cycle as x=b*x+c with c>0 shows b<1,
so subsequent visits have smaller clocks. This includes future
returns beyond the checked interval; finite nonrepetition alone
would not have sufficed. The same pool excludes smaller-source ties.

The rational interval, odd count and digit count are finite
computational clauses. The all-length reduction is the preceding
argument, not an inverse search with a length cutoff.

If the orbit is unbounded and its limiting completion is less than
eight, it cannot repeat or meet U. The same finite source argument
therefore applies to every t. These hypotheses are explicit. An
enormous current clock does not bound future clock returns or the
uncomputed completion tail.

For the general shifted quantity c=1/(a-2),
\(J_t=(x_t+c)/A_t\) is constant on odd steps and increases by
c/A_t on even steps. This identity is checked for a=5 here. It
does not supply the all-time hypotheses, nor a gain on the
three-map.
