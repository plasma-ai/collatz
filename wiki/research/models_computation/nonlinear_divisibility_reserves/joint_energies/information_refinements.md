---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/information_refinements
desc: "Exact information and separability obstructions leave Q2 and adjacent-profile coupling open; a local product pays an infinite creation domain."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T17:57:18Z
---

# research/models_computation/nonlinear_divisibility_reserves/joint_energies/information_refinements

***

All results here are author-recorded. The target remains termination of
every ordinary positive integer. No global natural rank is constructed.
Use the [profile and exit conventions](_index.md): local data f, signed
binary population P_h, energies Q_p, exit E and odd clock k.

## What an information quotient must satisfy

Let X consist of 1 and the positive even ternary units. Let F:X->V have
finite fibres and separate the halt, F^(-1)(F(1))={1}; retaining H is
sufficient. For every even unit n>=2 put an edge

```text
F(n) -> F(E(n/2)), with weight k(n/2)+1.
```

There exists S:V->N, S(F(1))=0, paying every edge by its weight if and
only if the quotient has no infinite directed path. Necessity follows
by natural descent with positive integer payments. Conversely the graph
has finite outdegree, counting parallel edge instances, because each
fibre is finite. If finite paths from one vertex had unbounded length,
their finitely branching path tree would have an infinite branch. Thus
there are only finitely many paths from that vertex; their maximum total
weight defines S. The halt is a sink. This includes the edge 2->1.

For identity F this criterion is equivalent to the target, after the odd
lift and finite nonunit-exit clock. A coarser quotient imposes an additional
condition and need not be well founded even if every integer terminates.
The criterion is not a strictly weaker keystone or a rank construction.

[[theory/models_computation/L9904_two_energy_information_return/_index|L9904 returns F0=(f,Q0,Q1) along two actual paths]].
It excludes every function of F0, including all mixed positive parts
and all local guards using only those data. The fixed two-energy
coefficient problem is therefore false as a global construction.
[[theory/models_computation/L9905_separable_profile_obstruction/_index|L9905 separately excludes arbitrary separable readouts]]
A(f)+sum_(h=2..H) g(H,h,P_h) by a positive integer balance on 2713
compressed edges. The balance leaves adjacent interactions uncanceled.
These are distinct, precisely scoped obstructions.

## Two tested information repairs

The Q2 extension is not returned by either short L9904 path: its endpoint
pairs are (21239,20935) and (35244,34556). The exact structured family

```text
64s+50 -> 48s+38 -> 54s+44, s=12t+5 or 12t+9,
```

has clocks 1,2, even unit endpoints, and endpoint valuations (1,0,2).
A search over 0<=t<200000000 reported 13151168 common q,H pairs among
400000000 sources, nineteen F0 returns and no (F0,Q2) return. The
nineteen witnesses are retained and independently replayed by the exact
evidence. The exhaustive-search code is retained as an optional discovery
tool; the default evidence replays witnesses, not the absence census.
The search is finite. Polynomially many feature values or concentration
does not prove a quotient cycle or exclude arbitrary additional moments.

Since only the source truncation contributes at binary position h=H,
P_H is 1 or -1, hence Q2>=H^2 for H>=2. In particular Q2 itself cannot
equal a fixed rational additive finite-machine output plus finitely many
fixed-centre valuations and H: every such expression grows at most
linearly in H. This separates that feature from L7717's additive
hypotheses, not every possible recovery or descent argument.
The two short returns also cease to be returns after adding one
even-exit lookahead, (F0(n),F0(E(n/2))): the next F0 observations
differ at their endpoints. This is only a first test of a different
information repair, with no proved global quotient or rank.

A natural candidate algebra is finite nonnegative combinations of
[v0 H^2 Q0+v1 H Q1+v2 Q2+v3 H^4]_+, with integral v and actual guards.
No globally paying coefficient list is known.

The second repair uses adjacent-profile readouts

```text
S(n)=A(f(n))+sum_(h=2..H(n)-1) g(H(n),h,P_h(n),P_(h+1)(n)),
```

with A,g natural-valued and S(1)=0. This supplies a total lower bound.
An exact finite prototype has 2231 positive integer indicator
coefficients. It pays 2792 compressed edges and all their 6482 native
steps, including the 191 packet edges, the four sources 514,560,517,523,
and 2->1. Its minimum compressed margin S(n)-S(E(n/2))-k(n/2)-1 is
1020. Its global payment is false at 2^128->2^127: both raw reserves
and both lifted ranks are zero. The finite indicator support is not an
all-height construction. The general adjacent class remains unrefuted.

The exact common-trunk identities P(n)=C+D and P(E(n/2))=C+I from
[[theory/models_computation/L9899_common_trunk_energy_transport/_index|L9899 preserve the actual deletion and insertion correlations]].
A global adjacent construction must bound the difference of its two
joint readouts on (C_h+D_h,C_(h+1)+D_(h+1)) and
(C_h+I_h,C_(h+1)+I_(h+1)), including unequal height ranges and A's switch.
No independent profile realizer or free Gram cone replaces this domain.

## An all-height polynomial test and its repair

Consider the 288 pieces

```text
M[a,b,d,p,r](n)=sum_(h=2..H-1) h^p (H-h)^r [a P_h+b P_(h+1)]_+^d,
```

where (a,b) is one of the sixteen primitive pairs in [-2,2]^2,
d=1,2,3, and (p,r) is (0,0),(1,0),(0,1),(2,0),(1,1),(0,2).
Nonnegative q-guarded combinations with H and arbitrary corrections
vanishing above H=64 cannot pay globally. Take n=7*2^(k+1)-2 and
e=7*3^k-1 for k=95 or 127. Both states are 41 and all endpoint heights
exceed64. For k=95 the heights are 99 and 154 and every piece drop is
negative, with maximum -120; for k=127 they are 131 and 205 with maximum
-202. H also increases. Exact native replay proves the scoped cone
exclusion. It says nothing about arbitrary all-height local products.

The natural local product S0(n)=H(n)^2*v2(n+10) pays both examples:
its drops are 5687 and 9458. More generally it pays a whole compatible
creation domain. Let n=2^(k+1)u-2 be an even unit, u positive odd,
k>=3, H=bitlen(n)>=5, and e=3^k u-1. Assume v2(e+10)=1,
equivalently u==(-1)^k mod 4. Then v2(n+10)=3. Write k=3a+r,
0<=r<=2, and L=bitlen(u). The inequalities 3^k<=2^(5a+2r)
and n>=2^k u give

```text
G=bitlen(e)<=L+5a+2r<=H+2a+r<=5H/3.
```

The last step uses r<=2L and H>=k+L. Therefore

```text
S0(n)-S0(e)=3H^2-G^2>=2H^2/9>=H>=k+1.
```

Also, when 8 divides n, both n and n/2 have b10=1 and the halving
drop is 2H-1. These all-height inequalities use the actual +1 exit law
and 27<32. They do not pay switching outside their domains: the lift
R0=S0(E)+k fails 14->7 with values 48->53 and 20->10 with 25->32.
Every required signed 3x-1 and 5x+1 control cycle still has a negative
edge and zero total drop for this readout.

Adding local powers and offset adjacent hinges to the global formula
gave numerical infeasibility or solver errors in the tested finite
systems. No exact dual was obtained; those enlarged classes remain
open. This is not an additional theorem of impossibility.

## Exact remaining link

Construct a finitely described natural adjacent or Q2-mixed reserve and
prove its payment on every even unit, including the halt edge, actual
state switches and unequal profile lengths. The local product lemma
pays specific creation and halving domains but supplies no switching
budget. The finite adjacent prototype shows that the separable balance
can be escaped; it does not supply an all-height formula. The separate
[block-word exclusion](block_words.md) remains an explicit additional
arithmetic target. No proved equivalence makes either proposed algebra
necessary for the conjecture.

The [literal switching repairs](switch_reserves.md) preserve natural
lower bounds through positive parts while using the actual next odd-run
length as a guard. Exact counterexamples exclude the tested gradient
and 109-feature contrast cones. They leave arbitrary joint thresholds
and nonseparable adjacent readouts open; neither more sampled payment
nor a new guard alone closes the all-height inequality.
