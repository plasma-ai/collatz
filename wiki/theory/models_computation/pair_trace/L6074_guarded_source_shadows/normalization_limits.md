---
name: theory/models_computation/pair_trace/L6074_guarded_source_shadows/normalization_limits
desc: "Complete finite inverse maxima and full-prefix clock checks identify the open step in iterating the smaller-source construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6074_guarded_source_shadows/normalization_limits

Let E(x) be the maximum clock of an actual positive integer head into x,
including the empty head. Its attainment and noncontracting maximizing
prefixes are supplied by
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008]].
The shifted bound W(m+1)<=x+1 from
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|L6016]]
puts any maximizing source of clock W>1 below x. It must be odd, since
removing an initial even step increases its clock. Thus E(x)>1 can be
tested completely if all smaller odd sources are followed to their first
clock below one. This is the same completeness argument as
[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/_index|the stopped-source atlas]].

The exact evidence finishes all required walks in these two cases:

| Target | Smaller odd sources | States before contraction | Maximum stopping time | Maximum state | E(target) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 12 | 44 | 7 | 80 | 1 |
| 82159 | 41079 | 244277 | 135 | 785412368 | 1 |

There is no incoming length or odd-count cap in these conclusions. Failure
to stop within the implementation guard is an error, never a successful
termination certificate. The actual original n=244391 realizes M1 M0 M1
and gives b=82159 in the difficult branch of L6074. A further time-zero
incoming improvement therefore need not exist.

For any S, an endpoint x=25 modulo 3^S has no strict time-zero head
with at most S odd symbols. Otherwise the same complete divisibility
condition would give an integer head of that word into 25. The forced
parities make it an actual head; its source is positive because the
nonpositive half-line is forward invariant. This contradicts E(25)=1.
In the difficult branch b=(1377n-3143)/4096, the condition b=25
modulo 3^S is compatible with arbitrarily long finite original GE binary
prefixes. For S>=3 the numerator congruence is solvable since
3143+4096*25=105543 is divisible by 81 and 1377=17*81; the resulting
congruence for n modulo 3^(S-4), when S>4, combines with every such
binary prefix by CRT. For S<=4 compatibility follows from the same
identity and the fixed congruence b=25 modulo 81. This obstructs a
uniform finite menu of time-zero heads, not an unbounded-count or later
meeting construction at one fixed source.

All four normalized sources in L6074 also have every nonempty forward
prefix clock greater than one under the infinite continuation. Every
prefix of each incoming word has that property. Each remaining suffix of
the current output block expands from its incoming clock; at the next
block boundary, even its smallest possible later prefix multiplier 1/2
leaves the total clock greater than one. Subsequent complete blocks multiply
it by 243/128. The evidence checks these finite prefix inequalities.

Thus neither compulsory clock contraction nor a time-zero inverse gain
closes the family. A reduction for the entire prefix-and-shadow language,
with a strict comparison to the original completion, remains open.
