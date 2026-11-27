---
name: theory/models_computation/weak_proper_interpretations/L5306_signed_series_concentration_counterexample/_proof
desc: "A four-dimensional cancellation series and de Bruijn families refute generic finite-configuration concentration."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5306_signed_series_concentration_counterexample/_proof

***

Write n=|w| and s=#t(w)-#f(w). Start with row (1,0,0,0), take the final
column (0,1,0,1)^T, and for e=-1 on f and e=1 on t use the ordinary matrix

    M_e = [[1,1,e,1],
           [0,1,0,0],
           [0,0,1,2e],
           [0,0,0,1]].

The row after w is (1,n,s,s^2), by direct multiplication. Therefore the
scalar is H(w)=n+s^2>=n. All entries are integers of either sign. Although
these matrices are unipotent and have no positive exponential growth rate,
the square term retains information at the polynomial scale.

Let B_j be a binary de Bruijn cycle of order j, written linearly with length
L=2^j. It is balanced. Put N=L^4 and q=L^2. For any fixed integer c>=0
and sufficiently large j define

    w_(j,c) = B_j^((N-cq)/L) t^(cq).

The exponent is a nonnegative integer, and every such word has length N.
Its signed letter sum is cq, so H(w_(j,c))=(1+c^2)N.

Fix a window length h and epsilon>0. For j>=h, the periodic infinite word
B_j B_j ... has exactly uniform h-window frequencies in each whole period.
In any interval of length at least epsilon N, the two partial periods cost
O(L) window positions and the terminal t-run costs at most cq=O(L^2).
The transition endpoints cost O(h). Dividing by epsilon L^4 shows, uniformly
over such intervals, that each window frequency tends to 2^(-h).
This proves the claimed local statistical uniformity.

Now fix K configurations and assign each w_(j,c), c=0,...,K, a configuration
arbitrarily. For each j, two distinct c values share a configuration. There
is an infinite subsequence with the same pair, since only finitely many
pairs occur. Their value ratio is the fixed number (1+c_1^2)/(1+c_2^2),
different from one. They therefore cannot both have relative error tending
to zero from a common positive quantity indexed by their common length and
configuration. No regularity assumption on the configuration assignment is
needed.

Finally H is not a Collatz certificate. The binary words below the leading
1 for 5 and 8 are ft and fff, with values H=2 and 12. For 14 and 7 they
are ttf and tt, with values 4 and 6. Both shortcut transitions increase H.
The counterexample blocks a generic concentration premise only; a replacement
must use more structure than a finite signed representation and window
statistics.
