---
name: theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_proof
title: "A length-independent closing bound \u2014 proof"
desc: "Exact scope and argument for the author-recorded claim."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A length-independent closing bound — proof

***

Multiplying the return ratios around one positive cycle gives

    Lambda=sum_i log(1+1/(3^t_i*z_i))>0,
    3^t_i*z_i=8u_(i+1)-1.

Thus Lambda<sum_i 1/(8u_i-1). Apply L10109 with the L10106 floor
F=16874602496. Exact rational summation through r=800 and the explicit
geometric upper tail give an upper bound smaller than 1.698479421e-10.

Put alpha=8ln2/ln(3/2). Then Lambda=ln(3/2)(m alpha-T). The
evidence encloses ln2 and ln3 using 700 terms of

    ln x=2 sum_(j>=0) z^(2j+1)/(2j+1), z=(x-1)/(x+1),

with upper remainder 2*z^(1401)/(1401*(1-z^2)). Rational endpoints
are propagated through the continued-fraction algorithm only while
their next partial quotients agree. Every positive-error lower
semiconvergent is tested. The first one below the displayed upper
bound has (m,T)=(992331170,13571210719). The preceding lower record
is (116282759,1590293516), with Lambda>4.233739537e-10.
All earlier lower records are checked above the bound.

The determinant-one Euclidean bases imply that every new minimum of
q*alpha-p>0 among bounded positive denominators is a lower convergent
or lower intermediate convergent: resolving (p,q) in two consecutive
bases gives the intermediate points until the next basis change.
Therefore an earlier denominator satisfying the required strict upper
bound would force an earlier record also satisfying it, which the
complete interval test excludes. This proves the stated period floor.
An aggregate pair passing this necessary test is not a closing word.
