---
name: theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption
desc: "A positive-dimensional irrational fast-grammar set avoids formal merger with all power donors and two additional donor formulas."
tags: []
sources: []
id: L10022
statement: "Let T use the odd affine branch (3x+1)/2 and even branch x/2 on 2-adic integers, and let x_0=Y-10. Every native word w(OOE|OOOE)^infinity with w=OOOO OOE OOOE OOOE avoids equal-clock formal merger with every donor 3^d*Y-1 (d any integer), Y/9-5 and Y/3-10. Formal merger means equality of the two finite affine functions of Y. The 2-adic realizations Y of these words have an irrational subset of Hausdorff dimension at least s, where 2^(-3s)+2^(-4s)=1, on which v2(Y-rho)<=8 log2 H(rho)+34 for every reduced rational rho=a/b with positive odd b and H=max(|a|,b). This statement neither produces a positive integer survivor nor excludes any other donor formula."
status: proved
tier: 0
depends_on: ["L10007"]
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:15:14Z
---

# theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_proof|_proof]]: A real critical test separates source and donor signs; a cylinder measure preserves irrational rational-separation bounds.

***

Let T use the odd affine branch (3x+1)/2 and even branch x/2 on 2-adic integers, and let x_0=Y-10. Every native word w(OOE|OOOE)^infinity with w=OOOO OOE OOOE OOOE avoids equal-clock formal merger with every donor 3^d*Y-1 (d any integer), Y/9-5 and Y/3-10. Formal merger means equality of the two finite affine functions of Y. The 2-adic realizations Y of these words have an irrational subset of Hausdorff dimension at least s, where 2^(-3s)+2^(-4s)=1, on which v2(Y-rho)<=8 log2 H(rho)+34 for every reduced rational rho=a/b with positive odd b and H=max(|a|,b). This statement neither produces a positive integer survivor nor excludes any other donor formula.

The [proof](_proof.md) is author-recorded, tier0, without independent
adversarial verification. It uses
[[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_index|L10007's cylinder-measure rational-exclusion estimate]]
after a fixed15-letter prefix. The two extra formulas are related to the
positive entrances of [[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021]], but this construction does
not retain Y=3^A for an ordinary positive integer A.

## How to verify

Read the real-interval sign argument and the measure estimate in the proof.
The finite relative states can be recomputed from the repository root with:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/main.py
```

The finite check does not substitute for either infinite argument.

## Roadmap

The stated formal obstruction is closed at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/_index|Arithmetic payment on the prescribed positive family]]
and the scope of all affordable heads remain open.
