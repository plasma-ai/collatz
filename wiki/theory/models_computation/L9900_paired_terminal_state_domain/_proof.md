---
name: theory/models_computation/L9900_paired_terminal_state_domain/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9900_paired_terminal_state_domain/_proof

***

[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 defines the complete terminal machine delta and canonical-word convention]].
While reading a canonical ternary prefix N, maintain

```text
(a,b,c,s)=(q(N), q(floor(N/2)), N mod 2, floor(N/2)>0),
```

where b is the initial machine state before the first nonzero quotient
digit. If a source digit d is appended, put e=floor((3c+d)/2) and
c'=(3c+d) mod 2. Update a by digit d, and b by e once the quotient
has started; only initial quotient zeros are suppressed. The Boolean
flag records whether a nonzero quotient digit has appeared. Correctness
is the exact integer identity

```text
floor((3N+d)/2)=3 floor(N/2)+floor((3c+d)/2).
```

Initialize using the two possible canonical first digits 1 and 2. Close
the reachable state set under digits 0,1,2. An accepted terminal digit
must be 1 or 2, exactly the unit guard. The only source whose quotient
has not started is N=1, and the halt guard removes it.

For even N, the target state is b. For odd N=2A+1>1,
T(N)=3A+2, so the ternary target appends digit 2 to the word of A and
has state delta(b,2).

The exact checker terminates with 717067 reachable states. For each
state it stores an actual canonical representative N, independently
recomputes the two terminal states and remainder, and verifies every
outgoing transition belongs to the closed set. It independently checks
a literal native unit witness for each accepted pair. The accepted
relations have the two sizes on the card; the largest chosen state
representative has binary height 141.

Initialization and transition closure prove by induction that EVERY
canonical positive integer is represented, not just those below height
141. Conversely, the retained representatives establish that each
accepted pair really occurs on an integer edge. These two inclusions
prove exactness. The deterministic closure algorithm and the existing
two defining machine tables are sufficient replay inputs; a cached
pair list is not a warrant.

Only q is covered. The result does not attach arbitrary valuations,
heights or profiles to an accepted q pair. Independently composing pairs
also need not preserve one integer through a long path. In applications,
those data and each successive source must remain coupled. Odd branches
for 3x-1 or 5x+1 have different quotient-word formulas, and the known
control cycles still prohibit any global strict rank for those maps.
