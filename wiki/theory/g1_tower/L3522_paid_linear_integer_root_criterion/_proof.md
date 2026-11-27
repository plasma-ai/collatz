---
name: theory/g1_tower/L3522_paid_linear_integer_root_criterion/_proof
title: "Proof: Integer-root criterion for paid linear images"
desc: After the cost is paid, root separation for the constructed sources is exactly finite integer-bank nonrealization.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Integer-root criterion for paid linear images

***

If eta is outside the finite set S_b, the maximum of v2(eta-a) over that set is finite. Each L3521 image h(u+vz) has odd slope hv. If it had root a in S_b, its value at eta would have order exactly v2(eta-a), contradicting sufficiently large nu. Its gain tends to infinity by L3521. This proves (i)->(ii); (ii)->(iii) is immediate.

For (iii)->(i), suppose eta=a in S_b. The evaluated image at a is a nonzero ordinary integer, divisible by both 2^nu and its full coefficient content. Its absolute value is at most the full literal norm W_(L,b). L3498 therefore gives 2^nu oddpart(content)<=W, contradicting the stated gain.

Finally suppose eta=-M. The primitive collision coefficients obey max(|u|,|v|)<=2^(nu/2). Thus

```text
|u-Mv| <= (1+M)2^(nu/2) < 2^nu
```

for every sufficiently late collision. Its congruence forces u=Mv. Coprimality and v>0 give (u,v)=(M,1).

For the positive-offset multiplier-three orbit eta=-x_0, this identifies the remaining root condition with exclusion of the same positive integer bank, once critical growth is supplied. It does not establish that H1 forces that exclusion. A negative-offset bank is positive instead; the negative-bank guard cannot be applied to it.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
