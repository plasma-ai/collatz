---
name: theory/spine_potential/L10867_conditional_inherited_image_moment
desc: "The critical first-word image law has an open uniform moment bound for its actual next window."
tags: []
sources: []
id: L10867
statement: |
  Let f_(H,o)(b) count the actual first-H-step images as in L10866.
  For y>=1 set ell(y)=max(1,floor(log_2 y)),
  q(y)=(3/2)^o_ell(y)(y)/(5/4)^ell(y), with o_ell(y)(y) the odd
  count of that actual window. Put alpha=log_2 3 and
  M_(H,o)=binom(H,o)^(-1)sum_b f_(H,o)(b)q(3^o+b).
  There exist C<infinity,H0 such that M_(H,o)<=C for every H>=H0
  and integer o with (H-2)/alpha<o<=2H/3.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10867_conditional_inherited_image_moment

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

This conditional moment (CM) is open. On the complete tested bands
B_8 through B_18 in its stated critical range, its minimum is
56341504/68359375 at (H,o)=(9,6), and its maximum is
3317184/2734375 at (8,5). Thus the unit bound for all H>=8 is false;
an eventual unit bound is not refuted. C=2 passes that finite rational test.

Here is its exact role. If gamma(z)>2, each of the two surviving endpoint
conditions forces its own odd count >(H-2)/alpha. For a fixed first o
in the critical range, the second length is at most 1+alpha o. Markov's
inequality and CM bound the surviving fraction by
C(5/4)^(1+alpha o)(3/2)^(-(H-2)/alpha). The first o>2H/3 tail is
binomial. Let p=1/alpha, I=1-h(p), and
delta=log_3(3/2)-log_2(5/4). Summing the critical first-count tail gives

```text
#{z in B_H:gamma(z)>2}<=C'2^((1-delta2)H),
delta2=min(1-h(2/3),I+delta)>I.
```

For this summation the binomial tilt (5/4)^alpha/[1+(5/4)^alpha]
is below 5/8<p, so its upper tail is bounded by a fixed multiple of
2^((h(p)+log_2(5/4))H). The last multiplier yields I+delta.
One can certify the tilt inequality using alpha<8/5 and
(5/4)^8<(5/3)^5. Also delta>47/1000 by the integer certificates
in [[theory/spine_potential/L10868_joint_likelihood_consumer/_index|L10868]]. This conditional implication does not reinitialize a second
complete residue band.

No propagation to later, conditioned source laws is proved. The local
induction candidate is refuted by [[theory/spine_potential/L10880_inherited_image_local_induction/_index|L10880]], and the information-only
Holder barrier in [[theory/spine_potential/L10881_sparse_source_holder_barrier/_index|L10881]] does not refute CM itself. The precise unpaid
input is the correlation of the actual first-word image measure with q.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
