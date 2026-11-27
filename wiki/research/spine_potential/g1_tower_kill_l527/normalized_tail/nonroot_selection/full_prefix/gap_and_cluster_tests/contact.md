---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/contact
desc: "Exact gap-aligned second-minimum tests, two-local kernel recovery and canonical cross-cut separation with its full norm cost."
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/contact

***

All arguments here are author-recorded. Finite formal words are not an
actual infinite integer orbit.

## Gap-aligned contact comparisons

Write r_2=(log2(lambda_2)-n log2(3)-J_(n-1))/n. The threshold is2/5.
The evidence retains the complete source, rational metric and odd-saturated
image. The actual pass test uses exact arithmetic:

    (lambda_2^2)^5 <= (3^n 2^J_(n-1))^10 2^(4n).

Cuts are at deep starts, the next ordinal, midpoints and exits of the paired
and alternating words; the less structured seed3 critical-density word is
tested at two anchors of depths60 and63. Rounded illustrative results:

| Source and location | n | r_2 | Exact finite threshold |
| --- | --- | --- | --- |
| paired, depth9 start | 9 | about0.198 | pass |
| paired, later depth9 exit | 28 | about0.994 | fail |
| paired, next deep start | 29 | about-0.361 | pass |
| alternating, depth9 exit | 18 | about0.721 | fail |
| alternating, next start | 19 | about-0.179 | pass |
| alternating, next start | 29 | about-0.309 | pass |
| critical, depth60 start | 28 | about0.276 | pass |
| critical, depth63 start | 119 | about-0.590 | pass |
| critical, depth63 middle | 150 | about-0.396 | pass |
| critical, depth63 last ordinal | 181 | about-0.537 | pass |

Many paired-word midpoint cuts are singular, including13,34,45,56 and67;
the first critical anchor's n29 and58 are singular too. A source gap does
not itself give normality at the desired location. Matrix regularization does
not make a singular Hankel order normal.

The further adversarial first test uses a long plateau (O^d E)^R followed by
runs of length d+1, then tending lengths. For d=3,5,8 and R=4,8,16, all
tested normal transition cuts pass; the anchor r_2 ranges from about-0.304
to-0.080. This is finite data, not an asymptotic bound for that family.

These finite tests do not settle the cofinal estimate. Some alignment effects are favorable,
some nearby cuts fail or are singular. The missing theorem must bound the
fully lifted second minimum, or an appropriately selected nonroot direction,
at cofinal cuts of one actual H1 source. The sparse zero pattern has not
bounded the residual full-prefix Schur system, its signed correction,
complete odd divisor or chosen direction. A critical source can have a long
gap and still leave a large residual system. No finite table bridges this.

### Faster exact kernel calculation

For rank two, saturate the coefficient kernel at TWO before saturating its
image at every odd prime. Start with two primitive integral rational-nullspace
rows. When their mod-two reductions coincide, replace one by their half-sum
and remove its integer content. The lattice index decreases until they are
independent modulo two. The resulting lattice has odd index in the full
integer kernel, so complete odd image saturation gives exactly the original
image. The rational coefficient metric is invariant under this basis change.
No binary content is dropped.

Both the complete metric and saturated Hermite basis were compared with the
retained LLL/Smith construction at43 normal actual-source cuts across all
three control charts. All agree. This avoids computing an unnecessary full integer-kernel saturation before
removing the odd index in the image.

## Canonical separation and its norm cost

The alternative was to use two cheap directions at different cuts. One bank
root cannot contain two nonproportional images. Their PARTICULAR lift costs
must be paid; the existence of cheap combinations does not suffice.

The choice deg P<n in the order2n kernel has FALSE adjacent-direction
separation. On the alternating word, n41 and42 give P=-1+128q^22 and qP,
with C also multiplied byq. Both cuts are normal but the directions coincide.

Use instead the diagonal pair: for h_n!=0 take P_n(0)=1,
deg P_n,deg C_n<=n and P_n f-C_n=0 modulo q^(2n+1). Consecutive normal
orders n,n+1 then do have distinct directions. Here is the exact proof.
Put m_j=f_(j+1), H_n=(m_(i+j)) and v=(m_n,...,m_(2n-1)). Reversing the
coefficients of P_n gives the monic moment-orthogonality system. Its next
residual is the Schur complement

    [q^(2n+1)](P_n f-C_n)
        =m_(2n)-v^t H_n^(-1)v=h_(n+1)/h_n.

The cross difference has degree at most2n+1 and all lower coefficients zero:

    P_n C_(n+1)-P_(n+1) C_n
        =(h_(n+1)/h_n) q^(2n+1).                        (P)

It is nonzero at q=2/3. Denominator clearing and complete odd image content
do not change that separation. Cofinal consecutive normal orders on arbitrary
H1 have not been established here.

The cost first test defeats the proposed easy supplier. On the SAME critical
source at n119 the canonical paid rate is about25.147, whereas the complete
second Gauss rate is about-0.590. At n181 these are about34.183 and-0.537.
Replacing an expensive canonical direction by a cheap combination can lose
the separation guarantee. There is no adjacent pair of canonical threshold
passes in the tested paired, alternating or critical samples. Individually,
5 of18 paired and4 of80 alternating normal canonical cuts pass. These are
finite failures of cheapness, not a cofinal refutation.

The repaired checker verifies (P) at every tested consecutive normal pair.
Controls include actual seeds27,6171, negative-sign17 and multiplier-five7.
The exact failure point is the paid norm of the separated directions and
their cofinal coverage. The fully optimized gap-aligned route remains live.
