---
name: research/g0_cycles/trace_integrality/admission_correlations
desc: "Exact control ratios and a positive binomial identity leave source-conditioned ordinary target existence open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:41:23Z
---

# research/g0_cycles/trace_integrality/admission_correlations

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/admission_correlations/evidence/_index|evidence/]]: Exact small-cycle enumeration, selected-coordinate witnesses, field ratios and finite binomial checks.

***

The target is a source-conditioned construction of a positive literal
ordinary cycle of lower primitive rank. The
[[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|full-algebra product criterion transfers integrality]]
under its denominator condition. These author-recorded first tests do
not supply a universal construction or a barrier to all signed descent.
No independent verification is claimed.

## Selected coordinates and exact controls

For a word e of length K, total A and prefixes S_i, set
rho_e(Y)=sum_i 2^S_i Y^(K-1-i) and D=2^A-m^K. When gcd(K,A)=1
and alpha^K=2, the original variable is Y=alpha^A. Thus the
[[theory/g0_cycles/L2651_selected_ideal_norm_barrier/_index|selected ideal]]
tests p_e=rho_e(alpha^A), not rho_e(alpha). The complete integer rows
m*x_i+b=2^e_i*x_(i+1) telescope to

```text
b*p_e=(alpha^A-m)*G_e(alpha^A),
G_e(Y)=sum_i x_i*2^S_i*Y^(K-1-i).
```

At b=1 the quotient is integral because the x_i are integers. For
noncoprime counts retain L2646's full algebra, including every component.
The positive-root field alone is insufficient.

The admitted 3x-1 word (1,1,1,2,1,1,4) has states
(17,25,37,55,41,61,91), K=7,A=11,D=-139. Modulo 139, alpha=88
satisfies alpha^7=2 and alpha^11=3. Exact evaluation gives
rho_e(88)=21, but rho_e(3)=0. The substitution matters on an actual source.

The [[research/g0_cycles/trace_integrality/admission_correlations/evidence/_index|complete small-control enumeration]]
finds the following cycles:

| map | word | odd states | rank (period, maximum) |
| --- | --- | --- | --- |
| 3x-1 | (1) | (1) | (1,1) |
| 3x-1 | (1,2) | (5,7) | (2,7) |
| 3x-1 | (1,1,1,2,1,1,4) | (17,25,37,55,41,61,91) | (7,91) |
| 5x+1 | (1,4) | (1,3) | (2,3) |
| 5x+1 | (1,3,3) | (17,43,27) | (3,43) |
| 5x+1 | (1,1,5) | (13,33,83) | (3,83) |

These lists are exhaustive through odd period seven and three,
respectively. The product bounds are 2^A<3^K for positive minus
cycles and 5^K<2^A<=6^K for positive five-map cycles. Enumerate all
positive compositions within these bounds and check every literal row.

There are four descending pairs with nonfixed odd targets: minus
17->5; five 13->17, 13->1 and 17->1, naming starting states.
The minus control therefore does have a period-two target. Its
36-candidate failure in the
[[research/g0_cycles/trace_integrality/selection_geometry/_index|rounding experiment]]
is only about that restricted same-period class. Negating minus states
gives the negative ordinary controls with identical words and absolute
maximum comparisons. The
[[theory/g0_cycles/L2650_mechanical_minimum_law/_index|three least changed-forcing controls]]
have no nonfixed lower-rank targets by their retained leastness proof;
their fixed states x=b are excluded here.

## Ratios and changed ideals

For each pair let L=lcm(K,K'), T^L=2 and
p_e=rho_e(T^(LA/K)), p_v=rho_v(T^(LA'/K')). All sample counts are
coprime. The exact norms use these degree-L fields and canonical phases.
The displayed valuations are of rational norms, not separate prime ideals.

| pair by maxima | equal density | norm of p_v/p_e | (v_2,v_3) |
| --- | --- | --- | --- |
| minus 91->7 | no | -1/58310051841196838410220873344614400 | (-84,0) |
| five 43->3 | no | -343/1327104 | (-14,-4) |
| five 83->3 | no | -343/3240000 | (-6,-4) |
| five 83->43 | yes | 16/25 | (4,0) |

None is a rotation, a power representing the same primitive cycle, or
a norm-one ratio in this normalization. For the last pair alpha^3=2,
Y=alpha^7=4alpha, and reduction modulo Y^3-128 gives

```text
rho_e=Y^2+2Y+4, rho_v=Y^2+2Y+16,
rho_v=Gamma*rho_e, Gamma=(Y+8)/10=(2alpha+4)/5.
```

The odd denominator 5 is prime to D=3, so L2646 applies. The literal
cycles verify maximum decrease from 83 to 43.

At unequal densities the ideals are I_e=(T^(LA/K)-m) and
I_v=(T^(LA'/K')-m). Their common ambient field does not transfer
membership. For five-map descents to (1,3), they contain determinants
3 and 7, respectively, so are comaximal. A ratio formed from an
already admitted target incorporates the missing admission information.
Also, ratios contain no forcing b and are unchanged under simultaneous
negation of b and the states. Their norms supply no stated sign-sensitive
selector; an oriented positive-source input would need its own argument.

## Explicit binomial repair and remaining construction

For n>=1 set e=(1,1,2n+1), v=(1,n+1,n+1), A=2n+3. In
Q[Y]/(Y^3-2^A), direct multiplication gives

```text
rho_v=Gamma*rho_e,
Gamma=(Y+2^(n+1))/(2*(2^n+1)).
```

Indeed (Y-2)*rho_e=2^A-8; reducing (Y-2)*rho_v gives the stated
quotient. Its full odd-denominator certificate is
gcd(2^n+1,2^A-m^3)=1, equivalently gcd(2^n+1,m^3-8)=1.
The finite test n=1,...,12 for m=3,5 checks exact product identities,
maximum decrease in every positive rational example, and admission of
every target whose source is admitted and whose certificate holds.
Only n=2,m=5 is an admitted source in this sample. At n=9,m=3 the
certificate fails: 19 divides both 2^9+1 and D=2097125.

The entire n>=1 family has no positive ordinary 3x+1 source:
rho_e(3)=19 for all n; n=1 gives D=5 not dividing 19, and n>=2
gives D>=101>19. This explains the control identity but supplies no
ordinary source. It does not refute binomial normalization on other words.

The open construction must choose a nonmonomial multiplier from one
ordinary source, control its odd denominator against the full determinant,
decode every positive literal letter, and lower original primitive rank.
The [[theory/g0_cycles/L2659_source_row_binomial_law/_index|exact source-row binomial law classifies the direct operation and gives its full prime-power criterion]].
Binary sources require a stronger operation; the
[[research/g0_cycles/trace_integrality/source_selection/_index|source-selection argument tests cofactor units and products with nonword intermediate vectors]].
The [[research/g0_cycles/trace_integrality/cofactor_descent/_index|integer-cofactor sketch]]
keeps a separate global periodic correction route and its exact gaps.

Any finite ratio sample lies in a finite union of singleton families.
Without a restricted family specified in advance, a finite classification
cannot distinguish mechanisms. A family explaining all controls need not
contain every ordinary supplier; an unexplained pair refutes at most that
family's exhaustiveness on the sample. A uniform-residue heuristic likewise
does not rule out counting conditioned on an actual integer source. No
general correlation barrier or solution of L526 follows.
