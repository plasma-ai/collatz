---
name: theory/models_computation/source_elimination/L10062_unpaid_ge_reentries/_proof
desc: "Original 27 has successive full binary-language entries before any eligible donor payment; rank stopping characterizes eventual payment under induction."
tags: []
sources: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:00:38Z
---

# theory/models_computation/source_elimination/L10062_unpaid_ge_reentries/_proof

Use the canonical rank and head identity of
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050]].
Here H(R) means termination for every positive original of rank below R.

## Eventual payment and rank stopping

An eligible donor meeting implies termination by H(R). Termination
implies a later rank decrease because rho(1)=2<R. Conversely suppose
rho(T^t n)=Q<R. Write v for the odd part of T^t n and b=v3(v+1).
The positive canonical head h=Q-1 has full rank Q and reaches v in
b native odd steps. The source reaches v at clock t+v2(T^t n).
This gives the positive integral donor and both clocks explicitly.
No bound on either clock is inferred.

Consequently the full supplier-plus-exhaustion induction step is
not already a weaker keystone. This equivalence does not prohibit a
constructive supplier proof or an auxiliary theorem with a different scope.

## Complete lower-rank certificate at 27

For Q=2^k*w with gcd(w,6)=1, the odd originals of rank Q are exactly

    2^a*3^(k-a)*w-1,    1<=a<=k.

Enumerating all Q<28 gives exactly

    1,3,5,7,9,11,13,15,17,19,21,23,25,29,35,53.

Every literal trajectory of these sixteen integers reaches 1--2. Their
union has maximum80. The exact enumerator in the closure evidence checks
each full trajectory and intersects the complete source trajectory with
this union. The first such intersection is at source59; the first rank
decrease is at57, with value92 and rank16.

Even originals add no omitted earlier meeting. Before their odd part,
their ranks remain the original lower rank, so a meeting would be a
source rank decrease. Afterwards they lie in the enumerated union.
Thus no eligible positive donor meets source27 through56, with no
restriction at all on the donor clock. Completeness comes from the
finite fibers and the even-alias argument, not from a donor-clock cap.

## The actual exit and next entry

Let d_G(x) be the number of initial matching native letters before the
first mismatch with the language {1101110,1110110}^omega, starting at
a block boundary at x. The complete positive calculation gives

| source clock | value | rank | d_G |
| ---: | ---: | ---: | ---: |
| 2 | 62 | 32 | 0 |
| 3 | 31 | 32 | 3 |
| 11 | 91 | 92 | 10 |
| 26 | 167 | 112 | 10 |

The entry at11 contains a full seven-letter block and three more
matching letters. Its mismatch is at21. The source path from21 to26
is 593,890,445,668,334,167. The new entry at26 again has a full block
and ten matching letters. Neither entry nor their intervening exit
is paid at the unchanged original price28.

This refutes payment before the next full GE entry and a strict decrease
of the pair (fixed R,d_G) across such entries. Replacing R by current
rank makes that coordinate increase and loses the original-price
obligation. It does not refute a construction allowing several unpaid
exits before a later payment.

Rank decrease is also different from ordinary numerical descent:
79,119,179,269,404,202,101 stays at least79, while ranks80 and68
occur at its first and last values. All checks retain one ordinary
positive source; no rational limit or favorable lift is substituted.
