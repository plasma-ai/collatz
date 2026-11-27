---
name: theory/models_computation/L11244_cofinal_useful_contact_families/evidence
title: "Exact evidence for the cofinal useful family"
desc: "Complete integer inverse witnesses, every family contact and original price, binary rank and boundary censuses, and native nonunit and fixed-source controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:25:28Z
---

# Exact evidence for the cofinal useful family

[[theory/models_computation/L11244_cofinal_useful_contact_families/_index|..]]

[[theory/models_computation/L11244_cofinal_useful_contact_families/evidence/main.py|main.py]]: ...

***

From the repository root, in the prepared project environment:

```sh
uv run --no-sync python wiki/theory/models_computation/L11244_cofinal_useful_contact_families/evidence/main.py
```

The same command with `python -O` retains every obligation. Expected
runtime is under three minutes on one thread; there is no quick mode.
Arithmetic is integral or rational using python-flint. The checker uses
the retained L11240--L11243 algebra helpers, resolved by repository paths.
It requires no private files, external service or floating-point reduction.

The input assets retain actual integer right inverses for eleven native
families, seven periodic stress families and four families at the unchanged
ceiling-3/2 source 7. The matrices were obtained from the full Hermite image
and reduced modulo its complete integer kernel. They are witnesses, not
claims of an optimal reduction. The checker reconstructs C and verifies
CA=delta I, computes the full index and minimum scalar independently,
constructs every F_a,G_a, and checks every contact and actual value.
It clears the whole original denominator, computes each full coefficient
content and checks primitive precision at the retained original. Reference
values in the assets are checked consequences of these witnesses, not
cached proof of their validity.

The finite grid covers every binary word of the minimal length 3J at
J=1,2,3,4. Its normal counts are 4,38,312,2872; adding one unused
last digit would double them. Prime support and the balanced scalar
bound are tested throughout. The 221 retained boundary words cover
J=1,...,8; their 167 normal blocks also check equality with the whole
once-divided contact space. All binary words of length ten give 2560
normal-jump checks over F_2 and 2850 over F_3. These are finite tests
of the separately proved cofinal argument.

Nine periodic words through J=48 test their exact image indices and
the independent positive linear repair Y_D-Y_0 with its full primitive
price. Explicit failures cover the extra-contact rank shortcut, an
insufficient squared-Hankel scalar, a positive old-family common root,
and unrefunded odd scalar cost. The fixed-square witness verifies that
its primitive original polynomial is unchanged despite added contact.

These tests establish their stated finite algebraic properties. They
provide no cofinal coefficient bound, infinite positive native example,
independent verification tier or proof of native termination.
