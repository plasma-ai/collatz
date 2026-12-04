---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes
desc: "Terminal local slope from internal responses, with three separated-pattern consequences."
tags: []
sources: []
created: 2026-10-29T00:48:18Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes

***

Standing: author argument only. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|literal-source conventions]] retain actual primitive coefficients, signed normalizers and one positive rational full return. No integer coverage, probability theorem, source-proof acceptance or independent verification is asserted. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|runnable evidence]] reconstructs all required inputs.

Use mu_i=3^i/2^S_i, x_i=mu_i(x0+A_i), P=3^(K-1)/D,
F0=x0/P=3A_K<32, and C_i=mu_i(A_K-A_i). The deterministic
BOD bounds give 0<=C_i<=64 and local normalized inverse constants at
most 64. Write lambda_j for a complete normalized cluster slope and
Lambda=sum_j lambda_j. Assume x0>=1. In the separated applications below,
cluster spans are O(Theta), C0 is initial, and Theta>=c log(K+2).

## 1. Local terminal slope without an after-top window

[[theory/g0_cycles/L10891_internal_response_terminal_bound/_proof|The proof page of L10891]] holds this lemma and its proof. From the quiet bound on every internal gap alone it derives (LB) and then (LAST), the bound |lambda_r/mu_t| <= 48B+780*2^(L0+Lr) on the last cluster slope.

**Consequence.** All uses of LS in the retained three-cluster argument can
use LAST instead. Combining this with constant_transport.md and the retained
large-divisor geometric-quotient proof removes both the Theta*log K loss
and the terminal physical-gap hypothesis from L10887's class. The two
internal height/physical gaps still exceed a sufficiently large constant
times Theta; initial locality, actual content bounds and quiet internal
gaps remain hypotheses. This also supplies LS for the other patterns
below.

The fixed identity test covers 356 comparisons on the retained K306 and
K15601 sources. It includes 125 ending at K-1, 214 comparisons involving
two-active/pair reductions, two fallback comparisons and three with
canceled labels. This checks (LB), the exact identities and (LAST), not
the asymptotic probability of Q.

## 2. Three pattern deductions

All exclusions in this section assume the simultaneous actual content
bound s+log2(3)t=O(Theta) for each nonaligned form, separated ordered
clusters and Q on the internal gaps. They are deterministic author
implications, not new carrier or probability theorems. Every primitive
divisor remains actual.

### 2.1 (2,1,0)/(1,1,1): excluded

The last cluster contains only the second triangle's top label. For its
positive height gaps m,d and n=gcd(m,d), its primitive top coefficient is

    c_top=2^m*(2^d-1)/(2^n-1)
          >=2^(m+d-n-1)>=2^((m+d)/2-1).

Its actual normalized local slope is therefore at least
2^((m+d)/2-CTheta-1), contradicting LAST. This holds without an
after-top window. The finite check retained eight actual instances with
both primitive vectors, actual units and exact GI; two-active cases were
explicitly kept out of this genuine class.

### 2.2 Pair versus a genuine triangle spanning separated clusters: excluded

An ordinary pair contributes only locally bounded coefficients to any
cluster. Consider the genuine triangle's highest cluster, which is
noninitial because it spans at least two clusters.

If that cluster contains one triangle label, the previous lower bound on
its primitive top coefficient makes its local slope exponentially large
in the triangle's height width. A pair cannot cancel it to LS size.

If it contains two triangle labels, order those by height, with upper gap
m=O(Theta) and lower gap d large. In local slope coordinates its exact
contribution is

    (u/g)[2^(m+d)*(mu_c-mu_b)+mu_b-2^m*mu_c].

Here g<=2^m-1 is local; the distinct local multipliers have a nonzero
rational difference of size at least 2^(-CTheta). The displayed leading
term dominates the local remainder and the pair contribution, again
contradicting LS. Reordering the two high labels by height is legitimate;
their temporal order need not agree. Equal heights reduce the canonical
presentation to a pair and belong to the separate pair class.

This pays the mixed pair/genuine class when the genuine triangle spans
clusters. It does **not** pay a triangle wholly inside a higher cluster
compared with a crossing pair. The fixed tests retain: 15 actual spanning examples,
and 110 exact upper cancellations in the latter unpaid class. All those
110 residual roots are -1 on the declared window, including reduced
presentations; this is not a classification of arbitrary local words.

### 2.3 (0,2,1)/(1,1,1): excluded by the actual primitive quotients

Let the first
triangle have a,b in C1 and c in C2; the second has A in C0, B in C1,
C in C2. Order a,b by height so d=h_b-h_a>0. Put m1=h_c-h_b,
m=h_C-h_B and D=h_B-h_A. Thus d is local, m1-m is local, and m,D
are large. Both oriented forms and actual units u1,u2 are positive:
the far top contribution dominates the middle contribution.

First, LAST forces the whole top slope to vanish EXACTLY. Each primitive
top coefficient is 2^m_j times an odd integer. After clearing the local
binary/ternary denominators of the actual units and local multiplier,
a nonzero top slope has modulus at least 2^(min(m1,m)-CTheta), too
large for LS. No small-divisor assumption is used in this argument.

The exact top equality makes the ratio of Q(d,gcd(m1,d)) and
Q(D,gcd(m,D)) a power of three. Apply the retained complete repunit
classification, with D much larger than d and D>63. Its exceptional
unequal nontrivial lengths cannot occur. Therefore

    gcd(m,D)=D,  D divides m,
    Q(d,gcd(m1,d)) is one of 1,3,9.                  (REP)

Keep the 3 and 9 cases; this is not just the pure-unit-top case. Set
g1=2^gcd(m1,d)-1, e=m1-m, p=m/D, and reference all middle multipliers
at B. Write M_a=mu_a/mu_B and M_b=mu_b/mu_B. Exact primitive division,
without a growing unit expansion, gives

    lambda_1/mu_B = 2^m A0+u2*Q(m,D)+B0,
    A0=(u1/g1)*2^e*(M_a-2^d M_b)+u2,
    B0=-(u1/g1)*(M_a-M_b).                         (MID)

A0,B0,u2 have local rational height. Since
Q(m,D)<=2^(m-D+1), the local rational floor and D>CTheta force
A0=0 from LS. If p>=2, Q(m,D)>=2^D, so the same bound forces p=1.
The second triangle's bottom coefficient is now exactly one. The lowest
whole slope is -u2*mu_A, which is locally bounded; L10886's quiet descent
forces lambda_1=0. But MID gives lambda_1/mu_B=u2+B0>0, a contradiction.

The last inequality uses the following elementary order fact, checked
before building on it. If the source minimum is greater than 2048,
the order of any two nonclosing states is the order of their multipliers
mu_i. For an interval of length r>=36, DENS and 3^36>2^57 make its
multiplier greater than one. If r<36 and its multiplier is below one,
the complete finite list r<=35, r<=F<=r+2 floor((r+6)/4), F=r mod2
has maximum contraction multiplier 3^17/2^27. There are 30 contractions
in this superset list, and 64/(1-3^17/2^27)<2048. Since the normalized
intercept is at most 64, a contracting interval then strictly decreases
its state. An expanding interval strictly increases it. Reverse temporal
order gives the same comparison. Hence h_a<h_b implies mu_a<mu_b,
so B0>0. BOD's source minimum tends to infinity, making this an eventual
deterministic condition, not an unproved logarithmic height estimate.

The first test has 177 actual matched-top comparisons on K15601; REP
has quotient 1 in 147 cases and quotient 3 in 30. Every MID identity
was checked exactly and every B0 was positive. None had A0=0 or a zero
middle slope, and none was close. The proof retains quotient 9 even
though this finite test did not encounter it. Actual divisor exponents
2612 and nearby values remain in these inputs.

[[theory/g0_cycles/L10891_internal_response_terminal_bound/_index|L10891 records the terminal bound]]. The pattern deductions also use [[theory/g0_cycles/L10886_quiet_lowest_slope_descent/_index|L10886 quiet descent]] and [[research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces|the complete repunit lemma]]. Their finite tests are terminal_slope_checks.py, mixed_resonance_checks.py and transport_controls.py.
