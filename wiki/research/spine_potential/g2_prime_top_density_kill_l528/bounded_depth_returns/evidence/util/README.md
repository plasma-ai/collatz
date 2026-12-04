# Local exact return arithmetic

Saturated integer kernels, explicit arithmetic obligations, literal
orbit checks, CRT interval recursion and primitive Hankel helpers.

These helpers are called by the [evidence entry point](../main.py).
`arithmetic.py` handles complete order images and positive completions;
`bilateral.py` handles exact P5 intervals; `hankel.py` handles primitive
forms and assignment certificates. `checks.py` keeps every obligation
active under optimized Python. None depends on disposable run data.

`return_minors.py` handles arbitrary row and column sets, complete
content, exact spans and control depths. `return_borders.py` keeps
common denominators and signed contents in the border identities.
`recurrence_bounds.py` and `recurrence_defects.py` check the finite-state
and first-defect formulas and the sparse example. `periodic_forms.py`
and `canonical_seeds.py` handle periodic mismatch certificates and
literal seed quotients. `return_checks.py` replays every retained
integer lift from its required inputs and calls these finite checks.
